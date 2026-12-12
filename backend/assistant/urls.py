from django.urls import path

from .views import AssistantAskView, DocumentSearchView


urlpatterns = [
    path("search/", DocumentSearchView.as_view(), name="document-search"),
    path("ask/", AssistantAskView.as_view(), name="assistant-ask"),
]