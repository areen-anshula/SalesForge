from rest_framework import serializers
from .models import UserProfile
from .models import Category
from .models import CartItem
from .models import Cart
from .models import Product

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = "__all__"
        read_only_fields = ('id', 'username', 'email', 'first_name', 'last_name')
        extra_kwargs = {}

    def validate_email(self, email):
        if UserProfile.objects.filter(email=email).exists():
            raise serializers.ValidationError('email already exists')
        elif '@' not in email:
            raise serializers.ValidationError('email not valid')
        return email

    def validate_username(self, username):
        if UserProfile.objects.filter(username=username).exists():
            raise serializers.ValidationError('username already exists')
        return username

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name')
        read_only_fields = ('id', 'name')
        extra_kwargs = {}

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ('id', 'name', 'description', 'price', 'image', 'category', 'user', 'is_active')
        read_only_fields = ('id', 'name')
        extra_kwargs = {'user': {'read_only': True}}

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError('price not valid')
        return value

class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ('id', 'user', 'product', 'quantity', 'cart_item')
        read_only_fields = ('id', 'user', 'product', 'quantity', 'cart_item')
        extra_kwargs = {'user': {'read_only': True}}

class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = ('id', 'user', 'product', 'quantity', 'cart_item')
        read_only_fields = ('id', 'user', 'product', 'quantity', 'cart_item')
        extra_kwargs = {'user': {'read_only': True}}