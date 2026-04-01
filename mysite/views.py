from django.http import HttpResponse,HttpResponseRedirect
from django.shortcuts import render
from banner import models
from team.models import Team
from banner.models import Banner
from slider.models import Slider
from blogs.models import Blogs
from testimonial.models import Testimonial
from mainblog.models import MainBlog
from savecontact.models import saveContact
from indexpurifier.models import indexPurifier
from indexcamera.models import indexCamera
from review.models import submitReview
from callrequest.models import callRequest
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib import messages
from enquiry.models import saveEnquiry
from studyvisa.models import studyVisa
from touristvisa.models import touristVisa
from airtickets.models import airTickets
from loanassistance.models import loanAssistance
from visitor.models import visitor

def  index(request):
    purifierData  = indexPurifier.objects.all()[0:6]
    cameraData  = indexCamera.objects.all()[0:6]
    bannerData = Banner.objects.all()
    sliderData = Slider.objects.all()
    testimonialData = Testimonial.objects.all()
    blogData = Blogs.objects.all()[0:3]
    reviewData = submitReview.objects.all()[0:6]
    data = {
        'bannerData': bannerData,
        'sliderData': sliderData,
        'testimonialData':testimonialData,
        'purifierData': purifierData,
        'cameraData': cameraData,
        'blogData':  blogData,
        'reviewData':  reviewData
    }
    return render(request,'index.html',data)


def visitorr(request):
    if request.method == "POST":
        name=request.POST.get('name')
        phone=request.POST.get('phone')

        saved = visitor(name=name,phone=phone)
        saved.save()
        show = 'data inserted'

    return render(request, 'index.html',{'visit': True})



def  base(request):
    bannerData = Banner.objects.all()
    data = {
        'bannerData': bannerData,
    }
    return render(request,'base.html',data)

def contact(request):
        return render(request, 'contact.html')

def savecontact(request):
    if request.method == "POST":
        name=request.POST.get('name')
        contact=request.POST.get('contact')
        email=request.POST.get('email')
        message=request.POST.get('message')

        saved = saveContact(s_name=name,s_contact=contact,s_email=email,s_message=message)
        saved.save()
        show = 'data inserted'


    return render (request,'contact.html',{'success':True})


def blog_three_columns(request):
    blogData = Blogs.objects.all()
    mainblogData = MainBlog.objects.all()
    data={
        'blogData':blogData,
        'mainblogData':mainblogData,
    }
    return render(request, 'blog.html',data)

def aboutus(request):
    return render(request, 'aboutus.html')

def testimonials(request):
    testimonialData = Testimonial.objects.all()
    data={
        'testimonialData':testimonialData,
    }
    return render(request, 'testimonials.html',data)

def products(request):
    return render(request, 'products.html')

def team(request):

    teamData = Team.objects.all().order_by('team_name')[0:4]
    data = {
        'teamData': teamData,
    }

    return render(request, 'team.html',data)

def feedback(request):
    return render(request, 'feedback.html')

def quickenquiry(request):
    return render(request, 'quickenquiry.html')
def allreviews(request):
    reviewData = submitReview.objects.all()[0:6]
    data = {
         'reviewData':  reviewData
    }
    return render(request, 'allreviews.html',data)
    


def submitreview(request):
    if request.method == "POST":
        image = request.FILES.get('file')
        name=request.POST.get('name')
        email=request.POST.get('email')
        rating = request.POST.get("rating")
        review=request.POST.get('review')

        saved = submitReview(r_image=image,r_name=name,r_email=email,r_rating=rating,r_review=review)
        saved.save()
        show = 'data inserted'




    return render (request,'index.html',{'success': True})

def callrequest(request):
    if request.method == "POST":
        call=request.POST.get('call')
        saved = callRequest(call=call)
        saved.save()

        

    return render (request,'index.html',{'success': True})





def enquiry(request):
    if request.method == "POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        contact=request.POST.get('contact')
        quiry=request.POST.get('quiry')
        message=request.POST.get('message')

        saved = saveEnquiry(name=name,email=email,contact=contact,quiry=quiry,message=message)
        saved.save()
        show = 'data inserted'


    return render (request,'quickenquiry.html',{'success': True})




def studyvisa(request):
    return render(request, 'studyvisa.html')

def studyvisaform(request):
    if request.method == "POST":
        name=request.POST.get('name')
        phone=request.POST.get('phone')
        email=request.POST.get('email')
        country=request.POST.get('country')
        course=request.POST.get('course')
        intake=request.POST.get('intake')
        message=request.POST.get('message')
        documents=request.FILES.get('documents')

        saved = studyVisa(name=name,phone=phone,email=email,country=country,course=course,intake=intake,message=message,documents=documents)
        saved.save()
        show = 'data inserted'

    return render(request, 'studyvisa.html',{'success': True})

def touristvisa(request):
    return render(request, 'touristvisa.html')

def touristvisaform(request):
    if request.method == "POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        country=request.POST.get('country')
        message=request.POST.get('message')
        consent=request.POST.get('consent')

        saved = touristVisa(name=name,phone=phone,email=email,country=country,message=message,consent=consent)
        saved.save()
        show = 'data inserted'

    return render(request, 'touristvisa.html',{'success': True})

def airtickets(request):
    return render(request, 'airtickets.html')

def airticketsform(request):
    if request.method == "POST":
        trip_type=request.POST.get('trip_type')
        origin=request.POST.get('origin')
        destination=request.POST.get('destination')
        depart_date=request.POST.get('depart_date')
        return_date=request.POST.get('return_date')
        passengers=request.POST.get('passengers')
        travel_class=request.POST.get('travel_class')
        visa_country=request.POST.get('visa_country')
        full_name=request.POST.get('full_name')
        passport_no=request.POST.get('passport_no')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        notes=request.POST.get('notes')

        saved = airTickets(trip_type=trip_type,origin=origin,destination=destination,depart_date=depart_date,return_date=return_date,passengers=passengers,travel_class=travel_class,visa_country=visa_country,full_name=full_name,passport_no=passport_no,email=email,phone=phone,notes=notes)
        saved.save()
        show = 'data inserted'

    return render(request, 'airtickets.html',{'airtickets': True})

def loan(request):
    return render(request, 'loan.html')

def loanassistance(request):
    if request.method == "POST":
        full_name=request.POST.get('full_name')
        phone=request.POST.get('phone')
        email=request.POST.get('email')
        country=request.POST.get('country')
        currency=request.POST.get('currency')
        loan_ammount=request.POST.get('loan_amount')
        course =request.POST.get('course')
        preferred_contact=request.POST.get('preferred_contact')
        message=request.POST.get('message')

        has_coborrower = request.POST.get('has_coborrower') == "on"
        co_full_name=request.POST.get('co_full_name')
        co_relation=request.POST.get('co_relation')
        co_income=request.POST.get('co_income')
        documents=request.FILES.get('documents')
        consent = request.POST.get('consent') == "on"


        saved = loanAssistance(full_name=full_name,phone=phone,email=email,country=country,currency=currency,loan_ammount=loan_ammount,course=course,preferred_contact=preferred_contact,message=message,has_coborrower=has_coborrower,co_full_name=co_full_name,co_relation=co_relation,co_income=co_income,documents=documents,consent=consent)
        saved.save()
        show = 'data inserted'

    return render(request, 'loan.html',{'loanassistance': True})
