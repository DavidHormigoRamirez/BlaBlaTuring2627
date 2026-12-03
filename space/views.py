
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import ParkingZone, SpaceAvailability


# Create your views here.

class ParkingZoneListView(ListView):
    model = ParkingZone


class ParkingZoneDetailView(DetailView):
    model = ParkingZone
    template_name = 'space/parking_zone_detail.html'


class ParkingZoneCreateView(CreateView):
    model = ParkingZone
    fields = '__all__'
    success_url = reverse_lazy('parking-zone-list')


class ParkingZoneUpdateView(UpdateView):
    model = ParkingZone
    fields = '__all__'
    success_url = reverse_lazy('parking-zone-list')


class ParkingZoneDeleteView(DeleteView):
    model = ParkingZone
    success_url = reverse_lazy('parking-zone-list')


class SpaceAvailabilityListView(ListView):
    model = SpaceAvailability


class SpaceAvailabilityDetailView(DetailView):
    model = SpaceAvailability
    template_name = 'space/space_availability_detail.html'


class SpaceAvailabilityCreateView(CreateView):
    model = SpaceAvailability
    fields = '__all__'
    success_url = reverse_lazy('space-availability-list')


class SpaceAvailabilityUpdateView(UpdateView):
    model = SpaceAvailability
    fields = '__all__'
    success_url = reverse_lazy('space-availability-list')


class SpaceAvailabilityDeleteView(DeleteView):
    model = SpaceAvailability
    success_url = reverse_lazy('space-availability-list')
