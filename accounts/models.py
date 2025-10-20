from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Profile(models.Model):
    role_choices=(('patiant','PATIANT'),('doctor','DOCTOR'))
    user =models.OneToOneField(User,on_delete=models.CASCADE)
    role =models.CharField(max_length=10,choices=role_choices,default='patiant')
    phone = models.CharField(max_length=15,blank=True)
    isapproved=models.BooleanField(default=False)
    address =models.TextField(blank=True)
    certificat =models.FileField( upload_to='certificat/', blank=True,null=True)
    department =models.ForeignKey('patiant.department', related_name="department", on_delete=models.CASCADE,blank=True,null=True)
    profile_image = models.ImageField(upload_to='profile_images/', blank=True, null=True)

    def __str__(self):
        return f'{self.user.username} - {self.role}'