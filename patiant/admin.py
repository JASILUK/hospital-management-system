from django.contrib import admin
from .models import department,appointments

# Register your models here.
@admin.register(department)
class patiantsadmin(admin.ModelAdmin):
    list_display=("name","description")


@admin.register(appointments)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patiant','department','doctor','booked_on','created_at')
    