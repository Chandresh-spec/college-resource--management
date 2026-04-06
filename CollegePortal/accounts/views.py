from django.shortcuts import render
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import viewsets
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django.core.cache import cache
from .serializers import RegisterSerializers,TokenObtain_PairSerializer,ProfileSerializer
from rest_framework.views import APIView
from rest_framework import status
from .models import Profile
from rest_framework.permissions import AllowAny,IsAuthenticated
# Create your views here.

User=get_user_model()

class Register_View(APIView):
    permission_classes=[AllowAny]
    def post(self,request):

        serializer=RegisterSerializers(data=request.data)
        print("hello")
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




class RegisterView(viewsets.ModelViewSet):
        permission_classes=[IsAuthenticated]
        
        serializer_class=ProfileSerializer


        def get_queryset(self):
            return Profile.objects.filter(user=self.request.user)
        

        def list(self, request, *args, **kwargs):
             
            user_id=request.user.id

            data=cache.get(user_id)

            if data:
                  return Response({
                       "data":data
                  })
            
            data=Profile.objects.get(user=user_id)
            serializer=self.get_serializer(data).data

            cache.set(user_id,serializer,timeout=5000)

            return Response({
                 "data":serializer
            })

             

        



     




         
