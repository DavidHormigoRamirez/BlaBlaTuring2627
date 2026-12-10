# bookings/views.py
from django.urls import reverse_lazy
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import UpdateView, DeleteView, CreateView

from .models import Booking

class BookingListView(ListView):
    model = Booking

class BookingDetailView(DetailView):
    model = Booking
    template_name = "bookings/booking_detail.html"

class BookingCreateView(CreateView):
    model = Booking
    template_name = "bookings/booking_form.html"
    fields = ['ReserveHour', 'user', 'route', 'active']
    success_url = reverse_lazy("Booking-list")


class BookingUpdateView(UpdateView):
    model = Booking
    fields = ['ReserveHour', 'user', 'route', 'active']
    success_url = reverse_lazy("Booking-list")

class BookingDeleteView(DeleteView):
    model = Booking
    success_url = reverse_lazy("Booking-list")