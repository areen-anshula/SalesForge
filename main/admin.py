from django.contrib import admin

from .models import UserProfile
from .models import Category
from .models import Product
from .models import Cart
from .models import CartItem

admin.site.register(UserProfile)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Cart)
admin.site.register(CartItem)