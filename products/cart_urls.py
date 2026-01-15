"""
Cart URLs for products app.
"""
from django.urls import path
from .views import cart_view

app_name = 'cart'

urlpatterns = [
    path('', cart_view, name='cart'),
]


