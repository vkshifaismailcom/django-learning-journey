from django.shortcuts import render
def hospitalinfo(request):
    hospitel="sivk hospital"
    hospital={
              'location':"ndm",
              'beds':10,
              'emergency':True,
              'open':True
              }
    doctors=["a","b","c"]
    return render(request,'news/info.html',{
        'name':hospitel,
        'info':hospital,
        'doctors':doctors,

    })
