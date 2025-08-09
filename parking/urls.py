
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from parking.views import ParkingRecordViewSet, ParkingSpotViewSet

router = DefaultRouter()
router.register('parking_recorde', ParkingRecordViewSet)
router.register('parking_spot', ParkingSpotViewSet)

urlpatterns = [
    path('', include(router.urls))
]
