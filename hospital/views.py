from django.shortcuts import render
from django.http import HttpResponse
def home(request):
    hospitalname="sivk hospital"
    return render(request,'hospital/home.html',{
        'name':hospitalname})
def about(request):
    return render(request,'hospital/about.html')
def doctors(request):
    doctors=["sivk",'shifa','shif']
    return render(request,'hospital/doctors.html',{
        'doctors':doctors
    })
def abouts(request):
    return HttpResponse("welcome to sivk hospital")
def contact(request):
    return render(request,'hospital/contact.html')