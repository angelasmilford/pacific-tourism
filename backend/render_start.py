import os
import subprocess
import sys


def run(*args):
    subprocess.run(
        [sys.executable, "manage.py", *args],
        check=True,
    )


def main():
    run("migrate")

    imports = [
        ("import_countries", "/data/processed/countries.csv"),
        ("import_locations", "/data/processed/locations.csv"),
        ("import_destinations", "/data/processed/destinations.csv"),
        ("import_attractions", "/data/processed/attractions.csv"),
        ("import_accommodations", "/data/processed/accommodations.csv"),
        ("import_restaurants", "/data/processed/restaurants.csv"),
        ("import_activities", "/data/processed/activities.csv"),
        ("import_sources", "/data/processed/data_sources.csv"),
        ("import_statistics", "/data/processed/tourism_statistics.csv"),
    ]

    for command, file_path in imports:
        run(command, "--file", file_path)

    run(
        "ingest_documents",
        "--file",
        "/data/processed/assistant_documents.csv",
    )
    run("embed_documents_local")
    run("collectstatic", "--noinput")

    port = os.getenv("PORT", "10000")

    os.execvp(
        "gunicorn",
        [
            "gunicorn",
            "config.wsgi:application",
            "--bind",
            f"0.0.0.0:{port}",
        ],
    )


if __name__ == "__main__":
    main()