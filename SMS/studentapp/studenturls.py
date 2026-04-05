from django .urls import path
from .views import *

urlpatterns = [
    path('studentapp',studenthome,name="studenthome"),
    path('stuattend',stuattend,name="stuattend"),
    path('stuslm',stuslm,name="stuslm"),
    path('studentlogout',studentlogout,name="studentlogout"),
    path('updatepass',updatepass,name="updatepass"),
    path('updatepro',updatepro,name="updatepro"),
    path('uploadpic',uploadpic,name="uploadpic")
]