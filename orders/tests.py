"""
Tests for orders app.
"""
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth import get_user_model
from decimal import Decimal
from products.models import Product, Cart, CartItem
from orders.models import Order
from users.models import UserProfile, Address

User = get_user_model()


class OrderTestCase(TestCase):
    """Test order operations."""
    
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            email='test@example.com',
            password='test123',
            first_name='Test',
            last_name='User'
        )
        
        # Create product
        self.product = Product(
            name='Test Product',
            description='Test Description',
            price=Decimal('99.99'),
            category='Electronics',
            stock=100
        )
        self.product.save()
        
        # Create cart with item
        self.cart = Cart(user_id=self.user.id)
        self.cart.add_item(self.product, quantity=2)
        
        # Create user profile with address
        self.profile = UserProfile(user_id=self.user.id)
        address = Address(
            street_address='123 Test St',
            city='Test City',
            state='Test State',
            postal_code='12345',
            country='USA',
            is_default=True
        )
        self.profile.addresses.append(address)
        self.profile.save()
        
        self.client.force_authenticate(user=self.user)
    
    def test_create_order_from_cart(self):
        """Test creating order from cart."""
        data = {
            'shipping_cost': '10.00',
        }
        response = self.client.post('/api/orders/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('order_number', response.data)
        self.assertEqual(response.data['status'], 'pending')
    
    def test_create_order_empty_cart(self):
        """Test creating order with empty cart."""
        # Clear cart
        self.cart.clear()
        
        data = {
            'shipping_cost': '10.00',
        }
        response = self.client.post('/api/orders/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


