from django.db import models
from django.conf import settings

class ParkingZone(models.Model):
    zone_type = models.CharField(max_length=50)
    number_of_spaces = models.PositiveIntegerField()
    description = models.CharField(max_length=100)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)

class SpaceAvailability(models.Model):
    zone = models.ForeignKey(ParkingZone, on_delete=models.CASCADE)
    start_time = models.TimeField()
    end_time = models.TimeField()
    free_spaces = models.PositiveIntegerField()

