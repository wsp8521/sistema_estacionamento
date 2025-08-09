from dj_rql.filter_cls import AutoRQLFilterClass
from customer.models import Customer


class CustomerFilter(AutoRQLFilterClass):
    MODEL = Customer
    
        