"""
Views for products app.
"""
from rest_framework import status, generics, viewsets
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.filters import SearchFilter, OrderingFilter
from bson import ObjectId
from bson.errors import InvalidId
from .models import Product, Cart, CartItem
from .serializers import ProductSerializer, CartSerializer, CartItemSerializer
from .permissions import IsAdminOrReadOnly
from .constants import PRODUCT_CATEGORIES
from users.permissions import IsAdminOrReadOnly as IsAdmin


class ProductViewSet(viewsets.ModelViewSet):
    """ViewSet for Product model."""
    serializer_class = ProductSerializer
    filter_backends = [SearchFilter, OrderingFilter]  # Removed DjangoFilterBackend for mongoengine compatibility
    search_fields = ['name', 'description', 'tags']
    ordering_fields = ['created_at', 'price', 'name']
    ordering = ['-created_at']
    permission_classes = [IsAdminOrReadOnly]
    
    def get_queryset(self):
        """Get queryset with filtering."""
        # Return empty queryset during schema generation to avoid MongoDB connection issues
        if getattr(self.request, 'swagger_fake_view', False):
            return Product.objects.none()
        
        try:
            # Start with base queryset
            queryset = Product.objects.filter(is_deleted=False)
            
            # Admin can see inactive products
            if not (self.request.user.is_authenticated and self.request.user.role == 'ADMIN'):
                queryset = queryset.filter(is_active=True)
            
            # Category filter (manual filtering since django_filters doesn't work with mongoengine)
            category = self.request.query_params.get('category', None)
            if category:
                queryset = queryset.filter(category=category)
            
            # Price range filter
            min_price = self.request.query_params.get('min_price', None)
            max_price = self.request.query_params.get('max_price', None)
            if min_price:
                queryset = queryset.filter(price__gte=float(min_price))
            if max_price:
                queryset = queryset.filter(price__lte=float(max_price))
            
            # Tags filter
            tags = self.request.query_params.getlist('tags', None)
            if tags:
                queryset = queryset.filter(tags__in=tags)
            
            # In stock filter
            in_stock = self.request.query_params.get('in_stock', None)
            if in_stock and in_stock.lower() == 'true':
                queryset = queryset.filter(stock__gt=0)
            
            return queryset
        except Exception:
            # Return empty queryset if MongoDB connection fails
            return Product.objects.none()
    
    def get_permissions(self):
        """Set permissions based on action."""
        if self.action in ['list', 'retrieve']:
            permission_classes = [AllowAny]
        else:
            permission_classes = [IsAdmin]
        return [permission() for permission in permission_classes]
    
    def destroy(self, request, *args, **kwargs):
        """Soft delete product."""
        product = self.get_object()
        product.is_deleted = True
        product.is_active = False
        product.save()
        return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def cart_view(request):
    """Cart operations."""
    try:
        # mongoengine doesn't have get_or_create, so we do it manually
        cart = Cart.objects(user_id=request.user.id).first()
        if not cart:
            cart = Cart(user_id=request.user.id)
            cart.save()
    except Exception as e:
        from django.conf import settings
        error_msg = {'error': f'Failed to access cart: {str(e)}'}
        if settings.DEBUG:
            import traceback
            error_msg['traceback'] = traceback.format_exc()
        return Response(error_msg, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    if request.method == 'GET':
        try:
            serializer = CartSerializer(cart)
            return Response(serializer.data)
        except Exception as e:
            from django.conf import settings
            error_msg = {'error': f'Failed to serialize cart: {str(e)}'}
            if settings.DEBUG:
                import traceback
                error_msg['traceback'] = traceback.format_exc()
            return Response(error_msg, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    elif request.method == 'POST':
        # Add item to cart
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity', 1))
        
        if not product_id:
            return Response(
                {'error': 'product_id is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            product = Product.objects.get(id=ObjectId(product_id), is_deleted=False, is_active=True)
        except (Product.DoesNotExist, InvalidId):
            return Response(
                {'error': 'Product not found.'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Check stock
        if product.stock < quantity:
            return Response(
                {'error': f'Insufficient stock. Available: {product.stock}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        cart.add_item(product, quantity)
        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        # Update item quantity
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity', 1))
        
        if not product_id:
            return Response(
                {'error': 'product_id is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            product = Product.objects.get(id=ObjectId(product_id), is_deleted=False, is_active=True)
        except (Product.DoesNotExist, InvalidId):
            return Response(
                {'error': 'Product not found.'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Check stock
        if product.stock < quantity:
            return Response(
                {'error': f'Insufficient stock. Available: {product.stock}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        cart.update_item_quantity(product_id, quantity)
        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'DELETE':
        # Remove item from cart or clear cart
        product_id = request.data.get('product_id')
        
        if product_id:
            cart.remove_item(product_id)
        else:
            cart.clear()
        
        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])
def categories_view(request):
    """Get list of available product categories."""
    return Response({'categories': PRODUCT_CATEGORIES})

