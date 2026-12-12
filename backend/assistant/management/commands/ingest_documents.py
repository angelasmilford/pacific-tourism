import csv
import hashlib
from datetime import datetime
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from assistant.models import Document, DocumentChunk
from tourism.models import Country, DataSource, Destination


def chunk_text(text, chunk_size=1200, overlap=150):
    chunks = []
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        start = max(end - overlap, start + 1)

    return chunks


class Command(BaseCommand):
    help = "Import source-linked documents and create document chunks."

    def add_arguments(self, parser):
        parser.add_argument("--file", required=True)
        parser.add_argument("--chunk-size", type=int, default=1200)
        parser.add_argument("--overlap", type=int, default=150)

    def handle(self, *args, **options):
        file_path = Path(options["file"])
        chunk_size = options["chunk_size"]
        overlap = options["overlap"]

        if not file_path.exists():
            raise CommandError(f"File does not exist: {file_path}")

        if overlap >= chunk_size:
            raise CommandError("Overlap must be smaller than chunk size.")

        required_columns = {
            "source_name",
            "publisher",
            "source_url",
            "title",
            "country_iso_code",
            "destination_slug",
            "retrieved_at",
            "content",
        }

        imported = 0

        with file_path.open("r", encoding="utf-8-sig", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            missing = required_columns - set(reader.fieldnames or [])

            if missing:
                raise CommandError(
                    f"Missing columns: {', '.join(sorted(missing))}"
                )

            for row_number, row in enumerate(reader, start=2):
                content = row["content"].strip()

                if not content:
                    raise CommandError(
                        f"Row {row_number} contains empty content."
                    )

                country = Country.objects.get(
                    iso_code=row["country_iso_code"].strip().upper()
                )

                destination = Destination.objects.get(
                    country=country,
                    slug=row["destination_slug"].strip(),
                )

                retrieved_at = timezone.make_aware(
                    datetime.strptime(
                        row["retrieved_at"].strip(),
                        "%Y-%m-%d",
                    )
                )

                source, _ = DataSource.objects.update_or_create(
                    name=row["source_name"].strip(),
                    defaults={
                        "publisher": row["publisher"].strip(),
                        "url": row["source_url"].strip(),
                        "retrieved_at": retrieved_at,
                        "notes": row.get("notes", "").strip(),
                    },
                )

                checksum = hashlib.sha256(
                    content.encode("utf-8")
                ).hexdigest()

                with transaction.atomic():
                    document, _ = Document.objects.update_or_create(
                        checksum=checksum,
                        defaults={
                            "source": source,
                            "title": row["title"].strip(),
                            "source_url": row["source_url"].strip(),
                            "country": country,
                            "destination": destination,
                            "content": content,
                            "retrieved_at": retrieved_at,
                            "status": "pending",
                            "is_active": True,
                        },
                    )

                    document.chunks.all().delete()

                    chunks = chunk_text(
                        content,
                        chunk_size=chunk_size,
                        overlap=overlap,
                    )

                    DocumentChunk.objects.bulk_create(
                        [
                            DocumentChunk(
                                document=document,
                                chunk_index=index,
                                content=chunk,
                                token_count=len(chunk.split()),
                            )
                            for index, chunk in enumerate(chunks)
                        ]
                    )

                imported += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Imported or updated {imported} documents."
            )
        )