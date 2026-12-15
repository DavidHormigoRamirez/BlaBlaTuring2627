
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import ParkingZone, SpaceAvailability
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.

class ParkingZoneListView(ListView):
    model = ParkingZone


class ParkingZoneDetailView(LoginRequiredMixin, DetailView):
    model = ParkingZone
    template_name = 'space/parking_zone_detail.html'

    def get_queryset(self):
        return ParkingZone.objects.filter(owner=self.request.user)



class ParkingZoneCreateView(LoginRequiredMixin, CreateView):
    model = ParkingZone
    fields = ['zone_type', 'number_of_spaces', 'description']
    success_url = reverse_lazy('parking-zone-list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)



class ParkingZoneUpdateView(LoginRequiredMixin, UpdateView):
    model = ParkingZone
    fields = ['zone_type', 'number_of_spaces', 'description']
    success_url = reverse_lazy('parking-zone-list')

    def get_queryset(self):
        return ParkingZone.objects.filter(owner=self.request.user)


class ParkingZoneDeleteView(LoginRequiredMixin, DeleteView):
    model = ParkingZone
    success_url = reverse_lazy('parking-zone-list')

    def get_queryset(self):
        return ParkingZone.objects.filter(owner=self.request.user)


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


class MyParkingZoneListView(LoginRequiredMixin, ListView):
    model = ParkingZone
    template_name = 'space/my_parking_zones.html'

    def get_queryset(self):
        return ParkingZone.objects.filter(owner=self.request.user)


class MyParkingZoneDetailView(LoginRequiredMixin, DetailView):
    model = ParkingZone
    template_name = 'space/my_parking_zone_detail.html'

    def get_queryset(self):
        return ParkingZone.objects.filter(owner=self.request.user)


