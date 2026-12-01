from django.urls import path
from .views import IncidentsListView
from .views import IncidentsDetailView
from .views import IncidentsCreateView
from .views import IncidentsUpdateView

urlpatterns = [
    path('', IncidentsListView.as_view(),name='incident-list'),
    path('<int:pk>/', IncidentsDetailView.as_view(),name='incident-detail'),
    path('create/', IncidentsCreateView.as_view(),name='incident-create'),
    path('<int:pk>/update', IncidentsUpdateView.as_view(),name='incident-create'),
]