from django.db import models

# Create your models here.
from django.db import models
from tinymce.models import HTMLField

# Create your models here.

class Blogs(models.Model):
    # blogs_img = models.CharField(max_length=200)
    blogs_img = models.ImageField(upload_to='blogs/')   # ✅ will upload to media/blogs/
    blogs_title = models.CharField(max_length=100)
    blogs_mini_desc = models.CharField(max_length=100)
    blogs_max_desc = HTMLField()
    author_name = models.CharField(max_length=20)
    blogs_date  = models.DateField(auto_now_add=True)
    