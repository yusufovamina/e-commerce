"""
Review models for e-commerce application.
"""
from mongoengine import Document, EmbeddedDocument, fields
from datetime import datetime
from bson import ObjectId


class Review(Document):
    """Review document in MongoDB."""
    RATING_CHOICES = [
        (1, '1 Star'),
        (2, '2 Stars'),
        (3, '3 Stars'),
        (4, '4 Stars'),
        (5, '5 Stars'),
    ]
    
    user_id = fields.IntField(required=True)
    product_id = fields.ObjectIdField(required=True)
    rating = fields.IntField(required=True, choices=[r[0] for r in RATING_CHOICES])
    title = fields.StringField(max_length=200)
    comment = fields.StringField(max_length=1000)
    is_verified_purchase = fields.BooleanField(default=False)  # Only purchased products
    is_approved = fields.BooleanField(default=True)  # Admin can moderate
    created_at = fields.DateTimeField(default=datetime.utcnow)
    updated_at = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'reviews',
        'indexes': [
            'user_id',
            'product_id',
            'rating',
            'is_approved',
            ('user_id', 'product_id'),  # Unique constraint: one review per user per product
            ('product_id', 'is_approved'),
        ]
    }
    
    def __str__(self):
        return f"Review by User {self.user_id} for Product {self.product_id} - {self.rating} stars"
    
    def save(self, *args, **kwargs):
        """Override save to update updated_at and product rating aggregation."""
        self.updated_at = datetime.utcnow()
        result = super().save(*args, **kwargs)
        
        # Update product rating aggregation
        update_product_rating(self.product_id)
        
        return result


class ProductRating(Document):
    """Product rating aggregation document."""
    product_id = fields.ObjectIdField(required=True, unique=True)
    average_rating = fields.FloatField(default=0.0)
    total_reviews = fields.IntField(default=0)
    rating_distribution = fields.DictField(default=dict)  # {1: count, 2: count, ...}
    last_updated = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'product_ratings',
        'indexes': ['product_id', 'average_rating']
    }
    
    def __str__(self):
        return f"Rating for Product {self.product_id}: {self.average_rating} ({self.total_reviews} reviews)"


def update_product_rating(product_id):
    """Update product rating aggregation."""
    # Get all approved reviews for this product
    reviews = Review.objects.filter(product_id=product_id, is_approved=True)
    
    if not reviews:
        # No reviews, set defaults
        ProductRating.objects.filter(product_id=product_id).delete()
        return
    
    # Calculate statistics
    total_reviews = reviews.count()
    total_rating = sum(review.rating for review in reviews)
    average_rating = total_rating / total_reviews if total_reviews > 0 else 0.0
    
    # Calculate rating distribution
    rating_distribution = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    for review in reviews:
        rating_distribution[review.rating] += 1
    
    # Update or create ProductRating
    product_rating, created = ProductRating.objects.get_or_create(product_id=product_id)
    product_rating.average_rating = round(average_rating, 2)
    product_rating.total_reviews = total_reviews
    product_rating.rating_distribution = rating_distribution
    product_rating.last_updated = datetime.utcnow()
    product_rating.save()

