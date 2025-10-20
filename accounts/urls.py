from django.urls import path
from .views import login,doctor_register,register,logout

urlpatterns  =[
    path('login/',login,name='login'),
    path('register/',register,name='register'),
    path('doctor_register/',doctor_register,name="doctor_register"),
    path('logout/',logout,name='logout')
    ]