from dj_rql.filter_cls import AutoRQLFilterClass
from parking.models import ParkingRecord, ParkingSpot


class ParkingRecordFilter(AutoRQLFilterClass):
    MODEL = ParkingRecord
    # FILTERS = (
    #     {
    #     'filter':'licence_plate', #nome do filtro na url
    #     'source':'vehicle__licence_plate',
    #    }
    # )
    
    
class ParkingSpotFilter(AutoRQLFilterClass):
    MODEL = ParkingSpot
    
        