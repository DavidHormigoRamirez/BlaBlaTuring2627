from django.shortcuts import render
from .models import Incident
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
from django.views.generic.edit import UpdateView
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