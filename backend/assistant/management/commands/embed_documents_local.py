from django.core.management.base import BaseCommand

from assistant.embedding_utils import local_hash_embedding
from assistant.models import Document, DocumentChunk


class Command(BaseCommand):
    help = "Create local development embeddings for document chunks."

    def handle(self, *args, **options):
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

        document_ids = set()

        for chunk in chunks:
            chunk.embedding = local_hash_embedding(chunk.content)
            chunk.embedding_model = "local-hash-1536"
            document_ids.add(chunk.document_id)

        DocumentChunk.objects.bulk_update(
            chunks,
            ["embedding", "embedding_model"],
        )

        for document_id in document_ids:
            Document.objects.filter(id=document_id).update(
                status="embedded"
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Embedded {len(chunks)} chunks locally."
            )
        )