#!/bin/bash

# Stop E-Commerce Servers

echo "🛑 Stopping E-Commerce servers..."

# Kill backend (Django)
pkill -f "python3 manage.py runserver"
echo "✅ Backend stopped"

# Kill frontend (Vite)
pkill -f "vite"
echo "✅ Frontend stopped"

echo "✨ All servers stopped!"

