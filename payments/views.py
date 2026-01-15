"""
Views for payments app.
"""
from rest_framework import status, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from bson import ObjectId
from bson.errors import InvalidId
from decimal import Decimal
import uuid
import time
from .models import Payment, PaymentLog
from .serializers import PaymentSerializer, CreatePaymentSerializer, PaymentLogSerializer
from orders.models import Order
from .permissions import IsOwnerOrAdmin


class PaymentViewSet(viewsets.ModelViewSet):
    """ViewSet for Payment model."""
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    
    def get_queryset(self):
        """Get payments for the current user."""
        # Return empty queryset during schema generation
        if getattr(self.request, 'swagger_fake_view', False):
            return Payment.objects.none()
        
        try:
            if self.request.user.role == 'ADMIN':
                return Payment.objects.all()
            return Payment.objects.filter(user_id=self.request.user.id)
        except Exception:
            return Payment.objects.none()
    
    def get_serializer_class(self):
        if self.action == 'create':
            return CreatePaymentSerializer
        return PaymentSerializer
    
    def create(self, request, *args, **kwargs):
        """Process payment for an order."""
        serializer = CreatePaymentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        order_id = serializer.validated_data['order_id']
        payment_method = serializer.validated_data.get('payment_method', 'credit_card')
        
        try:
            order = Order.objects.get(id=ObjectId(order_id))
        except (Order.DoesNotExist, InvalidId):
            return Response(
                {'error': 'Order not found.'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Check if order belongs to user
        if order.user_id != request.user.id and request.user.role != 'ADMIN':
            return Response(
                {'error': 'Order not found.'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Check if order is already paid
        if order.status == 'paid':
            return Response(
                {'error': 'Order is already paid.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Check idempotency - prevent duplicate payments
        idempotency_key = Payment.generate_idempotency_key(str(order.id), request.user.id)
        existing_payment = Payment.objects.filter(idempotency_key=idempotency_key).first()
        
        if existing_payment:
            if existing_payment.status == 'completed':
                return Response(
                    {'error': 'Payment already processed.'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            # Return existing payment if it's pending/processing
            return Response(
                PaymentSerializer(existing_payment).data,
                status=status.HTTP_200_OK
            )
        
        # Create payment
        payment_id = f"PAY-{int(time.time())}-{uuid.uuid4().hex[:8].upper()}"
        payment = Payment(
            order_id=order.id,
            user_id=request.user.id,
            payment_id=payment_id,
            idempotency_key=idempotency_key,
            amount=order.total,
            payment_method=payment_method,
            status='processing'
        )
        payment.save()
        
        # Log payment creation
        PaymentLog.objects.create(
            payment_id=payment_id,
            action='created',
            details={'order_id': str(order.id), 'amount': float(order.total)}
        )
        
        # Process payment (mock payment gateway)
        try:
            # Simulate payment processing
            success = mock_payment_gateway(
                amount=float(order.total),
                payment_method=payment_method,
                card_token=serializer.validated_data.get('card_token'),
                card_number=serializer.validated_data.get('card_number'),
            )
            
            if success:
                # Mark payment as completed
                gateway_transaction_id = f"TXN-{uuid.uuid4().hex[:16].upper()}"
                payment.mark_completed(
                    gateway_transaction_id=gateway_transaction_id,
                    gateway_response={'status': 'success', 'transaction_id': gateway_transaction_id}
                )
                
                # Update order status
                order.update_status('paid')
                order.payment_id = payment_id
                order.save()
                
                # Log payment completion
                PaymentLog.objects.create(
                    payment_id=payment_id,
                    action='completed',
                    details={'gateway_transaction_id': gateway_transaction_id}
                )
                
                return Response(
                    PaymentSerializer(payment).data,
                    status=status.HTTP_201_CREATED
                )
            else:
                # Mark payment as failed
                payment.mark_failed(
                    error_message='Payment gateway declined the transaction',
                    error_code='PAYMENT_DECLINED'
                )
                
                # Log payment failure
                PaymentLog.objects.create(
                    payment_id=payment_id,
                    action='failed',
                    details={'error': 'Payment gateway declined'}
                )
                
                return Response(
                    {'error': 'Payment failed. Please try again.'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        
        except Exception as e:
            payment.mark_failed(
                error_message=str(e),
                error_code='PAYMENT_ERROR'
            )
            
            PaymentLog.objects.create(
                payment_id=payment_id,
                action='failed',
                details={'error': str(e)}
            )
            
            return Response(
                {'error': f'Payment processing error: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


def mock_payment_gateway(amount, payment_method, card_token=None, card_number=None):
    """
    Mock payment gateway (simulates Stripe-like behavior).
    In production, replace with actual payment gateway integration.
    """
    import random
    
    # Simulate payment processing delay
    time.sleep(0.5)
    
    # Simulate 95% success rate (for testing)
    # In production, this would call actual payment gateway API
    success_rate = 0.95
    
    # Reject payments over $10000 (fraud check simulation)
    if amount > 10000:
        return False
    
    # Random success/failure based on success rate
    return random.random() < success_rate


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def payment_logs(request, payment_id):
    """Get payment logs for a payment."""
    try:
        payment = Payment.objects.get(payment_id=payment_id)
    except Payment.DoesNotExist:
        return Response(
            {'error': 'Payment not found.'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    # Check permissions
    if payment.user_id != request.user.id and request.user.role != 'ADMIN':
        return Response(
            {'error': 'Permission denied.'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    logs = PaymentLog.objects.filter(payment_id=payment_id).order_by('-created_at')
    serializer = PaymentLogSerializer(logs, many=True)
    return Response(serializer.data)

