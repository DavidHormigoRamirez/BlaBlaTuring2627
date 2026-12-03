from django.urls import reverse_lazy
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic.list import ListView

from .models import Vehicle

# Create your views here.

class VehicleListView(ListView):
    model = Vehicle
   #template_name = 'vehicles/vehicle_list.html'

class VehicleDetailView(DetailView):
    model = Vehicle
    #template_name = 'vehicles/vehicle_detail.html'

class VehicleCreateView(CreateView):
    model = Vehicle
    fields = ['description','plate']
    success_url = reverse_lazy('vehicle_list')

class VehicleUpdateView(UpdateView):
    model = Vehicle
    fields = ['description','plate']

class VehicleDeleteView(DeleteView):
    model = Vehicle
    success_url = reverse_lazy('vehicle_list')