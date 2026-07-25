from django.contrib import admin
from .models import Registered_User
from .models import Admin
from .models import Address

admin.site.register(Registered_User)
admin.site.register(Admin)
admin.site.register(Address)