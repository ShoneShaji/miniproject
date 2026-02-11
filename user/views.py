from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from products.views import homepage
from .forms import RegisterForm
from django.contrib import messages
from .models import Userprofile

# Create your views here.


def loginpage(request):
    if request.method == 'POST':
        usern = request.POST.get('username')
        passw = request.POST.get('password')
        
        user = authenticate(request, username=usern, password=passw)
        if user:
            login(request, user)
            messages.success(request, 'user has been logged in')
            return redirect(homepage)
        else:
            print('invalid credentials')
    return render(request, 'login.html')

def Register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            usr = form.save()
            Userprofile.objects.create(user=usr)
            messages.success(request,'user has been registered')
            return redirect(loginpage)
    else:
        form = RegisterForm()
    return render(request,'reg.html',{'form':form})

def logoutpage(request):
    logout(request)
    messages.success(request,'user logged out')
    return redirect(loginpage)

def profilepage(request):
    pro = Userprofile.objects.get(user = request.user)
    return render(request,'profile.html',{'pro':pro})
    