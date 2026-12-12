from rest_framework import serializers

from .models import (
    Accommodation,
    Activity,
    Attraction,
    Country,
    Destination,
    Restaurant,
)


class CountryDestinationSerializer(serializers.ModelSerializer):
    location = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Destination
        fields = [
            "id",
            "name",
            "slug",
            "location",
            "summary",
            "description",
            "website_url",
            "is_featured",
            "is_active",
        ]


class CountrySerializer(serializers.ModelSerializer):
    destinations = CountryDestinationSerializer(
        many=True,
        read_only=True,
    )

    class Meta:
        model = Country
        fields = [
            "id",
            "name",
            "iso_code",
            "slug",
            "description",
            "is_active",
            "destinations",
        ]


class AttractionSummarySerializer(serializers.ModelSerializer):
    location = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Attraction
        fields = [
            "id", "name", "slug", "location", "description",
            "website_url", "is_featured", "is_active",
        ]


class AccommodationSummarySerializer(serializers.ModelSerializer):
    location = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Accommodation
        fields = [
            "id", "name", "slug", "location", "accommodation_type",
            "description", "website_url", "is_featured", "is_active",
        ]


class RestaurantSummarySerializer(serializers.ModelSerializer):
    location = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Restaurant
        fields = [
            "id", "name", "slug", "location", "cuisine", "price_range",
            "description", "website_url", "is_featured", "is_active",
        ]


class ActivitySummarySerializer(serializers.ModelSerializer):
    location = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Activity
        fields = [
            "id", "name", "slug", "location", "category",
            "duration_minutes", "description", "website_url",
            "is_featured", "is_active",
        ]


class DestinationSerializer(serializers.ModelSerializer):
    country = serializers.StringRelatedField(read_only=True)
    location = serializers.StringRelatedField(read_only=True)

    attractions = AttractionSummarySerializer(
        source="attraction_set", many=True, read_only=True
    )
    accommodations = AccommodationSummarySerializer(
        source="accommodation_set", many=True, read_only=True
    )
    restaurants = RestaurantSummarySerializer(
        source="restaurant_set", many=True, read_only=True
    )
    activities = ActivitySummarySerializer(
        source="activity_set", many=True, read_only=True
    )

    latitude = serializers.SerializerMethodField()
    longitude = serializers.SerializerMethodField()

    def get_latitude(self, obj):
        if not obj.location or not obj.location.point:
            return None
        return obj.location.point.y

    def get_longitude(self, obj):
        if not obj.location or not obj.location.point:
            return None
        return obj.location.point.x

    class Meta:
        model = Destination
        fields = [
            "id", "name", "slug", "country", "location",
            "summary", "description", "website_url",
            "is_featured", "is_active", "attractions",
            "accommodations", "restaurants", "activities",
            "latitude", "longitude",
        ]