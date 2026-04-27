from django.contrib import admin
from.models import Vehicle, ParkingRecord


# Register your models here.
@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ['number_plate', 'model', 'vehicle_type', 'color']
    list_filter = ['vehicle_type']
    search_fields = ['number_plate', 'model']

@admin.register(ParkingRecord)
class ParkingRecordAdmin(admin.ModelAdmin):
    list_display = ['receipt_number', 'vehicle', 'arrival_time', 'driver_name', 'is_active', 'total_fee']
    list_filter = ['is_active', 'vehicle__vehicle_type', 'arrival_time']
    search_fields = ['receipt_number', 'driver_name', 'vehicle__number_plate', 'phone']
    readonly_fields = ['receipt_number', 'arrival_time', 'total_fee']