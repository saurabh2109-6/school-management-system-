from django.urls import path
from .views import *

urlpatterns = [
    path('teacherhome',teacherhome,name="teacherhome"),
    path('teacherprofile',teacherprofile,name="teacherprofile"),
    path('teacherlogout',teacherlogout,name="teacherlogout"),
    path('addannouncement',addannouncement,name="addannouncement"),
    path('viewannouncement',viewannouncement,name="viewannouncement"),
    path('addattendence',addattendence,name="addattendence"),
    path('viewattendence',viewattendence,name="viewattendence"),
    path('viewslm',viewslm,name="viewslm"),
    path('addslm',addslm,name="addslm"),
    path('uploadpic',uploadpic,name="uploadpic"),
    path('tchangepass',tchangepass,name="tchangepass")
    
   
]