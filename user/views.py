from django.contrib.auth.views import LoginView
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView, FormView
from django.views.generic.detail import DetailView
from django.views.generic.list import ListView
from .models import User
from .form import UserRequestForm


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

class UserFormView(FormView):
    model = User
    template_name = 'user/user_clientform.html'
    success_url = reverse_lazy('user_list')
    form_class = UserRequestForm

class UserAuthenticationView(LoginView):
    model = User
    template_name = 'registration/login.html'
    success_url = reverse_lazy('user_list')
