"""ParkEase Parking Management System Copyright (c) 2026 Dainty Rose All Rights Reserved.
This software is the property of Dainty Rose and is protected by copyright law. 
Unauthorized reproduction is prohibited."""

from django.db import models
from django.utils import timezone
import uuid


# Create your models here.
VEHICLE_TYPES = [
    ('Truck', 'Truck'),
    ('Personal Car', 'Personal Car'),
    ('Taxi', 'Taxi'),
    ('Coaster', 'Coaster'),
    ('Boda-boda', 'Boda-boda'),
]

GENDER_CHOICES = [
    ('Male', 'Male'),
    ('Female', 'Female'),
]

class Vehicle(models.Model):
    number_plate = models.CharField(max_length=6, unique=True)  # <6 chars
    model = models.CharField(max_length=50)
    color = models.CharField(max_length=30)
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPES)
    
    def __str__(self):
        return f"{self.number_plate} - {self.vehicle_type}"

class ParkingRecord(models.Model):
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE)
    driver_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=10)
    nin = models.CharField(max_length=14, blank=True, null=True)
    arrival_time = models.DateTimeField(auto_now_add=True)
    sign_out_time = models.DateTimeField(null=True, blank=True)
    
    receiver_name = models.CharField(max_length=100, blank=True)
    receiver_phone = models.CharField(max_length=10, blank=True)
    receiver_gender = models.CharField(max_length=6, choices=GENDER_CHOICES, blank=True)
    receiver_nin = models.CharField(max_length=14, blank=True)
    
    receipt_number = models.CharField(max_length=20, unique=True, blank=True)
    total_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)
    
    def save(self, *args, **kwargs):
        if not self.receipt_number:
            import uuid 
            self.receipt_number = f"PKT-{uuid.uuid4().hex[:8].upper()}"
        if not self.arrival_time:
            self.arrival_time = timezone.now()
        super().save(*args, **kwargs)
    
    def calculate_fee(self):
        if not self.sign_out_time:
            return 0
        duration = self.sign_out_time - self.arrival_time
        hours = duration.total_seconds() / 3600
        arrival_hour = self.arrival_time.hour
        is_day = 6 <= arrival_hour <= 18
        
        rates = {
            'Truck': {'day': 5000, 'night': 10000, 'short': 2000},
            'Personal Car': {'day': 3000, 'night': 2000, 'short': 2000},
            'Taxi': {'day': 3000, 'night': 2000, 'short': 2000},
            'Coaster': {'day': 4000, 'night': 2000, 'short': 3000},
            'Boda-boda': {'day': 2000, 'night': 2000, 'short': 1000},
        }
        
        vehicle_rate = rates[self.vehicle.vehicle_type]
        if hours < 3:
            return vehicle_rate['short']
        elif is_day:
            return vehicle_rate['day']
        else:
            return vehicle_rate['night']
