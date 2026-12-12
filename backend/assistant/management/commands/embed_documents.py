import os

from django.core.management.base import BaseCommand, CommandError
from openai import OpenAI

from assistant.models import Document, DocumentChunk


EXPECTED_DIMENSIONS = 1536


class Command(BaseCommand):
    help = "Generate OpenAI embeddings for document chunks."

    def add_arguments(self, parser):
        parser.add_argument("--batch-size", type=int, default=50)
        parser.add_argument("--force", action="store_true")

    def handle(self, *args, **options):
        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        model = os.getenv(
            "OPENAI_EMBEDDING_MODEL",
            "text-embedding-3-small",
        )

        if not api_key or api_key == "your_key_here":
            raise CommandError("OPENAI_API_KEY is not configured.")

        queryset = DocumentChunk.objects.filter(
            document__is_active=True,
        ).select_related("document")

        if not options["force"]:
            queryset = queryset.filter(embedding__isnull=True)

        chunks = list(queryset.order_by("id"))

        if not chunks:
            self.stdout.write("No document chunks need embedding.")
            return

        client = OpenAI(api_key=api_key)
        document_ids = {chunk.document_id for chunk in chunks}

        Document.objects.filter(id__in=document_ids).update(
            status="pending"
        )

        for start in range(0, len(chunks), options["batch_size"]):
            batch = chunks[start : start + options["batch_size"]]

            response = client.embeddings.create(
                model=model,
                input=[chunk.content for chunk in batch],
            )

            results = sorted(response.data, key=lambda item: item.index)

            for chunk, result in zip(batch, results):
                if len(result.embedding) != EXPECTED_DIMENSIONS:
                    raise CommandError(
                        f"Expected {EXPECTED_DIMENSIONS} dimensions, "
                        f"received {len(result.embedding)}."
                    )

                chunk.embedding = result.embedding
                chunk.embedding_model = model

            DocumentChunk.objects.bulk_update(
                batch,
                ["embedding", "embedding_model"],
            )

        Document.objects.filter(id__in=document_ids).update(
            status="embedded"
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Embedded {len(chunks)} chunks with {model}."
            )
        )