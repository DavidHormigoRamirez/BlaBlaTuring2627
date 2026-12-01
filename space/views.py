from django.views.generic import ListView, DetailView
from .models import ParkingZone


class ParkingZoneListView(ListView):
    model = ParkingZone


class SpaceAvailabilityDetailView(DetailView):
    model = ParkingZone
    template_name = 'space/spaceavailability_detail.html'
