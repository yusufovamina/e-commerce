"""
Serializers for payments app.
"""
from rest_framework import serializers
from .models import Payment, PaymentLog


class PaymentSerializer(serializers.Serializer):
    """Serializer for Payment model."""
    id = serializers.SerializerMethodField()
    order_id = serializers.CharField()
    user_id = serializers.IntegerField(read_only=True)
    payment_id = serializers.CharField(read_only=True)
    idempotency_key = serializers.CharField(read_only=True)
    amount = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    currency = serializers.CharField(read_only=True)
    payment_method = serializers.ChoiceField(choices=Payment.PAYMENT_METHOD_CHOICES)
    status = serializers.ChoiceField(choices=Payment.PAYMENT_STATUS_CHOICES, read_only=True)
    gateway_response = serializers.DictField(read_only=True)
    gateway_transaction_id = serializers.CharField(read_only=True, allow_null=True)
    error_message = serializers.CharField(read_only=True, allow_null=True)
    error_code = serializers.CharField(read_only=True, allow_null=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    completed_at = serializers.DateTimeField(read_only=True, allow_null=True)
    failed_at = serializers.DateTimeField(read_only=True, allow_null=True)
    
    def get_id(self, obj):
        return str(obj.id)


class CreatePaymentSerializer(serializers.Serializer):
    """Serializer for creating a payment."""
    order_id = serializers.CharField(required=True)
    payment_method = serializers.ChoiceField(
        choices=Payment.PAYMENT_METHOD_CHOICES,
        default='credit_card'
    )
    # Payment gateway specific fields (mock)
    card_token = serializers.CharField(required=False)
    card_number = serializers.CharField(required=False, max_length=19)
    card_expiry = serializers.CharField(required=False, max_length=5)
    card_cvv = serializers.CharField(required=False, max_length=4)


class PaymentLogSerializer(serializers.Serializer):
    """Serializer for PaymentLog."""
    id = serializers.SerializerMethodField()
    payment_id = serializers.CharField(read_only=True)
    action = serializers.CharField(read_only=True)
    details = serializers.DictField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    
    def get_id(self, obj):
        return str(obj.id)


