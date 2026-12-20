from django.contrib import admin
from django.urls import path
from hospital import views as hviews
urlpatterns = [
    path('admin/', admin.site.urls),
    path("",hviews.home,name="hhome"),
    path("about/",hviews.about,name='habout')
]                                         