from django.http import HttpResponse
def home(request):
    return HttpResponse("welcome to hospital management")
def about(request):
    return HttpResponse("<h1>about our hospital</h1>")
