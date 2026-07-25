from django.db import models

class Category(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.category_name

class Brand(models.Model):
    brand_id = models.AutoField(primary_key=True)
    brand_name = models.CharField(max_length=255)
    country = models.CharField(max_length=255)
    logo = models.CharField(max_length=255, null=True)
    website = models.CharField(max_length=255, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.brand_name

class Product(models.Model):
    id = models.AutoField(primary_key=True)
    product_name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255)
    description = models.TextField()
    status = models.CharField(max_length=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(auto_now_add=True)
    category_id = models.ForeignKey(Category, on_delete=models.CASCADE)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)

    def __str__(self):
        return self.product_name

class Product_image(models.Model):
    image_id = models.AutoField(primary_key=True)
    image_url = models.CharField(max_length=255)
    display_order = models.IntegerField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_primary = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.image_url

class Product_variant(models.Model):
    id = models.AutoField(primary_key=True)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE)
    sku = models.CharField(max_length=255, null=True)
    barcode = models.CharField(max_length=255, null=True)
    color = models.CharField(max_length=255, null=True)
    size = models.CharField(max_length=255, null=True)
    storage = models.CharField(max_length=255, null=True)
    weight = models.DecimalField(max_digits=5, decimal_places=2, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    cost_price = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    stock_quantity = models.IntegerField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    product_image_id = models.ForeignKey(Product_image, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return f"{Product_variant.product_id} {Product_variant.id}"

class Product_tag(models.Model):
    tag_id = models.AutoField(primary_key=True)
    tag_name = models.CharField(max_length=255)

    def __str__(self):
        return self.tag_name

class Attribute(models.Model):
    attribute_id = models.AutoField(primary_key=True)
    attribute_name = models.CharField(max_length=255)

    def __str__(self):
        return self.attribute_name

class Attribute_value(models.Model):
    attribute_value_id = models.AutoField(primary_key=True)
    attribute_id = models.ForeignKey(Attribute, on_delete=models.CASCADE)
    attribute_value = models.CharField(max_length=255)

    def __str__(self):
        return str(self.attribute_value_id)