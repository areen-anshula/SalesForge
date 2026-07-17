from django.contrib import admin

from .models import UserProfile
from .models import Category
from .models import Product
from .models import Cart, Order
from .models import CartItem, OrderItem

admin.site.register(UserProfile)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItem)