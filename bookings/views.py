# bookings/views.py
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import UpdateView, DeleteView, CreateView

import bookings
from .models import Booking

class MisBookingsMixin(LoginRequiredMixin):
    model = Booking

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)
    

class BookingListView(ListView):
    model = Booking

class BookingDetailView(MisBookingsMixin, DetailView):
    model = Booking
    template_name = "bookings/booking_detail.html"

class BookingCreateView(CreateView):
    model = Booking
    template_name = "bookings/booking_form.html"
    fields = ['ReserveHour', 'route', 'active']
    success_url = reverse_lazy("Booking-list")


class BookingUpdateView(MisBookingsMixin, UpdateView):
    model = Booking
    fields = ['ReserveHour', 'user', 'route', 'active']
    success_url = reverse_lazy("Booking-list")

class BookingDeleteView(MisBookingsMixin, DeleteView):
    model = Booking
    success_url = reverse_lazy("Booking-list")