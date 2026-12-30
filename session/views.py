from django.shortcuts import render,redirect
def login(request):
    request.session['user']='shifa'
    return redirect('dashboard')
def dashboard(request):
    username=request.session.get('user')
    return render(request,'session/dashboard.html',{
        'username':username
    })
def logout(request):
    request.session.flush()
    return redirect('login')