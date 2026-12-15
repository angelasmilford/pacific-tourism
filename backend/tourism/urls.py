from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    CountryViewSet,
    DashboardStatisticsView,
    DestinationViewSet,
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
] + router.urls