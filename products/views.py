from django.shortcuts import render,redirect
from .models import Products,Caregory,Emplooyee
from .forms import EmplooyeeForm,ProductForm,CategoryForm
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required 

# Create your views here.

def homepage(request):
    c = request.session.get('count',0)
    c = c+1
    request.session['count'] = c
    cat = Caregory.objects.all()
    return render(request,'home.html',{'cat':cat, 'c':c})

def catpro(request,cid):
    pro = Products.objects.filter(category = cid )
    return render(request,'cpro.html',{'pro': pro})

@login_required(login_url='login')
def Allproducts(request):
    product = Products.objects.all()
    print(product)
    return render(request,'products.html',{'pro' : product})    

def productdetails(request,pid):
    pro = Products.objects.get(id=pid)
    return render(request,'prodect.html',{'pro' : pro})

def updateproduct(request,pid):
    pro = Products.objects.get(id = pid)
    
    if request.method=='POST':
        form = ProductForm(request.POST,request.FILES,instance=pro)
        if form.is_valid():
            form.save()
            return redirect(Allproducts)
    else:
        form = ProductForm(instance=pro)
    return render(request,'editpro.html',{'form':form})

def deleteproduct(request,pid):
    pro = Products.objects.get(id = pid)
    if request.method == 'POST':
        pro.delete()
        return redirect(Allproducts)
    return render(request,'deletepro.html',{'pro':pro})


def addcategory(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
    else:
        form = CategoryForm()
    return render(request,'addcat.html',{'form':form})

def addproduct(request):
    if request.method == 'POST':
        form = ProductForm(request.POST,request.FILES)
        if form.is_valid():
            a = form.save(commit=False)
            a.user = request.user
            a.save()
            return redirect(Allproducts)
    else:
        form = ProductForm()
    return render(request,'addpro.html',{'form': form})

def addemployee(request):
    if request.method == 'POST':
        form = EmplooyeeForm(request.POST)
        if form.is_valid():
            Emplooyee.objects.create(
                name = form.cleaned_data['name'], age = form.cleaned_data['age'], description = form.cleaned_data['description'], email = form.cleaned_data['email'], salary = form.cleaned_data['salary']
            )
            return HttpResponse('form submitted')
    else:
        form = EmplooyeeForm()
    return render(request,'addemp.html',{'form':form})
    

