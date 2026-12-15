
from django.urls import path

from .views import ParkingZoneListView
from .views import ParkingZoneDetailView
from .views import ParkingZoneCreateView
from .views import ParkingZoneUpdateView
from .views import ParkingZoneDeleteView

from .views import SpaceAvailabilityListView
from .views import SpaceAvailabilityDetailView
from .views import SpaceAvailabilityCreateView
from .views import SpaceAvailabilityUpdateView
from .views import SpaceAvailabilityDeleteView

from .views import MyParkingZoneListView
from .views import MyParkingZoneDetailView


urlpatterns = [
    path('zone/', ParkingZoneListView.as_view(), name='parking-zone-list'),
    path('zone/<int:pk>/', ParkingZoneDetailView.as_view(), name='parking-zone-detail'),
    path('zone/create/', ParkingZoneCreateView.as_view(), name='parking-zone-create'),
    path('zone/<int:pk>/update/', ParkingZoneUpdateView.as_view(), name='parking-zone-update'),
    path('zone/<int:pk>/delete/', ParkingZoneDeleteView.as_view(), name='parking-zone-delete'),

    path('availability/', SpaceAvailabilityListView.as_view(), name='space-availability-list'),
    path('availability/<int:pk>/', SpaceAvailabilityDetailView.as_view(), name='space-availability-detail'),
    path('availability/create/', SpaceAvailabilityCreateView.as_view(), name='space-availability-create'),
    path('availability/<int:pk>/update/', SpaceAvailabilityUpdateView.as_view(), name='space-availability-update'),
    path('availability/<int:pk>/delete/', SpaceAvailabilityDeleteView.as_view(), name='space-availability-delete'),

    path('my-zones/', MyParkingZoneListView.as_view(), name='my-parking-zones'),
    path('my-zones/<int:pk>/', MyParkingZoneDetailView.as_view(), name='my-parking-zone-detail'),

]
