from django.urls import path
from. import views

app_name = 'carservice'

urlpatterns = [
    path('tyre/', views.tyre_clinic_view, name='tyre'),
    path('battery/', views.battery_hire_view, name='battery'),
    path('dashboard/', views.service_dashboard, name='dashboard'),
    path('complete/<int:pk>/', views.complete_service, name='complete'),
    path('invoice/<int:pk>/', views.invoice_view, name='invoice'),
]