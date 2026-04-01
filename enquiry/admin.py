
from django.contrib import admin
from enquiry.models import saveEnquiry

# Register your models here.

class saveEnquiryAdmin(admin.ModelAdmin):
    list_display = ('name','email','contact','quiry','message','created_at')

admin.site.register(saveEnquiry,saveEnquiryAdmin)