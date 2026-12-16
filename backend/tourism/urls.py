from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    CountryViewSet,
    DashboardStatisticsView,
    DestinationViewSet,
    SavedTripItemDetailView,
    SavedTripView,
)


router = DefaultRouter()
router.register("countries", CountryViewSet, basename="country")
router.register("destinations", DestinationViewSet, basename="destination")

urlpatterns = [
    path("", include(router.urls)),
    path(
        "dashboard-statistics/",
        DashboardStatisticsView.as_view(),
        name="dashboard-statistics",
    ),
    path("trips/", SavedTripView.as_view(), name="saved-trip"),
    path(
        "trips/items/<int:pk>/",
        SavedTripItemDetailView.as_view(),
        name="saved-trip-item",
    ),
] + router.urls