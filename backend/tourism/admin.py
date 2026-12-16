from django.contrib import admin

from .models import (
    Accommodation,
    Activity,
    Attraction,
    Country,
    DataSource,
    Destination,
    Location,
    Restaurant,
    SavedTrip,
    SavedTripItem,
    TourismStatistic,
)


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ("name", "iso_code", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "iso_code", "slug")


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ("name", "country", "location_type")
    list_filter = ("country", "location_type")
    search_fields = ("name", "country__name")


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "country",
        "location",
        "is_featured",
        "is_active",
    )
    list_filter = ("country", "is_featured", "is_active")
    search_fields = ("name", "slug", "country__name")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Attraction)
class AttractionAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "destination",
        "category",
        "is_featured",
        "is_active",
    )
    list_filter = ("category", "is_featured", "is_active")
    search_fields = (
        "name",
        "slug",
        "destination__name",
    )
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Accommodation)
class AccommodationAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "destination",
        "accommodation_type",
        "is_active",
    )
    list_filter = ("accommodation_type", "is_active")
    search_fields = ("name", "slug", "destination__name")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "destination",
        "cuisine",
        "price_range",
        "is_active",
    )
    list_filter = ("cuisine", "price_range", "is_active")
    search_fields = ("name", "slug", "destination__name")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "destination",
        "category",
        "duration_minutes",
        "is_active",
    )
    list_filter = ("category", "is_active")
    search_fields = ("name", "slug", "destination__name")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(DataSource)
class DataSourceAdmin(admin.ModelAdmin):
    list_display = ("name", "publisher", "retrieved_at")
    search_fields = ("name", "publisher")


@admin.register(TourismStatistic)
class TourismStatisticAdmin(admin.ModelAdmin):
    list_display = (
        "country",
        "metric",
        "year",
        "value",
        "unit",
    )
    list_filter = ("country", "metric", "year")
    search_fields = ("metric", "country__name")


@admin.register(SavedTrip)
class SavedTripAdmin(admin.ModelAdmin):
    list_display = ("user", "name", "updated_at")
    search_fields = ("user__username", "name")


@admin.register(SavedTripItem)
class SavedTripItemAdmin(admin.ModelAdmin):
    list_display = (
        "trip",
        "content_type",
        "object_id",
        "position",
    )
    list_filter = ("content_type",)