from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import ServiceType, Customer, ServiceRecord
from .forms import CustomerForm, ServiceRecordForm
import uuid
from django.utils import timezone


# Create your views here.
@login_required
def tyre_clinic_view(request):
    service_type = get_object_or_404(ServiceType, name='Tyre Clinic')
    if request.method == 'POST':
        customer_form = CustomerForm(request.POST)
        if customer_form.is_valid():
            customer, created = Customer.objects.get_or_create(
                number_plate=customer_form.cleaned_data['number_plate'],
                defaults=customer_form.cleaned_data
            )
            invoice_num = f"TYR-{uuid.uuid4().hex[:6].upper()}"
            ServiceRecord.objects.create(
                customer=customer,
                service_type=service_type,
                attendant=request.user,
                invoice_number=invoice_num,
                total_fee=service_type.base_price
            )
            messages.success(request, f'Car {customer.number_plate} registered for Tyre Clinic. Invoice: {invoice_num}')
            return redirect('carservice:dashboard')
    else:
        customer_form = CustomerForm()
    
    return render(request, 'carservice/register_service.html', {
        'customer_form': customer_form,
        'service_name': 'Tyre Clinic'
    })

@login_required
def battery_hire_view(request):
    service_type = get_object_or_404(ServiceType, name='Battery Hire')
    if request.method == 'POST':
        customer_form = CustomerForm(request.POST)
        if customer_form.is_valid():
            customer, created = Customer.objects.get_or_create(
                number_plate=customer_form.cleaned_data['number_plate'],
                defaults=customer_form.cleaned_data
            )
            invoice_num = f"BAT-{uuid.uuid4().hex[:6].upper()}"
            ServiceRecord.objects.create(
                customer=customer,
                service_type=service_type,
                attendant=request.user,
                invoice_number=invoice_num,
                total_fee=service_type.base_price
            )
            messages.success(request, f'Car {customer.number_plate} registered for Battery Hire. Invoice: {invoice_num}')
            return redirect('carservice:dashboard')
    else:
        customer_form = CustomerForm()
    
    return render(request, 'carservice/register_service.html', {
        'customer_form': customer_form,
        'service_name': 'Battery Hire'
    })

@login_required
def service_dashboard(request):
    active_services = ServiceRecord.objects.filter(is_completed=False).order_by('-time_in')
    completed_services = ServiceRecord.objects.filter(is_completed=True).order_by('-time_out')[:10]
    return render(request, 'carservice/dashboard.html', {
        'active_services': active_services,
        'completed_services': completed_services
    })

@login_required
def complete_service(request, pk):
    service = get_object_or_404(ServiceRecord, pk=pk)
    if request.method == 'POST':
        form = ServiceRecordForm(request.POST, instance=service)
        if form.is_valid():
            service = form.save(commit=False)
            service.is_completed = True
            service.time_out = timezone.now()
            service.save()
            messages.success(request, f'Service {service.invoice_number} completed.')
            return redirect('carservice:invoice', pk=service.pk)
    else:
        form = ServiceRecordForm(instance=service)
    
    return render(request, 'carservice/complete_service.html', {
        'form': form,
        'service': service
    })

@login_required
def invoice_view(request, pk):
    service = get_object_or_404(ServiceRecord, pk=pk, is_completed=True)
    return render(request, 'carservice/invoice.html', {'service': service})