"""
URLs for reviews app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ReviewViewSet, product_rating

router = DefaultRouter()
router.register(r'', ReviewViewSet, basename='review')

app_name = 'reviews'

urlpatterns = [
    path('', include(router.urls)),
    path('product/<str:product_id>/rating/', product_rating, name='product-rating'),
]


