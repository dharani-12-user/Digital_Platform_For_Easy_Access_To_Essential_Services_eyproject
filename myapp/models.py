from django.db import models

class Users(models.Model):
    username = models.CharField(max_length=50)
    email = models.EmailField()

class Admins(models.Model):
    username = models.CharField(max_length=50)
    email = models.EmailField()

class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

class Booking(models.Model):
    user = models.ForeignKey(Users, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    booking_date = models.DateField()
    booking_time = models.TimeField()
