/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#f0f4ff',
          100: '#e5e9ff',
          200: '#d1d9ff',
          300: '#b3bfff',
          400: '#8b9aff',
          500: '#6366f1', // Indigo-500 - Professional and modern
          600: '#4f46e5', // Indigo-600
          700: '#4338ca', // Indigo-700
          800: '#3730a3', // Indigo-800
          900: '#312e81', // Indigo-900
        },
        accent: {
          50: '#fef2f2',
          100: '#fee2e2',
          200: '#fecaca',
          300: '#fca5a5',
          400: '#f87171',
          500: '#ef4444', // Red-500 for CTAs
          600: '#dc2626',
          700: '#b91c1c',
        },
        success: {
          50: '#f0fdf4',
          100: '#dcfce7',
          200: '#bbf7d0',
          300: '#86efac',
          400: '#4ade80',
          500: '#22c55e', // Green-500
          600: '#16a34a',
          700: '#15803d',
        },
        warning: {
          50: '#fffbeb',
          100: '#fef3c7',
          200: '#fde68a',
          300: '#fcd34d',
          400: '#fbbf24',
          500: '#f59e0b', // Amber-500
          600: '#d97706',
          700: '#b45309',
        },
      },
    },
  },
  plugins: [],
}

