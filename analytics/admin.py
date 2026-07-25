from django.contrib import admin

from .models import Review
from .models import Inventory_transaction
from .models import Search_history
from .models import Product_view

admin.site.register(Review)
admin.site.register(Inventory_transaction)
admin.site.register(Search_history)
admin.site.register(Product_view)