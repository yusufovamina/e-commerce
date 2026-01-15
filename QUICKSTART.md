# Quick Start Guide

## 🚀 Quick Setup (5 minutes)

### 1. Install Dependencies

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here-change-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# MongoDB Atlas Connection
MONGODB_NAME=ecommerce_db
MONGODB_HOST=your-cluster.mongodb.net
MONGODB_USERNAME=your-username
MONGODB_PASSWORD=your-password
MONGODB_PORT=27017

# JWT Settings
JWT_SECRET_KEY=your-jwt-secret-key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_LIFETIME=60
REFRESH_TOKEN_LIFETIME=1440
```

### 3. Run Migrations

```bash
python3 manage.py makemigrations
python3 manage.py migrate
```

### 4. Create Admin User

```bash
python3 manage.py createsuperuser
```

### 5. Start Server

```bash
python3 manage.py runserver
```

Visit:
- API: http://localhost:8000
- Swagger Docs: http://localhost:8000/swagger/
- Admin Panel: http://localhost:8000/admin/

## 📝 Example API Calls

### Register User

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123",
    "password2": "password123",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### Login

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'
```

### Create Product (Admin)

```bash
curl -X POST http://localhost:8000/api/products/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Laptop",
    "description": "High-performance laptop",
    "price": "999.99",
    "category": "Electronics",
    "stock": 50,
    "tags": ["laptop", "computer"]
  }'
```

### Add to Cart

```bash
curl -X POST http://localhost:8000/api/cart/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "product_id": "PRODUCT_ID",
    "quantity": 2
  }'
```

### Create Order

```bash
curl -X POST http://localhost:8000/api/orders/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "shipping_cost": "10.00"
  }'
```

## 🔑 Key Features

- ✅ JWT Authentication
- ✅ Role-based Access (Admin/Customer)
- ✅ Product Management with MongoDB
- ✅ Shopping Cart (per-user)
- ✅ Order Processing with Stock Management
- ✅ Payment Processing (Mock Gateway)
- ✅ Reviews & Ratings
- ✅ Admin Dashboard

## 🐛 Troubleshooting

### MongoDB Connection Error

- Verify your MongoDB Atlas credentials in `.env`
- Check network access in MongoDB Atlas (IP whitelist)
- Ensure MongoDB cluster is running

### Import Errors

- Make sure virtual environment is activated
- Run `pip install -r requirements.txt` again

### Migration Errors

- Run `python manage.py makemigrations` first
- Then `python manage.py migrate`

## 📚 Next Steps

1. Read the full [README.md](README.md) for detailed documentation
2. Explore API endpoints at `/swagger/`
3. Check test files for usage examples
4. Customize payment gateway integration

