from django.db import models
from vehicle.models import Vehicle


class ParkingSpot(models.Model):
    class Meta:
        verbose_name = "Vaga"
        verbose_name_plural = "Vagas"

    spot_numeber = models.CharField(max_length=10, unique=True, verbose_name="Número de vagas")
    is_occupied = models.BooleanField(default=False, verbose_name="Ocupado")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Criado em")
    update_at = models.DateTimeField(auto_now=True, verbose_name="Atualizado em")

    def __str__(self):
        return self.spot_numeber


class ParkingRecord(models.Model):
    class Meta:
        verbose_name = "Registro"
        verbose_name_plural = "Registos"

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.PROTECT,
        related_name="parking_records",
        verbose_name="Veículos"
    )
    parking_spot = models.ForeignKey(
        ParkingSpot,
        on_delete=models.PROTECT,
        related_name="parking_records",
        verbose_name="Vaga"
    )
    entry_time = models.DateTimeField(auto_now_add=True, verbose_name="Horário de entrada")
    exit_time = models.DateTimeField(blank=True, null=True, verbose_name="Horário de saída")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Criado em")
    update_at = models.DateTimeField(auto_now=True, verbose_name="Atualizado em")

    def __str__(self):
        return f'{self.vehicle} - {self.parking_spot} - {self.entry_time}'
