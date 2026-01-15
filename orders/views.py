"""
Views for orders app.
"""
from rest_framework import status, generics, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from bson import ObjectId
from bson.errors import InvalidId
from decimal import Decimal
from pymongo import MongoClient
from django.conf import settings
from .models import Order, OrderItem
from .serializers import OrderSerializer, CreateOrderSerializer
from products.models import Cart, Product
from users.models import UserProfile
from .permissions import IsOwnerOrAdmin


class OrderViewSet(viewsets.ModelViewSet):
    """ViewSet for Order model."""
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    
    def get_queryset(self):
        """Get orders for the current user."""
        # Return empty queryset during schema generation
        if getattr(self.request, 'swagger_fake_view', False):
            return Order.objects.none()
        
        try:
            if self.request.user.role == 'ADMIN':
                return Order.objects.all()
            return Order.objects.filter(user_id=self.request.user.id)
        except Exception:
            return Order.objects.none()
    
    def get_serializer_class(self):
        if self.action == 'create':
            return CreateOrderSerializer
        return OrderSerializer
    
    def create(self, request, *args, **kwargs):
        """Create order from cart."""
        serializer = CreateOrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Get user's cart
        try:
            cart = Cart.objects.get(user_id=request.user.id)
        except Cart.DoesNotExist:
            return Response(
                {'error': 'Cart is empty.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not cart.items:
            return Response(
                {'error': 'Cart is empty.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Get shipping address
        shipping_address = None
        if serializer.validated_data.get('shipping_address'):
            shipping_address = serializer.validated_data['shipping_address']
        elif serializer.validated_data.get('shipping_address_id'):
            try:
                profile = UserProfile.objects.get(user_id=request.user.id)
                address_id = serializer.validated_data['shipping_address_id']
                # Find address in profile
                for addr in profile.addresses:
                    if str(addr.id) == address_id:
                        shipping_address = {
                            'street_address': addr.street_address,
                            'city': addr.city,
                            'state': addr.state,
                            'postal_code': addr.postal_code,
                            'country': addr.country,
                        }
                        break
                if not shipping_address:
                    return Response(
                        {'error': 'Shipping address not found.'},
                        status=status.HTTP_404_NOT_FOUND
                    )
            except UserProfile.DoesNotExist:
                return Response(
                    {'error': 'User profile not found.'},
                    status=status.HTTP_404_NOT_FOUND
                )
        else:
            # Get default address
            try:
                profile = UserProfile.objects.get(user_id=request.user.id)
                default_address = next((addr for addr in profile.addresses if addr.is_default), None)
                if not default_address:
                    return Response(
                        {'error': 'No shipping address provided.'},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                shipping_address = {
                    'street_address': default_address.street_address,
                    'city': default_address.city,
                    'state': default_address.state,
                    'postal_code': default_address.postal_code,
                    'country': default_address.country,
                }
            except UserProfile.DoesNotExist:
                return Response(
                    {'error': 'User profile not found. Please add a shipping address.'},
                    status=status.HTTP_404_NOT_FOUND
                )
        
        # Atomic operation: Check stock and create order
        try:
            # Connect to MongoDB for atomic operations
            from pymongo import MongoClient
            
            # Use MongoDB transaction for atomicity
            client = MongoClient(settings.MONGODB_CONNECTION_URI)
            db = client[settings.MONGODB_NAME]
            
            with client.start_session() as session:
                with session.start_transaction():
                    # Verify stock and create order items
                    order_items = []
                    subtotal = Decimal('0.00')
                    
                    for cart_item in cart.items:
                        try:
                            product = Product.objects.get(id=cart_item.product_id, is_deleted=False)
                        except Product.DoesNotExist:
                            session.abort_transaction()
                            return Response(
                                {'error': f'Product {cart_item.product_name} no longer available.'},
                                status=status.HTTP_400_BAD_REQUEST
                            )
                        
                        # Check stock
                        if product.stock < cart_item.quantity:
                            session.abort_transaction()
                            return Response(
                                {'error': f'Insufficient stock for {product.name}. Available: {product.stock}'},
                                status=status.HTTP_400_BAD_REQUEST
                            )
                        
                        # Reserve stock (decrease stock)
                        product.stock -= cart_item.quantity
                        product.save()
                        
                        # Create order item
                        order_item = OrderItem(
                            product_id=product.id,
                            product_name=product.name,
                            product_price=cart_item.product_price,
                            quantity=cart_item.quantity
                        )
                        order_items.append(order_item)
                        subtotal += order_item.subtotal
                    
                    # Calculate totals
                    shipping_cost = Decimal(str(serializer.validated_data.get('shipping_cost', 0)))
                    tax = subtotal * Decimal('0.10')  # 10% tax
                    total = subtotal + shipping_cost + tax
                    
                    # Create order
                    order = Order(
                        user_id=request.user.id,
                        order_number=Order.generate_order_number(),
                        items=order_items,
                        subtotal=subtotal,
                        shipping_cost=shipping_cost,
                        tax=tax,
                        total=total,
                        shipping_address=shipping_address,
                        status='pending'
                    )
                    order.save()
                    
                    # Clear cart
                    cart.clear()
                    
                    # Commit transaction
                    session.commit_transaction()
                    
                    return Response(
                        OrderSerializer(order).data,
                        status=status.HTTP_201_CREATED
                    )
        
        except Exception as e:
            return Response(
                {'error': f'Failed to create order: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    def update(self, request, *args, **kwargs):
        """Update order status (admin only)."""
        order = self.get_object()
        new_status = request.data.get('status')
        
        if not new_status:
            return Response(
                {'error': 'status field is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if new_status not in [choice[0] for choice in Order.ORDER_STATUS_CHOICES]:
            return Response(
                {'error': 'Invalid status.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Only allow status updates by admin
        if request.user.role != 'ADMIN':
            return Response(
                {'error': 'Only admins can update order status.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Handle cancellation - restore stock
        if new_status == 'cancelled' and order.status != 'cancelled':
            # Restore stock for cancelled items
            for item in order.items:
                try:
                    product = Product.objects.get(id=item.product_id)
                    product.stock += item.quantity
                    product.save()
                except Product.DoesNotExist:
                    pass  # Product may have been deleted
        
        order.update_status(new_status)
        return Response(OrderSerializer(order).data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def order_history(request):
    """Get user's order history."""
    orders = Order.objects.filter(user_id=request.user.id).order_by('-created_at')
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)


# Admin Dashboard Views
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_dashboard(request):
    """Admin dashboard overview."""
    if request.user.role != 'ADMIN':
        return Response(
            {'error': 'Admin access required.'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    try:
        from datetime import datetime, timedelta
        from decimal import Decimal
        
        # Today's stats
        today = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        today_orders = Order.objects.filter(created_at__gte=today)
        today_revenue = sum(order.total for order in today_orders if order.status != 'cancelled')
        today_count = today_orders.count()
        
        # This month's stats
        month_start = datetime.utcnow().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        month_orders = Order.objects.filter(created_at__gte=month_start)
        month_revenue = sum(order.total for order in month_orders if order.status != 'cancelled')
        month_count = month_orders.count()
        
        # Total stats
        total_orders = Order.objects.count()
        total_revenue = sum(order.total for order in Order.objects.all() if order.status != 'cancelled')
        
        # Pending orders
        pending_orders = Order.objects.filter(status='pending').count()
        
        return Response({
            'today': {
                'orders': today_count,
                'revenue': float(today_revenue),
            },
            'this_month': {
                'orders': month_count,
                'revenue': float(month_revenue),
            },
            'total': {
                'orders': total_orders,
                'revenue': float(total_revenue),
            },
            'pending_orders': pending_orders,
        })
    except Exception as e:
        return Response(
            {'error': f'Failed to fetch dashboard data: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def sales_statistics(request):
    """Sales statistics for admin."""
    if request.user.role != 'ADMIN':
        return Response(
            {'error': 'Admin access required.'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    try:
        from datetime import datetime, timedelta
        from collections import defaultdict
        from decimal import Decimal
        
        # Last 30 days
        thirty_days_ago = datetime.utcnow() - timedelta(days=30)
        orders = Order.objects.filter(created_at__gte=thirty_days_ago, status__ne='cancelled')
        
        # Group by date
        daily_stats = defaultdict(lambda: {'count': 0, 'revenue': Decimal('0.00')})
        for order in orders:
            date_key = order.created_at.date().isoformat()
            daily_stats[date_key]['count'] += 1
            daily_stats[date_key]['revenue'] += order.total
        
        # Convert to list
        stats = [
            {
                'date': date,
                'orders': data['count'],
                'revenue': float(data['revenue'])
            }
            for date, data in sorted(daily_stats.items())
        ]
        
        return Response(stats)
    except Exception as e:
        return Response(
            {'error': f'Failed to fetch statistics: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def best_selling_products(request):
    """Get best selling products."""
    if request.user.role != 'ADMIN':
        return Response(
            {'error': 'Admin access required.'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    from collections import defaultdict
    from products.models import Product
    
    # Get all completed orders
    orders = Order.objects.filter(status__in=['paid', 'shipped', 'delivered'])
    
    # Count product sales
    product_sales = defaultdict(lambda: {'quantity': 0, 'revenue': Decimal('0.00'), 'name': ''})
    
    for order in orders:
        for item in order.items:
            product_id = str(item.product_id)
            product_sales[product_id]['quantity'] += item.quantity
            product_sales[product_id]['revenue'] += item.subtotal
            product_sales[product_id]['name'] = item.product_name
    
    # Sort by quantity
    sorted_products = sorted(
        product_sales.items(),
        key=lambda x: x[1]['quantity'],
        reverse=True
    )[:10]  # Top 10
    
    result = [
        {
            'product_id': pid,
            'product_name': data['name'],
            'quantity_sold': data['quantity'],
            'revenue': float(data['revenue'])
        }
        for pid, data in sorted_products
    ]
    
    return Response(result)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def revenue_analytics(request):
    """Revenue analytics by day/month."""
    if request.user.role != 'ADMIN':
        return Response(
            {'error': 'Admin access required.'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    from datetime import datetime, timedelta
    from collections import defaultdict
    
    period = request.query_params.get('period', 'day')  # 'day' or 'month'
    
    if period == 'month':
        # Last 12 months
        twelve_months_ago = datetime.utcnow() - timedelta(days=365)
        orders = Order.objects.filter(created_at__gte=twelve_months_ago, status__ne='cancelled')
        
        monthly_stats = defaultdict(lambda: {'count': 0, 'revenue': Decimal('0.00')})
        for order in orders:
            month_key = order.created_at.strftime('%Y-%m')
            monthly_stats[month_key]['count'] += 1
            monthly_stats[month_key]['revenue'] += order.total
        
        stats = [
            {
                'period': month,
                'orders': data['count'],
                'revenue': float(data['revenue'])
            }
            for month, data in sorted(monthly_stats.items())
        ]
    else:
        # Last 30 days
        thirty_days_ago = datetime.utcnow() - timedelta(days=30)
        orders = Order.objects.filter(created_at__gte=thirty_days_ago, status__ne='cancelled')
        
        daily_stats = defaultdict(lambda: {'count': 0, 'revenue': Decimal('0.00')})
        for order in orders:
            date_key = order.created_at.date().isoformat()
            daily_stats[date_key]['count'] += 1
            daily_stats[date_key]['revenue'] += order.total
        
        stats = [
            {
                'period': date,
                'orders': data['count'],
                'revenue': float(data['revenue'])
            }
            for date, data in sorted(daily_stats.items())
        ]
    
    return Response(stats)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_analytics(request):
    """User analytics for admin."""
    if request.user.role != 'ADMIN':
        return Response(
            {'error': 'Admin access required.'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    from django.contrib.auth import get_user_model
    from collections import defaultdict
    
    User = get_user_model()
    
    # Total users
    total_users = User.objects.count()
    active_users = User.objects.filter(is_active=True).count()
    customers = User.objects.filter(role='CUSTOMER').count()
    admins = User.objects.filter(role='ADMIN').count()
    
    # Users with orders
    users_with_orders = set(Order.objects.values_list('user_id', flat=True))
    users_with_orders_count = len(users_with_orders)
    
    # Top customers by order count
    customer_orders = defaultdict(int)
    customer_revenue = defaultdict(lambda: Decimal('0.00'))
    
    for order in Order.objects.filter(status__ne='cancelled'):
        customer_orders[order.user_id] += 1
        customer_revenue[order.user_id] += order.total
    
    top_customers = sorted(
        customer_orders.items(),
        key=lambda x: x[1],
        reverse=True
    )[:10]
    
    top_customers_data = [
        {
            'user_id': uid,
            'order_count': count,
            'total_revenue': float(customer_revenue[uid])
        }
        for uid, count in top_customers
    ]
    
    return Response({
        'total_users': total_users,
        'active_users': active_users,
        'customers': customers,
        'admins': admins,
        'users_with_orders': users_with_orders_count,
        'top_customers': top_customers_data,
    })

