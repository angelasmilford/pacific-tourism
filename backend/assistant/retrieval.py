import os

from openai import OpenAI
from pgvector.django import CosineDistance

from assistant.embedding_utils import (
    EMBEDDING_DIMENSIONS,
    local_hash_embedding,
)
from assistant.models import DocumentChunk


def get_query_embedding(query):
    provider = os.getenv(
        "EMBEDDING_PROVIDER",
        "local",
    ).strip().lower()

    if provider != "openai":
        return (
            local_hash_embedding(query),
            "local-hash-1536",
        )

    api_key = os.getenv("OPENAI_API_KEY", "").strip()

    if not api_key:
        raise ValueError("OPENAI_API_KEY is not configured.")

    model = os.getenv(
        "OPENAI_EMBEDDING_MODEL",
        "text-embedding-3-small",
    )

    client = OpenAI(api_key=api_key)
    response = client.embeddings.create(
        model=model,
        input=query,
    )

    return response.data[0].embedding, model


def retrieve_chunks(query, limit=5):
    query_embedding, embedding_model = get_query_embedding(query)

    return list(
        DocumentChunk.objects.filter(
            embedding__isnull=False,
            embedding_model=embedding_model,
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