#!/usr/bin/env python
"""
User Management Script
Helps you view and manage users in the database.
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from users.models import User

def list_users():
    """List all users."""
    users = User.objects.all()
    print(f"\n{'='*60}")
    print(f"Total Users: {users.count()}")
    print(f"{'='*60}\n")
    
    if users.exists():
        print(f"{'ID':<5} {'Email':<30} {'Name':<25} {'Role':<10} {'Active'}")
        print("-" * 80)
        for user in users:
            print(f"{user.id:<5} {user.email:<30} {user.full_name:<25} {user.role:<10} {user.is_active}")
    else:
        print("No users found in database.")
    print()

def create_admin(email, password, first_name="Admin", last_name="User"):
    """Create an admin user."""
    if User.objects.filter(email=email).exists():
        print(f"❌ User with email {email} already exists!")
        return False
    
    user = User.objects.create_user(
        email=email,
        password=password,
        first_name=first_name,
        last_name=last_name,
        role='ADMIN'
    )
    print(f"✅ Admin user created successfully!")
    print(f"   Email: {user.email}")
    print(f"   Role: {user.role}")
    return True

def make_admin(email):
    """Make an existing user an admin."""
    try:
        user = User.objects.get(email=email)
        user.role = 'ADMIN'
        user.save()
        print(f"✅ User {email} is now an ADMIN")
        return True
    except User.DoesNotExist:
        print(f"❌ User with email {email} not found!")
        return False

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python3 manage_users.py list                    # List all users")
        print("  python3 manage_users.py create-admin <email>   # Create admin user")
        print("  python3 manage_users.py make-admin <email>      # Make user admin")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == 'list':
        list_users()
    elif command == 'create-admin':
        if len(sys.argv) < 3:
            print("❌ Please provide email: python3 manage_users.py create-admin <email>")
            sys.exit(1)
        email = sys.argv[2]
        password = input("Enter password: ")
        create_admin(email, password)
    elif command == 'make-admin':
        if len(sys.argv) < 3:
            print("❌ Please provide email: python3 manage_users.py make-admin <email>")
            sys.exit(1)
        email = sys.argv[2]
        make_admin(email)
    else:
        print(f"❌ Unknown command: {command}")

