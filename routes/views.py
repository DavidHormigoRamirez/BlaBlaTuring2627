from django.urls import reverse_lazy
from django.views.generic import DeleteView
from django.views.generic.edit import CreateView,UpdateView

from .models import Route
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView


# Create your views here.
class RoutesListView(ListView):
    model = Route

class RouteDetailView(DetailView):
    model = Route

class RouteCreateView(CreateView):
    model = Route
    fields = ["description","owner","from_date"]

class RouteUpdateView(UpdateView):
    model = Route
    fields = ["description", "owner","active"]

class RouteDeleteView(DeleteView):
    model = Route
    success_url = reverse_lazy("route-list")