"""
URLs for products app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, cart_view, categories_view

router = DefaultRouter()
router.register(r'', ProductViewSet, basename='product')

app_name = 'products'

urlpatterns = [
    path('categories/', categories_view, name='categories'),
    path('', include(router.urls)),
]

