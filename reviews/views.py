"""
Views for reviews app.
"""
from rest_framework import status, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from bson import ObjectId
from bson.errors import InvalidId
from .models import Review, ProductRating
from .serializers import ReviewSerializer, ProductRatingSerializer
from .permissions import IsOwnerOrAdmin, IsAdminOrReadOnly


class ReviewViewSet(viewsets.ModelViewSet):
    """ViewSet for Review model."""
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Get reviews based on filters."""
        # Return empty queryset during schema generation
        if getattr(self.request, 'swagger_fake_view', False):
            return Review.objects.none()
        
        try:
            queryset = Review.objects.filter(is_approved=True)
            
            # Filter by product
            product_id = self.request.query_params.get('product_id', None)
            if product_id:
                try:
                    queryset = queryset.filter(product_id=ObjectId(product_id))
                except InvalidId:
                    queryset = Review.objects.none()
            
            # Filter by user
            user_id = self.request.query_params.get('user_id', None)
            if user_id:
                queryset = queryset.filter(user_id=int(user_id))
            
            return queryset.order_by('-created_at')
        except Exception:
            return Review.objects.none()
    
    def get_permissions(self):
        """Set permissions based on action."""
        if self.action in ['list', 'retrieve']:
            permission_classes = [AllowAny]
        elif self.action == 'destroy':
            permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]
    
    def get_serializer_context(self):
        """Add request to serializer context."""
        context = super().get_serializer_context()
        context['request'] = self.request
        return context
    
    def create(self, request, *args, **kwargs):
        """Create a new review."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Check if user has purchased the product
        product_id = serializer.validated_data.get('product_id')
        user_id = request.user.id
        
        from orders.models import Order
        has_purchased = False
        
        orders = Order.objects.filter(
            user_id=user_id,
            status__in=['paid', 'shipped', 'delivered']
        )
        
        for order in orders:
            for item in order.items:
                if str(item.product_id) == str(product_id):
                    has_purchased = True
                    break
            if has_purchased:
                break
        
        if not has_purchased:
            return Response(
                {'error': 'You can only review products you have purchased.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    def update(self, request, *args, **kwargs):
        """Update a review (only owner can update)."""
        review = self.get_object()
        
        # Check if user owns this review
        if review.user_id != request.user.id:
            return Response(
                {'error': 'You can only update your own reviews.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        return super().update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """Delete a review."""
        review = self.get_object()
        
        # Check permissions
        if review.user_id != request.user.id and request.user.role != 'ADMIN':
            return Response(
                {'error': 'Permission denied.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        product_id = review.product_id
        review.delete()
        
        # Update product rating aggregation
        from .models import update_product_rating
        update_product_rating(product_id)
        
        return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['GET'])
@permission_classes([AllowAny])
def product_rating(request, product_id):
    """Get product rating aggregation."""
    try:
        product_rating = ProductRating.objects.get(product_id=ObjectId(product_id))
        serializer = ProductRatingSerializer(product_rating)
        return Response(serializer.data)
    except (ProductRating.DoesNotExist, InvalidId):
        return Response(
            {
                'product_id': product_id,
                'average_rating': 0.0,
                'total_reviews': 0,
                'rating_distribution': {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
            },
            status=status.HTTP_200_OK
        )

