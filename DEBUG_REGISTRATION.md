# Debugging Registration 400 Error

## Common Causes

### 1. CSRF Token Issue
The error might be CSRF-related. Check browser console for detailed error.

### 2. Password Validation
Django has password validators. Make sure password:
- Is at least 8 characters
- Not too common
- Not entirely numeric
- Not too similar to user info

### 3. Email Already Exists
If email already exists, you'll get a 400 error.

## How to Debug

### Step 1: Check Browser Console
Open browser DevTools (F12) → Console tab
Look for the actual error message

### Step 2: Check Network Tab
1. Open DevTools → Network tab
2. Try registering again
3. Click on the `register` request
4. Check:
   - **Request Payload** - What data is being sent
   - **Response** - What error message backend returns

### Step 3: Test Backend Directly

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test2@example.com",
    "password": "testpass123",
    "password2": "testpass123",
    "first_name": "Test",
    "last_name": "User"
  }'
```

If this works, the issue is frontend-related.

### Step 4: Check Backend Logs

Look at the terminal where Django is running for error messages.

## Quick Fixes

### Fix 1: Clear Browser Cache
```bash
# Or use browser DevTools → Application → Clear Storage
```

### Fix 2: Check Backend is Running
```bash
curl http://localhost:8000/api/auth/register/
# Should return method not allowed, not connection refused
```

### Fix 3: Verify CORS Settings
Make sure `.env` has:
```
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
```

### Fix 4: Check Password Requirements
Try a stronger password:
- At least 8 characters
- Mix of letters and numbers
- Example: `Test1234!`

## Expected Request Format

The frontend should send:
```json
{
  "email": "user@example.com",
  "password": "password123",
  "password2": "password123",
  "first_name": "John",
  "last_name": "Doe"
}
```

## Check These

1. ✅ Backend running on port 8000?
2. ✅ Frontend running on port 3000?
3. ✅ CORS configured correctly?
4. ✅ Password meets requirements?
5. ✅ Email not already registered?

## Get Detailed Error

The updated Register.jsx now logs errors to console. Check browser console for details!

