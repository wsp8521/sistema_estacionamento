from rest_framework import viewsets
from customer.models import Customer
from customer.serializer import CustomerSerializer
from rest_framework.permissions import IsAdminUser, DjangoModelPermissions
from customer.filter import CustomerFilter


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [IsAdminUser, DjangoModelPermissions]  # configurando permissões
    rql_filter_class = CustomerFilter
    
