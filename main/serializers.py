from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile
from .models import Category
from .models import CartItem, OrderItem
from .models import Cart, Order
from .models import Product

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = "__all__"
        extra_kwargs = {}

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

    def validate_email(self, email):
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError('email already exists')
        elif '@' not in email:
            raise serializers.ValidationError('email address not allowed')
        return email

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
        read_only_fields = ('id',)
        extra_kwargs = {}

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ('id', 'total_sold', 'created_at', 'updated_at')
        extra_kwargs = {'user': {'read_only': True}}

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError('price not valid')
        return value

class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'
        read_only_fields = ('id')
        extra_kwargs = {'user': {'read_only': True}}

class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = '__all__'
        read_only_fields = ('id', 'created_at')
        extra_kwargs = {'user': {'read_only': True}}

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = '__all__'