from django.contrib.gis.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Country(TimeStampedModel):
    name = models.CharField(max_length=100, unique=True)
    iso_code = models.CharField(max_length=3, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Location(TimeStampedModel):
    class LocationType(models.TextChoices):
        ISLAND = "island", "Island"
        CITY = "city", "City"
        REGION = "region", "Region"
        VILLAGE = "village", "Village"
        OTHER = "other", "Other"

    country = models.ForeignKey(
        Country,
        on_delete=models.PROTECT,
        related_name="locations",
    )
    name = models.CharField(max_length=150)
    location_type = models.CharField(
        max_length=20,
        choices=LocationType.choices,
        default=LocationType.OTHER,
    )
    point = models.PointField(
        geography=True,
        srid=4326,
        null=True,
        blank=True,
    )
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["country", "name"],
                name="unique_location_name_per_country",
            )
        ]

    def __str__(self):
        return f"{self.name}, {self.country.name}"


class Destination(TimeStampedModel):
    country = models.ForeignKey(
        Country,
        on_delete=models.PROTECT,
        related_name="destinations",
    )
    location = models.ForeignKey(
        Location,
        on_delete=models.PROTECT,
        related_name="destinations",
        null=True,
        blank=True,
    )
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=160)
    summary = models.TextField(blank=True)
    description = models.TextField(blank=True)
    website_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["country", "slug"],
                name="unique_destination_slug_per_country",
            )
        ]

    def __str__(self):
        return self.name


class TourismListing(TimeStampedModel):
    destination = models.ForeignKey(
        Destination,
        on_delete=models.PROTECT,
    )
    location = models.ForeignKey(
        Location,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
    )
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=160)
    description = models.TextField(blank=True)
    website_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True


class Attraction(TourismListing):
    category = models.CharField(max_length=100, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["destination", "slug"],
                name="unique_attraction_slug",
            )
        ]

    def __str__(self):
        return self.name


class Accommodation(TourismListing):
    class AccommodationType(models.TextChoices):
        HOTEL = "hotel", "Hotel"
        RESORT = "resort", "Resort"
        HOSTEL = "hostel", "Hostel"
        GUESTHOUSE = "guesthouse", "Guesthouse"
        VILLA = "villa", "Villa"
        OTHER = "other", "Other"

    accommodation_type = models.CharField(
        max_length=20,
        choices=AccommodationType.choices,
        default=AccommodationType.OTHER,
    )

    def __str__(self):
        return self.name


class Restaurant(TourismListing):
    cuisine = models.CharField(max_length=100, blank=True)
    price_range = models.CharField(max_length=10, blank=True)

    def __str__(self):
        return self.name


class Activity(TourismListing):
    category = models.CharField(max_length=100, blank=True)
    duration_minutes = models.PositiveIntegerField(
        null=True,
        blank=True,
    )

    def __str__(self):
        return self.name


class DataSource(TimeStampedModel):
    name = models.CharField(max_length=150)
    publisher = models.CharField(max_length=150, blank=True)
    url = models.URLField(blank=True)
    retrieved_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class TourismStatistic(TimeStampedModel):
    country = models.ForeignKey(
        Country,
        on_delete=models.PROTECT,
        related_name="statistics",
    )
    destination = models.ForeignKey(
        Destination,
        on_delete=models.PROTECT,
        related_name="statistics",
        null=True,
        blank=True,
    )
    source = models.ForeignKey(
        DataSource,
        on_delete=models.PROTECT,
        related_name="statistics",
    )
    year = models.PositiveIntegerField()
    metric = models.CharField(max_length=120)
    value = models.DecimalField(max_digits=14, decimal_places=2)
    unit = models.CharField(max_length=50)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-year", "metric"]
        indexes = [
            models.Index(fields=["country", "year"]),
            models.Index(fields=["metric", "year"]),
        ]

    def __str__(self):
        return f"{self.metric} ({self.year})"