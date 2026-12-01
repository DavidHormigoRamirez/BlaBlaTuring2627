from django.views.generic.list import ListView
from django.views.generic.detail import DetailView

from .models import ParkingZone, SpaceAvailability


# Create your views here.

class ParkingZonesListView(ListView):
    model = ParkingZone
    template_name = 'Space/parking_zone_list.html'


class ParkingZonesDetailView(DetailView):
    model = ParkingZone
    template_name = 'Space/parking_zone_detail.html'


class SpaceAvailabilitiesListView(ListView):
    model = SpaceAvailability
    template_name = 'Space/space_availability_list.html'


class SpaceAvailabilitiesDetailView(DetailView):
    model = SpaceAvailability
    template_name = 'Space/space_availability_detail.html'