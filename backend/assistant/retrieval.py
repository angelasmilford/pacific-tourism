from pgvector.django import CosineDistance

from assistant.embedding_utils import local_hash_embedding
from assistant.models import DocumentChunk


def retrieve_chunks(query, limit=5):
    query_embedding = local_hash_embedding(query)

    return list(
        DocumentChunk.objects.filter(
            embedding__isnull=False,
            document__is_active=True,
        )
        .select_related(
            "document",
            "document__source",
            "document__country",
            "document__destination",
        )
        .annotate(
            distance=CosineDistance(
                "embedding",
                query_embedding,
            )
        )
        .order_by("distance")[:limit]
    )