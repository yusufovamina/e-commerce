"""
Serializers for reviews app.
"""
from rest_framework import serializers
from .models import Review, ProductRating


class ReviewSerializer(serializers.Serializer):
    """Serializer for Review model."""
    id = serializers.SerializerMethodField()
    user_id = serializers.IntegerField(read_only=True)
    product_id = serializers.CharField()
    rating = serializers.IntegerField(min_value=1, max_value=5)
    title = serializers.CharField(max_length=200, required=False, allow_blank=True)
    comment = serializers.CharField(max_length=1000, required=False, allow_blank=True)
    is_verified_purchase = serializers.BooleanField(read_only=True)
    is_approved = serializers.BooleanField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    
    def get_id(self, obj):
        return str(obj.id)
    
    def create(self, validated_data):
        """Create a new review."""
        product_id = validated_data.pop('product_id')
        user_id = self.context['request'].user.id
        
        # Check if user has already reviewed this product
        from bson import ObjectId
        existing_review = Review.objects.filter(
            user_id=user_id,
            product_id=ObjectId(product_id)
        ).first()
        
        if existing_review:
            raise serializers.ValidationError(
                {'error': 'You have already reviewed this product.'}
            )
        
        # Check if user has purchased this product (for verified purchase)
        is_verified = check_user_purchased_product(user_id, product_id)
        
        review = Review(
            user_id=user_id,
            product_id=ObjectId(product_id),
            is_verified_purchase=is_verified,
            **validated_data
        )
        review.save()
        return review
    
    def update(self, instance, validated_data):
        """Update an existing review."""
        # Only allow updating title, comment, and rating
        for key, value in validated_data.items():
            if key in ['title', 'comment', 'rating']:
                setattr(instance, key, value)
        instance.save()
        return instance


class ProductRatingSerializer(serializers.Serializer):
    """Serializer for ProductRating model."""
    product_id = serializers.CharField(read_only=True)
    average_rating = serializers.FloatField(read_only=True)
    total_reviews = serializers.IntegerField(read_only=True)
    rating_distribution = serializers.DictField(read_only=True)
    last_updated = serializers.DateTimeField(read_only=True)


def check_user_purchased_product(user_id, product_id):
    """Check if user has purchased a product."""
    from orders.models import Order
    from bson import ObjectId
    
    # Get all completed orders for this user
    orders = Order.objects.filter(
        user_id=user_id,
        status__in=['paid', 'shipped', 'delivered']
    )
    
    # Check if any order contains this product
    for order in orders:
        for item in order.items:
            if str(item.product_id) == str(product_id):
                return True
    
    return False


