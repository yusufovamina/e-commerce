import { useParams } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { useForm } from 'react-hook-form'
import api from '../api/axios'
import toast from 'react-hot-toast'
import useAuthStore from '../store/authStore'
import { ShoppingCart, Star, Package } from 'lucide-react'

function ProductDetail() {
  const { id } = useParams()
  const { isAuthenticated } = useAuthStore()
  const queryClient = useQueryClient()
  const { register, handleSubmit, watch } = useForm({ defaultValues: { quantity: 1 } })

  const { data: product, isLoading } = useQuery({
    queryKey: ['product', id],
    queryFn: async () => {
      const response = await api.get(`/products/${id}/`)
      return response.data
    },
  })

  const addToCartMutation = useMutation({
    mutationFn: async ({ productId, quantity }) => {
      await api.post('/cart/', { product_id: productId, quantity })
    },
    onSuccess: () => {
      queryClient.invalidateQueries(['cart'])
      toast('Added to cart!', {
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
    onError: (error) => {
      toast.error(error.response?.data?.error || 'Failed to add to cart')
    },
  })

  const onSubmit = (data) => {
    if (!isAuthenticated) {
      toast.error('Please login to add items to cart')
      return
    }
    addToCartMutation.mutate({ productId: id, quantity: parseInt(data.quantity) })
  }

  if (isLoading) {
    return <div className="text-center py-12">Loading...</div>
  }

  if (!product) {
    return <div className="text-center py-12">Product not found</div>
  }

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
      <div className="card overflow-hidden p-0">
        {product.images && product.images.length > 0 ? (
          <img
            src={product.images[0]}
            alt={product.name}
            className="w-full h-96 object-cover"
          />
        ) : (
          <div className="w-full h-96 bg-gradient-to-br from-gray-200 to-gray-300 flex items-center justify-center">
            <Package className="w-24 h-24 text-gray-400" />
          </div>
        )}
      </div>

      <div className="card">
        <h1 className="text-4xl font-bold mb-4 gradient-text">{product.name}</h1>
        <div className="mb-6">
          <div className="flex items-baseline gap-3">
            <span className="text-4xl font-bold text-primary-600">
              ${product.final_price || product.price}
            </span>
            {product.discount_price && (
              <>
                <span className="text-2xl text-gray-500 line-through">
                  ${product.price}
                </span>
                <span className="badge badge-danger">
                  {product.discount_percentage?.toFixed(0)}% OFF
                </span>
              </>
            )}
          </div>
        </div>

        <p className="text-gray-600 mb-6">{product.description}</p>

        <div className="mb-6 space-y-3">
          <div className="flex items-center gap-2">
            <span className="font-semibold">Category:</span>
            <span className="badge badge-primary">{product.category}</span>
          </div>
          {product.tags && product.tags.length > 0 && (
            <div className="flex flex-wrap gap-2">
              <span className="font-semibold">Tags:</span>
              {product.tags.map((tag, idx) => (
                <span key={idx} className="badge badge-secondary">{tag}</span>
              ))}
            </div>
          )}
          <div className="flex items-center gap-2">
            <span className="font-semibold">Stock:</span>
            {product.stock > 0 ? (
              <span className="badge badge-success">In Stock ({product.stock})</span>
            ) : (
              <span className="badge badge-danger">Out of Stock</span>
            )}
          </div>
        </div>

        {product.stock > 0 && (
          <form onSubmit={handleSubmit(onSubmit)} className="flex gap-4">
            <div className="flex items-center border-2 border-gray-200 rounded-xl overflow-hidden">
              <button
                type="button"
                onClick={() => {
                  const current = watch('quantity') || 1
                  if (current > 1) {
                    reset({ quantity: current - 1 })
                  }
                }}
                className="px-4 py-3 hover:bg-gray-100 transition-colors"
              >
                -
              </button>
              <input
                type="number"
                min="1"
                max={product.stock}
                {...register('quantity', { required: true, min: 1, max: product.stock })}
                className="w-20 text-center border-0 focus:ring-0"
              />
              <button
                type="button"
                onClick={() => {
                  const current = watch('quantity') || 1
                  if (current < product.stock) {
                    reset({ quantity: current + 1 })
                  }
                }}
                className="px-4 py-3 hover:bg-gray-100 transition-colors"
              >
                +
              </button>
            </div>
            <button
              type="submit"
              disabled={addToCartMutation.isPending}
              className="btn btn-primary flex-1 flex items-center justify-center gap-2 text-lg"
            >
              <ShoppingCart className="w-5 h-5" />
              {addToCartMutation.isPending ? 'Adding...' : 'Add to Cart'}
            </button>
          </form>
        )}
      </div>
    </div>
  )
}

export default ProductDetail

