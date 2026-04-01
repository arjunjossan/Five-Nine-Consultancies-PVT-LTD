from django.db import models

# Create your models here.
from django.db import models

class airTickets(models.Model):
    trip_type = models.CharField(max_length=50, blank=True, null=True)
    origin = models.CharField(max_length=100, blank=True, null=True)
    destination = models.CharField(max_length=100, blank=True, null=True)
    depart_date = models.DateField(blank=True, null=True)
    return_date = models.CharField(max_length=100, blank=True, null=True)
    passengers = models.IntegerField(blank=True, null=True)
    travel_class = models.CharField(max_length=50, blank=True, null=True)
    visa_country = models.CharField(max_length=100, blank=True, null=True)
    full_name = models.CharField(max_length=200, blank=True, null=True)
    passport_no = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)