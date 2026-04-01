"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from mysite import views

from django.conf import settings
from django.conf.urls.static import static



urlpatterns = [
    path('admin/', admin.site.urls),
    path('index/', views.index,name='index'),
    path('visitorr/', views.visitorr, name='visitor'),
    path('submitreview/', views.submitreview, name='submitreview'),
    path('allreviews/', views.allreviews, name='allreviews'),
    path('callrequest/', views.callrequest, name='callrequest'),
    path('', views.index),
    path('base/', views.base),
    path('contact/', views.contact, name='contact'),
    path('savecontact/', views.savecontact, name='savecontact'),
    path('blog/', views.blog_three_columns, name='blog_three_columns'),
    path('aboutus/', views.aboutus, name='aboutus'),
    path('testimonials/', views.testimonials, name='testimonials'),
    path('products/', views.products, name='products'),
    path('team/', views.team, name='team'),
    path('feedback/', views.feedback, name='feedback'),
    path('quickenquiry/', views.quickenquiry, name='quickenquiry'),
    path('enquiry/', views.enquiry, name='enquiry'),
    path('studyvisa/', views.studyvisa, name='studyvisa'),
    path('studyvisaform/', views.studyvisaform, name='studyvisaform'),
    path('touristvisa/', views.touristvisa, name='touristvisa'),
    path('touristvisaform/', views.touristvisaform, name='touristvisaform'),
    path('airtickets/', views.airtickets, name='airtickets'),
    path('airticketsform/', views.airticketsform, name='airticketsform'),
    path('loan/', views.loan, name='loan'),
    path('loanassistance/', views.loanassistance, name='loanassistance'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
