import { useQuery } from '@tanstack/react-query'
import api from '../../api/axios'
import { Users as UsersIcon, Mail, Shield, User as UserIcon } from 'lucide-react'

function AdminUsers() {
  const { data: analytics, isLoading } = useQuery({
    queryKey: ['admin', 'users'],
    queryFn: async () => {
      const response = await api.get('/admin/users/')
      return response.data
    },
  })

  if (isLoading) {
    return <div className="text-center py-12">Loading user analytics...</div>
  }

  const stats = [
    {
      name: 'Total Users',
      value: analytics?.total_users || 0,
      icon: UsersIcon,
      color: 'from-blue-500 to-cyan-600',
    },
    {
      name: 'Active Users',
      value: analytics?.active_users || 0,
      icon: UserIcon,
      color: 'from-green-500 to-emerald-600',
    },
    {
      name: 'Customers',
      value: analytics?.customers || 0,
      icon: UserIcon,
      color: 'from-purple-500 to-pink-600',
    },
    {
      name: 'Admins',
      value: analytics?.admins || 0,
      icon: Shield,
      color: 'from-orange-500 to-red-600',
    },
  ]

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-4xl font-bold gradient-text mb-2">User Management</h1>
        <p className="text-gray-600">View user statistics and analytics</p>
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
                </div>
                <div className={`w-16 h-16 rounded-2xl bg-gradient-to-br ${stat.color} flex items-center justify-center shadow-lg`}>
                  <Icon className="w-8 h-8 text-white" />
                </div>
              </div>
            </div>
          )
        })}
      </div>

      {/* Top Customers */}
      {analytics?.top_customers && analytics.top_customers.length > 0 && (
        <div className="card">
          <h2 className="text-xl font-bold mb-4">Top Customers</h2>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-gray-200">
                  <th className="text-left py-3 px-4 font-semibold text-gray-700">User ID</th>
                  <th className="text-left py-3 px-4 font-semibold text-gray-700">Orders</th>
                  <th className="text-left py-3 px-4 font-semibold text-gray-700">Total Revenue</th>
                </tr>
              </thead>
              <tbody>
                {analytics.top_customers.map((customer) => (
                  <tr key={customer.user_id} className="border-b border-gray-100 hover:bg-gray-50">
                    <td className="py-3 px-4 font-medium">#{customer.user_id}</td>
                    <td className="py-3 px-4">{customer.order_count}</td>
                    <td className="py-3 px-4 font-semibold text-green-600">
                      ${customer.total_revenue.toFixed(2)}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      <div className="card bg-blue-50 border-blue-200">
        <div className="flex items-start space-x-3">
          <Mail className="w-6 h-6 text-blue-600 mt-1" />
          <div>
            <h3 className="font-semibold text-blue-900 mb-1">User Management</h3>
            <p className="text-sm text-blue-700">
              For detailed user management, use the Django admin panel at{' '}
              <a href="http://localhost:8000/admin" target="_blank" className="underline">
                /admin
              </a>
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default AdminUsers

