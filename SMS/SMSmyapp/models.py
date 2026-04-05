from django.db import models

# Create your models here.


class enquiry(models.Model):
    id = models.IntegerField(primary_key=True,auto_created=True)
    name = models.CharField( max_length=225)
    gender = models.CharField(max_length=20)
    address = models.CharField(max_length=225)
    contact = models.CharField(max_length=10)
    emailadd = models.EmailField(max_length=100)
    enquirytext = models.CharField(max_length=225)
    enquirydate=models.DateTimeField(max_length=30)

class AdminLogin(models.Model):
    userid=models.CharField(max_length=50)
    password=models.CharField(max_length=50)
    
 



                                                           