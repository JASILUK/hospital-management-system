from django.urls import path,include
from .views import home,about,service,department,docters,contact

urlpatterns =[
    path('',home,name='home'),
    path('about/',about,name='about'),
    path('services/',service,name='service'),
    path('department/',department,name='department'),
    path('docters/',docters,name='docters'),
    path('contact/',contact,name='contact'),
]