from django import forms
from accounts.models import Profile



class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['phone', 'address', 'profile_image', 'department','profile_image'] 

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        if self.instance.role != 'doctor':
            self.fields.pop('department')

