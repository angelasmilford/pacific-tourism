from django.contrib import admin

from .models import Document, DocumentChunk


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "source",
        "country",
        "destination",
        "status",
        "retrieved_at",
        "is_active",
    )
    list_filter = ("status", "is_active", "country")
    search_fields = ("title", "content", "source__name")
    readonly_fields = ("checksum",)


@admin.register(DocumentChunk)
class DocumentChunkAdmin(admin.ModelAdmin):
    list_display = ("document", "chunk_index", "token_count")
    search_fields = ("document__title", "content")