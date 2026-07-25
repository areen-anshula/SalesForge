from django.db import models
from catalog.models import Product, Product_variant
from accounts.models import Registered_User

class Review(models.Model):
    review_id = models.AutoField(primary_key=True)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE)
    user_id = models.ForeignKey(Registered_User, on_delete=models.CASCADE)
    ratings = models.IntegerField()
    title = models.CharField(max_length=255)
    comment = models.TextField()
    verified_purchase = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(self.review_id)

class Product_view(models.Model):
    product_view_id = models.AutoField(primary_key=True)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE)
    user_id = models.ForeignKey(Registered_User, on_delete=models.CASCADE)
    viewed_at = models.DateField(auto_now=True)

    def __str__(self):
        return str(self.product_id)

class Search_history(models.Model):
    search_id = models.AutoField(primary_key=True)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE)
    user_id = models.ForeignKey(Registered_User, on_delete=models.CASCADE)
    search_query = models.TextField()
    searched_at = models.DateField(auto_now=True)

    def __str__(self):
        return str(self.search_id)

class Inventory_transaction(models.Model):
    transaction_id = models.AutoField(primary_key=True)
    product_variant_id = models.ForeignKey(Product_variant, on_delete=models.CASCADE)
    quantity_change = models.IntegerField()
    transaction_type = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.product_variant_id)