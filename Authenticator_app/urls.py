from django.urls import path
from . import views

urlpatterns = [
    path('login/',views.user_login , name = 'login_form'),
    path('registration/',views.registration , name = 'register'),
    path('',views.home , name = 'home'),
    
]