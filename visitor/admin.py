
from django.contrib import admin
from visitor.models import visitor

# Register your models here.

class visitorAdmin(admin.ModelAdmin):
    list_display = ('name','phone')

admin.site.register(visitor,visitorAdmin)