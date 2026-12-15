from django.urls import path
from .views import *
from django.urls import path

urlpatterns = [
    # bookings/urls.py
    path("", MisBookingsListView.as_view(), name="Booking-list"),
    path("<int:pk>/", BookingDetailView.as_view(), name="Booking-detail"),
    path('create/', BookingCreateView.as_view(), name='Booking-create'),
    path('<int:pk>/update', BookingUpdateView.as_view(), name='Booking-update'),
    path('<int:pk>/delete', BookingDeleteView.as_view(), name='Booking-delete'),
]