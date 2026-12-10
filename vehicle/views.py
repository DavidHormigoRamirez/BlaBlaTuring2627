from django.urls import reverse_lazy
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic.list import ListView
from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Vehicle
from .forms import VehicleForm

# Create your views here.

class OwnerRequiredMixin(LoginRequiredMixin):
    def get_queryset(self):
        return Vehicle.objects.filter(owner=self.request.user).order_by('plate')

class VehicleListView(OwnerRequiredMixin ,ListView):
    model = Vehicle
   #template_name = 'vehicles/vehicle_list.html'

class VehicleDetailView(OwnerRequiredMixin ,DetailView):
    model = Vehicle
    #template_name = 'vehicles/vehicle_detail.html'

class VehicleCreateView(LoginRequiredMixin ,CreateView):
    model = Vehicle
    form_class = VehicleForm
    success_url = reverse_lazy('vehicle_list')
    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class VehicleUpdateView(OwnerRequiredMixin ,UpdateView):
    model = Vehicle
    form_class = VehicleForm
    success_url = reverse_lazy('vehicle_list')

class VehicleDeleteView(OwnerRequiredMixin ,DeleteView):
    model = Vehicle
    success_url = reverse_lazy('vehicle_list')