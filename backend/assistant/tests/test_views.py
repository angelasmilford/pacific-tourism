from types import SimpleNamespace
from unittest.mock import patch

from django.test import SimpleTestCase
from rest_framework.test import APIRequestFactory

from assistant.views import AssistantAskView, DocumentSearchView


class AssistantApiTests(SimpleTestCase):
    def setUp(self):
        self.factory = APIRequestFactory()
        self.ask_view = AssistantAskView.as_view()
        self.search_view = DocumentSearchView.as_view()

        self.chunk = SimpleNamespace(
            content="Sabeto Mud Pools are an activity in Nadi.",
            distance=0.12,
            document=SimpleNamespace(
                title="Nadi source document",
                source_url="https://www.fiji.travel/places-to-go/nadi",
                source=SimpleNamespace(
                    name="Nadi official destination source",
                    publisher="Tourism Fiji",
                    url="https://www.fiji.travel/places-to-go/nadi",
                ),
                country=SimpleNamespace(name="Fiji"),
                destination=SimpleNamespace(name="Nadi"),
            ),
        )

    def test_question_is_required(self):
        request = self.factory.post(
            "/api/assistant/ask/",
            {},
            format="json",
        )

        response = self.ask_view(request)

        self.assertEqual(response.status_code, 400)

    def test_returns_generated_answer(self):
        request = self.factory.post(
            "/api/assistant/ask/",
            {"question": "What activities are available in Nadi?"},
            format="json",
        )

        with patch(
            "assistant.views.retrieve_chunks",
            return_value=[self.chunk],
        ), patch(
            "assistant.views.generate_answer",
            return_value="Sabeto Mud Pools are available in Nadi.",
        ):
            response = self.ask_view(request)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["mode"], "openai")
        self.assertEqual(
            response.data["sources"][0]["source"]["url"],
            "https://www.fiji.travel/places-to-go/nadi",
        )

    def test_falls_back_when_answer_generation_fails(self):
        request = self.factory.post(
            "/api/assistant/ask/",
            {"question": "What activities are available in Nadi?"},
            format="json",
        )

        with patch(
            "assistant.views.retrieve_chunks",
            return_value=[self.chunk],
        ), patch(
            "assistant.views.generate_answer",
            side_effect=RuntimeError("quota exhausted"),
        ):
            response = self.ask_view(request)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["mode"], "retrieval_only")
        self.assertIn("Sabeto Mud Pools", response.data["answer"])

    def test_returns_message_when_no_sources_are_found(self):
        request = self.factory.post(
            "/api/assistant/ask/",
            {"question": "Unknown question"},
            format="json",
        )

        with patch(
            "assistant.views.retrieve_chunks",
            return_value=[],
        ):
            response = self.ask_view(request)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["sources"], [])
        self.assertEqual(response.data["mode"], "retrieval_only")

    def test_search_endpoint_serializes_sources(self):
        request = self.factory.get(
            "/api/assistant/search/",
            {"q": "Nadi activities", "limit": "2"},
        )

        with patch(
            "assistant.views.retrieve_chunks",
            return_value=[self.chunk],
        ):
            response = self.search_view(request)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(
            response.data["results"][0]["destination"],
            "Nadi",
        )

    def test_search_query_is_required(self):
        request = self.factory.get("/api/assistant/search/")

        response = self.search_view(request)

        self.assertEqual(response.status_code, 400)