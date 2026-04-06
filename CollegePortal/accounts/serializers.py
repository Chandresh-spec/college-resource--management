from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Profile
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
User=get_user_model()
import re

class RegisterSerializers(serializers.ModelSerializer):
    password2=serializers.CharField()
    class Meta:
        model=User
        fields=['username','password','password2','email','role','mobile_number','cls','year','section','reg_no']
        extra_kwargs={
            'password':{'write_only':True}
        }
    
    def validate(self, attrs):
        if attrs['password']!=attrs['password2']:
            raise serializers.ValidationError("password must be same")
        
        return attrs
    def validate_username(self,value):

        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("User name must be unique")
        
        if len(value)<3:
            raise serializers.ValidationError("User name Must have atleast Three character")
        
        
        if not re.match(r'^[a-zA-Z0-9._@+-]+$', value):
            raise serializers.ValidationError("Username can only contain letters, digits and ./@/+/-/_ characters (no spaces).")
        
        return value
    
    def  validate_password(self,value):
        if len(value)<8:
             raise serializers.ValidationError("password must include atleast 8 character")
        if not re.match(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&*])[A-Za-z\d@#$%^&*]{8,}$',value):
             raise serializers.ValidationError("Password must be at least 8 characters long and include uppercase, lowercase, number, and special character (@#$%^&*).")
        
        return value
    

    def validate_email(self,value):
        if not value.endswith('@gmail.com'):
            raise serializers.ValidationError("email must end with @gamil.com")
        


        return value
    


    def validate_mobile_number(self,value):
        
        if len(value)<9:
            raise  serializers.ValidationError("invalid mobile_number")
        

        return value
    


    def validate_regno(self,value):
        if not value.startswith('UUCMS'):
            raise serializers.ValidationError("REG No must startwith uucms")
        

        return value
    

    def create(self, validated_data):
        user=User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data['email'],
            mobile_number=validated_data['mobile_number'],
            year=validated_data['year'],
            section=validated_data['section'],
            cls=validated_data['cls'],
            reg_no=validated_data['reg_no']
            )

        user.save()
        return user
    

    
    

class TokenObtain_PairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token= super().get_token(user)

        token['username']=user.username
        token['user_id']=user.id
    

        return token
    

    def validate(self, attrs):
        data=super().validate(attrs)
        data['username']=self.user.username
        data['user_id']=self.user.id

        print(data)
        return data
    
        
        
    


class ProfileSerializer(serializers.ModelSerializer):
    username=serializers.CharField(source='user.username')
    email=serializers.CharField(source='user.email')
    year=serializers.CharField(source='user.year')
    section=serializers.CharField(source='user.section')
    cls=serializers.CharField(source='user.cls')
    reg_no=serializers.CharField(source='user.reg_no')
    class Meta:
        model=Profile
        fields=['bio','photo','username','email','year','section','cls','reg_no']
        extra_kwargs={
            'role':{'read_only':True}
        }




    
        
