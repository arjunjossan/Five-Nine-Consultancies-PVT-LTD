from django.db import models

class submitReview(models.Model):
    r_name = models.CharField(max_length=50, blank=True, null=True)
    r_email = models.EmailField(max_length=100, blank=True, null=True)
    r_image = models.ImageField(upload_to='reviews/', blank=True, null=True)
    r_rating = models.TextField(default=5)  # optional: 1-5 stars
    r_review = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True) 
