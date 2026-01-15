# Frontend Setup Guide

## Prerequisites

- Node.js 18+ and npm installed
- Backend server running on http://localhost:8000

## Quick Start

1. **Navigate to frontend directory:**
```bash
cd frontend
```

2. **Install dependencies:**
```bash
npm install
```

3. **Start development server:**
```bash
npm run dev
```

4. **Open browser:**
Visit http://localhost:3000 (or the port shown in terminal)

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build

## Features Implemented

### ✅ Completed
- User authentication (Login/Register)
- Product listing and search
- Shopping cart
- Responsive navigation
- Protected routes

### 🚧 To Be Completed
- Product detail page
- Checkout page
- User profile page
- Order history page
- Address management

## Backend Connection

The frontend is configured to connect to:
- API Base URL: `http://localhost:8000/api`
- Proxy configured in `vite.config.js` for development

## Environment Variables

Create a `.env` file in the frontend directory if needed:
```env
VITE_API_URL=http://localhost:8000/api
```

## Troubleshooting

### CORS Errors
- Make sure backend CORS settings include `http://localhost:3000`
- Check that backend is running

### API Connection Issues
- Verify backend is running on port 8000
- Check browser console for errors
- Verify API endpoints in `src/api/axios.js`

