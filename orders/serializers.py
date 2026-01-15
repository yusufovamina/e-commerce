"""
Serializers for orders app.
"""
from rest_framework import serializers
from .models import Order, OrderItem


class OrderItemSerializer(serializers.Serializer):
    """Serializer for OrderItem."""
    product_id = serializers.CharField()
    product_name = serializers.CharField(read_only=True)
    product_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    quantity = serializers.IntegerField(min_value=1)
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)


class OrderSerializer(serializers.Serializer):
    """Serializer for Order model."""
    id = serializers.SerializerMethodField()
    user_id = serializers.IntegerField(read_only=True)
    order_number = serializers.CharField(read_only=True)
    items = OrderItemSerializer(many=True)
    status = serializers.ChoiceField(choices=Order.ORDER_STATUS_CHOICES, read_only=True)
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    shipping_cost = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    tax = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    total = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    shipping_address = serializers.DictField(read_only=True)
    payment_id = serializers.CharField(read_only=True, allow_null=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    paid_at = serializers.DateTimeField(read_only=True, allow_null=True)
    shipped_at = serializers.DateTimeField(read_only=True, allow_null=True)
    delivered_at = serializers.DateTimeField(read_only=True, allow_null=True)
    cancelled_at = serializers.DateTimeField(read_only=True, allow_null=True)
    
    def get_id(self, obj):
        return str(obj.id)


class CreateOrderSerializer(serializers.Serializer):
    """Serializer for creating an order."""
    shipping_address_id = serializers.CharField(required=False)
    shipping_address = serializers.DictField(required=False)
    shipping_cost = serializers.DecimalField(max_digits=10, decimal_places=2, default=0.00)


