from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import patientForms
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
def registration(request):
    if request.method == 'POST':
        form = patientForms(request.POST)

        if form.is_valid():
            return redirect('home')
    else:
        form = patientForms()

    return render(request, 'hospital/registration.html', {
        'form': form
    })