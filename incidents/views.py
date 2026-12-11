
from django.shortcuts import render
from django.urls import reverse_lazy

from .models import Incident
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
from django.views.generic.edit import UpdateView
from django.views.generic.edit import DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.mixins import UserPassesTestMixin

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

class MyIncidentsListView(LoginRequiredMixin,ListView):
    model = Incident
    template_name = "incidents/incident_list.html"

    def get_queryset(self):
        return Incident.objects.filter(sender=self.request.user)



class MyIncidentsDetailView(LoginRequiredMixin,UserPassesTestMixin,DetailView):
    model = Incident
    template_name = "incidents/incident_detail.html"

    def test_func(self):
        return Incident.objects.filter(sender=self.request.user)