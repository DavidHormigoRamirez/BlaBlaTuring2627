from django.urls import path

from .views import ParkingZonesListView
from .views import ParkingZonesDetailView
from .views import SpaceAvailabilitiesListView
from .views import SpaceAvailabilitiesDetailView


urlpatterns = [
    path('zones/', ParkingZonesListView.as_view(), name='parking-zone-list'),
    path('zones/<int:pk>/', ParkingZonesDetailView.as_view(), name='parking-zone-detail'),
    path('availability/', SpaceAvailabilitiesListView.as_view(), name='space-availability-list'),
    path('availability/<int:pk>/', SpaceAvailabilitiesDetailView.as_view(), name='space-availability-detail'),
]