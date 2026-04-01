from django.db import models

# Create your models here.
from django.db import models

class touristVisa(models.Model):
    name = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField(max_length=100, blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True, null=True)
    country = models.CharField(max_length=50, blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    consent = models.CharField(max_length=50, blank=True, null=True)
