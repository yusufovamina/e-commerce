# E-Commerce Backend API

A production-ready e-commerce backend built with Django, Django REST Framework, and MongoDB Atlas.

## 🏗️ Architecture

```
e-commerce/
├── ecommerce/              # Main Django project
│   ├── settings.py        # Django settings with MongoDB config
│   ├── urls.py           # Main URL routing
│   └── wsgi.py           # WSGI configuration
├── users/                 # User management app
│   ├── models.py         # Custom user model + MongoDB UserProfile
│   ├── views.py          # Auth endpoints (register, login, profile)
│   └── serializers.py    # User serializers
├── products/              # Products & Cart app
│   ├── models.py         # Product & Cart MongoDB models
│   ├── views.py          # Product CRUD & Cart operations
│   └── serializers.py    # Product & Cart serializers
├── orders/                # Order management app
│   ├── models.py         # Order MongoDB model
│   ├── views.py          # Order creation & status management
│   └── admin_urls.py     # Admin dashboard endpoints
├── payments/              # Payment processing app
│   ├── models.py         # Payment & PaymentLog models
│   ├── views.py          # Payment processing with idempotency
│   └── serializers.py    # Payment serializers
└── reviews/               # Reviews & Ratings app
    ├── models.py         # Review & ProductRating models
    ├── views.py          # Review CRUD & rating aggregation
    └── serializers.py    # Review serializers
```

## 🚀 Tech Stack

- **Django 4.2.7** - Web framework
- **Django REST Framework 3.14.0** - REST API framework
- **MongoDB Atlas** - NoSQL database
- **mongoengine 0.27.0** - MongoDB ODM
- **JWT Authentication** - Token-based auth
- **Python 3.11** - Programming language
- **Docker** - Containerization (optional)

## 📋 Prerequisites

- Python 3.11+
- MongoDB Atlas account (or local MongoDB)
- pip (Python package manager)

## 🔧 Setup Instructions

### 1. Clone and Navigate

```bash
cd e-commerce
```

### 2. Create Virtual Environment

```bash
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` with your MongoDB Atlas credentials:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

MONGODB_NAME=ecommerce_db
MONGODB_HOST=your-cluster.mongodb.net
MONGODB_USERNAME=your-username
MONGODB_PASSWORD=your-password
MONGODB_PORT=27017

JWT_SECRET_KEY=your-jwt-secret-key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_LIFETIME=60
REFRESH_TOKEN_LIFETIME=1440
```

### 5. Run Migrations (for Django admin)

```bash
python3 manage.py makemigrations
python3 manage.py migrate
```

### 6. Create Superuser

```bash
python3 manage.py createsuperuser
```

### 7. Run Development Server

```bash
python3 manage.py runserver
```

The API will be available at `http://localhost:8000`

### 8. Access API Documentation

- Swagger UI: `http://localhost:8000/swagger/`
- ReDoc: `http://localhost:8000/redoc/`

## 🐳 Docker Setup (Optional)

```bash
# Build and run with Docker Compose
docker-compose up --build

# Run in background
docker-compose up -d
```

## 📊 MongoDB Schema

### Collections

#### `products`
```json
{
  "_id": ObjectId,
  "name": "Product Name",
  "description": "Product description",
  "price": 99.99,
  "discount_price": 79.99,
  "category": "Electronics",
  "tags": ["tag1", "tag2"],
  "stock": 100,
  "images": ["https://..."],
  "is_active": true,
  "is_deleted": false,
  "created_at": ISODate,
  "updated_at": ISODate
}
```

#### `carts`
```json
{
  "_id": ObjectId,
  "user_id": 1,
  "items": [
    {
      "product_id": ObjectId,
      "product_name": "Product Name",
      "product_price": 99.99,
      "quantity": 2,
      "added_at": ISODate
    }
  ],
  "created_at": ISODate,
  "updated_at": ISODate
}
```

#### `orders`
```json
{
  "_id": ObjectId,
  "user_id": 1,
  "order_number": "ORD-20240101120000-ABC123",
  "items": [
    {
      "product_id": ObjectId,
      "product_name": "Product Name",
      "product_price": 99.99,
      "quantity": 2
    }
  ],
  "status": "pending",
  "subtotal": 199.98,
  "shipping_cost": 10.00,
  "tax": 20.00,
  "total": 229.98,
  "shipping_address": {...},
  "payment_id": "PAY-...",
  "created_at": ISODate,
  "updated_at": ISODate
}
```

#### `payments`
```json
{
  "_id": ObjectId,
  "order_id": ObjectId,
  "user_id": 1,
  "payment_id": "PAY-...",
  "idempotency_key": "...",
  "amount": 229.98,
  "currency": "USD",
  "payment_method": "credit_card",
  "status": "completed",
  "gateway_transaction_id": "TXN-...",
  "created_at": ISODate,
  "completed_at": ISODate
}
```

#### `reviews`
```json
{
  "_id": ObjectId,
  "user_id": 1,
  "product_id": ObjectId,
  "rating": 5,
  "title": "Great product!",
  "comment": "Very satisfied...",
  "is_verified_purchase": true,
  "is_approved": true,
  "created_at": ISODate
}
```

#### `product_ratings`
```json
{
  "_id": ObjectId,
  "product_id": ObjectId,
  "average_rating": 4.5,
  "total_reviews": 10,
  "rating_distribution": {
    "1": 0,
    "2": 1,
    "3": 2,
    "4": 3,
    "5": 4
  },
  "last_updated": ISODate
}
```

## 🔌 API Endpoints

### Authentication (`/api/auth/`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/auth/register/` | Register new user | No |
| POST | `/api/auth/login/` | Login user | No |
| POST | `/api/auth/refresh/` | Refresh JWT token | No |
| GET | `/api/auth/profile/` | Get user profile | Yes |
| PUT | `/api/auth/profile/` | Update user profile | Yes |
| POST | `/api/auth/change-password/` | Change password | Yes |

### Products (`/api/products/`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/products/` | List products (with filters) | No |
| GET | `/api/products/{id}/` | Get product details | No |
| POST | `/api/products/` | Create product | Admin |
| PUT | `/api/products/{id}/` | Update product | Admin |
| DELETE | `/api/products/{id}/` | Delete product (soft) | Admin |

**Query Parameters:**
- `category` - Filter by category
- `tags` - Filter by tags
- `min_price` / `max_price` - Price range
- `in_stock` - Filter in-stock products
- `search` - Full-text search
- `ordering` - Sort by field

### Cart (`/api/cart/`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/cart/` | Get user's cart | Yes |
| POST | `/api/cart/` | Add item to cart | Yes |
| PUT | `/api/cart/` | Update item quantity | Yes |
| DELETE | `/api/cart/` | Remove item or clear cart | Yes |

**Request Body for POST/PUT:**
```json
{
  "product_id": "product_object_id",
  "quantity": 2
}
```

**Request Body for DELETE:**
```json
{
  "product_id": "product_object_id"  // Optional: omit to clear entire cart
}
```

### Orders (`/api/orders/`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/orders/` | List user's orders | Yes |
| GET | `/api/orders/{id}/` | Get order details | Yes |
| POST | `/api/orders/` | Create order from cart | Yes |
| PUT | `/api/orders/{id}/` | Update order status | Admin |
| GET | `/api/orders/history/` | Get order history | Yes |

### Payments (`/api/payments/`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/payments/` | List user's payments | Yes |
| GET | `/api/payments/{id}/` | Get payment details | Yes |
| POST | `/api/payments/` | Process payment | Yes |
| GET | `/api/payments/{payment_id}/logs/` | Get payment logs | Yes |

### Reviews (`/api/reviews/`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/reviews/` | List reviews | No |
| GET | `/api/reviews/{id}/` | Get review details | No |
| POST | `/api/reviews/` | Create review | Yes |
| PUT | `/api/reviews/{id}/` | Update review | Owner |
| DELETE | `/api/reviews/{id}/` | Delete review | Owner/Admin |
| GET | `/api/reviews/product/{product_id}/rating/` | Get product rating | No |

### Admin Dashboard (`/api/admin/`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/admin/dashboard/` | Dashboard overview | Admin |
| GET | `/api/admin/statistics/` | Sales statistics | Admin |
| GET | `/api/admin/best-selling/` | Best selling products | Admin |
| GET | `/api/admin/revenue/` | Revenue analytics | Admin |
| GET | `/api/admin/users/` | User analytics | Admin |

## 🔐 Security Features

- **JWT Authentication** - Secure token-based authentication
- **Role-Based Access Control** - ADMIN and CUSTOMER roles
- **Input Validation** - Comprehensive validation on all endpoints
- **Rate Limiting** - Ready for rate limiting (configured in settings)
- **Secure MongoDB Connection** - Encrypted connection to MongoDB Atlas
- **Idempotency Keys** - Prevent duplicate payments
- **Soft Deletes** - Products are soft-deleted, not permanently removed

## 🧪 Testing

Run tests using pytest:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=.

# Run specific app tests
pytest users/tests.py
pytest products/tests.py
pytest orders/tests.py
```

## 📝 Key Features

### User System
- ✅ Custom user model with email authentication
- ✅ JWT token-based authentication
- ✅ Role-based permissions (ADMIN, CUSTOMER)
- ✅ User profile with multiple addresses
- ✅ Password change functionality

### Product System
- ✅ Full CRUD operations
- ✅ Advanced filtering (category, price, tags, stock)
- ✅ Full-text search
- ✅ Pagination
- ✅ Soft delete
- ✅ Discount pricing

### Cart System
- ✅ Per-user cart (not session-based)
- ✅ Add/remove/update items
- ✅ Auto price recalculation
- ✅ Stock validation
- ✅ Embedded documents in MongoDB

### Order System
- ✅ Convert cart to order
- ✅ Order status management (pending, paid, shipped, delivered, cancelled)
- ✅ Product snapshot at order time
- ✅ Stock prevention (atomic operations)
- ✅ Shipping address management
- ✅ Tax and shipping cost calculation

### Payment System
- ✅ Mock payment gateway (Stripe-like)
- ✅ Payment status tracking
- ✅ Payment logs for audit trail
- ✅ Idempotency handling
- ✅ Error handling

### Reviews & Ratings
- ✅ One review per user per product
- ✅ Rating aggregation
- ✅ Verified purchase validation
- ✅ Rating distribution
- ✅ Review moderation

### Admin Features
- ✅ Admin dashboard
- ✅ Sales statistics
- ✅ Best-selling products
- ✅ Revenue analytics (daily/monthly)
- ✅ User analytics

## 🚨 Important Notes

1. **MongoDB Connection**: The app connects to MongoDB on startup. Ensure your MongoDB Atlas credentials are correct.

2. **Payment Gateway**: The payment system uses a mock gateway. Replace `mock_payment_gateway()` in `payments/views.py` with actual payment gateway integration.

3. **Stock Management**: Stock is decremented atomically when orders are created. Cancelled orders restore stock.

4. **Reviews**: Users can only review products they have purchased (verified purchase).

5. **Admin Access**: Admin endpoints require `role='ADMIN'` in the user model.

## 📚 Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
- [mongoengine Documentation](http://docs.mongoengine.org/)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

---

**Built with ❤️ using Django + MongoDB Atlas**

