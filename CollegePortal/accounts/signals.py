from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
User=get_user_model()
from .models import TeacherProfile,StudentProfile

@receiver(post_save,sender=User)

def create_profile(sender,instance,created,**kwargs):
    if created:
        role=instance.role
        print(role)

        if  role=='STUDENT':
            StudentProfile.objects.create(user=instance)
        
        elif role=='TEACHER':
            TeacherProfile.objects.create(user=instance)
      
        
