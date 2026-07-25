from django.contrib import admin

from .models import Order
from .models import OrderItem
from .models import Payment
from .models import Shipment
from .models import Coupon

admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Payment)
admin.site.register(Shipment)
admin.site.register(Coupon)