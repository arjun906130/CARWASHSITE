from datetime import date

from django.db import models

class service(models.Model):
    sname=models.CharField(max_length=150)
    scharge=models.IntegerField()
    photo=models.ImageField(upload_to='photos/')

class userreg(models.Model):
    fname=models.CharField(max_length=150)
    email=models.CharField(max_length=50)
    phone=models.IntegerField()
    vno=models.CharField(max_length=25)
    vname=models.CharField(max_length=100)
    uname=models.CharField(max_length=50)
    pword=models.CharField(max_length=50)
    rights=models.CharField(max_length=50,default='U')

class booking(models.Model):
    bno=models.IntegerField(default=0)
    bdate=models.DateField(default=date.today)
    cid=models.IntegerField()
    cname=models.CharField(max_length=150)
    vno=models.CharField(max_length=25)
    vname = models.CharField(max_length=100)
    srdate=models.DateField()
    sname=models.CharField(max_length=100)
    scharge=models.IntegerField()
    status=models.CharField(max_length=50,default='New Booking')

class feedback(models.Model):
    cid =models.IntegerField()
    cname=models.CharField(max_length=150)
    remark=models.CharField(max_length=250)

# Create your models here.
