from django.db import models

# Create your models here.

    
class department(models.Model):
    name=models.CharField(max_length=20)
    description = models.TextField()

    def __str__(self):
        return self.name
    
    
class appointments(models.Model):
    choice_option =(('pending','PENDING'),('confirm','CONFIRM'),('rejected','REJECTED'))
    patiant = models.ForeignKey('accounts.Profile',on_delete=models.CASCADE,related_name='patiant_appointment',limit_choices_to={'role':'patiant'})
    department = models.ForeignKey(department,on_delete=models.CASCADE)
    doctor = models.ForeignKey('accounts.Profile',related_name='doctor_appointment',limit_choices_to={'role':'doctor'},on_delete=models.CASCADE)
    booked_on =models.DateField()
    created_at =models.DateTimeField( auto_now_add=True)
    status = models.CharField(max_length=10,choices=choice_option,default='pending')
    