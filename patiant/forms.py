from django import forms
from .models import appointments
from accounts.models import Profile
from django.utils import timezone
from .models import department

class AppointmentForm(forms.ModelForm):  
    department= forms.ModelChoiceField(
        empty_label ='select department',
        queryset=department.objects.all(),
        widget= forms.Select(attrs={'class':'form-control'}),
        
    )
    doctor = forms.ModelChoiceField(
        queryset =None,
        empty_label ='select doctor',
        widget= forms.Select(attrs={'class':'form-control'})
    
    )
    class Meta:
        model =appointments
        fields = ("department","doctor","booked_on")
        widgets ={
            'booked_on':forms.DateInput(attrs={"type":"date", 'min': timezone.now().date().strftime('%Y-%m-%d'),'class': 'form-control' })            
        }
        

    def __init__(self,*args, **kwargs):
        super().__init__(*args,**kwargs)
        self.fields['doctor'].queryset =Profile.objects.filter(role='doctor')
    