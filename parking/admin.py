from django.contrib import admin
from parking.models import ParkingRecord, ParkingSpot


@admin.register(ParkingSpot)
class AdminParkingSpot(admin.ModelAdmin):
    list_display = ['spot_numeber', 'is_occupied', 'created_at']
    search_fields = ['spot_numeber']
    list_filter = ['is_occupied']


@admin.register(ParkingRecord)
class AdminParkingRecord(admin.ModelAdmin):
    list_display = ['vehicle', 'parking_spot', 'entry_time', 'exit_time', 'created_at']
    search_fields = ['vehicle', 'parking_spot']
    list_filter = ['parking_spot']

    # Customizando o campo parking_spot para exibir no campo apenas as vagas em aberto
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        # Intercepta a criação do campo parking_spot no formulário do admin
        if db_field.name == "parking_spot" and not request.resolver_match.url_name.endswith('change'):
            # Verifica se o campo atual é parking_spot e se não está na página de alteração
            kwargs['queryset'] = ParkingSpot.objects.filter(is_occupied=False)  # Filtra os valores
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
