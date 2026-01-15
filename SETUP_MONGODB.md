# MongoDB Atlas Setup - Quick Guide

## Your Connection Details

From your connection string:
- **Username:** `yusufovamina`
- **Host:** `cluster.jk5jq46.mongodb.net`
- **Password:** ⚠️ **You need to replace `<db_password>` with your actual password**

## Step 1: Update .env File

I've created a `.env` file for you. Now you need to:

1. **Open the `.env` file:**
   ```bash
   nano .env
   # or
   open -e .env
   ```

2. **Replace `REPLACE_WITH_YOUR_ACTUAL_PASSWORD` with your actual MongoDB password**

   Find this line:
   ```
   MONGODB_PASSWORD=REPLACE_WITH_YOUR_ACTUAL_PASSWORD
   ```
   
   Replace it with your actual password:
   ```
   MONGODB_PASSWORD=your_actual_password_here
   ```

3. **Save the file**

## Step 2: Whitelist Your IP Address

1. Go to MongoDB Atlas Dashboard: https://cloud.mongodb.com/
2. Click on **"Network Access"** in the left sidebar
3. Click **"Add IP Address"**
4. For development, click **"Allow Access from Anywhere"** (adds 0.0.0.0/0)
   - Or add your specific IP address
5. Click **"Confirm"**

## Step 3: Test Connection

After updating the password in `.env`, test the connection:

```bash
source venv/bin/activate
python3 connect_mongodb.py
```

You should see:
```
✅ MongoDB connected successfully!
✅ Found X products in database
```

## Step 4: Start the Application

Once connection is successful:

```bash
# Start backend
source venv/bin/activate
python3 manage.py runserver

# In another terminal, start frontend
cd frontend
npm run dev
```

## Troubleshooting

### "Authentication failed"
- Double-check your password in `.env` file
- Make sure there are no extra spaces
- Password is case-sensitive

### "Connection timeout"
- Check Network Access in MongoDB Atlas
- Make sure your IP is whitelisted
- Try "Allow Access from Anywhere" for testing

### "Database not found"
- This is normal! MongoDB will create the database automatically when you first use it

## Your Current .env Configuration

```
MONGODB_NAME=ecommerce_db
MONGODB_HOST=cluster.jk5jq46.mongodb.net
MONGODB_USERNAME=yusufovamina
MONGODB_PASSWORD=<YOUR_PASSWORD_HERE>
```

**⚠️ Important:** Replace `<YOUR_PASSWORD_HERE>` with your actual MongoDB password!

