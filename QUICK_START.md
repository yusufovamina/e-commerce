# ✅ Quick Start Guide

## 🎉 MongoDB Connection: SUCCESS!

Your MongoDB Atlas connection is working! ✅

## 🚀 Start Services

### Method 1: Automated Script (Easiest)

```bash
cd /Users/amina/Desktop/e-commerce
./start.sh
```

This starts both backend and frontend automatically!

**To stop:**
```bash
./stop.sh
```

---

### Method 2: Manual Start (Two Terminals)

#### Terminal 1 - Backend:
```bash
cd /Users/amina/Desktop/e-commerce
source venv/bin/activate
python3 manage.py runserver
```

✅ Backend: http://localhost:8000
- API: http://localhost:8000/api/
- Swagger: http://localhost:8000/swagger/
- Admin: http://localhost:8000/admin/

#### Terminal 2 - Frontend:
```bash
cd /Users/amina/Desktop/e-commerce/frontend
npm run dev
```

✅ Frontend: http://localhost:3000

---

## 📋 First Time Setup (If Needed)

### Backend Dependencies:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Frontend Dependencies:
```bash
cd frontend
npm install
```

### Run Migrations:
```bash
python3 manage.py migrate
```

### Create Admin User (Optional):
```bash
python3 manage.py createsuperuser
```

---

## 🎯 What's Running?

| Service | URL | Status |
|---------|-----|--------|
| **Frontend** | http://localhost:3000 | ✅ Ready |
| **Backend API** | http://localhost:8000/api/ | ✅ Ready |
| **API Docs** | http://localhost:8000/swagger/ | ✅ Ready |
| **Admin Panel** | http://localhost:8000/admin/ | ✅ Ready |
| **MongoDB** | Atlas Cloud | ✅ Connected |

---

## 🧪 Test the Application

1. **Open Frontend:** http://localhost:3000
2. **Register a new account**
3. **Browse products** (create some via admin if needed)
4. **Add items to cart**
5. **Checkout**

---

## 📚 Documentation

- **Start Guide:** `START_GUIDE.md`
- **MongoDB Setup:** `SETUP_MONGODB.md`
- **Complete Setup:** `COMPLETE_SETUP.md`

---

## 🆘 Troubleshooting

### Port Already in Use?
```bash
# Backend on different port
python3 manage.py runserver 8001

# Frontend will auto-use next available port
```

### Frontend Can't Connect to Backend?
- Make sure backend is running on port 8000
- Check browser console for errors
- Verify CORS settings in `.env`

### MongoDB Connection Issues?
- Your connection is working! ✅
- If issues occur, check `SETUP_MONGODB.md`

---

**Ready to go!** 🚀

