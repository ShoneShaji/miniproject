from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Userprofile
from django import forms

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email']
        
        
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Userprofile
        exclude = ['user']
        
