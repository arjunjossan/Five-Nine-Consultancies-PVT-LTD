from django.db import models

# Create your models here.
from django.db import models

class visitor(models.Model):
    name = models.CharField(max_length=50, blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True, null=True)