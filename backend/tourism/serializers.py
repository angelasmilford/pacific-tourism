from rest_framework import serializers

from .models import Country, Destination


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = [
            "id",
            "name",
            "iso_code",
            "slug",
            "description",
            "is_active",
        ]


class DestinationSerializer(serializers.ModelSerializer):
    country = serializers.StringRelatedField(read_only=True)
    location = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Destination
        fields = [
            "id",
            "name",
            "slug",
            "country",
            "location",
            "summary",
            "description",
            "website_url",
            "is_featured",
            "is_active",
        ]