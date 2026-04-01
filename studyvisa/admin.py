
from django.contrib import admin
from studyvisa.models import studyVisa

# Register your models here.

class studyVisaAdmin(admin.ModelAdmin):
    list_display = ('name','phone','email','country','course','intake','message','documents')

admin.site.register(studyVisa,studyVisaAdmin)