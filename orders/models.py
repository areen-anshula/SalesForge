from django.db import models
from accounts.models import *
from catalog.models import Product, Product_variant


class Order(models.Model):
    id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(Registered_User, on_delete=models.CASCADE)
    address_id = models.ForeignKey(Address, on_delete=models.CASCADE)
    subtotal = models.FloatField()
    discount = models.FloatField()
    total = models.FloatField()
    status = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.id)

class OrderItem(models.Model):
    id = models.AutoField(primary_key=True)
    order_id = models.ForeignKey(Order, on_delete=models.CASCADE)
    product_id = models.ForeignKey(Product_variant, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    unit_price = models.FloatField()
    subtotal = models.FloatField()

    def __str__(self):
        return str(self.id)

class Payment(models.Model):
    id = models.AutoField(primary_key=True)
    order_id = models.ForeignKey(Order, on_delete=models.CASCADE)
    payment_method = models.CharField(max_length=50)
    transaction_id = models.CharField(max_length=50)
    amount = models.FloatField()
    status = models.CharField(max_length=50)
    paid_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.id)

class Shipment(models.Model):
    id = models.AutoField(primary_key=True)
    order_id = models.ForeignKey(Order, on_delete=models.CASCADE)
    tracking_number = models.CharField(max_length=50)
    status = models.CharField(max_length=50)
    shipped_at = models.DateTimeField(auto_now_add=True)
    delivery_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.id)

class Coupon(models.Model):
    id = models.AutoField(primary_key=True)
    discount = models.FloatField()

    def __str__(self):
        return str(self.id)
