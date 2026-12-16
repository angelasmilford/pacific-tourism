from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("tourism.urls")),
    path("api/assistant/", include("assistant.urls")),
    path("api-auth/", include("rest_framework.urls")),
    path("api/auth/", include("accounts.urls")),
]