from django.urls import path
from rest_framework.routers import DefaultRouter
from django.urls import path

from .views import (
    CountryViewSet,
    DestinationViewSet,
    DashboardStatisticsView,
    SavedTripItemDetailView,
    SavedTripView,
)


router = DefaultRouter()
router.register("countries", CountryViewSet, basename="country")
router.register("destinations", DestinationViewSet, basename="destination")

urlpatterns = [
    path(
        "dashboard-statistics/",
        DashboardStatisticsView.as_view(),
        name="dashboard-statistics",
    ),
    path(
        "trips/",
        SavedTripView.as_view(),
        name="saved-trip",
    ),
    path(
        "trips/items/<int:pk>/",
        SavedTripItemDetailView.as_view(),
        name="saved-trip-item-detail",
    ),
] + router.urls