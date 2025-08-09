from django.db import models
from customer.models import Customer


class VehicleType(models.Model):
    class Meta:
        verbose_name = "Tipo do veículo"
        verbose_name_plural = "Tipos do veículos"

    name = models.CharField(max_length=50, unique=True, verbose_name="Nome")
    descriptions = models.TextField(blank=True, null=True, verbose_name="Descrição")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Criado em")
    update_at = models.DateTimeField(auto_now=True, verbose_name="Atualizado em")

    def __str__(self):
        return self.name


class Vehicle(models.Model):
    class Meta:
        verbose_name = "Veículo"
        verbose_name_plural = "Veículos"

    vehicle_type = models.ForeignKey(
        VehicleType,
        on_delete=models.PROTECT,
        blank=True,
        null=True,
        related_name="vehicles",
        verbose_name="Tipo do veículo"
    )
    licence_plate = models.CharField(max_length=10, unique=True, verbose_name="Placa")
    brand = models.CharField(max_length=50, blank=True, null=True, verbose_name="Marca")
    model = models.CharField(max_length=50, blank=True, null=True, verbose_name="Modelo")
    cor = models.CharField(max_length=50, blank=True, null=True, verbose_name="Cor")
    owner = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        blank=True,
        null=True,
        related_name="vehicles",
        verbose_name="Proprietário"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Criado em")
    update_at = models.DateTimeField(auto_now=True, verbose_name="Atualizado em")

    def __str__(self):
        return self.licence_plate
