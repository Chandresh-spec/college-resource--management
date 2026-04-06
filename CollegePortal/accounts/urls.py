from django.urls import path,include
from .views import Register_View,Token_Obtain_PairView,RegisterView
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register('profile',RegisterView,basename='profile')


urlpatterns = [
    path('register/',Register_View.as_view()),
    path('login/',Token_Obtain_PairView.as_view()),
    path('',include(router.urls)),

]
