
from django.contrib import admin
from loanassistance.models import loanAssistance

# Register your models here.

class loanAssistanceAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone', 'email', 'country', 'currency', 'loan_ammount', 'course', 'preferred_contact', 'has_coborrower', 'consent', 'submitted_at')

admin.site.register(loanAssistance,loanAssistanceAdmin)