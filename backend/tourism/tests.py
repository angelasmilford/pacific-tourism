from rest_framework.test import APITestCase

from .models import Country, DataSource, TourismStatistic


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
