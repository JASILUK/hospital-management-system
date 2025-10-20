from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .decorators import patiant_required
from .forms import AppointmentForm
from accounts.models import Profile
from .models import department,appointments

# Create your views here.

@login_required
@patiant_required
def patiant_dashboard(request):
    if request.method == "POST":
        form =AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patiant = request.user.profile
            appointment.save()
            return redirect('p_profile')
        
    else :
        form =AppointmentForm()
    return render(request,"patiant_dashboard.html",{'form':form})


@login_required
@patiant_required
def p_doctors(request):
    doctors = Profile.objects.filter(role='doctor')
    return render(request,"p_doctors.html",{'doctor':doctors})

@login_required
@patiant_required
def p_departments(request):
    departments = department.objects.all()
    return render(request,'p_departments.html',{'departments':departments})

@login_required
@patiant_required
def p_appointments(request):
    appointment= request.user.profile.patiant_appointment.all()
    return render(request,'p_appointments.html',{'appointments':appointment})

@login_required
@patiant_required
def p_profile(request):
    return render(request,'p_profile.html')
def p_logout(request):
    return render(request,'home.html')


    