#!/bin/bash

# E-Commerce Backend Setup Script

echo "🚀 Setting up E-Commerce Backend..."

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from .env.example..."
    if [ -f .env.example ]; then
        cp .env.example .env
        echo "⚠️  Please edit .env file with your MongoDB Atlas credentials!"
    else
        echo "⚠️  .env.example not found. Please create .env manually."
    fi
else
    echo "✅ .env file already exists"
fi

# Run migrations
echo "🗄️  Running migrations..."
python3 manage.py makemigrations
python3 manage.py migrate

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your MongoDB Atlas credentials"
echo "2. Create a superuser: python3 manage.py createsuperuser"
echo "3. Run the server: python3 manage.py runserver"
echo ""
echo "API will be available at: http://localhost:8000"
echo "API Documentation: http://localhost:8000/swagger/"

