from rest_framework import viewsets
from vehicle.models import Vehicle, VehicleType
from vehicle.serializer import VehicleSerializer, VehicleTypeSerializer
from rest_framework.permissions import IsAdminUser, DjangoModelPermissions
from app.permissions import IsOwnerOfVehicleOrRecord


class VehicleViewSet(viewsets.ModelViewSet):
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer
    permission_classes = [DjangoModelPermissions, IsOwnerOfVehicleOrRecord]  # Configurando permissões

    def get_queryset(self):
        user = self.request.user

        # Filtra apenas os registros do usuário requisitante
        if user.is_staff:  # Verifica se é usuário administrador
            return Vehicle.objects.all()  # Retorna todos os registros
        return Vehicle.objects.filter(owner__user=user)  # Retorna registros do usuário requisitante


class VehicleTypetViewSet(viewsets.ModelViewSet):
    queryset = VehicleType.objects.all()
    serializer_class = VehicleTypeSerializer
    permission_classes = [DjangoModelPermissions, IsAdminUser]  # Configurando permissões
