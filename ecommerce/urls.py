"""
URL configuration for ecommerce project.
"""
from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
   openapi.Info(
      title="E-Commerce API",
      default_version='v1',
      description="""
      Production-ready e-commerce backend API built with Django REST Framework and MongoDB Atlas.
      
      ## Features
      - JWT Authentication
      - User Management with Roles (Admin/Customer)
      - Product Management
      - Shopping Cart
      - Order Processing
      - Payment Processing
      - Reviews & Ratings
      - Admin Dashboard
      
      ## Authentication
      Most endpoints require JWT authentication. Get your token by:
      1. Register: POST /api/auth/register/
      2. Login: POST /api/auth/login/
      3. Use the token in Authorization header: Bearer <your_token>
      
      ## Quick Start
      1. Register a new user
      2. Login to get access token
      3. Browse products (no auth required)
      4. Add items to cart (auth required)
      5. Create order from cart
      6. Process payment
      """,
      terms_of_service="https://www.google.com/policies/terms/",
      contact=openapi.Contact(email="contact@ecommerce.local"),
      license=openapi.License(name="BSD License"),
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # API Documentation
    re_path(r'^swagger(?P<format>\.json|\.yaml)$', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    
    # API Routes
    path('api/auth/', include('users.urls')),
    path('api/products/', include('products.urls')),
    path('api/cart/', include('products.cart_urls')),
    path('api/orders/', include('orders.urls')),
    path('api/payments/', include('payments.urls')),
    path('api/reviews/', include('reviews.urls')),
    path('api/admin/', include('orders.admin_urls')),  # Admin dashboard
]

