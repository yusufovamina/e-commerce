"""
URLs for user app.
"""
from django.urls import path
from .views import (
    register,
    login,
    refresh_token,
    UserProfileView,
    ChangePasswordView
)

app_name = 'users'

urlpatterns = [
    path('register/', register, name='register'),
    path('login/', login, name='login'),
    path('refresh/', refresh_token, name='refresh'),
    path('profile/', UserProfileView.as_view(), name='profile'),
    path('change-password/', ChangePasswordView.as_view(), name='change-password'),
]


