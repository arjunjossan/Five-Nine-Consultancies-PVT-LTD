from django.db import models

class callRequest(models.Model):
    call = models.CharField(max_length=50, blank=True, null=True)