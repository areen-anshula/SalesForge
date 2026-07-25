from django.db import models
from accounts.models import Registered_User
from catalog.models import Product_variant


class Cart(models.Model):
    id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(Registered_User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(self.id)

class Cart_Item(models.Model):
    id = models.AutoField(primary_key=True)
    cart_id = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product_variant_id = models.ForeignKey(Product_variant, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=0)

    def __str__(self):
        return str(self.id)

class Wishlist(models.Model):
    id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(Registered_User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.id)

class Wishlist_Item(models.Model):
    id = models.AutoField(primary_key=True)
    wishlist_id = models.ForeignKey(Wishlist, on_delete=models.CASCADE)
    product_variant_id = models.ForeignKey(Product_variant, on_delete=models.CASCADE)

    def __str__(self):
        return str(self.id)