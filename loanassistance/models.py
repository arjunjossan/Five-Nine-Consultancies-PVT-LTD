from django.db import models

# Create your models here.
from django.db import models

class loanAssistance(models.Model):
    full_name = models.CharField(max_length=50, blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    currency = models.CharField(max_length=10, blank=True, null=True)
    loan_ammount = models.CharField(max_length=10, blank=True, null=True)
    course = models.CharField(max_length=100, blank=True, null=True)
    preferred_contact = models.CharField(max_length=50, blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    has_coborrower = models.BooleanField(default=False)
    co_full_name = models.CharField(max_length=50, blank=True, null=True)
    co_relation = models.CharField(max_length=50, blank=True, null=True)
    co_income = models.CharField(max_length=10, blank=True, null=True)
    documents = models.FileField(upload_to='loanassistancedocuments/', blank=True, null=True)
    consent = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now_add=True)