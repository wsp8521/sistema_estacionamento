from rest_framework import viewsets
from parking.models import ParkingRecord, ParkingSpot
from parking.serializer import ParkingRecordSerializer, ParkingSpotSerializer
from rest_framework.permissions import IsAdminUser, DjangoModelPermissions
from app.permissions import IsOwnerOfVehicleOrRecord
from parking.filter import ParkingRecordFilter, ParkingSpotFilter

class ParkingRecordViewSet(viewsets.ModelViewSet):
    queryset = ParkingRecord.objects.all()
    serializer_class = ParkingRecordSerializer
    permission_classes = [DjangoModelPermissions, IsOwnerOfVehicleOrRecord]  # Configurando permissões
    rql_filter_class = ParkingRecordFilter

    def get_queryset(self):
        user = self.request.user

        # Filtra apenas os registros do usuário requisitante
        if user.is_staff:  # Verifica se é usuário administrador
            return ParkingRecord.objects.all()  # Retorna todos os registros
        return ParkingRecord.objects.filter(vehicle__owner__user=user)  # Retorna registros do usuário requisitante


class ParkingSpotViewSet(viewsets.ModelViewSet):
    queryset = ParkingSpot.objects.all()
    serializer_class = ParkingSpotSerializer
    permission_classes = [DjangoModelPermissions, IsAdminUser]  # Configurando permissões
    rql_filter_class = ParkingSpotFilter
