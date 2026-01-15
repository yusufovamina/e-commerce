import { useState } from 'react'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { useForm } from 'react-hook-form'
import api from '../../api/axios'
import toast from 'react-hot-toast'
import { Plus, Edit, Trash2, Search, X } from 'lucide-react'

function AdminProducts() {
  const [showModal, setShowModal] = useState(false)
  const [editingProduct, setEditingProduct] = useState(null)
  const queryClient = useQueryClient()
  const { register, handleSubmit, reset, formState: { errors } } = useForm()

  const { data: products, isLoading } = useQuery({
    queryKey: ['admin', 'products'],
    queryFn: async () => {
      const response = await api.get('/products/')
      return response.data.results || response.data
    },
  })

  const { data: categoriesData } = useQuery({
    queryKey: ['categories'],
    queryFn: async () => {
      const response = await api.get('/products/categories/')
      return response.data.categories || []
    },
  })

  const categories = categoriesData || []

  const createMutation = useMutation({
    mutationFn: async (data) => {
      const response = await api.post('/products/', data)
      return response.data
    },
    onSuccess: () => {
      queryClient.invalidateQueries(['admin', 'products'])
      toast.success('Product created successfully!')
      setShowModal(false)
      reset()
    },
    onError: (error) => {
      toast.error(error.response?.data?.error || 'Failed to create product')
    },
  })

  const updateMutation = useMutation({
    mutationFn: async ({ id, data }) => {
      const response = await api.put(`/products/${id}/`, data)
      return response.data
    },
    onSuccess: () => {
      queryClient.invalidateQueries(['admin', 'products'])
      toast.success('Product updated successfully!')
      setShowModal(false)
      setEditingProduct(null)
      reset()
    },
    onError: (error) => {
      toast.error(error.response?.data?.error || 'Failed to update product')
    },
  })

  const deleteMutation = useMutation({
    mutationFn: async (id) => {
      await api.delete(`/products/${id}/`)
    },
    onSuccess: () => {
      queryClient.invalidateQueries(['admin', 'products'])
      toast.success('Product deleted successfully!')
    },
    onError: (error) => {
      toast.error(error.response?.data?.error || 'Failed to delete product')
    },
  })

  const onSubmit = (data) => {
    const productData = {
      ...data,
      price: parseFloat(data.price),
      discount_price: data.discount_price ? parseFloat(data.discount_price) : null,
      stock: parseInt(data.stock),
      tags: data.tags ? data.tags.split(',').map(t => t.trim()) : [],
      images: data.images ? data.images.split(',').map(i => i.trim()) : [],
    }

    if (editingProduct) {
      updateMutation.mutate({ id: editingProduct.id, data: productData })
    } else {
      createMutation.mutate(productData)
    }
  }

  const handleEdit = (product) => {
    setEditingProduct(product)
    reset({
      name: product.name,
      description: product.description,
      price: product.price,
      discount_price: product.discount_price || '',
      category: product.category,
      stock: product.stock,
      tags: product.tags?.join(', ') || '',
      images: product.images?.join(', ') || '',
      is_active: product.is_active,
    })
    setShowModal(true)
  }

  const handleDelete = (id) => {
    if (window.confirm('Are you sure you want to delete this product?')) {
      deleteMutation.mutate(id)
    }
  }

  if (isLoading) {
    return <div className="text-center py-12">Loading products...</div>
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-4xl font-bold gradient-text mb-2">Manage Products</h1>
          <p className="text-gray-600">Create, edit, and manage your product catalog</p>
        </div>
        <button
          onClick={() => {
            setEditingProduct(null)
            reset()
            setShowModal(true)
          }}
          className="btn btn-primary flex items-center gap-2"
        >
          <Plus className="w-5 h-5" />
          Add Product
        </button>
      </div>

      {/* Products Table */}
      <div className="card overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="border-b border-gray-200">
              <th className="text-left py-4 px-4 font-semibold text-gray-700">Name</th>
              <th className="text-left py-4 px-4 font-semibold text-gray-700">Category</th>
              <th className="text-left py-4 px-4 font-semibold text-gray-700">Price</th>
              <th className="text-left py-4 px-4 font-semibold text-gray-700">Stock</th>
              <th className="text-left py-4 px-4 font-semibold text-gray-700">Status</th>
              <th className="text-right py-4 px-4 font-semibold text-gray-700">Actions</th>
            </tr>
          </thead>
          <tbody>
            {products && products.length > 0 ? (
              products.map((product) => (
                <tr key={product.id} className="border-b border-gray-100 hover:bg-gray-50">
                  <td className="py-4 px-4">
                    <div className="font-medium">{product.name}</div>
                    <div className="text-sm text-gray-500 truncate max-w-xs">
                      {product.description}
                    </div>
                  </td>
                  <td className="py-4 px-4">
                    <span className="badge badge-primary">{product.category}</span>
                  </td>
                  <td className="py-4 px-4">
                    <div className="font-semibold">${product.final_price || product.price}</div>
                    {product.discount_price && (
                      <div className="text-sm text-gray-500 line-through">
                        ${product.price}
                      </div>
                    )}
                  </td>
                  <td className="py-4 px-4">
                    <span className={product.stock > 0 ? 'text-green-600 font-semibold' : 'text-red-600 font-semibold'}>
                      {product.stock}
                    </span>
                  </td>
                  <td className="py-4 px-4">
                    {product.is_active ? (
                      <span className="badge badge-success">Active</span>
                    ) : (
                      <span className="badge badge-warning">Inactive</span>
                    )}
                  </td>
                  <td className="py-4 px-4">
                    <div className="flex justify-end space-x-2">
                      <button
                        onClick={() => handleEdit(product)}
                        className="p-2 text-blue-600 hover:bg-blue-50 rounded-lg transition-colors"
                      >
                        <Edit className="w-5 h-5" />
                      </button>
                      <button
                        onClick={() => handleDelete(product.id)}
                        className="p-2 text-red-600 hover:bg-red-50 rounded-lg transition-colors"
                      >
                        <Trash2 className="w-5 h-5" />
                      </button>
                    </div>
                  </td>
                </tr>
              ))
            ) : (
              <tr>
                <td colSpan="6" className="py-12 text-center text-gray-500">
                  No products found. Create your first product!
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>

      {/* Create/Edit Modal */}
      {showModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
          <div className="bg-white rounded-2xl shadow-2xl max-w-2xl w-full max-h-[90vh] overflow-y-auto">
            <div className="p-6 border-b border-gray-200 flex justify-between items-center">
              <h2 className="text-2xl font-bold">
                {editingProduct ? 'Edit Product' : 'Create Product'}
              </h2>
              <button
                onClick={() => {
                  setShowModal(false)
                  setEditingProduct(null)
                  reset()
                }}
                className="p-2 hover:bg-gray-100 rounded-lg"
              >
                <X className="w-6 h-6" />
              </button>
            </div>
            <form onSubmit={handleSubmit(onSubmit)} className="p-6 space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium mb-2">Product Name *</label>
                  <input
                    {...register('name', { required: 'Name is required' })}
                    className="input"
                  />
                  {errors.name && (
                    <p className="text-red-500 text-sm mt-1">{errors.name.message}</p>
                  )}
                </div>
                <div>
                  <label className="block text-sm font-medium mb-2">Category *</label>
                  <select
                    {...register('category', { required: 'Category is required' })}
                    className="input"
                  >
                    <option value="">Select a category</option>
                    {categories.map((cat) => (
                      <option key={cat} value={cat}>
                        {cat}
                      </option>
                    ))}
                  </select>
                  {errors.category && (
                    <p className="text-red-500 text-sm mt-1">{errors.category.message}</p>
                  )}
                </div>
              </div>

              <div>
                <label className="block text-sm font-medium mb-2">Description *</label>
                <textarea
                  {...register('description', { required: 'Description is required' })}
                  rows="3"
                  className="input"
                />
                {errors.description && (
                  <p className="text-red-500 text-sm mt-1">{errors.description.message}</p>
                )}
              </div>

              <div className="grid grid-cols-3 gap-4">
                <div>
                  <label className="block text-sm font-medium mb-2">Price *</label>
                  <input
                    type="number"
                    step="0.01"
                    {...register('price', { required: 'Price is required', min: 0 })}
                    className="input"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium mb-2">Discount Price</label>
                  <input
                    type="number"
                    step="0.01"
                    {...register('discount_price', { min: 0 })}
                    className="input"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium mb-2">Stock *</label>
                  <input
                    type="number"
                    {...register('stock', { required: 'Stock is required', min: 0 })}
                    className="input"
                  />
                </div>
              </div>

              <div>
                <label className="block text-sm font-medium mb-2">Tags (comma-separated)</label>
                <input
                  {...register('tags')}
                  placeholder="electronics, laptop, computer"
                  className="input"
                />
              </div>

              <div>
                <label className="block text-sm font-medium mb-2">Image URLs (comma-separated)</label>
                <input
                  {...register('images')}
                  placeholder="https://example.com/image1.jpg, https://example.com/image2.jpg"
                  className="input"
                />
              </div>

              <div className="flex items-center">
                <input
                  type="checkbox"
                  {...register('is_active')}
                  defaultChecked
                  className="w-4 h-4 text-primary-600 rounded"
                />
                <label className="ml-2 text-sm font-medium">Active</label>
              </div>

              <div className="flex justify-end space-x-3 pt-4 border-t">
                <button
                  type="button"
                  onClick={() => {
                    setShowModal(false)
                    setEditingProduct(null)
                    reset()
                  }}
                  className="btn btn-secondary"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={createMutation.isPending || updateMutation.isPending}
                  className="btn btn-primary"
                >
                  {createMutation.isPending || updateMutation.isPending
                    ? 'Saving...'
                    : editingProduct
                    ? 'Update Product'
                    : 'Create Product'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  )
}

export default AdminProducts

