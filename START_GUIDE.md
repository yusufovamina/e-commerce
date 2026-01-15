# 🚀 How to Start Services

## Quick Start (Automated)

### Option 1: Use Start Script (Easiest)

```bash
cd /Users/amina/Desktop/e-commerce
./start.sh
```

This will start both backend and frontend automatically!

To stop:
```bash
./stop.sh
```

---

## Manual Start (Step by Step)

### Step 1: Start Backend (Django)

Open **Terminal 1**:

```bash
# Navigate to project directory
cd /Users/amina/Desktop/e-commerce

# Activate virtual environment
source venv/bin/activate

# Start Django server
python3 manage.py runserver
```

✅ Backend will run on: **http://localhost:8000**
- API: http://localhost:8000/api/
- Swagger Docs: http://localhost:8000/swagger/
- Admin Panel: http://localhost:8000/admin/

---

### Step 2: Start Frontend (React)

Open **Terminal 2** (new terminal window):

```bash
# Navigate to frontend directory
cd /Users/amina/Desktop/e-commerce/frontend

# Install dependencies (first time only)
npm install

# Start development server
npm run dev
```

✅ Frontend will run on: **http://localhost:3000**

---

## Verify Everything is Running

### Check Backend:
1. Open browser: http://localhost:8000/swagger/
2. You should see the API documentation

### Check Frontend:
1. Open browser: http://localhost:3000
2. You should see the homepage

---

## Troubleshooting

### Backend Won't Start

**Error: "No module named 'django'"**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

**Error: "Port 8000 already in use"**
```bash
# Use a different port
python3 manage.py runserver 8001
```

**Error: "MongoDB connection failed"**
- Check your `.env` file has correct MongoDB credentials
- See `MONGODB_SETUP.md` for help

### Frontend Won't Start

**Error: "npm: command not found"**
- Install Node.js from https://nodejs.org/

**Error: "Port 3000 already in use"**
- Vite will automatically use the next available port (3001, 3002, etc.)

**Error: "Cannot connect to backend"**
- Make sure backend is running on port 8000
- Check CORS settings in backend `.env` file

---

## Running in Background

### Backend (Background):
```bash
cd /Users/amina/Desktop/e-commerce
source venv/bin/activate
nohup python3 manage.py runserver > backend.log 2>&1 &
```

### Frontend (Background):
```bash
cd /Users/amina/Desktop/e-commerce/frontend
nohup npm run dev > ../frontend.log 2>&1 &
```

### View Logs:
```bash
# Backend logs
tail -f backend.log

# Frontend logs
tail -f frontend.log
```

### Stop Background Processes:
```bash
# Find and kill processes
pkill -f "python3 manage.py runserver"
pkill -f "vite"

# Or use the stop script
./stop.sh
```

---

## Development Workflow

1. **Start Backend** (Terminal 1)
   ```bash
   source venv/bin/activate
   python3 manage.py runserver
   ```

2. **Start Frontend** (Terminal 2)
   ```bash
   cd frontend
   npm run dev
   ```

3. **Open Browser**
   - Frontend: http://localhost:3000
   - API Docs: http://localhost:8000/swagger/

4. **Make Changes**
   - Backend: Auto-reloads on file changes
   - Frontend: Hot module replacement (instant updates)

---

## Production Build

### Build Frontend:
```bash
cd frontend
npm run build
```

### Serve Frontend (with backend):
The built files will be in `frontend/dist/` directory.

---

## Quick Reference

| Service | Command | URL | Port |
|---------|---------|-----|------|
| Backend | `python3 manage.py runserver` | http://localhost:8000 | 8000 |
| Frontend | `npm run dev` | http://localhost:3000 | 3000 |
| API Docs | - | http://localhost:8000/swagger/ | - |
| Admin | - | http://localhost:8000/admin/ | - |

---

## Need Help?

- **MongoDB Issues:** See `MONGODB_SETUP.md`
- **Frontend Issues:** See `FRONTEND_SETUP.md`
- **Complete Setup:** See `COMPLETE_SETUP.md`

