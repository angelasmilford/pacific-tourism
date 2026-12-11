from pathlib import Path

import pandas as pd
from django.core.management.base import BaseCommand, CommandError

from tourism.models import DataSource


class Command(BaseCommand):
    help = "Import data sources from a processed CSV file."

    def add_arguments(self, parser):
        parser.add_argument(
            "--file",
            default="/data/processed/data_sources.csv",
        )

    def handle(self, *args, **options):
        file_path = Path(options["file"])

        if not file_path.exists():
            raise CommandError(f"File not found: {file_path}")

        dataframe = pd.read_csv(
            file_path,
            dtype=str,
            keep_default_na=False,
        )

        required_columns = {"name"}

        missing_columns = required_columns - set(dataframe.columns)

        if missing_columns:
            raise CommandError(
                f"Missing columns: {', '.join(sorted(missing_columns))}"
            )

        imported_count = 0

        for row_number, row in enumerate(
            dataframe.to_dict(orient="records"),
            start=2,
        ):
            name = row["name"].strip()

            if not name:
                raise CommandError(
                    f"Row {row_number} must contain a source name."
                )

            retrieved_at = row.get("retrieved_at", "").strip()
            retrieved_timestamp = pd.to_datetime(
                retrieved_at,
                errors="coerce",
                utc=True,
            )

            if pd.isna(retrieved_timestamp):
                retrieved_timestamp = None
            else:
                retrieved_timestamp = retrieved_timestamp.to_pydatetime()

            DataSource.objects.update_or_create(
                name=name,
                defaults={
                    "publisher": row.get("publisher", "").strip(),
                    "url": row.get("url", "").strip(),
                    "retrieved_at": retrieved_timestamp,
                    "notes": row.get("notes", "").strip(),
                },
            )

            imported_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Imported or updated {imported_count} data sources."
            )
        )