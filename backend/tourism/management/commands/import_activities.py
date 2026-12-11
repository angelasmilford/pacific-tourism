from pathlib import Path

import pandas as pd
from django.core.management.base import BaseCommand, CommandError

from tourism.models import Activity, Country, Destination, Location


def parse_bool(value, default=True):
    if value is None or str(value).strip() == "":
        return default

    return str(value).strip().lower() not in {"false", "0", "no", "n"}


class Command(BaseCommand):
    help = "Import activities from a processed CSV file."

    def add_arguments(self, parser):
        parser.add_argument(
            "--file",
            default="/data/processed/activities.csv",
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
            "destination_slug",
            "name",
            "slug",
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
            destination_slug = row["destination_slug"].strip()
            name = row["name"].strip()
            slug = row["slug"].strip()

            try:
                country = Country.objects.get(iso_code=iso_code)
                destination = Destination.objects.get(
                    country=country,
                    slug=destination_slug,
                )
            except (Country.DoesNotExist, Destination.DoesNotExist) as error:
                raise CommandError(
                    f"Row {row_number} references missing country "
                    f"or destination."
                ) from error

            location = None
            location_name = row.get("location_name", "").strip()

            if location_name:
                try:
                    location = Location.objects.get(
                        country=country,
                        name=location_name,
                    )
                except Location.DoesNotExist as error:
                    raise CommandError(
                        f"Location does not exist: {location_name}"
                    ) from error

            duration_raw = row.get("duration_minutes", "").strip()

            try:
                duration_minutes = (
                    int(duration_raw) if duration_raw else None
                )
            except ValueError as error:
                raise CommandError(
                    f"Row {row_number} has an invalid duration."
                ) from error

            if duration_minutes is not None and duration_minutes < 1:
                raise CommandError(
                    f"Row {row_number} must have a positive duration."
                )

            Activity.objects.update_or_create(
                destination=destination,
                slug=slug,
                defaults={
                    "location": location,
                    "name": name,
                    "category": row.get("category", "").strip(),
                    "duration_minutes": duration_minutes,
                    "description": row.get("description", "").strip(),
                    "website_url": row.get("website_url", "").strip(),
                    "is_featured": parse_bool(
                        row.get("is_featured"),
                        default=False,
                    ),
                    "is_active": parse_bool(
                        row.get("is_active"),
                        default=True,
                    ),
                },
            )

            imported_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Imported or updated {imported_count} activities."
            )
        )