from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Userprofile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    bio = models.TextField()
    pimg = models.ImageField(upload_to='profile')