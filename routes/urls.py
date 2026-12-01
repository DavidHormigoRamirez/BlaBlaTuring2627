
from django.urls import path
from .views import RoutesListView, RouteCreateView, RouteUpdateView, RouteDeleteView, RouteDetailView

urlpatterns = [
        path('', RoutesListView.as_view(),name="route-list"),
        path('create/', RouteCreateView.as_view(),name="route-create"),
        path('<int:pk>',RouteDetailView.as_view(),name="route-detail"),
        path('<int:pk>/update/', RouteUpdateView.as_view(),name="route-update"),
        path('<int:pk>/delete/', RouteDeleteView.as_view(),name="route-delete"),
    ]