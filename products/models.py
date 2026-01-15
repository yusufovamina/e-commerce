"""
Product models for e-commerce application.
"""
from mongoengine import Document, EmbeddedDocument, fields
from datetime import datetime
from decimal import Decimal


class Product(Document):
    """Product document in MongoDB."""
    name = fields.StringField(required=True, max_length=200)
    description = fields.StringField(required=True)
    price = fields.DecimalField(required=True, precision=2)
    discount_price = fields.DecimalField(precision=2, default=Decimal('0.00'))
    category = fields.StringField(required=True, max_length=100)
    tags = fields.ListField(fields.StringField(), default=list)
    stock = fields.IntField(required=True, default=0)
    images = fields.ListField(fields.URLField(), default=list)
    is_active = fields.BooleanField(default=True)
    is_deleted = fields.BooleanField(default=False)  # Soft delete
    created_at = fields.DateTimeField(default=datetime.utcnow)
    updated_at = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'products',
        'indexes': [
            'name',
            'category',
            'tags',
            'is_active',
            'is_deleted',
            ('name', 'description'),  # Text search index
            ('category', 'is_active', 'is_deleted'),  # Compound index
        ]
    }
    
    def __str__(self):
        return self.name
    
    @property
    def final_price(self):
        """Calculate final price after discount."""
        if self.discount_price and self.discount_price > 0:
            return self.discount_price
        return self.price
    
    @property
    def discount_percentage(self):
        """Calculate discount percentage."""
        if self.discount_price and self.discount_price > 0 and self.price > 0:
            return ((self.price - self.discount_price) / self.price) * 100
        return 0
    
    def save(self, *args, **kwargs):
        """Override save to update updated_at."""
        self.updated_at = datetime.utcnow()
        return super().save(*args, **kwargs)


class CartItem(EmbeddedDocument):
    """Embedded cart item document."""
    product_id = fields.ObjectIdField(required=True)
    product_name = fields.StringField(required=True)
    product_price = fields.DecimalField(required=True, precision=2)
    quantity = fields.IntField(required=True, min_value=1)
    added_at = fields.DateTimeField(default=datetime.utcnow)
    
    @property
    def subtotal(self):
        """Calculate subtotal for this item."""
        try:
            price = float(self.product_price) if hasattr(self.product_price, '__float__') else self.product_price
            return price * self.quantity
        except (TypeError, ValueError, AttributeError):
            return 0


class Cart(Document):
    """Cart document in MongoDB."""
    user_id = fields.IntField(required=True, unique=True)
    items = fields.ListField(fields.EmbeddedDocumentField(CartItem), default=list)
    created_at = fields.DateTimeField(default=datetime.utcnow)
    updated_at = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'carts',
        'indexes': ['user_id']
    }
    
    def __str__(self):
        return f"Cart for User ID: {self.user_id}"
    
    @property
    def total_items(self):
        """Get total number of items in cart."""
        try:
            return sum(item.quantity for item in self.items) if self.items else 0
        except (TypeError, AttributeError):
            return 0
    
    @property
    def total_price(self):
        """Calculate total price of cart."""
        try:
            return sum(item.subtotal for item in self.items) if self.items else 0
        except (TypeError, AttributeError):
            return 0
    
    def add_item(self, product, quantity=1):
        """Add item to cart."""
        # Check if product already exists in cart
        for item in self.items:
            if str(item.product_id) == str(product.id):
                item.quantity += quantity
                self.updated_at = datetime.utcnow()
                self.save()
                return item
        
        # Add new item
        cart_item = CartItem(
            product_id=product.id,
            product_name=product.name,
            product_price=product.final_price,
            quantity=quantity
        )
        self.items.append(cart_item)
        self.updated_at = datetime.utcnow()
        self.save()
        return cart_item
    
    def remove_item(self, product_id):
        """Remove item from cart."""
        self.items = [item for item in self.items if str(item.product_id) != str(product_id)]
        self.updated_at = datetime.utcnow()
        self.save()
    
    def update_item_quantity(self, product_id, quantity):
        """Update item quantity in cart."""
        if quantity <= 0:
            self.remove_item(product_id)
            return None
        
        for item in self.items:
            if str(item.product_id) == str(product_id):
                item.quantity = quantity
                self.updated_at = datetime.utcnow()
                self.save()
                return item
        return None
    
    def clear(self):
        """Clear all items from cart."""
        self.items = []
        self.updated_at = datetime.utcnow()
        self.save()


