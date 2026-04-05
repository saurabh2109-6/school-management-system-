from django.shortcuts import render,redirect
from adminapp.models import Teacher , student,Attendance,Notification
from django.core.files.storage import FileSystemStorage
from .models import StudyMaterial
import datetime
# Create your views here.
def teacherhome(req):
    try:
        if req.session['teacherid']!=None:
            teacherid = req.session['teacherid']
            teacher = Teacher.objects.get(emailadd=teacherid)
            st=student.objects.filter(sclass=teacher.tclass).count()
            pt=Attendance.objects.filter(status="P",created_date=datetime.date.today()).count()
            abt=Attendance.objects.filter(status="A",created_date=datetime.date.today()).count()
            slm=StudyMaterial.objects.filter(tclass=teacher.tclass).count()
            return render(req,'teacherhome.html',{'teacher':teacher,'st':st,'pt':pt,'slm':slm,'abt':abt})
    except KeyError:
        return redirect('login')

def teacherprofile(req):
    try:
        if req.session['teacherid']!=None:
            teacherid = req.session['teacherid']
            teacher = Teacher.objects.get(emailadd=teacherid)
            if req.method=='POST':
                name=req.POST['name']
                fname=req.POST['fname']
                mname=req.POST['mname']
                gender=req.POST['gender']
                dob=req.POST['dob']
                contactno=req.POST['contactno']
                address=req.POST['address']
                qualification=req.POST['qualification']
                Teacher.objects.filter(emailadd=teacherid).update(name=name,fname=fname,mname=mname,gender=gender,dob=dob,contactno=contactno,address=address,qualification=qualification,)
                return redirect('teacherapp:teacherprofile')
            return render(req,'teacherprofile.html',{'teacher':teacher})
    except KeyError:
        return redirect('login')

def uploadpic(req):
    if req.method=='POST':
        teacherid = req.session['teacherid']
        teacher = Teacher.objects.get(emailadd=teacherid)
        pic = req.FILES['pic']
        fs=FileSystemStorage()
        filename=fs.save(pic.name,pic)
        teacher.pic=filename
        teacher.save()
        return redirect('teacherapp:teacherprofile')
    

def teacherlogout(req):
    try:
        if req.session['teacherid']!=None:
            del req.session['teacherid']
            return redirect('login')
    except KeyError:
        return redirect('login')

def tchangepass(req):
    try:
        if req.session['teacherid']!=None:
            teacherid = req.session['teacherid']
            teacher = Teacher.objects.get(emailadd=teacherid)
            if req.method == 'POST':
                oldpassword = req.POST['oldpassword']
                newpassword = req.POST['newpassword']
                cnfpassword = req.POST['cnfpassword']
                if newpassword != cnfpassword:
                    msg = "Please Enter Same Password"
                    return render(req,'tchangepass.html',{'msg':msg})
                elif teacher.password !=oldpassword:
                    msg = "Old Password Not Matched"
                    return render(req,'tchangepass.html',{'msg':msg})
                elif teacher.password==oldpassword:
                    Teacher.objects.filter(emailadd=teacherid).update(password=newpassword)
                    return redirect('teacherapp:teacherlogout')
            return render(req,'tchangepass.html',{'teacher':teacher})
    except KeyError:
        return redirect('login')

# =========================================================================================
# ===============Announcement Mangement====================================================
# =========================================================================================
def addannouncement(req):
    try:
        if req.session['teacherid']!=None:
            teacherid = req.session['teacherid']
            teacher = Teacher.objects.get(emailadd=teacherid)
            return render(req,'addannouncement.html',{'teacher':teacher})
    except KeyError:
        return redirect('login')

def viewannouncement(req):
    try:
        if req.session['teacherid']!=None:
            teacherid = req.session['teacherid']
            teacher = Teacher.objects.get(emailadd=teacherid)
            return render(req,'viewannouncement.html',{'teacher':teacher})
    except KeyError:
        return redirect('login')


# =========================================================================================
# ============== Attendence Mangement =====================================================
# =========================================================================================

def addattendence(req):
    try:
        if req.session['teacherid']!=None:
            teacherid = req.session['teacherid']
            teacher = Teacher.objects.get(emailadd=teacherid)
            st=student.objects.filter(sclass=teacher.tclass)
            if req.method =='POST':
                sid=req.POST['sid']
                name = req.POST['name']
                rollno=req.POST['rollno']
                status=req.POST['status']
                created_date=req.POST['created_date']
                a=Attendance.objects.filter(sid=sid,created_date=created_date).first()
                if a is not None:
                    msg="Already Marked attendence for this student"
                    return render(req,'addattendence.html',{'msg':msg,'teacher':teacher,'st':st})
                else:
                     Att=Attendance(sid=sid,name=name,rollno=rollno,status=status,created_date=created_date,sclass=teacher.tclass,tclass=teacher.tclass)
                     Att.save()
                     return redirect('teacherapp:addattendence')
            return render(req,'addattendence.html',{'teacher':teacher,'st':st})
    except KeyError:
        return redirect('login')

def viewattendence(req):
    try:
        if req.session['teacherid']!=None:
            teacherid = req.session['teacherid']
            teacher = Teacher.objects.get(emailadd=teacherid)
            att=Attendance.objects.filter(sclass=teacher.tclass)
            return render(req,'viewattendence.html',{'teacher':teacher,'att':att})
    except KeyError:
        return redirect('login')
    
# =========================================================================================
# ============== Study Learning Material Mangement ========================================
# =========================================================================================

def addslm(req):
    try:
        if req.session['teacherid']!=None:
            teacherid = req.session['teacherid']
            teacher = Teacher.objects.get(emailadd=teacherid)
            if req.method =='POST':
                title=req.POST['title']
                sm=req.FILES['sm']
                slm=StudyMaterial(title=title,sm=sm,tclass=teacher.tclass)
                slm.save()
                return redirect('teacherapp:viewslm')
            return render(req,'addslm.html',{'teacher':teacher})
    except KeyError:
        return redirect('login')

def viewslm(req):
    try:
        if req.session['teacherid']!=None:
            teacherid = req.session['teacherid']
            teacher = Teacher.objects.get(emailadd=teacherid)
            slm = StudyMaterial.objects.filter(tclass=teacher.tclass)
            return render(req,'viewslm.html',{'teacher':teacher,'slm':slm})
    except KeyError:
        return redirect('login')