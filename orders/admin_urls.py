"""
Admin dashboard URLs for orders app.
"""
from django.urls import path
from .views import admin_dashboard, sales_statistics, best_selling_products, revenue_analytics, user_analytics

app_name = 'admin_dashboard'

urlpatterns = [
    path('dashboard/', admin_dashboard, name='dashboard'),
    path('statistics/', sales_statistics, name='statistics'),
    path('best-selling/', best_selling_products, name='best-selling'),
    path('revenue/', revenue_analytics, name='revenue'),
    path('users/', user_analytics, name='user-analytics'),
]

