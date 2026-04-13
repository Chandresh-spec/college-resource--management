from django.shortcuts import render
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import viewsets
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django.core.cache import cache
from .serializers import RegisterSerializers,TokenObtain_PairSerializer,StudentProfileSerializer,TeacherProfileSerializers
from rest_framework.views import APIView
from rest_framework import status
from .models import StudentProfile,TeacherProfile
from rest_framework.permissions import AllowAny,IsAuthenticated
from .permissions import IsTeacher,IsStudent
# Create your views here.

User=get_user_model()

class Register_View(APIView):
    permission_classes=[AllowAny]
    def post(self,request):

        serializer=RegisterSerializers(data=request.data)
        
        if not serializer.is_valid():
            return Response(
                {
                    "message":"user registration failed",
                    "status":False,
                    "erros":serializer.errors
                },status=status.HTTP_400_BAD_REQUEST
            )
        serializer.save()
        return Response(
            {
                "message":"User Registered Sucessfully",
                "status":True
            },status=status.HTTP_201_CREATED
        )


    


class Token_Obtain_PairView(TokenObtainPairView):
    permission_classes=[AllowAny]
    serializer_class=TokenObtain_PairSerializer




class ProfileViews(viewsets.ModelViewSet):
    http_method_names=['get','put','patch']
    
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
       
        user=self.request.user
        if user.role=='STUDENT':
           return StudentProfile.objects.filter(user=user)
        elif user.role=='TEACHER':
            return TeacherProfile.objects.filter(user=user)
        
    def get_serializer_class(self, *args, **kwargs):
        user=self.request.user
        if user.role=='STUDENT':
            return StudentProfileSerializer
        
        elif user.role=='TEACHER':
            return TeacherProfileSerializers
    

    def get_permissions(self):
        user=self.request.user

        if user.role=='STUDENT':
            return [IsAuthenticated(),IsStudent()]
        
        elif user.role=='TEACHER':
            return [IsAuthenticated(),IsTeacher()]
        return [IsAuthenticated()]
    

    def get_object(self):
        queryset=self.get_queryset()
        return queryset.first()
    

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        







    





             

        



     




         
