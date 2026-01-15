# MongoDB Atlas Setup Guide

## Step 1: Create MongoDB Atlas Account

1. Go to https://www.mongodb.com/cloud/atlas/register
2. Sign up for a free account
3. Create a new cluster (choose FREE tier)

## Step 2: Get Connection String

1. Click "Connect" on your cluster
2. Choose "Connect your application"
3. Copy the connection string (looks like):
   ```
   mongodb+srv://<username>:<password>@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
   ```

## Step 3: Configure .env File

Create a `.env` file in the project root:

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

**Important:**
- Extract the hostname from your connection string (e.g., `cluster0.xxxxx.mongodb.net`)
- Use your MongoDB username and password
- Make sure your IP is whitelisted in MongoDB Atlas (Network Access)

## Step 4: Test Connection

```bash
source venv/bin/activate
python3 connect_mongodb.py
```

## Step 5: Whitelist IP Address

1. Go to MongoDB Atlas → Network Access
2. Click "Add IP Address"
3. Click "Allow Access from Anywhere" (for development) or add your specific IP
4. Save

## Troubleshooting

- **Connection timeout**: Check IP whitelist
- **Authentication failed**: Verify username/password
- **Database not found**: MongoDB will create it automatically on first use

