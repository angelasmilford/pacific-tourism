from django.core.management.base import BaseCommand

from assistant.retrieval import retrieve_chunks


class Command(BaseCommand):
    help = "Search source documents using vector similarity."

    def add_arguments(self, parser):
        parser.add_argument("query")
        parser.add_argument("--limit", type=int, default=3)

    def handle(self, *args, **options):
        results = retrieve_chunks(
            options["query"],
            limit=options["limit"],
        )

        if not results:
            self.stdout.write("No matching document chunks found.")
            return

        for rank, chunk in enumerate(results, start=1):
            self.stdout.write(
                f"\n[{rank}] {chunk.document.title}"
            )
            self.stdout.write(
                f"Distance: {chunk.distance:.4f}"
            )
            self.stdout.write(
                f"Source: {chunk.document.source_url}"
            )
            self.stdout.write(chunk.content)