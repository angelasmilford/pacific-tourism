from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase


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