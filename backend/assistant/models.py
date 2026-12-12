from django.db import models
from django.utils import timezone
from pgvector.django import HnswIndex, VectorField

from tourism.models import Country, DataSource, Destination


class Document(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("embedded", "Embedded"),
        ("failed", "Failed"),
    ]

    source = models.ForeignKey(
        DataSource,
        on_delete=models.PROTECT,
        related_name="documents",
    )
    title = models.CharField(max_length=255)
    source_url = models.URLField(max_length=500, blank=True)
    country = models.ForeignKey(
        Country,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="documents",
    )
    destination = models.ForeignKey(
        Destination,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="documents",
    )
    content = models.TextField()
    checksum = models.CharField(max_length=64, unique=True)
    retrieved_at = models.DateTimeField(default=timezone.now)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending",
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title


class DocumentChunk(models.Model):
    document = models.ForeignKey(
        Document,
        on_delete=models.CASCADE,
        related_name="chunks",
    )
    chunk_index = models.PositiveIntegerField()
    content = models.TextField()
    token_count = models.PositiveIntegerField(null=True, blank=True)

    # 1536 dimensions matches the planned embedding model.
    embedding = VectorField(
        dimensions=1536,
        null=True,
        blank=True,
    )

    embedding_model = models.CharField(
        max_length=100,
        default="",
        blank=True,
    )

    class Meta:
        ordering = ["document", "chunk_index"]
        constraints = [
            models.UniqueConstraint(
                fields=["document", "chunk_index"],
                name="unique_document_chunk_index",
            ),
        ]
        indexes = [
            HnswIndex(
                name="assistant_chunk_embedding_hnsw",
                fields=["embedding"],
                m=16,
                ef_construction=64,
                opclasses=["vector_cosine_ops"],
            ),
        ]

    def __str__(self):
        return f"{self.document.title} — chunk {self.chunk_index}"