from decimal import Decimal, InvalidOperation
from pathlib import Path

import pandas as pd
from django.core.management.base import BaseCommand, CommandError

from tourism.models import (
    Country,
    DataSource,
    Destination,
    TourismStatistic,
)


class Command(BaseCommand):
    help = "Import tourism statistics from a processed CSV file."

    def add_arguments(self, parser):
        parser.add_argument(
            "--file",
            default="/data/processed/tourism_statistics.csv",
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

        required_columns = {
            "country_iso_code",
            "source_name",
            "year",
            "metric",
            "value",
            "unit",
        }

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
            iso_code = row["country_iso_code"].strip().upper()
            source_name = row["source_name"].strip()
            metric = row["metric"].strip()
            unit = row["unit"].strip()

            try:
                year = int(row["year"])
                value = Decimal(row["value"])
            except (ValueError, InvalidOperation) as error:
                raise CommandError(
                    f"Row {row_number} has an invalid year or value."
                ) from error

            try:
                country = Country.objects.get(iso_code=iso_code)
                source = DataSource.objects.get(name=source_name)
            except (Country.DoesNotExist, DataSource.DoesNotExist) as error:
                raise CommandError(
                    f"Row {row_number} references a missing country "
                    f"or data source."
                ) from error

            destination = None
            destination_slug = row.get("destination_slug", "").strip()

            if destination_slug:
                try:
                    destination = Destination.objects.get(
                        country=country,
                        slug=destination_slug,
                    )
                except Destination.DoesNotExist as error:
                    raise CommandError(
                        f"Destination does not exist: {destination_slug}"
                    ) from error

            TourismStatistic.objects.update_or_create(
                country=country,
                destination=destination,
                source=source,
                year=year,
                metric=metric,
                defaults={
                    "value": value,
                    "unit": unit,
                    "notes": row.get("notes", "").strip(),
                },
            )

            imported_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Imported or updated {imported_count} tourism statistics."
            )
        )