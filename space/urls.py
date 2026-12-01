from django.urls import path
from .views import ParkingZoneListView, SpaceAvailabilityDetailView

urlpatterns = [
    path('zones/', ParkingZoneListView.as_view(), name='parking-zone-list'),
    path('availability/<int:pk>/', SpaceAvailabilityDetailView.as_view(), name='space-availability-detail'),
]
