#!/usr/bin/env python
"""
Test MongoDB Atlas connection script.
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from django.conf import settings
import mongoengine

print("Testing MongoDB Atlas Connection...")
print(f"MongoDB Name: {settings.MONGODB_NAME}")
print(f"MongoDB Host: {settings.MONGODB_HOST}")

try:
    if settings.MONGODB_USERNAME and settings.MONGODB_PASSWORD:
        uri = f"mongodb+srv://{settings.MONGODB_USERNAME}:{settings.MONGODB_PASSWORD}@{settings.MONGODB_HOST}/{settings.MONGODB_NAME}?retryWrites=true&w=majority"
        print(f"Connecting to: mongodb+srv://{settings.MONGODB_USERNAME}:***@{settings.MONGODB_HOST}/{settings.MONGODB_NAME}")
    else:
        uri = f"mongodb://{settings.MONGODB_HOST}:{settings.MONGODB_PORT}/{settings.MONGODB_NAME}"
        print(f"Connecting to: {uri}")
    
    mongoengine.connect(
        db=settings.MONGODB_NAME,
        host=uri,
        alias='default'
    )
    
    # Test connection
    from products.models import Product
    count = Product.objects.count()
    print(f"✅ MongoDB connected successfully!")
    print(f"✅ Found {count} products in database")
    
except Exception as e:
    print(f"❌ MongoDB connection failed: {e}")
    print("\nPlease check:")
    print("1. Your .env file has correct MongoDB credentials")
    print("2. Your IP is whitelisted in MongoDB Atlas")
    print("3. Your MongoDB cluster is running")
    sys.exit(1)

