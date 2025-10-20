from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,"home.html")
def service(request):
    return render(request,"service.html")
def about(request):
    return render(request,"about.html")
def department(request):
    return render(request,"department.html")
def docters(request):
    return render(request,"docter.html")
def contact(request):
    return render(request,"contact.html")
