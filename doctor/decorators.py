from functools import wraps
from django.contrib import messages
from django.shortcuts import redirect
def doctor_required(view_func):
    @wraps(view_func)
    def wrapper(request,*args, **kwargs):
        if hasattr(request.user,'profile'):
            if request.user.profile.role=='doctor':
                return view_func(request,*args,**kwargs)
            else :
                messages.error(request,'not permission required')
                return redirect('login')
        else :
            messages.error(request,'profile not existed')
            return redirect('login')
    return wrapper
            
