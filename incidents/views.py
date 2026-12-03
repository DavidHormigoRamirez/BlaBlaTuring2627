from django.shortcuts import render
from django.urls import reverse_lazy

from .models import Incident
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
from django.views.generic.edit import UpdateView
from django.views.generic.edit import DeleteView
# Create your views here.

def index(request):
    pass

class IncidentsListView(ListView):
    model = Incident

class IncidentsDetailView(DetailView):
    model = Incident

class IncidentsCreateView(CreateView):
    model = Incident
    fields = ['subject','description','severity','sender']

class IncidentsUpdateView(UpdateView):
    model = Incident
    fields = ['subject', 'description', 'severity', 'status', 'sender']

class IncidentsDeleteView(DeleteView):
    model = Incident
    success_url = reverse_lazy("incident-list")