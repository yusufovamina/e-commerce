# Swagger API Documentation Guide

## Accessing Swagger UI

Once your server is running, access the Swagger documentation at:

- **Swagger UI**: http://localhost:8000/swagger/
- **ReDoc**: http://localhost:8000/redoc/
- **OpenAPI JSON**: http://localhost:8000/swagger.json
- **OpenAPI YAML**: http://localhost:8000/swagger.yaml

## Using Swagger UI

### 1. Authentication

1. Click on the **"Authorize"** button (lock icon) at the top right
2. Enter your JWT token in the format: `Bearer <your_access_token>`
3. Click **"Authorize"** and then **"Close"**

### 2. Testing Endpoints

1. Find the endpoint you want to test
2. Click on it to expand
3. Click **"Try it out"**
4. Fill in the required parameters/request body
5. Click **"Execute"**
6. View the response below

### 3. Getting Your Token

1. Use the **POST /api/auth/register/** endpoint to create an account
2. Or use **POST /api/auth/login/** to login with existing credentials
3. Copy the `access` token from the response
4. Use it in the Authorization header

## Example Workflow

### Step 1: Register
```json
POST /api/auth/register/
{
  "email": "user@example.com",
  "password": "password123",
  "password2": "password123",
  "first_name": "John",
  "last_name": "Doe"
}
```

Response:
```json
{
  "user": {...},
  "tokens": {
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  }
}
```

### Step 2: Authorize
- Copy the `access` token
- Click "Authorize" in Swagger
- Enter: `Bearer eyJ0eXAiOiJKV1QiLCJhbGc...`
- Click "Authorize"

### Step 3: Browse Products
- GET /api/products/ (no auth needed)
- Try filters: `?category=Electronics&min_price=50`

### Step 4: Add to Cart
```json
POST /api/cart/
{
  "product_id": "product_object_id",
  "quantity": 2
}
```

### Step 5: Create Order
```json
POST /api/orders/
{
  "shipping_cost": "10.00"
}
```

## API Endpoints Overview

### Authentication (`/api/auth/`)
- `POST /register/` - Register new user
- `POST /login/` - Login user
- `POST /refresh/` - Refresh JWT token
- `GET /profile/` - Get user profile
- `PUT /profile/` - Update profile
- `POST /change-password/` - Change password

### Products (`/api/products/`)
- `GET /` - List products (with filters)
- `GET /{id}/` - Get product details
- `POST /` - Create product (Admin only)
- `PUT /{id}/` - Update product (Admin only)
- `DELETE /{id}/` - Delete product (Admin only)

### Cart (`/api/cart/`)
- `GET /` - Get user's cart
- `POST /` - Add item to cart
- `PUT /` - Update item quantity
- `DELETE /` - Remove item or clear cart

### Orders (`/api/orders/`)
- `GET /` - List user's orders
- `GET /{id}/` - Get order details
- `POST /` - Create order from cart
- `PUT /{id}/` - Update order status (Admin only)
- `GET /history/` - Get order history

### Payments (`/api/payments/`)
- `GET /` - List user's payments
- `GET /{id}/` - Get payment details
- `POST /` - Process payment
- `GET /{payment_id}/logs/` - Get payment logs

### Reviews (`/api/reviews/`)
- `GET /` - List reviews
- `GET /{id}/` - Get review details
- `POST /` - Create review
- `PUT /{id}/` - Update review
- `DELETE /{id}/` - Delete review
- `GET /product/{product_id}/rating/` - Get product rating

### Admin Dashboard (`/api/admin/`)
- `GET /dashboard/` - Dashboard overview
- `GET /statistics/` - Sales statistics
- `GET /best-selling/` - Best selling products
- `GET /revenue/` - Revenue analytics
- `GET /users/` - User analytics

## Tips

1. **Always authorize first** - Most endpoints require authentication
2. **Check response codes** - 200 = success, 400 = bad request, 401 = unauthorized, 403 = forbidden
3. **Use filters** - Many endpoints support query parameters for filtering
4. **Read descriptions** - Each endpoint has a description explaining its purpose
5. **Try examples** - Request/response examples are provided for most endpoints

## Troubleshooting

### "401 Unauthorized"
- Make sure you've authorized with a valid JWT token
- Token might be expired - login again to get a new token

### "403 Forbidden"
- You don't have permission (e.g., trying to create product as customer)
- Admin endpoints require `role='ADMIN'`

### "400 Bad Request"
- Check your request body format
- Verify all required fields are provided
- Check field types (e.g., email format, number ranges)

### Server Not Running
```bash
source venv/bin/activate
python3 manage.py runserver
```


