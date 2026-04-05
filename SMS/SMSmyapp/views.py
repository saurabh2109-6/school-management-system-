from django.shortcuts import render,redirect
from .models import enquiry , AdminLogin
from django.utils import timezone
from django.core.exceptions import ObjectDoesNotExist
from adminapp.models import *
# Create your views here.
def home(request):
    noti=Notification.objects.all()
    return render(request,'index.html',{'noti':noti})
def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')
def layout(request):
    return render(request,'layout.html')
def missviss(request):
    return render(request,'miss&vison.html')
def founder(request):
    return render(request,'founder.html')
def chairman(request):
    return render(request,'chairman.html')
def principle(request):
    return render(request,'principle.html')
def schoolmgmt(request):
    return render(request,'schoolmgmt.html')
def academics(request):
    return render(request,'academics.html')
def transpoart(request):
    return render(request,'transpoart.html')
def medical(request):
    return render(request,'medical.html')
def smartclass(request):
    return render(request,'smartclass.html')
def facilities(request):
    return render(request,'facilities.html')
def admissionpro(request):
    return render(request,'admissionpro.html')
def downloadpro(request):
    return render(request,'downloadpro.html')
def rulesregu(request):
    return render (request,'Rules&regulations.html')
def feestructure(request):
    return render (request,'feestructure.html')
def career(request):
    return render(request,'career.html')
def newsevent(request):
    return render(request,'newevent.html')
def gallery(request):
    return render(request,'gallery.html')


def enqsave(request):
    name = request.POST['name']
    gender = request.POST['gender']
    address = request.POST['address']
    contact = request.POST['contact']
    emailadd = request.POST['emailadd']
    enquirytext = request.POST['enquirytext']
    enquirydate = timezone.now()

    sv= enquiry(name=name,gender=gender,address=address,contact=contact,emailadd=emailadd,enquirytext=enquirytext,enquirydate=enquirydate)

    sv.save()

    return redirect('home')

def login(req):
    return render(req,'login.html')
def logcode(req):
    if req.method=="POST":
        usertype=req.POST['usertype']
        userid=req.POST['userid']
        password=req.POST['password']

        if usertype == 'admin':
            try:
                user=AdminLogin.objects.get(userid=userid,password=password)
                if user is not None:
                    req.session['adminid']=userid
                    return redirect('adminapp:admin')
            except ObjectDoesNotExist:
                    return render(req,'login.html',{'msg':'Invalid user'})
        
        elif usertype == 'teacher':
            try:
               teacher = Teacher.objects.get(emailadd=userid,password=password)
               if teacher is not None:
                   req.session['teacherid']= userid
                   return redirect('teacherapp:teacherhome')
            except ObjectDoesNotExist:
                return render(req,'login.html',{'msg':'Invalid user'})
        
        elif usertype == 'student':
            try:
                Student =student.objects.get(emailaddress=userid,password=password)
                if Student is not None:
                    req.session['studentid']=userid
                    return redirect('studentapp:studenthome')
            except ObjectDoesNotExist:
                return render(req,'login.html',{'msg':'Invalid user'})