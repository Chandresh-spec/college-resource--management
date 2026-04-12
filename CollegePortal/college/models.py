from django.db import models
from django.contrib.auth import get_user_model
User=get_user_model()
# Create your models here.
class Clsdetails(models.Model):
    classname=models.CharField(max_length=10)


    def __str__(self):
        return self.classname



class Section(models.Model):
    section_name=models.CharField()
    cls_id=models.ForeignKey(Clsdetails,on_delete=models.CASCADE)

    
    def __str__(self):
        return self.section_name



class Subject(models.Model):
    sub_name=models.CharField()

    
    def __str__(self):
        return self.sub_name



class Teacher_Assignment(models.Model):
    teacher_id=models.ForeignKey(User,on_delete=models.CASCADE)
    cls_id=models.ForeignKey(Clsdetails,on_delete=models.CASCADE)
    section_id=models.ForeignKey(Section,on_delete=models.CASCADE)
    sub_id=models.ForeignKey(Subject,on_delete=models.CASCADE)


    
    def __str__(self):
        return f"{self.teacher_id.username} notes"



class Notes(models.Model):
    notes_name=models.CharField(max_length=50,null=True,blank=True)
    uploaded_info=models.ForeignKey(Teacher_Assignment,on_delete=models.CASCADE)
    about=models.CharField(max_length=100,blank=True,null=True)
    upload_notes=models.FileField(upload_to='notes/')


    
    def __str__(self):
        return self.notes_name




class NotesFiles(models.Model):
    notes_id=models.ForeignKey(Notes,on_delete=models.CASCADE)
    file_name=models.CharField(max_length=30,null=True,blank=True)



    
    def __str__(self):
        return self.file_name
