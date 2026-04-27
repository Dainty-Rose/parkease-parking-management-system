"""ParkEase Parking Management System Copyright (c) 2026 Dainty Rose All Rights Reserved.
This software is the property of Dainty Rose and is protected by copyright law. 
Unauthorized reproduction is prohibited."""

from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.parking_dashboard, name='parking_dashboard'),
    path('register/', views.register_vehicle, name='register_vehicle'),
    path('signout/<int:pk>/', views.sign_out_vehicle, name='sign_out'),
    path('receipt/<int:pk>/', views.parking_receipt, name='parking_receipt'),
    path('report/', views.daily_report, name='daily_report'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]