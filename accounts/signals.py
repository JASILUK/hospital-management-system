from django.db.models.signals import post_save,pre_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile
import os
@receiver(post_save,sender=User)
def creat_profie(sender,instance,created,**kwargs):
    if created :
        Profile.objects.create(user=instance)

@receiver(post_save,sender=User)
def save_profile(sender,instance,**kwargs):
    if hasattr(instance,'Profile'):
        instance.save() 

@receiver(pre_save,sender=Profile)
def oldfile_delete(sender,instance,**kwrags):
    if not instance.pk:
        return
    old_file = Profile.objects.get(pk=instance.pk).certificat
    new_file = instance.certificat
    if old_file and old_file != new_file:
        if os.path.isfile(old_file.path):
            os.remove(old_file.path)