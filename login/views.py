from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,logout,login
from django.contrib.auth.decorators import login_required
def loginpage(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            request.session['username']=username
            return redirect('dashboard')
        else:
            return render(request,'login/login.html',{
                'error':'invalid password or the username'
            })
    return render(request,'login/login.html')
@login_required
def dashboard(request):
    username=request.session.get('username')
    return render(request,'login/dashboard.html',{
        'username':username
    })
def logoutpage(request):
    logout(request)
    return redirect('login')