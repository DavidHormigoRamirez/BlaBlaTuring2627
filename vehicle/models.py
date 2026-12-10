from django.db import models
from django.conf import settings

# Create your models here.
class Vehicle(models.Model):
    description = models.CharField(max_length=100)
    plate = models.CharField(max_length=10, unique=True)
    active = models.BooleanField(default=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='vehicles',
        null=True,
        blank=True,
    )