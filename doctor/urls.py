from django.urls import path
from .views import edit_profile,doctor_dashboard,doctor_settings,doctor_appointments,doctor_notifications,doctor_patients,doctor_profile

urlpatterns = [
    path('',doctor_dashboard,name='doctor_dashboard'),
    path('profile/',doctor_profile,name='doctor_profile'),
    path('appointments/',doctor_appointments,name='doctor_appointments'),
    path('patients/',doctor_patients,name='doctor_patients'),
    path('notifications/',doctor_notifications,name='doctor_notifications'),
    path('settings/',doctor_settings,name='doctor_settings'),
    path('edit_profile/',edit_profile,name='D_edit_profile')
        
]
