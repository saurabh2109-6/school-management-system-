from django.urls import path,include
from .views import*

urlpatterns = [
    path('admin',admin,name="admin"),
    path('viewenq',viewenq,name="viewenq"),
    path('delenq/<id>',delenq,name="delenq"),
    path('addclass',addclass,name="addclass"),
    path('delcall/<id>',delclass,name='delclass'),
    path('editclass/<id>',editclass,name="editclass"),
    path('viewclass',viewclass,name="viewclass"),
    path('adminlogut',adminlogut,name="adminlogut"),
    path('viewsubject',viewsubject,name="viewsubject"),
    path('addsubject',addsubject,name="addsubject"),
    path('delsub/<id>',delsub,name="delsub"),
    path('editsub/<id>',editsub,name="editsub"),
    path('addteacher',addteacher,name="addteacher"),
    path('viewteacher',viewteacher,name="viewteacher"),
    path('delteacher/<id>',delteacher,name="delteacher"),
    path('editteacher/<id>',editteacher,name="editteacher"),
    path('addstudent',addstudent,name="addstudent"),
    path('viewstudent',viewstudent,name="viewstudent"),
    path('delstudent/<id>',delstudent,name="delstudent"),
    path('editstudent/<id>',editstudent,name="editstudent"),
    path('addnoti',addnoti,name="addnoti"),
    path('viewnoti',viewnoti,name="viewnoti"),
    path('delnoti/<id>',delnoti,name="delnoti"),


]