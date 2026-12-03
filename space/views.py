from django.views.generic.list import ListView
from django.views.generic.detail import DetailView

from .models import ParkingZone, SpaceAvailability


# Create your views here.

class ParkingZoneListView(ListView):
    model = ParkingZone
    template_name = 'Space/parking_zone_list.html'


class ParkingZoneDetailView(DetailView):
    model = ParkingZone
    template_name = 'Space/parking_zone_detail.html'


class SpaceAvailabilityListView(ListView):
    model = SpaceAvailability
    template_name = 'Space/space_availability_list.html'


class SpaceAvailabilityDetailView(DetailView):
    model = SpaceAvailability
    template_name = 'Space/space_availability_detail.html'