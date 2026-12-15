from django.urls import path
from .views import IncidentsListView
from .views import IncidentsDetailView
from .views import IncidentsCreateView
from .views import IncidentsUpdateView
from .views import IncidentsDeleteView
from .views import MyIncidentsListView

urlpatterns = [
    path('', IncidentsListView.as_view(),name='incident-list'),
    path('<int:pk>/', IncidentsDetailView.as_view(),name='incident-detail'),
    path('create/', IncidentsCreateView.as_view(),name='incident-create'),
    path('<int:pk>/update', IncidentsUpdateView.as_view(),name='incident-create'),
    path('<int:pk>/delete', IncidentsDeleteView.as_view(),name='incident-delete'),
    path('listuser/', MyIncidentsListView.as_view(),name='incident-list'),
    path('detail/<int:pk>/', MyIncidentsListView.as_view(), name='incident-detail'),

]