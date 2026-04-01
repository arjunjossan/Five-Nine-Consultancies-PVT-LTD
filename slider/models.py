from django.db import models

# Create your models here.
from django.db import models
from tinymce.models import HTMLField

# Create your models here.

class Slider(models.Model):
    # slider_img_desktop = models.CharField(max_length=200,blank=True)
    slider_img_desktop = models.ImageField(upload_to='sliders/')
    # slider_img_mobile = models.CharField(max_length=200,blank=True)
    slider_img_mobile = models.ImageField(upload_to='sliders/')
    