from django.contrib import admin
from django.contrib.auth import get_user_model
from .models import User,StudentProfile,TeacherProfile
# Register your models here.



admin.site.register(User)

admin.site.register(StudentProfile)
admin.site.register(TeacherProfile)