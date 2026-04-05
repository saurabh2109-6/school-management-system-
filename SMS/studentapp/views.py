from django.shortcuts import render,redirect
from adminapp.models import student,Attendance,Teacher
from teacherapp.models import StudyMaterial
from django.core.files.storage import FileSystemStorage
import datetime

# Create your views here.

def studenthome(req):
    try:
        if req.session['studentid']!=None:
             studentid = req.session['studentid']
             Student = student.objects.get(emailaddress=studentid)
             # Use filter().first() to avoid DoesNotExist error if no attendance today
             at = Attendance.objects.filter(sid=Student.id,created_date=datetime.date.today()).first()
             slm=StudyMaterial.objects.filter(tclass=Student.sclass).count()
             # Use filter().first() to handle cases with no teacher assigned to the class
             teacher_obj = Teacher.objects.filter(tclass=Student.sclass).first()
             tname = teacher_obj.name if teacher_obj else "Not Assigned"
             return render(req,'studenthome.html',{'studentid':studentid,'Student':Student,'at':at,'slm':slm,'tname':tname})
    except KeyError:
        return redirect('login')

def studentlogout(req):
    try:
        if req.session['studentid']!=None:
            del req.session['studentid']
            return redirect('login')
    except KeyError:
        return redirect('login')

def stuattend(req):
    try:
        if req.session['studentid']!=None:
             studentid = req.session['studentid']
             Student = student.objects.get(emailaddress=studentid)
             att=Attendance.objects.filter(sid=Student.id)
             return render(req,'stuattend.html',{'studentid':studentid,'Student':Student,'att':att})
    except KeyError:
        return redirect('login')

def stuslm(req):
    try:
        if req.session['studentid']!=None:
             studentid = req.session['studentid']
             Student = student.objects.get(emailaddress=studentid)
             slm = StudyMaterial.objects.filter(tclass=Student.sclass)
             return render(req,'stuslm.html',{'studentid':studentid,'Student':Student,'slm':slm})
    except KeyError:
        return redirect('login')

def updatepass(req):
    try:
        if req.session['studentid']!=None:
             studentid = req.session['studentid']
             Student = student.objects.get(emailaddress=studentid)
             if req.method == 'POST':
                oldpassword = req.POST['oldpassword']
                newpassword = req.POST['newpassword']
                cnfpassword = req.POST['cnfpassword']
                if newpassword != cnfpassword:
                    msg = "Please Enter Same Password"
                    return render(req,'tchangepass.html',{'msg':msg})
                elif Student.password !=oldpassword:
                    msg = "Old Password Not Matched"
                    return render(req,'tchangepass.html',{'msg':msg})
                elif Student.password==oldpassword:
                    student.objects.filter(emailaddress=studentid).update(password=newpassword)
                    return redirect('studentapp:studentlogout')
             return render(req,'stchangepass.html',{'studentid':studentid,'Student':Student})
    except KeyError:
        return redirect('login')

    
def updatepro(req):
    try:
        if req.session['studentid']!=None:
            studentid = req.session['studentid']
            Student = student.objects.get(emailaddress=studentid)
            if req.method=='POST':
                return redirect('studentapp:studenthome')
            return render(req,'updatepro.html',{'Student':Student})
    except KeyError:
        return redirect('login')


def uploadpic(req):
    if req.method=='POST':
        studentid = req.session['studentid']
        Student = student.objects.get(emailaddress=studentid)
        pic = req.FILES['pic']
        fs=FileSystemStorage()
        filename=fs.save(pic.name,pic)
        Student.pic=filename
        Student.save()
        return redirect('studentapp:updatepro')