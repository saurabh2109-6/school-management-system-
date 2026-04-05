from django.db import models

# Create your models here.

class Class(models.Model):
    cid=models.IntegerField(primary_key=True,auto_created=1)
    class_name = models.CharField(max_length=30)
    seats = models.IntegerField()
    roomno=models.CharField(max_length=50)
    created_date=models.DateTimeField() 

class subject(models.Model):
    id = models.IntegerField(primary_key=True,auto_created=1)
    subject_name=models.CharField(max_length=50)
    sub_class = models.CharField(max_length=50)
    book=models.CharField(max_length=50)
    steacher=models.CharField(max_length=50)
    created_data=models.DateTimeField()

class Teacher(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    fname = models.CharField(max_length=50)
    mname = models.CharField(max_length=50)
    gender = models.CharField(max_length=15)
    dob = models.CharField(max_length=15)
    contactno = models.CharField(max_length=15)
    emailadd = models.CharField(max_length=50)
    tclass = models.CharField(max_length=50)
    address = models.TextField()
    salary = models.CharField(max_length=10)
    qualification = models.CharField(max_length=50)
    pic = models.ImageField(upload_to='stuimage/',default='defaults/user.png')
    password = models.CharField(max_length=50)
    created_date = models.DateTimeField()

class student(models.Model):
    rollno = models.IntegerField()
    name=models.CharField(max_length=50)
    fname=models.CharField(max_length=50)
    ename=models.CharField(max_length=50)
    gender = models.CharField(max_length=10)
    dob=models.CharField(max_length=15)
    contactno = models.CharField(max_length=15)
    emailaddress=models.EmailField(max_length=50)
    address=models.TextField()
    sclass=models.CharField(max_length=20)
    feepaid=models.CharField(max_length=10)
    duefees=models.CharField(max_length=10)
    password=models.CharField(max_length=50)
    pic=models.ImageField(upload_to='stuimage/',default='defaults/user.png')
    created_date=models.DateTimeField()

class Attendance(models.Model):
    sid=models.CharField(max_length=10)
    name=models.CharField(max_length=50)
    rollno=models.CharField(max_length=50)
    semail = models.CharField(max_length=50)
    sclass=models.CharField(max_length=50)
    tclass=models.CharField(max_length=50)
    status=models.CharField(max_length=1)
    created_date=models.DateField()

class Notification(models.Model):
    text=models.TextField()
    doc=models.FileField()
    created_date=models.DateField()
    