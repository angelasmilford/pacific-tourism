from rest_framework import filters, permissions, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Country, Destination, TourismStatistic
from .serializers import CountrySerializer, DestinationSerializer


class CountryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = (
        Country.objects.filter(is_active=True)
        .prefetch_related("destinations__location")
        .order_by("name")
    )
    serializer_class = CountrySerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"


class DestinationViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = (
        Destination.objects.filter(is_active=True)
        .select_related("country", "location")
        .prefetch_related(
            "attraction_set",
            "accommodation_set",
            "restaurant_set",
            "activity_set",
        )
        .order_by("name")
    )
    serializer_class = DestinationSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter]
    search_fields = [
        "name",
        "summary",
        "description",
        "country__name",
        "location__name",
    ]

class DashboardStatisticsView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        statistics = (
            TourismStatistic.objects.filter(
                destination__isnull=True,
                country__is_active=True,
            )
            .select_related("country", "source")
            .order_by("country__name", "metric", "-year", "-id")
        )

        latest = {}
        for statistic in statistics:
            key = (statistic.country_id, statistic.metric)
            latest.setdefault(key, statistic)

        countries = {}
        for statistic in latest.values():
            country = countries.setdefault(
                statistic.country_id,
                {
                    "name": statistic.country.name,
                    "iso_code": statistic.country.iso_code,
                    "year": statistic.year,
                    "metrics": [],
                },
            )
            country["year"] = max(country["year"], statistic.year)
            country["metrics"].append(
                {
                    "metric": statistic.metric,
                    "value": float(statistic.value),
                    "unit": statistic.unit,
                    "notes": statistic.notes,
                    "source": {
                        "name": statistic.source.name,
                        "publisher": statistic.source.publisher,
                        "url": statistic.source.url,
                    },
                }
            )

        return Response(
            {
                "countries": sorted(
                    countries.values(),
                    key=lambda item: item["name"],
                )
            }
        )
