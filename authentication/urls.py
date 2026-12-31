from django.urls import path
from authentication import views
urlpatterns=[
    path('login/',views.loginpage,name='login'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('logout/',views.logoutpage,name='logout')
]