# User Model Database Guide

## 📍 Where is the User Model Stored?

The **User model is stored in SQLite** (Django's default database), **NOT in MongoDB**.

### Database Structure

- **SQLite (db.sqlite3)**: 
  - User accounts (Django User model)
  - Django admin data
  - Sessions
  - Permissions

- **MongoDB Atlas**: 
  - Products
  - Carts
  - Orders
  - Payments
  - Reviews
  - User Profiles (with addresses)

## 🔍 How to View Users

### Method 1: Django Admin Panel (Easiest)

1. **Create superuser** (if you haven't):
   ```bash
   python3 manage.py createsuperuser
   ```

2. **Start server:**
   ```bash
   python3 manage.py runserver
   ```

3. **Access admin:**
   - Go to: http://localhost:8000/admin
   - Login with superuser credentials
   - Click "Users" to see all users

### Method 2: Django Shell

```bash
source venv/bin/activate
python3 manage.py shell
```

Then in the shell:
```python
from users.models import User

# List all users
users = User.objects.all()
for user in users:
    print(f"{user.email} - {user.role} - {user.full_name}")

# Find specific user
user = User.objects.get(email='user@example.com')
print(user.role)

# Make user admin
user.role = 'ADMIN'
user.save()
```

### Method 3: Management Script

```bash
# List all users
python3 manage_users.py list

# Create admin user
python3 manage_users.py create-admin admin@example.com

# Make existing user admin
python3 manage_users.py make-admin user@example.com
```

### Method 4: SQLite Browser

1. Install DB Browser for SQLite (optional)
2. Open `db.sqlite3` file
3. Browse `users_user` table

## 🛠️ Common Tasks

### Create Admin User

**Option A: Via Script**
```bash
python3 manage_users.py create-admin admin@example.com
```

**Option B: Via Django Shell**
```bash
python3 manage.py shell
```
```python
from users.models import User
user = User.objects.create_user(
    email='admin@example.com',
    password='admin123',
    first_name='Admin',
    last_name='User',
    role='ADMIN'
)
```

**Option C: Via Django Admin**
1. Go to http://localhost:8000/admin
2. Click "Users" → "Add User"
3. Fill in details
4. Set role to ADMIN

### Make Existing User Admin

```bash
python3 manage_users.py make-admin user@example.com
```

Or in Django shell:
```python
from users.models import User
user = User.objects.get(email='user@example.com')
user.role = 'ADMIN'
user.save()
```

### Check User Role

```bash
python3 manage_users.py list
```

## 🔐 User Model Fields

The User model has these fields:
- `id` - Primary key
- `email` - Unique email (username)
- `password` - Hashed password
- `first_name` - First name
- `last_name` - Last name
- `phone_number` - Optional phone
- `role` - 'ADMIN' or 'CUSTOMER'
- `is_active` - Account status
- `is_staff` - Staff status
- `date_joined` - Registration date

## 📊 User Data Location

| Data Type | Database | Location |
|-----------|----------|----------|
| User Accounts | SQLite | `users_user` table |
| User Profiles | MongoDB | `user_profiles` collection |
| Addresses | MongoDB | Embedded in `user_profiles` |
| Products | MongoDB | `products` collection |
| Orders | MongoDB | `orders` collection |

## 🐛 Troubleshooting

### "No users found"
- Check if migrations ran: `python3 manage.py showmigrations users`
- Check if you registered any users via API
- Try creating a user via registration endpoint

### "Can't access admin"
- Create superuser: `python3 manage.py createsuperuser`
- Make sure user has `is_staff=True` and `is_superuser=True`

### "User not admin"
- Use `manage_users.py make-admin <email>`
- Or update in Django admin panel

## ✅ Quick Check

Run this to see all users:
```bash
python3 manage_users.py list
```

This will show:
- User ID
- Email
- Name
- Role (ADMIN/CUSTOMER)
- Active status

