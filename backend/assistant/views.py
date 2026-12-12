import logging

from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .answering import generate_answer
from .retrieval import retrieve_chunks


logger = logging.getLogger(__name__)


def serialize_chunk(chunk):
    source_url = (
        chunk.document.source_url
        or chunk.document.source.url
    )

    return {
        "title": chunk.document.title,
        "content": chunk.content,
        "distance": round(float(chunk.distance), 4),
        "source": {
            "title": chunk.document.source.name,
            "publisher": chunk.document.source.publisher,
            "url": source_url,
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


def build_fallback_answer(chunks):
    excerpts = [
        "OpenAI answer generation is unavailable, so these are the most relevant source excerpts:"
    ]

    for index, chunk in enumerate(chunks, start=1):
        excerpts.append(f"[{index}] {chunk.content}")

    return "\n\n".join(excerpts)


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

        return Response(
            {
                "query": query,
                "count": len(chunks),
                "results": [serialize_chunk(chunk) for chunk in chunks],
            }
        )


class AssistantAskView(APIView):
    permission_classes = [permissions.AllowAny]
    authentication_classes = []

    def post(self, request):
        question = request.data.get("question", "").strip()

        if not question:
            return Response(
                {"detail": "The question field is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        chunks = retrieve_chunks(question, limit=5)

        if not chunks:
            return Response(
                {
                    "question": question,
                    "answer": (
                        "I could not find supporting source records "
                        "for that question."
                    ),
                    "mode": "retrieval_only",
                    "sources": [],
                }
            )

        try:
            answer = generate_answer(question, chunks)
            mode = "openai"
        except RuntimeError:
            answer = build_fallback_answer(chunks)
            mode = "retrieval_only"
        except Exception:
            logger.exception("OpenAI answer generation failed.")
            answer = build_fallback_answer(chunks)
            mode = "retrieval_only"

        return Response(
            {
                "question": question,
                "answer": answer,
                "mode": mode,
                "sources": [serialize_chunk(chunk) for chunk in chunks],
            }
        )