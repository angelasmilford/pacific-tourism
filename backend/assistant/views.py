from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .retrieval import retrieve_chunks


class DocumentSearchView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        query = request.query_params.get("q", "").strip()

        if not query:
            return Response(
                {"detail": "The q query parameter is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            limit = int(request.query_params.get("limit", 5))
        except ValueError:
            limit = 5

        limit = min(max(limit, 1), 10)
        chunks = retrieve_chunks(query, limit=limit)

        results = [
            {
                "title": chunk.document.title,
                "content": chunk.content,
                "distance": round(float(chunk.distance), 4),
                "source": {
                    "title": chunk.document.source.name,
                    "publisher": chunk.document.source.publisher,
                    "url": (
                        chunk.document.source_url
                        or chunk.document.source.url
                    ),
                },
                "country": (
                    chunk.document.country.name
                    if chunk.document.country
                    else None
                ),
                "destination": (
                    chunk.document.destination.name
                    if chunk.document.destination
                    else None
                ),
            }
            for chunk in chunks
        ]

        return Response(
            {
                "query": query,
                "count": len(results),
                "results": results,
            }
        )