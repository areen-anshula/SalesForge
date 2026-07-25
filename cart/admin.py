from django.contrib import admin
from .models import Cart
from .models import Cart_Item
from .models import Wishlist
from .models import Wishlist_Item

admin.site.register(Cart)
admin.site.register(Cart_Item)
admin.site.register(Wishlist)
admin.site.register(Wishlist_Item)