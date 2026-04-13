from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class UserModel(AbstractUser):
    
    nid = models.IntegerField(null=True, blank=True)
    phone = models.IntegerField(null=True, blank=True)
    
    
    
    def __str__(self):
        return self.username
    
class StudentProfileModel(models.Model):
    name = models.CharField(max_length=200)
    class_no = models.CharField(max_length=200)
    batch = models.CharField(max_length=200)
    roll = models.IntegerField()
    
    def __str__(self):
        return self.name

class TeacherProfileModel(models.Model):
    name = models.CharField(max_length=200)
    dept = models.CharField(max_length=200)
    mobile = models.IntegerField()
    bio = models.CharField(max_length=200)
    
    def __str__(self):
        return self.name