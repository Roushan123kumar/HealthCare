from django.urls import path

from .views import MappingDetailView, MappingListCreateView

urlpatterns = [
    path("mappings/", MappingListCreateView.as_view()),
    path("mappings/<int:pk>/", MappingDetailView.as_view()),
]
