
from django.contrib import admin
from review.models import submitReview

# Register your models here.

class submitReviewAdmin(admin.ModelAdmin):
    list_display = ('r_image','r_name','r_email','r_rating','r_review','created_at')
    list_filter = ("r_rating", "created_at")  # filters on sidebar
    search_fields = ("r_name", "r_email", "r_review")  # search bar fields
    ordering = ("-created_at",)  # latest review first

admin.site.register(submitReview,submitReviewAdmin)