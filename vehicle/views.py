from django.views.generic import ListView, DetailView
from .models import Vehicle

# Create your views here.

class VehicleListView(ListView):
    model = Vehicle

class VehicleDetailView(DetailView):
    model = Vehicle