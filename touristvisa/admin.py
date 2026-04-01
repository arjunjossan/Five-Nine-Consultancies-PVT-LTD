
from django.contrib import admin
from touristvisa.models import touristVisa

# Register your models here.

class touristVisaAdmin(admin.ModelAdmin):
    list_display = ('name','email','phone','country','message','consent')

admin.site.register(touristVisa,touristVisaAdmin)