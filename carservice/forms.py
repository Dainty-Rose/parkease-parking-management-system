"""
ParkEase Parking Management System Copyright 
(c) 2026 Dainty Rose All Rights Reserved.
"""
from django import forms
from django.core.validators import RegexValidator
from .models import Customer, ServiceRecord

class CustomerForm(forms.ModelForm):
    name = forms.CharField(
        max_length=100,
        validators=[
            RegexValidator(
                regex='^[a-zA-Z ]+$',
                message='Name must contain only letters and spaces'
            )
        ],
        widget=forms.TextInput(attrs={
            'class': 'form-control', 
            'placeholder': 'Customer Name',
            'pattern': '[A-Za-z ]+',
            'title': 'Letters and spaces only'
        })
    )
    
    phone = forms.CharField(
        validators=[
            RegexValidator(
                regex='^07\d{8}$',
                message='Phone must be 0XXXXXXXXX format - 10 digits total'
            )
        ],
        widget=forms.TextInput(attrs={
            'class': 'form-control', 
            'placeholder': '0XXXXXXXXX',
            'pattern': '07[0-9]{8}',
            'maxlength': '10'
        })
    )
    
    number_plate = forms.CharField(
        validators=[
            RegexValidator(
                regex='^U[A-Z]{2}\s?\d{3}[A-Z]$',
                message='Use format: UAA 123A to UZZ 999Z'
            )
        ],
        widget=forms.TextInput(attrs={
            'class': 'form-control', 
            'placeholder': 'UAA 123A',
            'style': 'text-transform: uppercase;'
        })
    )

    class Meta:
        model = Customer
        fields = ['name', 'phone', 'number_plate']

    def clean_number_plate(self):
        plate = self.cleaned_data['number_plate'].upper().replace(' ', '')
        # Insert space: UAX123X → UAX 123X
        if len(plate) == 7 and plate[0] == 'U':
            plate = f"{plate[:3]} {plate[3:6]}{plate[6]}"
        return plate

class ServiceRecordForm(forms.ModelForm):
    class Meta:
        model = ServiceRecord
        fields = ['notes']
        widgets = {
            'notes': forms.Textarea(attrs={
                'class': 'form-control', 
                'rows': 3, 
                'placeholder': 'Any extra work done...',
                'maxlength': '500'
            })
        }
    
    def clean_notes(self):
        notes = self.cleaned_data.get('notes', '')
        if len(notes) > 500:
            raise forms.ValidationError("Notes too long. Max 500 characters.")
        return notes