# Getting Started - macOS

## Quick Fix for "python: command not found"

On macOS, Python 3 is typically available as `python3` instead of `python`.

### Option 1: Use `python3` (Recommended)

Simply use `python3` for all commands:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python3 manage.py makemigrations
python3 manage.py migrate

# Create superuser
python3 manage.py createsuperuser

# Run server
python3 manage.py runserver
```

### Option 2: Create an alias (Optional)

Add this to your `~/.zshrc` file:

```bash
alias python=python3
alias pip=pip3
```

Then reload your shell:

```bash
source ~/.zshrc
```

## Step-by-Step Setup

### 1. Check Python Version

```bash
python3 --version
```

You need Python 3.9+ (Python 3.11 recommended but 3.9.6 will work).

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Create .env File

Create a `.env` file in the project root:

```bash
cat > .env << EOF
SECRET_KEY=your-secret-key-here-change-in-production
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
EOF
```

**Important:** Replace the MongoDB credentials with your actual MongoDB Atlas connection details.

### 5. Run Migrations

```bash
python3 manage.py makemigrations
python3 manage.py migrate
```

### 6. Create Admin User

```bash
python3 manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 7. Start the Server

```bash
python3 manage.py runserver
```

### 8. Access the API

- API Base: http://localhost:8000
- Swagger Docs: http://localhost:8000/swagger/
- ReDoc: http://localhost:8000/redoc/
- Admin Panel: http://localhost:8000/admin/

## Troubleshooting

### Virtual Environment Not Activating

Make sure you're in the project directory:

```bash
cd /Users/amina/Desktop/e-commerce
source venv/bin/activate
```

### MongoDB Connection Error

1. Verify your MongoDB Atlas credentials in `.env`
2. Check that your IP is whitelisted in MongoDB Atlas
3. Ensure your MongoDB cluster is running

### Module Not Found Errors

Make sure virtual environment is activated and dependencies are installed:

```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Port Already in Use

If port 8000 is busy, use a different port:

```bash
python3 manage.py runserver 8001
```

## Next Steps

1. Read the [README.md](README.md) for full documentation
2. Check [QUICKSTART.md](QUICKSTART.md) for API examples
3. Explore the Swagger documentation at `/swagger/`


