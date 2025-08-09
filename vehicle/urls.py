
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from vehicle.views import VehicleViewSet, VehicleTypetViewSet

router = DefaultRouter()
router.register('vehicle', VehicleViewSet)
router.register('vehicle_type', VehicleTypetViewSet)

urlpatterns = [
    path('', include(router.urls))
]
