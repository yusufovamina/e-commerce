"""
Order models for e-commerce application.
"""
from mongoengine import Document, EmbeddedDocument, fields
from datetime import datetime
from decimal import Decimal
from bson import ObjectId


class OrderItem(EmbeddedDocument):
    """Embedded order item document (snapshot of product at order time)."""
    product_id = fields.ObjectIdField(required=True)
    product_name = fields.StringField(required=True)
    product_price = fields.DecimalField(required=True, precision=2)
    quantity = fields.IntField(required=True, min_value=1)
    
    @property
    def subtotal(self):
        """Calculate subtotal for this item."""
        return self.product_price * self.quantity


class Order(Document):
    """Order document in MongoDB."""
    ORDER_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    
    user_id = fields.IntField(required=True)
    order_number = fields.StringField(required=True, unique=True)
    items = fields.ListField(fields.EmbeddedDocumentField(OrderItem), required=True)
    status = fields.StringField(choices=ORDER_STATUS_CHOICES, default='pending')
    subtotal = fields.DecimalField(required=True, precision=2)
    shipping_cost = fields.DecimalField(precision=2, default=Decimal('0.00'))
    tax = fields.DecimalField(precision=2, default=Decimal('0.00'))
    total = fields.DecimalField(required=True, precision=2)
    
    # Shipping address (snapshot at order time)
    shipping_address = fields.DictField(required=True)
    
    # Payment reference
    payment_id = fields.StringField()
    
    # Timestamps
    created_at = fields.DateTimeField(default=datetime.utcnow)
    updated_at = fields.DateTimeField(default=datetime.utcnow)
    paid_at = fields.DateTimeField()
    shipped_at = fields.DateTimeField()
    delivered_at = fields.DateTimeField()
    cancelled_at = fields.DateTimeField()
    
    meta = {
        'collection': 'orders',
        'indexes': [
            'user_id',
            'order_number',
            'status',
            'created_at',
            ('user_id', 'status'),
            ('status', 'created_at'),
        ]
    }
    
    def __str__(self):
        return f"Order {self.order_number}"
    
    def update_status(self, new_status, commit=True):
        """Update order status with timestamp."""
        self.status = new_status
        self.updated_at = datetime.utcnow()
        
        if new_status == 'paid' and not self.paid_at:
            self.paid_at = datetime.utcnow()
        elif new_status == 'shipped' and not self.shipped_at:
            self.shipped_at = datetime.utcnow()
        elif new_status == 'delivered' and not self.delivered_at:
            self.delivered_at = datetime.utcnow()
        elif new_status == 'cancelled' and not self.cancelled_at:
            self.cancelled_at = datetime.utcnow()
        
        if commit:
            self.save()
    
    @staticmethod
    def generate_order_number():
        """Generate unique order number."""
        import random
        import string
        timestamp = datetime.utcnow().strftime('%Y%m%d%H%M%S')
        random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        return f"ORD-{timestamp}-{random_str}"


