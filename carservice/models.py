"""
CarServices Management System
Copyright (c) 2026 Dainty Rose
All Rights Reserved.
"""
from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class ServiceType(models.Model):
    name = models.CharField(max_length=50)  # "Tyre Clinic", "Battery Hire"
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return self.name

class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    number_plate = models.CharField(max_length=10)
    
    def __str__(self):
        return f"{self.name} - {self.number_plate}"

class ServiceRecord(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    service_type = models.ForeignKey(ServiceType, on_delete=models.CASCADE)
    attendant = models.ForeignKey(User, on_delete=models.CASCADE)
    invoice_number = models.CharField(max_length=20, unique=True)
    time_in = models.DateTimeField(auto_now_add=True)
    time_out = models.DateTimeField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    total_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notes = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.invoice_number} - {self.customer.number_plate}"
