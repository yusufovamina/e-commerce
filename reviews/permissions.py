"""
Custom permissions for reviews app.
"""
from rest_framework import permissions


class IsOwnerOrAdmin(permissions.BasePermission):
    """Custom permission to only allow owners or admins to access."""
    
    def has_object_permission(self, request, view, obj):
        # Admins can access all reviews
        if request.user.role == 'ADMIN':
            return True
        
        # Users can only access their own reviews
        if hasattr(obj, 'user_id'):
            return obj.user_id == request.user.id
        
        return False


class IsAdminOrReadOnly(permissions.BasePermission):
    """Custom permission to only allow admins to edit."""
    
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.role == 'ADMIN'


