import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { Link } from 'react-router-dom'
import api from '../api/axios'
import toast from 'react-hot-toast'
import { Trash2, Plus, Minus, ShoppingBag } from 'lucide-react'
import useAuthStore from '../store/authStore'

function Cart() {
  const { isAuthenticated } = useAuthStore()
  const queryClient = useQueryClient()

  const { data: cart, isLoading } = useQuery({
    queryKey: ['cart'],
    queryFn: async () => {
      const response = await api.get('/cart/')
      return response.data
    },
    enabled: isAuthenticated,
  })

  const updateMutation = useMutation({
    mutationFn: async ({ productId, quantity }) => {
      await api.put('/cart/', { product_id: productId, quantity })
    },
    onSuccess: () => {
      queryClient.invalidateQueries(['cart'])
      toast('Cart updated', {
        icon: '🛒',
        style: {
          background: '#ef4444',
          color: '#fff',
          borderRadius: '12px',
          padding: '16px',
        },
        iconTheme: {
          primary: '#fff',
          secondary: '#ef4444',
        },
      })
    },
  })

  const removeMutation = useMutation({
    mutationFn: async (productId) => {
      await api.delete('/cart/', { data: { product_id: productId } })
    },
    onSuccess: () => {
      queryClient.invalidateQueries(['cart'])
      toast('Item removed', {
        icon: '🗑️',
        style: {
          background: '#ef4444',
          color: '#fff',
          borderRadius: '12px',
          padding: '16px',
        },
        iconTheme: {
          primary: '#fff',
          secondary: '#ef4444',
        },
      })
    },
  })

  if (!isAuthenticated) {
    return (
      <div className="text-center py-12">
        <ShoppingBag className="w-16 h-16 text-gray-400 mx-auto mb-4" />
        <p className="text-gray-600 mb-4">Please login to view your cart</p>
        <Link to="/login" className="btn btn-primary">
          Login
        </Link>
      </div>
    )
  }

  if (isLoading) {
    return <div className="text-center py-12">Loading cart...</div>
  }

  if (!cart || !cart.items || cart.items.length === 0) {
    return (
      <div className="text-center py-12">
        <ShoppingBag className="w-16 h-16 text-gray-400 mx-auto mb-4" />
        <p className="text-gray-600 mb-4">Your cart is empty</p>
        <Link to="/products" className="btn btn-primary">
          Browse Products
        </Link>
      </div>
    )
  }

  return (
    <div>
      <div className="mb-8">
        <h1 className="text-4xl font-bold gradient-text mb-2">Shopping Cart</h1>
        <p className="text-gray-600">Review your items before checkout</p>
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 space-y-4">
            {cart.items.map((item) => (
              <div key={item.product_id} className="card flex items-center gap-4 hover:shadow-xl transition-shadow">
              <div className="flex-1">
                <h3 className="font-semibold text-lg">{item.product_name}</h3>
                <p className="text-gray-600">${item.product_price} each</p>
              </div>
              <div className="flex items-center gap-2">
                <button
                  onClick={() =>
                    updateMutation.mutate({
                      productId: item.product_id,
                      quantity: item.quantity - 1,
                    })
                  }
                  className="p-1 hover:bg-gray-100 rounded"
                >
                  <Minus className="w-4 h-4" />
                </button>
                <span className="w-8 text-center">{item.quantity}</span>
                <button
                  onClick={() =>
                    updateMutation.mutate({
                      productId: item.product_id,
                      quantity: item.quantity + 1,
                    })
                  }
                  className="p-1 hover:bg-gray-100 rounded"
                >
                  <Plus className="w-4 h-4" />
                </button>
              </div>
              <div className="text-right">
                <p className="font-semibold">${item.subtotal}</p>
                <button
                  onClick={() => removeMutation.mutate(item.product_id)}
                  className="text-red-500 hover:text-red-700 mt-2"
                >
                  <Trash2 className="w-4 h-4" />
                </button>
              </div>
            </div>
          ))}
        </div>
        <div className="lg:col-span-1">
          <div className="card sticky top-24">
            <h2 className="text-xl font-bold mb-4">Order Summary</h2>
            <div className="space-y-2 mb-4">
              <div className="flex justify-between">
                <span>Subtotal</span>
                <span>${cart.total_price}</span>
              </div>
              <div className="flex justify-between">
                <span>Items</span>
                <span>{cart.total_items}</span>
              </div>
            </div>
            <div className="border-t pt-4 mb-4">
              <div className="flex justify-between font-bold text-lg">
                <span>Total</span>
                <span>${cart.total_price}</span>
              </div>
            </div>
            <Link to="/checkout" className="btn btn-primary w-full">
              Proceed to Checkout
            </Link>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Cart

