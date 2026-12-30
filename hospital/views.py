from django.shortcuts import render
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