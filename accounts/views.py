from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login as authLogin,authenticate,logout as authLogout
from django.contrib import messages
import os
# Create your views here.
def login(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password= request.POST.get('password')
        user =authenticate(request,username=username,password=password)
        if user :
            authLogin(request,user)
            if user.profile.role=='patiant':
                return redirect("patiant_dashboard")
            elif user.profile.role=='doctor':
                if user.profile.isapproved:
                    return redirect("doctor_dashboard")
                else:
                    messages.error(request,'not approved your request pleas wait ...')
                    return render(request,"login.html")
            else:
                    return render(request,"login.html")
 
        else :
            messages.error(request,'inavalid username or password')

    return render(request,"login.html")
def register(request):
    if request.method=="POST":
        username=request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password1')
        confirm_password = request.POST.get('password2')

        if password != confirm_password :
            messages.error(request,'password is not match !')
            return render(request,'register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request,'username is existed !')
            return render(request,'register.html')

        user=User.objects.create_user(username=username,email=email,password=password)
        messages.success(request,f'hey {user.username}, registered successfully ')
        return redirect('login')
    return render(request,'register.html')

def doctor_register(request):
    if request.method=="POST":
        username=request.POST.get("username")
        email = request.POST.get('email')
        password = request.POST.get("password1")
        confirm_pass =request.POST.get('password2')
        certificate =request.FILES.get('certificate')
        if User.objects.filter(username=username).exists():
            messages.error(request,'username is existed')
            return render(request,'doctor_register.html')
        if password != confirm_pass :
            messages.error(request,"password is not match")
            return render(request,'doctor_register.html')
        user =User.objects.create_user(username=username,email=email,password=password)
        user.profile.role='doctor'
        user.profile.certificat=certificate
        user.profile.save()
        return redirect('login')
    return render(request,"doctor_register.html")
def dashboard(request):
    return render(request,'home.html')

def logout (request):
    authLogout(request)
    return redirect('login')

