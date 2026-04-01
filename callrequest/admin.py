from django.contrib import admin
from callrequest.models import callRequest

# Register your models here.

class callRequestAdmin(admin.ModelAdmin):
    list_display = ('call','call','call')

admin.site.register(callRequest,callRequestAdmin)