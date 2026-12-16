from rest_framework.test import APITestCase

from .models import (
    Attraction,
    Country,
    DataSource,
    Destination,
    SavedTripItem,
    TourismStatistic,
)

from django.contrib.auth import get_user_model


class DashboardStatisticsTests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.fiji = Country.objects.create(
            name="Fiji",
            iso_code="FJI",
            slug="fiji",
            is_active=True,
        )
        cls.samoa = Country.objects.create(
            name="Samoa",
            iso_code="WSM",
            slug="samoa",
            is_active=True,
        )
        cls.source = DataSource.objects.create(
            name="Tourism statistics source",
            publisher="Tourism authority",
            url="https://example.com/statistics",
        )

        TourismStatistic.objects.create(
            country=cls.fiji,
            source=cls.source,
            year=2024,
            metric="visitor_arrivals",
            value=900000,
            unit="visitors",
        )
        TourismStatistic.objects.create(
            country=cls.fiji,
            source=cls.source,
            year=2025,
            metric="visitor_arrivals",
            value=986367,
            unit="visitors",
        )

    def test_returns_latest_statistics(self):
        response = self.client.get("/api/dashboard-statistics/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.data["countries"][0]["metrics"][0]["value"],
            986367.0,
        )


User = get_user_model()


class SavedTripTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="trip_user",
            password="PacificDemo123!",
        )

        country = Country.objects.create(
            name="Fiji",
            iso_code="FJI",
            slug="fiji-trip-test",
            is_active=True,
        )

        destination = Destination.objects.create(
            country=country,
            name="Nadi",
            slug="nadi-trip-test",
            is_active=True,
        )

        self.attraction = Attraction.objects.create(
            destination=destination,
            name="Test Attraction",
            slug="test-attraction",
            description="A test attraction.",
            category="culture",
            is_active=True,
        )

    def test_saved_trip_requires_authentication(self):
        response = self.client.get("/api/trips/")

        self.assertEqual(response.status_code, 401)

    def test_user_can_save_and_remove_attraction(self):
        self.client.force_authenticate(user=self.user)

        save_response = self.client.post(
            "/api/trips/",
            {
                "kind": "attraction",
                "item_id": self.attraction.id,
            },
            format="json",
        )

        self.assertEqual(save_response.status_code, 201)
        self.assertEqual(
            save_response.data["name"],
            "Test Attraction",
        )

        trip_response = self.client.get("/api/trips/")

        self.assertEqual(trip_response.status_code, 200)
        self.assertEqual(
            len(trip_response.data["items"]),
            1,
        )

        saved_item_id = trip_response.data["items"][0]["id"]

        delete_response = self.client.delete(
            f"/api/trips/items/{saved_item_id}/"
        )

        self.assertEqual(delete_response.status_code, 204)

        final_response = self.client.get("/api/trips/")

        self.assertEqual(
            final_response.data["items"],
            [],
        )