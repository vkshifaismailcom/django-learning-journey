from django.shortcuts import render,redirect
from django.contrib.auth import authenticate
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
def loginpage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('dashboard')
        else:
            return render(request,'authentication/login.html',{
            'error':'invalid username or password'
        })
    return render(request, 'authentication/login.html')
@login_required
def dashboard(request):
    return render(request,'authentication/dashboard.html')
def logoutpage(request):
    logout(request)
    return redirect('login')