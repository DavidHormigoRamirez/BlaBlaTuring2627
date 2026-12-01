from django.urls import path

from .views import ParkingZoneListView
from .views import ParkingZoneDetailView
from .views import SpaceAvailabilityListView
from .views import SpaceAvailabilityDetailView


urlpatterns = [
    path('zone/', ParkingZoneListView.as_view(), name='parking-zone-list'),
    path('zone/<int:pk>/', ParkingZoneDetailView.as_view(), name='parking-zone-detail'),
    path('availability/', SpaceAvailabilityListView.as_view(), name='space-availability-list'),
    path('availability/<int:pk>/', SpaceAvailabilityDetailView.as_view(), name='space-availability-detail'),
]