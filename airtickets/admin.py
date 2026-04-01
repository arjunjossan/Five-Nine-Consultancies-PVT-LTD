
from django.contrib import admin
from airtickets.models import airTickets

# Register your models here.

class airTicketsAdmin(admin.ModelAdmin):
    list_display = ('trip_type','origin','destination','depart_date','return_date','passengers','travel_class','visa_country','full_name','passport_no','email','phone','notes','submitted_at')

admin.site.register(airTickets,airTicketsAdmin)