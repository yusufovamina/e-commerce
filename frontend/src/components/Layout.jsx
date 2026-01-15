import { Outlet, Link, useNavigate } from 'react-router-dom'
import { ShoppingCart, User, LogOut, Menu, Settings, Package, Users, BarChart3 } from 'lucide-react'
import { useState, useEffect } from 'react'
import useAuthStore from '../store/authStore'
import api from '../api/axios'
import { useQuery } from '@tanstack/react-query'

function Layout() {
  const { user, isAuthenticated, logout, initAuth } = useAuthStore()
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false)
  const navigate = useNavigate()

  useEffect(() => {
    initAuth()
  }, [initAuth])

  const { data: cart } = useQuery({
    queryKey: ['cart'],
    queryFn: async () => {
      if (!isAuthenticated) return null
      const response = await api.get('/cart/')
      return response.data
    },
    enabled: isAuthenticated,
  })

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  const cartItemCount = cart?.total_items || 0

  const isAdmin = user?.role === 'ADMIN'

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-indigo-50/30 to-purple-50/20">
      <nav className="bg-white/80 backdrop-blur-lg shadow-lg border-b border-gray-200 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-20">
            <div className="flex items-center">
              <Link to="/" className="flex items-center space-x-2">
                <div className="w-10 h-10 bg-gradient-to-br from-primary-600 to-primary-800 rounded-xl flex items-center justify-center">
                  <Package className="w-6 h-6 text-white" />
                </div>
                <span className="text-2xl font-bold gradient-text">E-Commerce</span>
              </Link>
              <div className="hidden md:flex ml-10 space-x-1">
                <Link
                  to="/products"
                  className="text-gray-700 hover:text-primary-600 hover:bg-primary-50 px-4 py-2 rounded-lg text-sm font-medium transition-colors"
                >
                  Products
                </Link>
                {isAdmin && (
                  <>
                    <Link
                      to="/admin"
                      className="text-gray-700 hover:text-primary-600 hover:bg-primary-50 px-4 py-2 rounded-lg text-sm font-medium transition-colors flex items-center gap-2"
                    >
                      <Settings className="w-4 h-4" />
                      Admin
                    </Link>
                  </>
                )}
              </div>
            </div>

            <div className="flex items-center space-x-3">
              <Link
                to="/cart"
                className="relative p-3 text-gray-700 hover:text-primary-600 hover:bg-primary-50 rounded-xl transition-colors"
              >
                <ShoppingCart className="w-6 h-6" />
                {cartItemCount > 0 && (
                  <span className="absolute -top-1 -right-1 bg-red-500 text-white text-xs rounded-full w-6 h-6 flex items-center justify-center font-bold shadow-lg animate-pulse">
                    {cartItemCount}
                  </span>
                )}
              </Link>

              {isAuthenticated ? (
                <div className="flex items-center space-x-3">
                  <Link
                    to="/profile"
                    className="p-3 text-gray-700 hover:text-primary-600 hover:bg-primary-50 rounded-xl transition-colors"
                    title="Profile"
                  >
                    <User className="w-6 h-6" />
                  </Link>
                  {isAdmin && (
                    <Link
                      to="/admin"
                      className="p-3 text-gray-700 hover:text-primary-600 hover:bg-primary-50 rounded-xl transition-colors"
                      title="Admin Dashboard"
                    >
                      <BarChart3 className="w-6 h-6" />
                    </Link>
                  )}
                  <div className="hidden sm:flex items-center space-x-2 px-4 py-2 bg-gray-100 rounded-xl">
                    <div className="w-8 h-8 bg-gradient-to-br from-primary-500 to-primary-700 rounded-full flex items-center justify-center">
                      <span className="text-white text-xs font-bold">
                        {user?.email?.charAt(0).toUpperCase()}
                      </span>
                    </div>
                    <span className="text-sm font-medium text-gray-700">
                      {user?.first_name || user?.email?.split('@')[0]}
                    </span>
                  </div>
                  <button
                    onClick={handleLogout}
                    className="p-3 text-gray-700 hover:text-red-600 hover:bg-red-50 rounded-xl transition-colors"
                    title="Logout"
                  >
                    <LogOut className="w-6 h-6" />
                  </button>
                </div>
              ) : (
                <>
                  <Link
                    to="/login"
                    className="text-gray-700 hover:text-primary-600 px-4 py-2 rounded-xl text-sm font-medium transition-colors"
                  >
                    Login
                  </Link>
                  <Link
                    to="/register"
                    className="btn btn-primary"
                  >
                    Sign Up
                  </Link>
                </>
              )}

              <button
                className="md:hidden p-2 hover:bg-gray-100 rounded-xl transition-colors"
                onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              >
                <Menu className="w-6 h-6" />
              </button>
            </div>
          </div>
        </div>

        {mobileMenuOpen && (
          <div className="md:hidden">
            <div className="px-2 pt-2 pb-3 space-y-1">
              <Link
                to="/products"
                className="block px-3 py-2 text-gray-700 hover:bg-gray-100"
                onClick={() => setMobileMenuOpen(false)}
              >
                Products
              </Link>
              {!isAuthenticated && (
                <>
                  <Link
                    to="/login"
                    className="block px-3 py-2 text-gray-700 hover:bg-gray-100"
                    onClick={() => setMobileMenuOpen(false)}
                  >
                    Login
                  </Link>
                  <Link
                    to="/register"
                    className="block px-3 py-2 text-gray-700 hover:bg-gray-100"
                    onClick={() => setMobileMenuOpen(false)}
                  >
                    Sign Up
                  </Link>
                </>
              )}
            </div>
          </div>
        )}
      </nav>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 animate-fade-in">
        <Outlet />
      </main>

      <footer className="bg-gradient-to-r from-gray-900 to-gray-800 text-white mt-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div>
              <div className="flex items-center space-x-2 mb-4">
                <div className="w-8 h-8 bg-gradient-to-br from-primary-600 to-primary-800 rounded-lg flex items-center justify-center">
                  <Package className="w-5 h-5 text-white" />
                </div>
                <span className="text-xl font-bold">E-Commerce</span>
              </div>
              <p className="text-gray-400">Your trusted online shopping destination</p>
            </div>
            <div>
              <h3 className="font-semibold mb-4">Quick Links</h3>
              <ul className="space-y-2 text-gray-400">
                <li><Link to="/products" className="hover:text-white transition-colors">Products</Link></li>
                <li><Link to="/cart" className="hover:text-white transition-colors">Cart</Link></li>
                {isAuthenticated && (
                  <>
                    <li><Link to="/orders" className="hover:text-white transition-colors">Orders</Link></li>
                    <li><Link to="/profile" className="hover:text-white transition-colors">Profile</Link></li>
                  </>
                )}
              </ul>
            </div>
            <div>
              <h3 className="font-semibold mb-4">Contact</h3>
              <p className="text-gray-400">support@ecommerce.com</p>
              <p className="text-gray-400">+1 (555) 123-4567</p>
            </div>
          </div>
          <div className="border-t border-gray-700 mt-8 pt-8 text-center text-gray-400">
            <p>&copy; 2024 E-Commerce Store. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </div>
  )
}

export default Layout

