"""
Custom permissions for payments app.
"""
from rest_framework import permissions


class IsOwnerOrAdmin(permissions.BasePermission):
    """Custom permission to only allow owners or admins to access."""
    
    def has_object_permission(self, request, view, obj):
        # Admins can access all payments
        if request.user.role == 'ADMIN':
            return True
        
        # Users can only access their own payments
        if hasattr(obj, 'user_id'):
            return obj.user_id == request.user.id
        
        return False


