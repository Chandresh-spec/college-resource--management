from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
# Create your models here.

class User(AbstractUser):
    ROLE_CHOICES=(
        ('STUDENT','student'),
        ('TEACHER','teacher'),
        ('ADMIN','admin')
    )
    role=models.CharField(max_length=10,choices=ROLE_CHOICES,default='STUDENT')
    

    def __str__(self):
        return self.username

class StudentProfile(models.Model):
    
    CLS_CHOICES=(
        ('BCA','bca'),
        ('BCOM','bcom'),
        ('BSC','bsc')
    )
    YEAR_CHOICES=(
        ('F_YEAR','1'),
        ('S_YEAR','2'),
        ('T_YEAR','3')

    )
    SECTION_CHOICES=(
        ('A','A'),
        ('B','B'),
        ('C','C'),
        ('D','D')
    )
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    mobile_number=models.CharField(max_length=12)
    reg_no=models.CharField(max_length=20)
    cls=models.CharField(max_length=10,choices=CLS_CHOICES)
    year=models.CharField(max_length=7,choices=YEAR_CHOICES)
    section=models.CharField(max_length=2,choices=SECTION_CHOICES)
    created_at=models.DateTimeField(default=timezone.now)



    def __str__(self):
        return self.user.username


class TeacherProfile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    employe_id=models.CharField(max_length=10)
    created_at=models.DateTimeField(default=timezone.now)



    def __str__(self):
        return self.user.username
    
    