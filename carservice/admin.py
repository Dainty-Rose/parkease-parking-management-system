from django.contrib import admin
from .models import ServiceType, ServiceRecord

# Register your models here.
admin.site.register(ServiceType)
admin.site.register(ServiceRecord)
