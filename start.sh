#!/bin/bash

# E-Commerce Start Script
# This script starts both backend and frontend servers

echo "🚀 Starting E-Commerce Application..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Run: python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  Warning: .env file not found!"
    echo "Please create .env file with your MongoDB credentials"
    echo "See MONGODB_SETUP.md for details"
    echo ""
fi

# Start backend in background
echo "📦 Starting Django backend server..."
source venv/bin/activate
python3 manage.py runserver > backend.log 2>&1 &
BACKEND_PID=$!
echo "✅ Backend started (PID: $BACKEND_PID)"
echo "   Backend URL: http://localhost:8000"
echo "   API Docs: http://localhost:8000/swagger/"
echo ""

# Wait a moment for backend to start
sleep 2

# Check if frontend directory exists
if [ ! -d "frontend" ]; then
    echo "⚠️  Frontend directory not found!"
    echo "Backend is running. Frontend not started."
    echo ""
    echo "To start frontend manually:"
    echo "  cd frontend && npm install && npm run dev"
    exit 0
fi

# Check if node_modules exists
if [ ! -d "frontend/node_modules" ]; then
    echo "📦 Installing frontend dependencies..."
    cd frontend
    npm install
    cd ..
fi

# Start frontend
echo "🎨 Starting React frontend server..."
cd frontend
npm run dev > ../frontend.log 2>&1 &
FRONTEND_PID=$!
cd ..
echo "✅ Frontend started (PID: $FRONTEND_PID)"
echo "   Frontend URL: http://localhost:3000"
echo ""

echo "✨ Both servers are running!"
echo ""
echo "To stop servers, run: ./stop.sh"
echo "Or manually kill PIDs: kill $BACKEND_PID $FRONTEND_PID"
echo ""
echo "Logs:"
echo "  Backend: tail -f backend.log"
echo "  Frontend: tail -f frontend.log"

