# bookings/views.py
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import UpdateView, DeleteView, CreateView

import bookings
from .models import Booking

class MisBookingsListView(LoginRequiredMixin, ListView):
    model = Booking
    template_name = "bookings/booking_list.html"

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)


class BookingDetailView(LoginRequiredMixin, DetailView):
    model = Booking
    template_name = "bookings/booking_detail.html"

class BookingCreateView(CreateView):
    model = Booking
    template_name = "bookings/booking_form.html"
    fields = ['ReserveHour', 'route', 'active']
    success_url = reverse_lazy("Booking-list")


class BookingUpdateView(LoginRequiredMixin, UpdateView):
    model = Booking
    fields = ['ReserveHour', 'user', 'route', 'active']
    success_url = reverse_lazy("Booking-list")

class BookingDeleteView(LoginRequiredMixin, DeleteView):
    model = Booking
    success_url = reverse_lazy("Booking-list")