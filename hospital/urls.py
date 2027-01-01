from django.urls import path
from hospital import views
urlpatterns=[
    path('',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('doctors/',views.doctors,name='doctors'),
    path('registration/',views.registration,name='registration')
]
