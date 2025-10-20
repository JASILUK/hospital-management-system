from django.shortcuts import render,redirect
from .decorators import doctor_required
from django.contrib.auth.decorators import login_required
from accounts.models import Profile
from .forms import ProfileForm

# Create your views here.
@login_required
@doctor_required
def doctor_dashboard(request):
    return render(request,'doctor/doctor_dashboard.html')

@login_required
@doctor_required
def doctor_profile(request):
    return render(request,'doctor/doctor_profile.html')


@login_required
@doctor_required
def doctor_appointments(request):
    appointments = request.user.profile.doctor_appointment.all()

    return render(request,'doctor/doctor_appointments.html',{'appointments':appointments})


@login_required
@doctor_required
def doctor_patients(request):
    doctor = request.user.profile
    patiants = Profile.objects.filter(role='patiant', patiant_appointment__doctor=doctor).distinct()
    return render(request, 'doctor/doctor_patients.html', {'patiants': patiants})


@login_required
@doctor_required
def doctor_notifications (request):
    return render(request,'doctor/doctor_notifications.html')

@login_required
@doctor_required
def doctor_settings (request):
    return render(request,'doctor/doctor_settings.html')

@login_required
@doctor_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('doctor_profile')  
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'doctor/doctor_editProfile.html', {'form': form})

