from django.db import models

# Create your models here.
class tbl_register(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    password=models.CharField(max_length=100)
    mobile=models.CharField(max_length=10)
    gender=models.CharField(max_length=10)
    dob=models.DateField()
    address=models.TextField()
    profile_pic=models.ImageField(upload_to='profile_pic/')
    status=models.CharField(max_length=10,default='active')
    role=models.CharField(max_length=10,default='user')
    def __str__(self):
        return self.name