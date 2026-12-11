from pathlib import Path

import pandas as pd
from django.core.management.base import BaseCommand, CommandError

from tourism.models import Country


class Command(BaseCommand):
    help = "Import countries from a processed CSV file."

    def add_arguments(self, parser):
        parser.add_argument(
            "--file",
            default="/data/processed/countries.csv",
            help="Path to the processed countries CSV file.",
        )

    def handle(self, *args, **options):
        file_path = Path(options["file"])

        if not file_path.exists():
            raise CommandError(f"File not found: {file_path}")

        try:
            dataframe = pd.read_csv(
                file_path,
                dtype=str,
                keep_default_na=False,
            )
        except Exception as error:
            raise CommandError(f"Could not read CSV: {error}") from error

        required_columns = {"name", "iso_code", "slug"}
        missing_columns = required_columns - set(dataframe.columns)

        if missing_columns:
            raise CommandError(
                f"Missing required columns: {', '.join(sorted(missing_columns))}"
            )

        imported_count = 0

        for row_number, row in enumerate(
            dataframe.to_dict(orient="records"),
            start=2,
        ):
            name = row["name"].strip()
            iso_code = row["iso_code"].strip().upper()
            slug = row["slug"].strip()
            description = row.get("description", "").strip()

            if not name or not iso_code or not slug:
                raise CommandError(
                    f"Row {row_number} must contain name, iso_code, and slug."
                )

            if len(iso_code) != 3:
                raise CommandError(
                    f"Row {row_number} has an invalid ISO code: {iso_code}"
                )

            active_value = str(row.get("is_active", "true")).strip().lower()
            is_active = active_value not in {"false", "0", "no", "n"}

            Country.objects.update_or_create(
                iso_code=iso_code,
                defaults={
                    "name": name,
                    "slug": slug,
                    "description": description,
                    "is_active": is_active,
                },
            )

            imported_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Imported or updated {imported_count} countries."
            )
        )