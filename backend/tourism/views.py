from rest_framework import filters, permissions, viewsets

from .models import Country, Destination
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