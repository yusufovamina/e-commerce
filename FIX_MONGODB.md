# Fixing MongoDB Connection

## Issue
If you see the error: `Bad database name "/username:password@cluster"`, it means your MongoDB connection string format is incorrect.

## Solution

### For MongoDB Atlas:

Your `.env` file should have:

```env
MONGODB_NAME=ecommerce_db
MONGODB_HOST=cluster0.xxxxx.mongodb.net
MONGODB_USERNAME=your-username
MONGODB_PASSWORD=your-password
MONGODB_PORT=27017
```

**Important Notes:**
1. `MONGODB_HOST` should be just the cluster hostname (e.g., `cluster0.xxxxx.mongodb.net`)
2. Do NOT include `mongodb+srv://` or credentials in the host field
3. The connection string will be built automatically as: `mongodb+srv://username:password@host/database`

### Example .env file:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

MONGODB_NAME=ecommerce_db
MONGODB_HOST=cluster0.abc123.mongodb.net
MONGODB_USERNAME=myuser
MONGODB_PASSWORD=mypassword123
MONGODB_PORT=27017

JWT_SECRET_KEY=your-jwt-secret-key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_LIFETIME=60
REFRESH_TOKEN_LIFETIME=1440
```

### Getting MongoDB Atlas Connection String:

1. Go to MongoDB Atlas Dashboard
2. Click "Connect" on your cluster
3. Choose "Connect your application"
4. Copy the connection string - it looks like:
   ```
   mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
   ```
5. Extract the parts:
   - **Host**: `cluster0.xxxxx.mongodb.net` (everything between `@` and `/?`)
   - **Username**: `username` (before the `:`)
   - **Password**: `password` (between `:` and `@`)
   - **Database**: Choose a name like `ecommerce_db`

### Testing Connection:

After updating `.env`, restart the server:

```bash
python3 manage.py runserver
```

The MongoDB connection will be established when you first access a MongoDB-related endpoint.


