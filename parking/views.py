from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Vehicle, ParkingRecord
from .forms import VehicleRegistrationForm, SignOutForm


#Create your views here.
"""v1
@login_required
def register_vehicle(request):
    if request.method == 'POST':
        form = VehicleRegistrationForm(request.POST)
        if form.is_valid():
            vehicle = form.save
            # Create or get vehicle
            plate = form.cleaned_data['number_plate']
            vehicle, created = Vehicle.objects.get_or_create(
                number_plate=plate,
                defaults={
                    'model': form.cleaned_data['model'],
                    'color': form.cleaned_data['color'],
                    'vehicle_type': form.cleaned_data['vehicle_type']
                }
            )
            
            # Create parking record
            record = ParkingRecord.objects.create(
                vehicle=vehicle,
                driver_name=form.cleaned_data['driver_name'],
                phone_number=form.cleaned_data['phone_number'],
                nin=form.cleaned_data.get('nin', ''),
                is_active=True
            )
            messages.success(request, f'Vehicle registered. Receipt: {record.receipt_number}')
            return redirect('parking_dashboard')
    else:
        form = VehicleRegistrationForm()
    
    return render(request, 'parking/register_vehicle.html', {'form': form})
"""

"""@login_required
def register_vehicle(request):
    if request.method == 'POST':
        form = VehicleRegistrationForm(request.POST)
        if form.is_valid():
            try:
                # Save Vehicle first
                vehicle = form.save()
                print(f"Vehicle saved: {vehicle.number_plate}")  # Debug line

                # Save ParkingRecord 
                record = ParkingRecord.objects.create(
                    vehicle=vehicle,
                    driver_name=form.cleaned_data['driver_name'],
                    phone_number=form.cleaned_data['phone_number'],
                    nin=form.cleaned_data.get('nin', ''),
                    is_active=True
                )
                print(f"Record saved: {record.receipt_number}")  # Debug line
                
                messages.success(request, f'Vehicle {vehicle.number_plate} registered!')
                return redirect('parking_dashboard')
                
            except Exception as e:
                print(f"ERROR: {e}")  # This will show in terminal
                messages.error(request, f'Error: {e}')
        else:
            print(f"FORM ERRORS: {form.errors}")  # This is key
            messages.error(request, 'Please fix the errors below')
    else:
        form = VehicleRegistrationForm()
    
    return render(request, 'parking/register_vehicle.html', {'form': form})
"""
@login_required
def register_vehicle(request):
    if request.method == 'POST':
        form = VehicleRegistrationForm(request.POST)
        if form.is_valid():
            try:
                print("1. Form valid - creating vehicle")
                vehicle, created = Vehicle.objects.get_or_create(
                    number_plate=form.cleaned_data['number_plate'],
                    defaults={
                        'model': form.cleaned_data['model'],
                        'color': form.cleaned_data['color'],
                        'vehicle_type': form.cleaned_data['vehicle_type']
                    }
                )
                print(f"2. Vehicle OK: {vehicle.id}")
                
                print("3. Creating parking record...")
                record = ParkingRecord.objects.create(
                    vehicle=vehicle,
                    driver_name=form.cleaned_data['driver_name'],
                    phone_number=form.cleaned_data['phone_number'],
                    nin=form.cleaned_data.get('nin', ''),
                    is_active=True
                )
                print(f"4. SUCCESS - Record ID: {record.id}, Receipt: {record.receipt_number}")
                
                messages.success(request, f'Registered {vehicle.number_plate}')
                return redirect('parking_dashboard')
                
            except Exception as e:
                print(f"!!! CRASHED: {type(e).__name__}: {e}")
                messages.error(request, f'Save failed: {e}')
        else:
            print("FORM ERRORS:", form.errors)
    else:
        form = VehicleRegistrationForm()
    
    return render(request, 'parking/register_vehicle.html', {'form': form})


@login_required
def parking_dashboard(request):
    active_vehicles = ParkingRecord.objects.filter(is_active=True).order_by('-arrival_time')
    print(f"DEBUG: found {active_vehicles.count()} active vehicles")
    
    context = {
        'active_vehicles': active_vehicles
    }
    return render(request, 'parking/dashboard.html', {'active_vehicles': active_vehicles})

"""@login_required
def sign_out_vehicle(request, pk):
    record = get_object_or_404(ParkingRecord, pk=pk, is_active=True)
    
    if request.method == 'POST':
        record.departure_time = timezone.now()
        record.is_active = False
        record.save()
        
        form = SignOutForm(request.POST, instance=record)
        if form.is_valid():
        # record = form.save(commit=False)
        # record.sign_out_time = timezone.now()
            record.total_fee = record.calculate_fee()
            record.is_active = False
            record.save()
            messages.success(request, f'Vehicle signed out. Total: UGX {record.total_fee}')
            return redirect('parking_receipt', pk=record.pk)
    else:
        form = SignOutForm(instance=record)
    
    return render(request, 'parking/sign_out.html', {'form': form, 'record': record})
    """ 
@login_required
def sign_out_vehicle(request, pk):
    record = get_object_or_404(ParkingRecord, pk=pk, is_active=True)
    
    if request.method == 'POST':
        record.sign_out_time = timezone.now()
        record.is_active = False
        record.total_fee = record.calculate_fee()  # If you have this method
        record.save()
        messages.success(request, f'Vehicle {record.vehicle.number_plate} signed out.')
        return redirect('parking_receipt', pk=record.pk)  # Keep going to receipt
    
    # If somehow it's not POST, just go back to dashboard
    return redirect('parking_dashboard')


@login_required
def parking_receipt(request, pk):
    record = get_object_or_404(ParkingRecord, pk=pk)
    duration = record.sign_out_time - record.arrival_time
    hours = round(duration.total_seconds() / 3600, 2)
    return render(request, 'parking/receipt.html', {
        'record': record,
        'duration': duration,
        'hours': round(hours, 2)
    })

@login_required
def daily_report(request):
    date = request.GET.get('date', timezone.now().date())
    signed_out = ParkingRecord.objects.filter(
        is_active=False, 
        sign_out_time__date=date
    ).order_by('-sign_out_time')
    
    total_revenue = sum(r.total_fee for r in signed_out)
    
    return render(request, 'parking/report.html', {
        'vehicles': signed_out,
        'total_revenue': total_revenue,
        'date': date
    })