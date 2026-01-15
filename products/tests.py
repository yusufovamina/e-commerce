"""
Tests for products app.
"""
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth import get_user_model
from decimal import Decimal
from products.models import Product, Cart

User = get_user_model()


class ProductTestCase(TestCase):
    """Test product operations."""
    
    def setUp(self):
        self.client = APIClient()
        self.admin_user = User.objects.create_user(
            email='admin@example.com',
            password='admin123',
            first_name='Admin',
            last_name='User',
            role='ADMIN'
        )
        self.customer_user = User.objects.create_user(
            email='customer@example.com',
            password='customer123',
            first_name='Customer',
            last_name='User'
        )
    
    def test_create_product_as_admin(self):
        """Test creating a product as admin."""
        self.client.force_authenticate(user=self.admin_user)
        data = {
            'name': 'Test Product',
            'description': 'Test Description',
            'price': '99.99',
            'category': 'Electronics',
            'stock': 100,
        }
        response = self.client.post('/api/products/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    
    def test_create_product_as_customer(self):
        """Test that customers cannot create products."""
        self.client.force_authenticate(user=self.customer_user)
        data = {
            'name': 'Test Product',
            'description': 'Test Description',
            'price': '99.99',
            'category': 'Electronics',
            'stock': 100,
        }
        response = self.client.post('/api/products/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


class CartTestCase(TestCase):
    """Test cart operations."""
    
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            email='test@example.com',
            password='test123',
            first_name='Test',
            last_name='User'
        )
        self.product = Product(
            name='Test Product',
            description='Test Description',
            price=Decimal('99.99'),
            category='Electronics',
            stock=100
        )
        self.product.save()
        self.client.force_authenticate(user=self.user)
    
    def test_add_item_to_cart(self):
        """Test adding item to cart."""
        data = {
            'product_id': str(self.product.id),
            'quantity': 2,
        }
        response = self.client.post('/api/cart/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('items', response.data)
    
    def test_get_cart(self):
        """Test getting cart."""
        # First add an item
        data = {
            'product_id': str(self.product.id),
            'quantity': 1,
        }
        self.client.post('/api/cart/', data, format='json')
        
        # Then get cart
        response = self.client.get('/api/cart/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('items', response.data)


