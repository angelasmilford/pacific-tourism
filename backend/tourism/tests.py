from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from django.contrib.auth import get_user_model

from .models import (
    Attraction,
    Country,
    DataSource,
    Destination,
    SavedTripItem,
    TourismStatistic,
)


User = get_user_model()


class AuthenticationTests(APITestCase):
    def test_register_hashes_password(self):
        response = self.client.post(
            "/api/auth/register/",
            {
                "username": "new_traveler",
                "email": "traveler@example.com",
                "display_name": "New Traveler",
                "password": "PacificDemo123!",
                "password_confirm": "PacificDemo123!",
            },
            format="json",
        )

        self.assertEqual(response.status_code, 201)

        user = User.objects.get(username="new_traveler")

        self.assertNotEqual(
            user.password,
            "PacificDemo123!",
        )
        self.assertTrue(
            user.check_password("PacificDemo123!")
        )
        self.assertIn("token", response.data)

    def test_login_returns_token(self):
        User.objects.create_user(
            username="existing_traveler",
            password="PacificDemo123!",
        )

        response = self.client.post(
            "/api/auth/login/",
            {
                "username": "existing_traveler",
                "password": "PacificDemo123!",
            },
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("token", response.data)

    def test_registration_rejects_mismatched_passwords(self):
        response = self.client.post(
            "/api/auth/register/",
            {
                "username": "invalid_traveler",
                "email": "invalid@example.com",
                "password": "PacificDemo123!",
                "password_confirm": "DifferentPassword123!",
            },
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertFalse(
            User.objects.filter(
                username="invalid_traveler"
            ).exists()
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