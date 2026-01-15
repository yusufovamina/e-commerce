import { useQuery } from '@tanstack/react-query'
import { Link } from 'react-router-dom'
import api from '../api/axios'
import { User, Mail, Phone, MapPin, Calendar, Package, ShoppingBag, CreditCard } from 'lucide-react'

function Profile() {
  const { data: profile, isLoading: profileLoading } = useQuery({
    queryKey: ['profile'],
    queryFn: async () => {
      const response = await api.get('/auth/profile/')
      return response.data
    },
  })

  const { data: orders, isLoading: ordersLoading } = useQuery({
    queryKey: ['orders'],
    queryFn: async () => {
      const response = await api.get('/orders/')
      return response.data.results || response.data || []
    },
  })

  const getStatusColor = (status) => {
    const colors = {
      pending: 'bg-yellow-100 text-yellow-800',
      paid: 'bg-blue-100 text-blue-800',
      shipped: 'bg-purple-100 text-purple-800',
      delivered: 'bg-green-100 text-green-800',
      cancelled: 'bg-red-100 text-red-800',
    }
    return colors[status] || 'bg-gray-100 text-gray-800'
  }

  const formatDate = (dateString) => {
    if (!dateString) return 'N/A'
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
    })
  }

  if (profileLoading) {
    return <div className="text-center py-12">Loading profile...</div>
  }

  const recentOrders = orders?.slice(0, 5) || []

  return (
    <div className="space-y-6">
      <div className="mb-8">
        <h1 className="text-4xl font-bold gradient-text mb-2">My Profile</h1>
        <p className="text-gray-600">Manage your account information and view your orders</p>
      </div>

      {/* User Information Card */}
      <div className="card">
        <div className="flex items-center gap-6 mb-8 pb-6 border-b border-gray-200">
          <div className="w-24 h-24 bg-gradient-to-br from-primary-500 to-primary-700 rounded-2xl flex items-center justify-center shadow-lg">
            <User className="w-12 h-12 text-white" />
          </div>
          <div className="flex-1">
            <h2 className="text-3xl font-bold mb-2">{profile?.user?.full_name || 'User'}</h2>
            <div className="flex flex-wrap gap-4 text-gray-600">
              <div className="flex items-center gap-2">
                <Mail className="w-5 h-5" />
                <span>{profile?.user?.email}</span>
              </div>
              {profile?.user?.phone_number && (
                <div className="flex items-center gap-2">
                  <Phone className="w-5 h-5" />
                  <span>{profile?.user?.phone_number}</span>
                </div>
              )}
              <div className="flex items-center gap-2">
                <Calendar className="w-5 h-5" />
                <span>Joined {formatDate(profile?.user?.date_joined)}</span>
              </div>
            </div>
            {profile?.user?.role === 'ADMIN' && (
              <span className="badge badge-warning mt-3 inline-block">Administrator</span>
            )}
          </div>
        </div>

        {/* Personal Information */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
          <div>
            <h3 className="font-semibold text-lg mb-4 flex items-center gap-2">
              <User className="w-5 h-5 text-primary-600" />
              Personal Information
            </h3>
            <div className="space-y-3">
              <div>
                <p className="text-sm text-gray-600">First Name</p>
                <p className="font-medium text-lg">{profile?.user?.first_name || 'N/A'}</p>
              </div>
              <div>
                <p className="text-sm text-gray-600">Last Name</p>
                <p className="font-medium text-lg">{profile?.user?.last_name || 'N/A'}</p>
              </div>
              <div>
                <p className="text-sm text-gray-600">Email Address</p>
                <p className="font-medium text-lg">{profile?.user?.email || 'N/A'}</p>
              </div>
              {profile?.user?.phone_number && (
                <div>
                  <p className="text-sm text-gray-600">Phone Number</p>
                  <p className="font-medium text-lg">{profile?.user?.phone_number}</p>
                </div>
              )}
              <div>
                <p className="text-sm text-gray-600">Account Status</p>
                <span className={`badge ${profile?.user?.is_active ? 'badge-success' : 'badge-danger'}`}>
                  {profile?.user?.is_active ? 'Active' : 'Inactive'}
                </span>
              </div>
            </div>
          </div>

          {/* Addresses */}
          <div>
            <h3 className="font-semibold text-lg mb-4 flex items-center gap-2">
              <MapPin className="w-5 h-5 text-primary-600" />
              Addresses
            </h3>
            {profile?.addresses && profile.addresses.length > 0 ? (
              <div className="space-y-3">
                {profile.addresses.map((address, index) => (
                  <div key={index} className="border-2 border-gray-200 rounded-xl p-4 hover:border-primary-300 transition-colors">
                    <div className="flex items-start justify-between mb-2">
                      <div className="flex-1">
                        <p className="font-semibold text-lg">{address.street_address}</p>
                        <p className="text-gray-600">
                          {address.city}, {address.state} {address.postal_code}
                        </p>
                        <p className="text-gray-600">{address.country}</p>
                      </div>
                      {address.is_default && (
                        <span className="badge badge-primary ml-2">Default</span>
                      )}
                    </div>
                    {address.address_type && (
                      <span className="text-xs text-gray-500 capitalize">{address.address_type}</span>
                    )}
                  </div>
                ))}
              </div>
            ) : (
              <div className="text-center py-8 border-2 border-dashed border-gray-300 rounded-xl">
                <MapPin className="w-12 h-12 text-gray-400 mx-auto mb-3" />
                <p className="text-gray-600">No addresses saved</p>
                <p className="text-sm text-gray-500 mt-1">Add an address during checkout</p>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Recent Orders */}
      <div className="card">
        <div className="flex items-center justify-between mb-6">
          <h3 className="font-semibold text-lg flex items-center gap-2">
            <ShoppingBag className="w-5 h-5 text-primary-600" />
            Recent Orders
          </h3>
          {orders && orders.length > 5 && (
            <Link to="/orders" className="text-primary-600 hover:text-primary-700 font-medium text-sm">
              View All Orders →
            </Link>
          )}
        </div>

        {ordersLoading ? (
          <div className="text-center py-8">Loading orders...</div>
        ) : recentOrders.length > 0 ? (
          <div className="space-y-4">
            {recentOrders.map((order) => (
              <Link
                key={order.id}
                to={`/orders/${order.id}`}
                className="block border-2 border-gray-200 rounded-xl p-4 hover:border-primary-300 hover:shadow-md transition-all"
              >
                <div className="flex justify-between items-start">
                  <div className="flex-1">
                    <div className="flex items-center gap-3 mb-2">
                      <Package className="w-5 h-5 text-gray-400" />
                      <span className="font-semibold text-lg">Order #{order.order_number || order.id.slice(-8)}</span>
                    </div>
                    <div className="flex items-center gap-4 text-sm text-gray-600 mb-2">
                      <div className="flex items-center gap-1">
                        <Calendar className="w-4 h-4" />
                        {formatDate(order.created_at)}
                      </div>
                      <div className="flex items-center gap-1">
                        <CreditCard className="w-4 h-4" />
                        {order.items?.length || 0} item(s)
                      </div>
                    </div>
                    {order.shipping_address && (
                      <p className="text-sm text-gray-500">
                        {order.shipping_address.city}, {order.shipping_address.state}
                      </p>
                    )}
                  </div>
                  <div className="text-right ml-4">
                    <span
                      className={`px-3 py-1 rounded-full text-xs font-medium mb-2 inline-block ${getStatusColor(
                        order.status
                      )}`}
                    >
                      {order.status?.toUpperCase() || 'PENDING'}
                    </span>
                    <p className="text-xl font-bold text-primary-600">${order.total || '0.00'}</p>
                  </div>
                </div>
              </Link>
            ))}
          </div>
        ) : (
          <div className="text-center py-12">
            <Package className="w-16 h-16 text-gray-400 mx-auto mb-4" />
            <p className="text-gray-600 mb-4">No orders yet</p>
            <Link to="/products" className="btn btn-primary">
              Start Shopping
            </Link>
          </div>
        )}
      </div>

      {/* Quick Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="card text-center">
          <div className="text-3xl font-bold text-primary-600 mb-2">
            {orders?.length || 0}
          </div>
          <div className="text-gray-600">Total Orders</div>
        </div>
        <div className="card text-center">
          <div className="text-3xl font-bold text-green-600 mb-2">
            {orders?.filter(o => o.status === 'delivered').length || 0}
          </div>
          <div className="text-gray-600">Delivered</div>
        </div>
        <div className="card text-center">
          <div className="text-3xl font-bold text-yellow-600 mb-2">
            {orders?.filter(o => o.status === 'pending' || o.status === 'paid').length || 0}
          </div>
          <div className="text-gray-600">In Progress</div>
        </div>
      </div>
    </div>
  )
}

export default Profile
