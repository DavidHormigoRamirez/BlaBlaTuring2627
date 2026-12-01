
from django.urls import path
from .views import RoutesListView, RouteCreateView,RouteUpdateView,RouteDeleteView

urlpatterns = [
        path('', RoutesListView.as_view(),name="route-list"),
        path('create/', RouteCreateView.as_view(),name="route-create"),
        path('<int:pk>/update/', RouteUpdateView.as_view(),name="route-update"),
        path('<int:pk>/delete/', RouteDeleteView.as_view(),name="route-delete"),
    ]