"""ParkEase Parking Management System Copyright (c) 2026 Dainty Rose All Rights Reserved.
This software is the property of Dainty Rose and is protected by copyright law. 
Unauthorized reproduction is prohibited."""

from django import forms
from django.core.validators import RegexValidator
from .models import Vehicle, ParkingRecord, GENDER_CHOICES


# Define your forms here.

name_validator = RegexValidator(
    regex='^[A-Z][a-zA-Z ]*$',
    message='Name must start with capital letter and contain only letters/spaces'
)

plate_validator = RegexValidator(
    regex='^U[A-Z0-9]{0,4}$',
    message='Plate must start with U, max 5 chars total, alphanumeric only'
)

phone_validator = RegexValidator(
    regex='^07\d{8}$',
    message='Phone must be valid Ugandan: 07XXXXXXXX'
)

nin_validator = RegexValidator(
    regex='^[A-Z0-9]{14}$',
    message='NIN must be 14 alphanumeric characters'
)

class VehicleRegistrationForm(forms.ModelForm):
    driver_name = forms.CharField(validators=[name_validator], widget=forms.TextInput(attrs={'class': 'form-control'}))
    phone_number = forms.CharField(validators=[phone_validator], widget=forms.TextInput(attrs={'class': 'form-control', 'pattern': '07[0-9]{8}', 'maxlength': '10'}))
    number_plate = forms.CharField(validators=[plate_validator], widget=forms.TextInput(attrs={'class': 'form-control', 'style': 'text-transform: uppercase;', 'maxlength': '5'}))
    nin = forms.CharField(required=False, validators=[nin_validator], widget=forms.TextInput(attrs={'class': 'form-control', 'maxlength': '14'}))

    class Meta:
        model = Vehicle
        fields = ['number_plate', 'model', 'color', 'vehicle_type']
        widgets = {
            'model': forms.TextInput(attrs={'class': 'form-control'}),
            'color': forms.TextInput(attrs={'class': 'form-control'}),
            'vehicle_type': forms.Select(attrs={'class': 'form-control', 'id': 'id_vehicle_type'}),
        }

class SignOutForm(forms.ModelForm):
    receiver_name = forms.CharField(validators=[name_validator], widget=forms.TextInput(attrs={'class': 'form-control'}))
    receiver_phone = forms.CharField(validators=[phone_validator], widget=forms.TextInput(attrs={'class': 'form-control'}))
    receiver_nin = forms.CharField(validators=[nin_validator], widget=forms.TextInput(attrs={'class': 'form-control', 'maxlength': '14'}))
    
    class Meta:
        model = ParkingRecord
        fields = ['receiver_name', 'receiver_phone', 'receiver_gender', 'receiver_nin']
        widgets = {'receiver_gender': forms.Select(attrs={'class': 'form-control'})}