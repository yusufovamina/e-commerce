import { useQuery } from '@tanstack/react-query'
import api from '../../api/axios'
import { Package, Users, ShoppingBag, DollarSign, TrendingUp, AlertCircle } from 'lucide-react'

function AdminDashboard() {
  const { data: dashboard, isLoading } = useQuery({
    queryKey: ['admin', 'dashboard'],
    queryFn: async () => {
      const response = await api.get('/admin/dashboard/')
      return response.data
    },
  })

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    )
  }

  const stats = [
    {
      name: 'Today\'s Revenue',
      value: `$${dashboard?.today?.revenue?.toFixed(2) || '0.00'}`,
      change: '+12%',
      icon: DollarSign,
      color: 'from-green-500 to-emerald-600',
    },
    {
      name: 'Today\'s Orders',
      value: dashboard?.today?.orders || 0,
      change: '+8%',
      icon: ShoppingBag,
      color: 'from-blue-500 to-cyan-600',
    },
    {
      name: 'Total Revenue',
      value: `$${dashboard?.total?.revenue?.toFixed(2) || '0.00'}`,
      change: '+24%',
      icon: TrendingUp,
      color: 'from-purple-500 to-pink-600',
    },
    {
      name: 'Pending Orders',
      value: dashboard?.pending_orders || 0,
      change: 'Action needed',
      icon: AlertCircle,
      color: 'from-orange-500 to-red-600',
    },
  ]

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-4xl font-bold gradient-text mb-2">Admin Dashboard</h1>
        <p className="text-gray-600">Welcome back! Here's what's happening today.</p>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat) => {
          const Icon = stat.icon
          return (
            <div key={stat.name} className="card hover:shadow-xl transition-shadow">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600 mb-1">{stat.name}</p>
                  <p className="text-3xl font-bold text-gray-900">{stat.value}</p>
                  <p className="text-xs text-gray-500 mt-2">{stat.change}</p>
                </div>
                <div className={`w-16 h-16 rounded-2xl bg-gradient-to-br ${stat.color} flex items-center justify-center shadow-lg`}>
                  <Icon className="w-8 h-8 text-white" />
                </div>
              </div>
            </div>
          )
        })}
      </div>

      {/* Quick Actions */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card">
          <h2 className="text-xl font-bold mb-4">Quick Actions</h2>
          <div className="space-y-3">
            <a
              href="/admin/products"
              className="flex items-center space-x-3 p-4 bg-primary-50 rounded-xl hover:bg-primary-100 transition-colors"
            >
              <Package className="w-6 h-6 text-primary-600" />
              <span className="font-medium">Manage Products</span>
            </a>
            <a
              href="/admin/users"
              className="flex items-center space-x-3 p-4 bg-blue-50 rounded-xl hover:bg-blue-100 transition-colors"
            >
              <Users className="w-6 h-6 text-blue-600" />
              <span className="font-medium">Manage Users</span>
            </a>
          </div>
        </div>

        <div className="card">
          <h2 className="text-xl font-bold mb-4">This Month</h2>
          <div className="space-y-4">
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Orders</span>
              <span className="text-2xl font-bold">{dashboard?.this_month?.orders || 0}</span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Revenue</span>
              <span className="text-2xl font-bold text-green-600">
                ${dashboard?.this_month?.revenue?.toFixed(2) || '0.00'}
              </span>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default AdminDashboard

