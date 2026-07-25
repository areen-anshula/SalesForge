from django.contrib import admin
from .models import Product
from .models import Product_variant
from .models import Product_tag
from .models import Product_image
from .models import Category
from.models import Brand
from .models import Attribute
from .models import Attribute_value

admin.site.register(Product)
admin.site.register(Product_tag)
admin.site.register(Product_variant)
admin.site.register(Product_image)
admin.site.register(Category)
admin.site.register(Brand)
admin.site.register(Attribute)
admin.site.register(Attribute_value)