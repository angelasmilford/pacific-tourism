import os

from django.core.management.base import BaseCommand, CommandError
from openai import OpenAI

from assistant.models import Document, DocumentChunk


EXPECTED_DIMENSIONS = 1536


class Command(BaseCommand):
    help = "Generate OpenAI embeddings for document chunks."

    def add_arguments(self, parser):
        parser.add_argument("--batch-size", type=int, default=50)

    def handle(self, *args, **options):
        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        model = os.getenv(
            "OPENAI_EMBEDDING_MODEL",
            "text-embedding-3-small",
        )

        if not api_key or api_key == "your_key_here":
            raise CommandError(
                "Set a real OPENAI_API_KEY in .env before embedding."
            )

        chunks = list(
            DocumentChunk.objects.filter(
                embedding__isnull=True,
                document__is_active=True,
            )
            .select_related("document")
            .order_by("id")
        )

        if not chunks:
            self.stdout.write("No pending document chunks.")
            return

        client = OpenAI(api_key=api_key)
        batch_size = options["batch_size"]
        document_ids = set()

        for start in range(0, len(chunks), batch_size):
            batch = chunks[start : start + batch_size]

            response = client.embeddings.create(
                model=model,
                input=[chunk.content for chunk in batch],
            )

            embeddings = sorted(response.data, key=lambda item: item.index)

            for chunk, result in zip(batch, embeddings):
                if len(result.embedding) != EXPECTED_DIMENSIONS:
                    raise CommandError(
                        f"Expected {EXPECTED_DIMENSIONS} dimensions, "
                        f"received {len(result.embedding)}."
                    )

                chunk.embedding = result.embedding
                document_ids.add(chunk.document_id)

            DocumentChunk.objects.bulk_update(batch, ["embedding"])

        for document_id in document_ids:
            has_pending_chunks = DocumentChunk.objects.filter(
                document_id=document_id,
                embedding__isnull=True,
            ).exists()

            if not has_pending_chunks:
                Document.objects.filter(id=document_id).update(
                    status="embedded"
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"Embedded {len(chunks)} document chunks."
            )
        )