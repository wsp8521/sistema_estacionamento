from django.contrib import admin
from vehicle.models import Vehicle, VehicleType


@admin.register(Vehicle)
class AdminVehicle(admin.ModelAdmin):
    list_display = ['vehicle_type', 'licence_plate', 'brand', 'model', 'cor', 'owner', 'created_at']
    search_fields = ['vehicle_type', 'licence_plate', 'owner']


@admin.register(VehicleType)
class AdminVehicleType(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']

    class Meta:
        verbose_name = "Tipo de veículo"
