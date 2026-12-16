from rest_framework import filters, permissions, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import (
    Accommodation,
    Activity,
    Attraction,
    Country,
    Destination,
    Restaurant,
    SavedTrip,
    SavedTripItem,
    TourismStatistic,
)

from .serializers import (
    CountrySerializer,
    DestinationSerializer,
    SavedTripItemSerializer,
)

from django.contrib.contenttypes.models import ContentType
from django.db.models import Max
from django.shortcuts import get_object_or_404
from rest_framework import filters, permissions, status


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


SUPPORTED_TRIP_MODELS = {
    "attraction": Attraction,
    "activity": Activity,
    "accommodation": Accommodation,
    "restaurant": Restaurant,
}


class SavedTripView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_trip(self, user):
        trip, _ = SavedTrip.objects.get_or_create(user=user)
        return trip

    def get(self, request):
        trip = self.get_trip(request.user)
        items = trip.items.select_related("content_type")

        return Response(
            {
                "id": trip.id,
                "name": trip.name,
                "items": SavedTripItemSerializer(
                    items,
                    many=True,
                ).data,
            }
        )

    def post(self, request):
        kind = str(request.data.get("kind", "")).strip().lower()
        raw_item_id = request.data.get("item_id")

        if kind not in SUPPORTED_TRIP_MODELS:
            return Response(
                {
                    "detail": (
                        "kind must be attraction, activity, "
                        "accommodation, or restaurant."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            item_id = int(raw_item_id)
        except (TypeError, ValueError):
            return Response(
                {"detail": "item_id must be a valid integer."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        model = SUPPORTED_TRIP_MODELS[kind]
        item = get_object_or_404(
            model,
            pk=item_id,
            is_active=True,
        )

        trip = self.get_trip(request.user)
        content_type = ContentType.objects.get_for_model(model)

        saved_item = trip.items.filter(
            content_type=content_type,
            object_id=item.id,
        ).first()

        if saved_item:
            return Response(
                SavedTripItemSerializer(saved_item).data
            )

        max_position = trip.items.aggregate(
            maximum=Max("position")
        )["maximum"]

        saved_item = SavedTripItem.objects.create(
            trip=trip,
            content_type=content_type,
            object_id=item.id,
            position=(max_position or 0) + 1,
        )

        return Response(
            SavedTripItemSerializer(saved_item).data,
            status=status.HTTP_201_CREATED,
        )


class SavedTripItemDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def delete(self, request, pk):
        saved_item = get_object_or_404(
            SavedTripItem,
            pk=pk,
            trip__user=request.user,
        )

        saved_item.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )