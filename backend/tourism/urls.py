from rest_framework.routers import DefaultRouter

from .views import CountryViewSet, DestinationViewSet


router = DefaultRouter()
router.register("countries", CountryViewSet, basename="country")
router.register("destinations", DestinationViewSet, basename="destination")

urlpatterns = router.urls