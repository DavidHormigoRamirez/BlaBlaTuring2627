from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView
from django.views.generic.detail import DetailView
from .models import User
from django.views.generic.list import ListView
# Create your views here.



def index(request):
    pass

class UserListView(ListView):
    model = User
    template_name = 'user/user_list.html'

class UserDetailView(DetailView):
    model = User
    template_name = 'user/user_detail.html'

class UserCreateView(CreateView):
    model = User
    template_name = 'user/user_form.html'
    fields = ['email','user_type']
    success_url = reverse_lazy('user_list')

class UserUpdateView(UpdateView):
    model = User
    template_name = 'user/user_update.html'
    fields = ['email','user_type']
    success_url = reverse_lazy('user_list')

class UserDeleteView(DeleteView):
    model = User
    template_name = 'user/user_delete.html'
    fields = ['email', 'user_type']
    success_url = reverse_lazy('user_list')