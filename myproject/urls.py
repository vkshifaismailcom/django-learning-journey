from django.contrib import admin
from django.urls import path,include


urlpatterns = [
    path('admin/', admin.site.urls),
    path("hospital/", include("hospital.urls")),
    path("news/",include("news.urls")),
    path("session/",include("session.urls")),
    path('authentication/',include('authentication.urls')),
    path('accounts/',include('accounts.urls')),
    path('login/',include('login.urls'))

]                                         