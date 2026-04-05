
from django.urls import path,include
from .views import*

urlpatterns = [
    path('layout',layout,name="layout"),
    path('',home,name="home"),
    path('about',about,name="about"),
    path('contact',contact,name="contact"),
    path('enqsav',enqsave,name="enqsave"),
    path('login',login,name="login"),
    path('logcode',logcode,name="logcode"),
    path('mission',missviss,name="mission"),
    path('founder',founder,name="founder"),
    path('chairman',chairman,name="chairman"),
    path('principle',principle,name="principle"),
    path('schoolmgmt',schoolmgmt,name="schoolmgmt"),
    path('academics',academics,name="academics"),
    path('transpoart',transpoart,name="transpoart"),
    path('medical',medical,name="medical"),
    path('smartclass',smartclass,name="smartclass"),
    path('facilities',facilities,name="facilities"),
    path('admissionpro',admissionpro,name="admissionpro"),
    path('downloadpro',downloadpro,name="downloadpro"),
    path('rulesregu',rulesregu,name="rulesregu"),
    path('feestructure',feestructure,name="feestructure"),
    path('career',career,name="career"),
    path('newevent',newsevent,name="newevent"),
    path('gallery',gallery,name="gallery")

]