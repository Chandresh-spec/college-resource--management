from django.contrib import admin
from .models import Clsdetails,Section,Subject,Notes,NotesFiles,Teacher_Assignment
# Register your models here.


admin.site.register(Clsdetails)

admin.site.register(Section)


admin.site.register(Subject)

admin.site.register(Notes)


admin.site.register(NotesFiles)

admin.site.register(Teacher_Assignment)