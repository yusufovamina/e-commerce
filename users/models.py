"""
User models for e-commerce application.
"""
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.core.validators import RegexValidator
from mongoengine import Document, EmbeddedDocument, fields
from datetime import datetime


class UserManager(BaseUserManager):
    """Custom user manager."""
    
    def create_user(self, email, password=None, **extra_fields):
        """Create and save a regular user."""
        if not email:
            raise ValueError('The Email field must be set')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, password=None, **extra_fields):
        """Create and save a superuser."""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', 'ADMIN')
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        
        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    """Custom user model."""
    
    ROLE_CHOICES = [
        ('ADMIN', 'Admin'),
        ('CUSTOMER', 'Customer'),
    ]
    
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message="Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed."
    )
    phone_number = models.CharField(validators=[phone_regex], max_length=17, blank=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='CUSTOMER')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    objects = UserManager()
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']
    
    class Meta:
        db_table = 'users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    
    def __str__(self):
        return self.email
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


# MongoDB Models for User Addresses
class Address(EmbeddedDocument):
    """Embedded address document for users."""
    street_address = fields.StringField(required=True, max_length=200)
    city = fields.StringField(required=True, max_length=100)
    state = fields.StringField(required=True, max_length=100)
    postal_code = fields.StringField(required=True, max_length=20)
    country = fields.StringField(required=True, max_length=100, default='USA')
    is_default = fields.BooleanField(default=False)
    address_type = fields.StringField(choices=['HOME', 'WORK', 'OTHER'], default='HOME')
    created_at = fields.DateTimeField(default=datetime.utcnow)
    
    def __str__(self):
        return f"{self.street_address}, {self.city}, {self.state} {self.postal_code}"


class UserProfile(Document):
    """User profile document in MongoDB."""
    user_id = fields.IntField(required=True, unique=True)
    addresses = fields.ListField(fields.EmbeddedDocumentField(Address), default=list)
    avatar_url = fields.URLField()
    bio = fields.StringField(max_length=500)
    preferences = fields.DictField(default=dict)
    created_at = fields.DateTimeField(default=datetime.utcnow)
    updated_at = fields.DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'user_profiles',
        'indexes': ['user_id']
    }
    
    def __str__(self):
        return f"Profile for User ID: {self.user_id}"


