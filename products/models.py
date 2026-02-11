from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Caregory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='category/')
    
    def __str__(self):
        return self.name
    
class Products(models.Model):
    user = models.ForeignKey(User,models.CASCADE,null=True)
    name = models.CharField(max_length=255,null=True)
    price = models.FloatField()
    description = models.TextField()
    image = models.ImageField(upload_to='images')
    category = models.ForeignKey(Caregory,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name    
    
class Emplooyee(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    description = models.TextField()
    email = models.EmailField(max_length=100)
    salary = models.FloatField() 