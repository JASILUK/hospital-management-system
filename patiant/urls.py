from django.urls import path
from .views import patiant_dashboard,p_doctors,p_departments,p_appointments,p_profile,p_logout

urlpatterns =[
    path('',patiant_dashboard,name='patiant_dashboard'),
    path('doctors/',p_doctors,name='p_doctors'),
    path('departments/',p_departments,name='p_departments'),
    path('appointments/',p_appointments,name='p_appointments'),
    path('profile/',p_profile,name='p_profile')
    ]