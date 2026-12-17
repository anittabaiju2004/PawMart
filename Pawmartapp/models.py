from django.db import models

# Create your models here.

#-------------------------------------------
# Model for user registration
#-------------------------------------------
class tbl_register(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    password=models.CharField(max_length=255)
    mobile=models.CharField(max_length=10)
    gender=models.CharField(max_length=10)
    dob=models.DateField()
    address=models.TextField()
    profile_pic=models.ImageField(upload_to='profile_pic/')
    status=models.CharField(max_length=10,default='active')
    role=models.CharField(max_length=10,default='user')
    def __str__(self):
        return self.name

#-------------------------------------------
# Model for admin registration
#-------------------------------------------

class tbl_admin(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=255)
    phone = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    role = models.CharField(max_length=10, default='admin')

    def __str__(self):
        return self.username