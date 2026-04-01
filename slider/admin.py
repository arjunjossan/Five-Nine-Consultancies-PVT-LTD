from django.contrib import admin
from slider.models import Slider

# Register your models here.

class SliderAdmin(admin.ModelAdmin):
    list_display = ('slider_img_desktop','slider_img_mobile')

admin.site.register(Slider,SliderAdmin)