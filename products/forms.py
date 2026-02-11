from django import forms
from django.forms import ValidationError
from .models import Products,Caregory

class ProductForm(forms.ModelForm):
    class Meta:
        model = Products
        exclude = ['user']
        
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Caregory
        fields = ['name','description','image']

def symbolerror(a):
    if '#' in a:
        raise ValidationError('name should not have #')
    
def capital(a):
    if a != a.capitalize():
        raise ValidationError('name should be of capital case')
    
class EmplooyeeForm(forms.Form):
    name = forms.CharField(
        label='Emp name',validators=[symbolerror,capital])
    age = forms.IntegerField(
        widget=forms.NumberInput(
            attrs={'placeholder':'enter your age','class':'age'})
    )
    description = forms.CharField(
        widget=forms.Textarea(
            attrs={'placeholder':'enter description'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={'placeholder':'enter your email'})
    )
    salary = forms.IntegerField(
        widget=forms.NumberInput(
            attrs={'placeholder': 'enter your salary'}
        )
    )
    