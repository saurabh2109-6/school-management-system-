from django.shortcuts import render,redirect
from .models import *
from SMSmyapp.models import enquiry
from django.utils import timezone
import datetime
from django.views.decorators.cache import cache_control

@cache_control(no_store=True,no_cache=True,must_revalidate=True)
#---------------------------------------------------------------------------------------------------------|
#------------------ADMIN PAGE-----------------------------------------------------------------------------|
# --------------------------------------------------------------------------------------------------------|
@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def admin(req):
    try:
        if req.session['adminid']!=None:
             adminid = req.session['adminid']
             stu_count = student.objects.all().count()
             teach_count=Teacher.objects.all().count()
             cls_count=Class.objects.all().count()
             sub_count=subject.objects.all().count()
             today=datetime.date.today()
             stu_Attend=Attendance.objects.filter(status="P",created_date=today).count()
             ab_attend=Attendance.objects.filter(status="A",created_date=today).count()
             nur=student.objects.filter(sclass="nursery").count()
             nur_Attend=Attendance.objects.filter(status="P",created_date=today,sclass="nursery").count()
             nur_ab=Attendance.objects.filter(status="A",created_date=today,sclass="nursery").count()
             lkg=student.objects.filter(sclass="lkg").count()
             lkg_Attend=Attendance.objects.filter(status="P",created_date=today,sclass="lkg").count()
             lkg_ab=Attendance.objects.filter(status="A",created_date=today,sclass="lkg").count()
             ukg=student.objects.filter(sclass="Ukg").count()
             ukg_Attend=Attendance.objects.filter(status="P",created_date=today,sclass="Ukg").count()
             ukg_ab=Attendance.objects.filter(status="A",created_date=today,sclass="Ukg").count()
             fst=student.objects.filter(sclass="1st").count()
             fst_Attend=Attendance.objects.filter(status="P",created_date=today,sclass="1st").count()
             fst_ab=Attendance.objects.filter(status="A",created_date=today,sclass="1st").count()
             scnd=student.objects.filter(sclass="2nd").count()
             scnd_Attend=Attendance.objects.filter(status="P",created_date=today,sclass="2nd").count()
             scnd_ab=Attendance.objects.filter(status="A",created_date=today,sclass="2nd").count()
             Ann=Notification.objects.all()  
             Ann_count=Ann.count()  
             enq=enquiry.objects.all().count()        
             return render(req,'admin.html',{'adminid':adminid,'stu_count':stu_count,'teach_count':teach_count,'cls_count':cls_count,'sub_count':sub_count,'stu_Attend':stu_Attend,'ab_attend':ab_attend,'nur':nur,'nur_Attend':nur_Attend,'nur_ab':nur_ab,'lkg':lkg,'lkg_Attend':lkg_Attend,'lkg_ab':lkg_ab,'ukg':ukg,'ukg_Attend':ukg_Attend,'ukg_ab':ukg_ab,'fst':fst,'fst_Attend':fst_Attend,'fst_ab':fst_ab,'scnd':scnd,'scnd_Attend':scnd_Attend,'scnd_ab':scnd_ab,'Ann':Ann,'Ann_count':Ann_count,'enq':enq})
    except KeyError:
        return redirect('login')
#-----------------------------------------------------------------------------------------------------------|
#----------------------MANAGE LOGOUT------------------------------------------------------------------------|
#-----------------------------------------------------------------------------------------------------------|
@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def adminlogut(req):
    try:
        if req.session['adminid']!=None:
            del req.session['adminid']
            return redirect('login')
    except KeyError:
        return redirect('login')

#--------------------------------------------------------------------------------------------------------
#------------------MAANGE ENQUIRY------------------------------------------------
# ---------------------------------------------------------------------------------------------------------
@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def viewenq(req):
    try:
        if req.session['adminid']!=None:
             adminid = req.session['adminid']
             enq=enquiry.objects.all()
             return render(req,'viewenq.html',{'adminid':adminid,'enq': enq})
    except KeyError:
        return redirect('login')
    
def delenq(req,id):
      try:
        if req.session['adminid']!=None:
             emp = enquiry.objects.get(id = id)
             emp.delete()
             return redirect('adminapp:viewenq')
      except KeyError:
        return redirect('login')

#--------------------------------------------------------------------------------------------------------------
#----------------------MANAGE CLASSES--------------------------------------------
#--------------------------------------------------------------------------------------------------------------
@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def viewclass(req):
    try:
        if req.session['adminid']!=None:
             adminid = req.session['adminid']
             cl=Class.objects.all()
             return render(req,'viewclass.html',{'adminid':adminid,'cl': cl})
    except KeyError:
        return redirect('login')
    
@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def addclass(req):
    try:
        if req.session['adminid']!=None:
             adminid = req.session['adminid']
             if req.method=="POST":
                 class_name=req.POST['class_name']
                 seats = req.POST['seats']
                 roomno = req.POST['roomno']
                 created_date=timezone.now()
                 
                 sv = Class(class_name=class_name,seats=seats,roomno=roomno,created_date=created_date)
                 sv.save()

                 return redirect('adminapp:addclass')
             return render(req,'addclass.html',{'adminid':adminid})
    except KeyError:
          return redirect('login')

@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def delclass(req,id):
    try:
        if req.session['adminid']!=None:
            cl = Class.objects.get(cid=id)
            cl.delete()
            return redirect('adminapp:viewclass')
    except KeyError:
        return redirect('login')
    
@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def editclass(req,id):
    try:
        if req.session['adminid']!=None:
            cl = Class.objects.get(cid=id)
            if req.method=="POST":
                cl.class_name=req.POST['class_name']
                cl.seats=req.POST['seats']
                cl.roomno=req.POST['roomno']
                cl.save()
                return redirect('adminapp:viewclass')
            return render(req,'editclass.html',{'cl':cl})
    except KeyError:
        return redirect('login')
#--------------------------------------------------------------------------------------------------------------
# ----------------------MANAGE SUBJECTS-----------------------------------------
# -------------------------------------------------------------------------------------------------------------
@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def addsubject(req):
    try:
        if req.session['adminid']!=None:
            adminid = req.session['adminid']
            cl = Class.objects.all()
            if req.method=='POST':
                subject_name = req.POST['subject_name']
                sub_class=req.POST['sub_class']
                book = req.POST['book']
                steacher = req.POST['steacher']
                created_data = timezone.now()
                sv = subject(subject_name=subject_name,sub_class=sub_class,book=book,steacher=steacher,created_data=created_data)
                sv.save()
                return redirect('adminapp:addsubject')
            return render(req,'addsubject.html',{'adminid': adminid,'cl': cl})
    except KeyError:
        return redirect('login')

@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def viewsubject(req):
    try:
        if req.session['adminid']!=None:
            adminid = req.session['adminid']
            sb=subject.objects.all()
            return render(req,'viewsubjects.html',{'adminid': adminid,'sb':sb})
    except KeyError:
        return redirect('login')

@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def delsub(req,id):
    try:
        if req.session['adminid']!=None:
            sub = subject.objects.get(id=id)
            sub.delete()
            return redirect('adminapp:viewsubject')
    except KeyError:
        return redirect('login')
    
@cache_control(no_store=True,no_cache=True,must_revalidate=True)   
def editsub(req,id):
    try:
        if req.session['adminid']!=None:
            sb = subject.objects.get(id=id)
            if req.method=='POST':
               
                subject_name = req.POST['subject_name']
                sub_class = req.POST['sub_class']
                book = req.POST['book']
                steacher = req.POST['steacher']
                subject.objects.filter(id=id).update(subject_name=subject_name,sub_class=sub_class,book=book,steacher=steacher)
                return redirect('adminapp:viewsubject')
            return render(req,'editsub.html',{'sb':sb})
    except KeyError:
        return redirect('login')
#----------------------------------------------------------------------------------------------------------------
#---------------------MANAGE TEACHER--------------------
#----------------------------------------------------------------------------------------------------------------
@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def addteacher(req):
    try:
        if req.session['adminid']!=None:
             adminid = req.session['adminid']
             cl=Class.objects.all()
             if req.method == 'POST':
                 name=req.POST['name']
                 fname=req.POST['fname']
                 mname=req.POST['mname']
                 gender=req.POST['gender']
                 dob = req.POST['dob']
                 contactno = req.POST['contactno']
                 emailadd = req.POST['emailadd']
                 tclass=req.POST['tclass']
                 address=req.POST['address']
                 salary=req.POST['salary']
                 qualification = req.POST['qualification']
                 created_date=timezone.now()

                 at = Teacher(name=name,fname=fname,mname=mname,gender=gender,dob=dob,contactno=contactno,emailadd=emailadd,tclass=tclass,address=address,salary=salary,qualification=qualification,password="12345",created_date=created_date)
                 at.save()
                 return redirect('adminapp:addteacher')
             return render(req,'addteacher.html',{'adminid':adminid,'cl':cl})
    except KeyError:
        return redirect('login')

def editteacher(req,id):
    try:
        if req.session['adminid']!=None:
             adminid = req.session['adminid']
             cl=Class.objects.all()
             st = Teacher.objects.get(id=id)
             if req.method == 'POST':
                 st.name=req.POST['name']
                 st.fname=req.POST['fname']
                 st.mname=req.POST['mname']
                 st.gender=req.POST['gender']
                 st.sdob = req.POST['dob']
                 st.contactno = req.POST['contactno']
                 st.emailadd = req.POST['emailadd']
                 st.tclass=req.POST['tclass']
                 st.address=req.POST['address']
                 st.salary=req.POST['salary']
                 st.qualification = req.POST['qualification']
                 st.password=req.POST['password']
                #  st.created_date=timezone.now()
                 st.save()
                 return redirect('adminapp:viewteacher')
                
             return render(req,'editteacher.html',{'adminid':adminid,'cl':cl,'st':st})
    except KeyError:
        return redirect('login')


@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def viewteacher(req):
    try:
        if req.session['adminid']!=None:
             adminid = req.session['adminid']
             vt=Teacher.objects.all()
             return render(req,'viewteacher.html',{'adminid':adminid,'vt':vt})
    except KeyError:
        return redirect('login')
    
def delteacher(req,id):
    try:
        if req.session['adminid']!=None:
            dt = Teacher.objects.get(id=id)
            dt.delete()
            return redirect('adminapp:viewteacher')
    except KeyError:
        return redirect('login')

#----------------------------------------------------------------------------------------------------------------
#---------------------MANAGE STUDENT-----------------------------------------------------------------------------
#----------------------------------------------------------------------------------------------------------------
@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def addstudent(req):
    try:
        if req.session['adminid']!=None:
             adminid = req.session['adminid']
             cl = Class.objects.all()
             if req.method =='POST':
                 rollno = req.POST['rollno']
                 name=req.POST['name']
                 fname=req.POST['fname']
                 ename=req.POST['ename']
                 gender=req.POST['gender']
                 dob = req.POST['dob']
                 contactno = req.POST['contactno']
                 emailaddress = req.POST['emailaddress']
                 sclass=req.POST['sclass']
                 address=req.POST['address']
                 feepaid=req.POST['feepaid']
                 duefees=req.POST['duefees']
                 created_date=timezone.now()
                 password="12345"
                 stu=student.objects.filter(emailaddress=emailaddress).first()
                 if stu is not None:
                    return render(req,'addstudent.html',{'adminid':adminid,'cl':cl,'msg':"this email address is already taken"})
                 else:
                    st=student(rollno=rollno,name=name,fname=fname,ename=ename,gender=gender,dob=dob,contactno=contactno,emailaddress=emailaddress,sclass=sclass,address=address,feepaid=feepaid,duefees=duefees,password=password,created_date=created_date)
                    st.save()

                 return redirect('adminapp:addstudent')
             return render(req,'addstudent.html',{'adminid':adminid,'cl':cl})
    except KeyError:
        return redirect('login')

@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def editstudent(req,id):
    try:
        if req.session['adminid']!=None:
             adminid = req.session['adminid']
             cl = Class.objects.all()
             st=student.objects.get(id=id)
             if req.method =='POST':
                 st.rollno = req.POST['rollno']
                 st.name=req.POST['name']
                 st.fname=req.POST['fname']
                 st.ename=req.POST['ename']
                 st.gender=req.POST['gender']
                 st.dob = req.POST['dob']
                 st.contactno = req.POST['contactno']
                 st.emailaddress = req.POST['emailaddress']
                 st.sclass=req.POST['sclass']
                 st.address=req.POST['address']
                 st.feepaid=req.POST['feepaid']
                 st.duefees=req.POST['duefees']
                 st.created_date=timezone.now()
                 st.password=req.POST['password']
                 st.save()

                 return redirect('adminapp:viewstudent')
             return render(req,'editstudent.html',{'adminid':adminid,'cl':cl,'st':st})
    except KeyError:
        return redirect('login')

@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def viewstudent(request):
    try:
        if request.session['adminid'] != None:
            adminid = request.session['adminid']
            class_list = Class.objects.all()
            sel_class = request.GET.get('sclass', '')   
            if sel_class:
                st = student.objects.filter(sclass=sel_class)
            else:
                st = student.objects.all()
            
            return render(request, 'viewstudent.html', {
                'adminid': adminid,
                'st': st,
                'class_list': class_list,
                'sel_class': sel_class
            })
        
        return redirect('login')
    except KeyError:
        return redirect('login')


@cache_control(no_store=True,no_cache=True,must_revalidate=True)
def delstudent(req,id):
    try:
        if req.session['adminid']!=None:
             adminid = req.session['adminid']
             st = student.objects.get(id=id)
             st.delete()
             return redirect('adminapp:viewstudent')
    except KeyError:
        return redirect('login')
# -----------------------------------------------------------------------------------
#------manage Announcement-------------------------------
# -----------------------------------------------------------------------------------
def addnoti(req):
    try:
        if req.session['adminid']!=None:
             adminid = req.session['adminid']
             if req.method=='POST':
                 text=req.POST['text']
                 doc=req.FILES['doc']
                 created_date=datetime.date.today()
                 nt=Notification(text=text,doc=doc,created_date=created_date)
                 nt.save()
                 return redirect('adminapp:viewnoti')
             return render(req,'addnoti.html',{'adminid':adminid})
    except KeyError:
        return redirect('login')

def viewnoti(req):
    try:
        if req.session['adminid']!=None:
            adminid = req.session['adminid']
            nt = Notification.objects.all()
            return render(req,'viewnoti.html',{'adminid':adminid,'nt':nt})
            # return render(req,'viewnoti.html',{'adminid':adminid})
    except KeyError:
        return redirect('login')
def delnoti(req,id):
    try:
        if req.session['adminid']!=None:
            adminid = req.session['adminid']
            nt=Notification.objects.get(id=id)
            nt.delete()
            return redirect('adminapp:viewnoti')
    except KeyError:
        return redirect('login')