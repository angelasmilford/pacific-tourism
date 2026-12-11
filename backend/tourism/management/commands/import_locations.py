from pathlib import Path

import pandas as pd
from django.contrib.gis.geos import Point
from django.core.management.base import BaseCommand, CommandError

from tourism.models import Country, Location


class Command(BaseCommand):
    help = "Import geographic locations from a processed CSV file."

    def add_arguments(self, parser):
        parser.add_argument(
            "--file",
            default="/data/processed/locations.csv",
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
            "name",
            "location_type",
            "latitude",
            "longitude",
        }

        missing_columns = required_columns - set(dataframe.columns)

        if missing_columns:
            raise CommandError(
                f"Missing columns: {', '.join(sorted(missing_columns))}"
            )

        valid_types = {
            choice[0] for choice in Location.LocationType.choices
        }

        imported_count = 0

        for row_number, row in enumerate(
            dataframe.to_dict(orient="records"),
            start=2,
        ):
            iso_code = row["country_iso_code"].strip().upper()
            name = row["name"].strip()
            location_type = row["location_type"].strip().lower()

            try:
                latitude = float(row["latitude"])
                longitude = float(row["longitude"])
            except ValueError as error:
                raise CommandError(
                    f"Row {row_number} has invalid coordinates."
                ) from error

            if not -90 <= latitude <= 90:
                raise CommandError(
                    f"Row {row_number} has invalid latitude."
                )

            if not -180 <= longitude <= 180:
                raise CommandError(
                    f"Row {row_number} has invalid longitude."
                )

            if location_type not in valid_types:
                raise CommandError(
                    f"Row {row_number} has invalid location type: "
                    f"{location_type}"
                )

            try:
                country = Country.objects.get(iso_code=iso_code)
            except Country.DoesNotExist as error:
                raise CommandError(
                    f"Country does not exist: {iso_code}"
                ) from error

            Location.objects.update_or_create(
                country=country,
                name=name,
                defaults={
                    "location_type": location_type,
                    "point": Point(
                        longitude,
                        latitude,
                        srid=4326,
                    ),
                    "description": row.get("description", "").strip(),
                },
            )

            imported_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Imported or updated {imported_count} locations."
            )
        )