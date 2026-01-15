# Update .env File with Your MongoDB Password

## Your MongoDB Connection Details

From your connection string, I've extracted:
- **Username:** `yusufovamina`
- **Host:** `cluster.jk5jq46.mongodb.net`
- **Password:** ⚠️ **You need to add your actual password**

## Quick Update Steps

### Option 1: Using Terminal (Recommended)

```bash
cd /Users/amina/Desktop/e-commerce

# Open .env file in nano editor
nano .env

# Or use vim
vim .env

# Or use VS Code
code .env
```

### Option 2: Using Text Editor

1. Open Finder
2. Navigate to `/Users/amina/Desktop/e-commerce`
3. Open `.env` file with TextEdit or your preferred editor

## What to Update

Find this line in your `.env` file:
```
MONGODB_PASSWORD=REPLACE_WITH_YOUR_ACTUAL_PASSWORD
```

Replace it with your actual MongoDB password:
```
MONGODB_PASSWORD=your_actual_password_here
```

**Important:** 
- Remove any spaces around the `=`
- Don't use quotes around the password
- Password is case-sensitive

## Complete MongoDB Section Should Look Like:

```env
# MongoDB Atlas Connection
MONGODB_NAME=ecommerce_db
MONGODB_HOST=cluster.jk5jq46.mongodb.net
MONGODB_USERNAME=yusufovamina
MONGODB_PASSWORD=your_actual_password_here
MONGODB_PORT=27017
```

## After Updating

1. **Save the file**

2. **Test the connection:**
   ```bash
   source venv/bin/activate
   python3 connect_mongodb.py
   ```

3. **If successful, you'll see:**
   ```
   ✅ MongoDB connected successfully!
   ✅ Found X products in database
   ```

4. **Start the servers:**
   ```bash
   # Backend
   python3 manage.py runserver
   
   # Frontend (in another terminal)
   cd frontend && npm run dev
   ```

## Need Help?

- Check `SETUP_MONGODB.md` for detailed MongoDB setup
- Make sure your IP is whitelisted in MongoDB Atlas Network Access

