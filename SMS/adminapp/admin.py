from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(Class)
admin.site.register(subject)
admin.site.register(Teacher)
admin.site.register(student)
admin.site.register(Attendance)
admin.site.register(Notification)