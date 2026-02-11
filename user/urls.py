from django.urls import path
from .views import *

urlpatterns =[
    path('',loginpage,name = 'login'),
    path('register',Register,name = 'register'),
    path('logout',logoutpage,name = 'logout'),
    path('profile',profilepage,name = 'profile')
]