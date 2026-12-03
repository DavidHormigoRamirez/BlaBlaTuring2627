from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
from django.views.generic.list import ListView

from .models import Vehicle

# Create your views here.

class VehicleListView(ListView):
    model = Vehicle
   #template_name = 'vehicles/vehicle_list.html'

class VehicleDetailView(DetailView):
    model = Vehicle
    #template_name = 'vehicles/vehicle_detail.html'

class VehicleListCreateView(CreateView):
    model = Vehicle
    fields = ['description','owner']