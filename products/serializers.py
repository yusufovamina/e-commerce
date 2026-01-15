"""
Serializers for products app.
"""
from rest_framework import serializers
from bson import ObjectId
from .models import Product, Cart, CartItem


class ProductSerializer(serializers.Serializer):
    """Serializer for Product model."""
    id = serializers.SerializerMethodField()
    name = serializers.CharField(max_length=200)
    description = serializers.CharField()
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    discount_price = serializers.DecimalField(max_digits=10, decimal_places=2, required=False, allow_null=True)
    category = serializers.CharField(max_length=100)
    tags = serializers.ListField(child=serializers.CharField(), required=False, allow_empty=True)
    stock = serializers.IntegerField(min_value=0)
    images = serializers.ListField(child=serializers.URLField(), required=False, allow_empty=True)
    is_active = serializers.BooleanField(default=True)
    final_price = serializers.ReadOnlyField()
    discount_percentage = serializers.ReadOnlyField()
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    
    def get_id(self, obj):
        return str(obj.id)
    
    def create(self, validated_data):
        """Create a new product."""
        product = Product(**validated_data)
        product.save()
        return product
    
    def update(self, instance, validated_data):
        """Update an existing product."""
        for key, value in validated_data.items():
            setattr(instance, key, value)
        instance.save()
        return instance


class CartItemSerializer(serializers.Serializer):
    """Serializer for CartItem."""
    product_id = serializers.CharField()
    product_name = serializers.CharField(read_only=True)
    product_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    quantity = serializers.IntegerField(min_value=1)
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    added_at = serializers.DateTimeField(read_only=True)


class CartSerializer(serializers.Serializer):
    """Serializer for Cart model."""
    id = serializers.SerializerMethodField()
    user_id = serializers.IntegerField(read_only=True)
    items = CartItemSerializer(many=True)
    total_items = serializers.IntegerField(read_only=True)
    total_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    
    def get_id(self, obj):
        return str(obj.id)


