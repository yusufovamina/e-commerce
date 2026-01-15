import { useState } from 'react'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { useNavigate } from 'react-router-dom'
import { useForm } from 'react-hook-form'
import api from '../api/axios'
import toast from 'react-hot-toast'

function Checkout() {
  const navigate = useNavigate()
  const queryClient = useQueryClient()
  const { register, handleSubmit, formState: { errors } } = useForm()

  const { data: cart } = useQuery({
    queryKey: ['cart'],
    queryFn: async () => {
      const response = await api.get('/cart/')
      return response.data
    },
  })

  const createOrderMutation = useMutation({
    mutationFn: async (data) => {
      const response = await api.post('/orders/', {
        shipping_address: {
          street_address: data.street_address,
          city: data.city,
          state: data.state,
          postal_code: data.postal_code,
          country: data.country || 'USA',
        },
        shipping_cost: '0.00',
      })
      return response.data
    },
    onSuccess: (order) => {
      queryClient.invalidateQueries(['cart'])
      queryClient.invalidateQueries(['orders'])
      toast.success('Order created successfully!')
      navigate(`/orders/${order.id}`)
    },
    onError: (error) => {
      toast.error(error.response?.data?.error || 'Failed to create order')
    },
  })

  const onSubmit = (data) => {
    createOrderMutation.mutate(data)
  }

  if (!cart || !cart.items || cart.items.length === 0) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-600 mb-4">Your cart is empty</p>
        <button onClick={() => navigate('/products')} className="btn btn-primary">
          Browse Products
        </button>
      </div>
    )
  }

  return (
    <div>
      <div className="mb-8">
        <h1 className="text-4xl font-bold gradient-text mb-2">Checkout</h1>
        <p className="text-gray-600">Complete your order</p>
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <div>
          <h2 className="text-2xl font-bold mb-6">Shipping Information</h2>
          <form onSubmit={handleSubmit(onSubmit)} className="card space-y-4">
          <div>
            <label className="block text-sm font-medium mb-2">Street Address</label>
            <input
              {...register('street_address', { required: 'Street address is required' })}
              className="input"
            />
            {errors.street_address && (
              <p className="text-red-500 text-sm mt-1">{errors.street_address.message}</p>
            )}
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium mb-2">City</label>
              <input
                {...register('city', { required: 'City is required' })}
                className="input"
              />
              {errors.city && (
                <p className="text-red-500 text-sm mt-1">{errors.city.message}</p>
              )}
            </div>

            <div>
              <label className="block text-sm font-medium mb-2">State</label>
              <input
                {...register('state', { required: 'State is required' })}
                className="input"
              />
              {errors.state && (
                <p className="text-red-500 text-sm mt-1">{errors.state.message}</p>
              )}
            </div>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium mb-2">Postal Code</label>
              <input
                {...register('postal_code', { required: 'Postal code is required' })}
                className="input"
              />
              {errors.postal_code && (
                <p className="text-red-500 text-sm mt-1">{errors.postal_code.message}</p>
              )}
            </div>

            <div>
              <label className="block text-sm font-medium mb-2">Country</label>
              <input
                {...register('country')}
                defaultValue="USA"
                className="input"
              />
            </div>
          </div>

          <button
            type="submit"
            disabled={createOrderMutation.isPending}
            className="btn btn-primary w-full"
          >
            {createOrderMutation.isPending ? 'Processing...' : 'Place Order'}
          </button>
        </form>
        </div>

        <div>
          <h2 className="text-2xl font-bold mb-6">Order Summary</h2>
          <div className="card sticky top-24">
          <div className="space-y-4 mb-6">
            {cart.items.map((item) => (
              <div key={item.product_id} className="flex justify-between">
                <div>
                  <p className="font-medium">{item.product_name}</p>
                  <p className="text-sm text-gray-600">Qty: {item.quantity}</p>
                </div>
                <p className="font-medium">${item.subtotal}</p>
              </div>
            ))}
          </div>

          <div className="border-t pt-4 space-y-2">
            <div className="flex justify-between">
              <span>Subtotal</span>
              <span>${cart.total_price}</span>
            </div>
            <div className="flex justify-between font-bold text-lg pt-2 border-t">
              <span>Total</span>
              <span>${cart.total_price}</span>
            </div>
          </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Checkout

