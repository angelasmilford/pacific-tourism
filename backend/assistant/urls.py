from django.urls import path

from .views import DocumentSearchView


urlpatterns = [
    path("search/", DocumentSearchView.as_view(), name="document-search"),
]