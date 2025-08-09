from django.contrib import admin
from customer.models import Customer


@admin.register(Customer)
class AdminCustomer(admin.ModelAdmin):
    list_display = ['name', 'cpf', 'phone', 'created_at']
    search_fields = ['name', 'cpf', 'phone']
