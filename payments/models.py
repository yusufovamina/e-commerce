"""
Payment models for e-commerce application.
"""
from mongoengine import Document, fields
from datetime import datetime
from decimal import Decimal
import uuid


class Payment(Document):
    """Payment document in MongoDB."""
    PAYMENT_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    ]
    
    PAYMENT_METHOD_CHOICES = [
        ('credit_card', 'Credit Card'),
        ('debit_card', 'Debit Card'),
        ('paypal', 'PayPal'),
        ('stripe', 'Stripe'),
    ]
    
    order_id = fields.ObjectIdField(required=True)
    user_id = fields.IntField(required=True)
    payment_id = fields.StringField(required=True, unique=True)  # External payment ID
    idempotency_key = fields.StringField(required=True, unique=True)  # Prevent duplicate payments
    amount = fields.DecimalField(required=True, precision=2)
    currency = fields.StringField(default='USD', max_length=3)
    payment_method = fields.StringField(choices=PAYMENT_METHOD_CHOICES, default='credit_card')
    status = fields.StringField(choices=PAYMENT_STATUS_CHOICES, default='pending')
    
    # Payment gateway response
    gateway_response = fields.DictField(default=dict)
    gateway_transaction_id = fields.StringField()
    
    # Timestamps
    created_at = fields.DateTimeField(default=datetime.utcnow)
    updated_at = fields.DateTimeField(default=datetime.utcnow)
    completed_at = fields.DateTimeField()
    failed_at = fields.DateTimeField()
    
    # Error information
    error_message = fields.StringField()
    error_code = fields.StringField()
    
    meta = {
        'collection': 'payments',
        'indexes': [
            'order_id',
            'user_id',
            'payment_id',
            'idempotency_key',
            'status',
            ('user_id', 'status'),
            ('order_id', 'status'),
        ]
    }
    
    def __str__(self):
        return f"Payment {self.payment_id} - {self.status}"
    
    @staticmethod
    def generate_idempotency_key(order_id, user_id):
        """Generate idempotency key for payment."""
        return f"{order_id}_{user_id}_{uuid.uuid4().hex[:16]}"
    
    def mark_completed(self, gateway_transaction_id=None, gateway_response=None):
        """Mark payment as completed."""
        self.status = 'completed'
        self.completed_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        if gateway_transaction_id:
            self.gateway_transaction_id = gateway_transaction_id
        if gateway_response:
            self.gateway_response = gateway_response
        self.save()
    
    def mark_failed(self, error_message=None, error_code=None):
        """Mark payment as failed."""
        self.status = 'failed'
        self.failed_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        if error_message:
            self.error_message = error_message
        if error_code:
            self.error_code = error_code
        self.save()


class PaymentLog(Document):
    """Payment log for audit trail."""
    payment_id = fields.StringField(required=True)
    action = fields.StringField(required=True)  # created, processed, completed, failed, refunded
    details = fields.DictField(default=dict)
    created_at = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'payment_logs',
        'indexes': ['payment_id', 'created_at']
    }
    
    def __str__(self):
        return f"PaymentLog {self.payment_id} - {self.action}"


