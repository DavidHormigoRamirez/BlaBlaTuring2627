from django import forms

from config.mixins import BulmaFormMixin
from routes.models import Route


class RouteForm(BulmaFormMixin,forms.ModelForm):
    class Meta:
        model = Route
        fields = ["description","owner","active","from_date","to_date","departure_time","leave_time"]

