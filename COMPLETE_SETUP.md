# Complete E-Commerce Setup Guide

## 🎯 Overview

This guide will help you set up both the backend (Django + MongoDB) and frontend (React) for the e-commerce application.

## 📋 Prerequisites

- Python 3.9+ installed
- Node.js 18+ and npm installed
- MongoDB Atlas account (free tier works)

## 🔧 Backend Setup

### 1. Setup Python Environment

```bash
cd /Users/amina/Desktop/e-commerce
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure MongoDB Atlas

1. **Create MongoDB Atlas Account:**
   - Go to https://www.mongodb.com/cloud/atlas/register
   - Sign up and create a free cluster

2. **Get Connection Details:**
   - Click "Connect" on your cluster
   - Choose "Connect your application"
   - Copy the connection string

3. **Create `.env` file:**
```bash
cp .env.example .env  # If .env.example exists, or create manually
```

Edit `.env` with your MongoDB credentials:
```env
SECRET_KEY=your-secret-key-here-change-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# MongoDB Atlas Connection
MONGODB_NAME=ecommerce_db
MONGODB_HOST=cluster0.xxxxx.mongodb.net
MONGODB_USERNAME=your-username
MONGODB_PASSWORD=your-password
MONGODB_PORT=27017

# JWT Settings
JWT_SECRET_KEY=your-jwt-secret-key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_LIFETIME=60
REFRESH_TOKEN_LIFETIME=1440

# CORS (for frontend)
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
```

4. **Whitelist IP in MongoDB Atlas:**
   - Go to Network Access
   - Add your IP or "Allow Access from Anywhere" (for development)

5. **Test MongoDB Connection:**
```bash
python3 connect_mongodb.py
```

### 3. Run Django Migrations

```bash
python3 manage.py migrate
python3 manage.py createsuperuser  # Optional: create admin user
```

### 4. Start Backend Server

```bash
python3 manage.py runserver
```

Backend will run on: http://localhost:8000
API Docs: http://localhost:8000/swagger/

## 🎨 Frontend Setup

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Start Development Server

```bash
npm run dev
```

Frontend will run on: http://localhost:3000

## ✅ Verification

### Backend Check:
- ✅ Server starts without errors
- ✅ MongoDB connection successful (check logs)
- ✅ Swagger UI loads: http://localhost:8000/swagger/
- ✅ Can register/login via API

### Frontend Check:
- ✅ Frontend loads: http://localhost:3000
- ✅ Can register/login
- ✅ Can browse products
- ✅ Can add items to cart

## 🚀 Quick Start Commands

### Terminal 1 - Backend:
```bash
cd /Users/amina/Desktop/e-commerce
source venv/bin/activate
python3 manage.py runserver
```

### Terminal 2 - Frontend:
```bash
cd /Users/amina/Desktop/e-commerce/frontend
npm run dev
```

## 📁 Project Structure

```
e-commerce/
├── backend (Django)
│   ├── ecommerce/        # Main project
│   ├── users/            # User management
│   ├── products/         # Products & Cart
│   ├── orders/           # Orders
│   ├── payments/         # Payments
│   └── reviews/          # Reviews
│
└── frontend (React)
    ├── src/
    │   ├── api/          # API client
    │   ├── components/   # Reusable components
    │   ├── pages/        # Page components
    │   └── store/        # State management
    └── package.json
```

## 🔗 API Endpoints

- **Auth:** `/api/auth/register/`, `/api/auth/login/`
- **Products:** `/api/products/`
- **Cart:** `/api/cart/`
- **Orders:** `/api/orders/`
- **Payments:** `/api/payments/`
- **Reviews:** `/api/reviews/`

## 🐛 Troubleshooting

### MongoDB Connection Issues:
- Verify `.env` file has correct credentials
- Check IP whitelist in MongoDB Atlas
- Test connection: `python3 connect_mongodb.py`

### Frontend CORS Errors:
- Ensure backend CORS settings include frontend URL
- Check backend is running on port 8000
- Verify `CORS_ALLOWED_ORIGINS` in `.env`

### Port Already in Use:
- Backend: `python3 manage.py runserver 8001`
- Frontend: Change port in `vite.config.js`

## 📚 Documentation

- **Backend API:** http://localhost:8000/swagger/
- **MongoDB Setup:** See `MONGODB_SETUP.md`
- **Frontend Setup:** See `FRONTEND_SETUP.md`

## 🎉 Next Steps

1. Create some products via admin panel or API
2. Test the full flow: Register → Login → Browse → Add to Cart → Checkout
3. Customize the frontend design
4. Add more features as needed

Happy coding! 🚀

