import { Link } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import api from '../api/axios'
import { ShoppingBag, Star, Package } from 'lucide-react'

function Home() {
  const { data: products } = useQuery({
    queryKey: ['products', 'featured'],
    queryFn: async () => {
      const response = await api.get('/products/?is_active=true&limit=8')
      return response.data.results || response.data
    },
  })

  return (
    <div>
      {/* Hero Section */}
      <div className="relative bg-gradient-to-br from-primary-600 via-primary-700 to-primary-900 text-white py-24 rounded-3xl mb-12 overflow-hidden shadow-2xl">
        <div className="absolute inset-0 bg-grid-pattern opacity-10"></div>
        <div className="relative text-center z-10">
          <h1 className="text-6xl font-bold mb-6 animate-fade-in">
            Welcome to E-Commerce Store
          </h1>
          <p className="text-xl mb-10 text-primary-100">
            Discover amazing products at great prices
          </p>
          <Link 
            to="/products" 
            className="inline-flex items-center gap-2 btn bg-white text-primary-600 hover:bg-gray-100 text-lg px-8 py-4 shadow-xl hover:shadow-2xl transform hover:scale-105 transition-all"
          >
            Shop Now
            <ShoppingBag className="w-5 h-5" />
          </Link>
        </div>
        <div className="absolute bottom-0 left-0 right-0 h-20 bg-gradient-to-t from-white to-transparent"></div>
      </div>

      {/* Featured Products */}
      <div>
        <div className="flex items-center justify-between mb-8">
          <h2 className="text-4xl font-bold gradient-text">Featured Products</h2>
          <Link 
            to="/products" 
            className="text-primary-600 hover:text-primary-700 font-medium flex items-center gap-2"
          >
            View All
            <span>→</span>
          </Link>
        </div>
        {products && products.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {products.map((product) => (
              <Link
                key={product.id}
                to={`/products/${product.id}`}
                className="card-hover group"
              >
                <div className="relative overflow-hidden rounded-xl mb-4 bg-gray-100">
                  {product.images && product.images.length > 0 ? (
                    <img
                      src={product.images[0]}
                      alt={product.name}
                      className="w-full h-48 object-cover group-hover:scale-110 transition-transform duration-300"
                    />
                  ) : (
                    <div className="w-full h-48 flex items-center justify-center bg-gradient-to-br from-gray-200 to-gray-300">
                      <Package className="w-16 h-16 text-gray-400" />
                    </div>
                  )}
                  {product.discount_price && (
                    <div className="absolute top-3 right-3 bg-red-500 text-white px-3 py-1 rounded-full text-xs font-bold">
                      Sale
                    </div>
                  )}
                </div>
                <h3 className="font-bold text-lg mb-2 group-hover:text-primary-600 transition-colors">
                  {product.name}
                </h3>
                <p className="text-gray-600 text-sm mb-4 line-clamp-2">
                  {product.description}
                </p>
                <div className="flex justify-between items-center mb-3">
                  <div>
                    <span className="text-2xl font-bold text-primary-600">
                      ${product.final_price || product.price}
                    </span>
                    {product.discount_price && (
                      <span className="text-sm text-gray-500 line-through ml-2">
                        ${product.price}
                      </span>
                    )}
                  </div>
                </div>
                {product.stock > 0 ? (
                  <span className="badge badge-success">
                    In Stock ({product.stock})
                  </span>
                ) : (
                  <span className="badge badge-danger">Out of Stock</span>
                )}
              </Link>
            ))}
          </div>
        ) : (
          <div className="text-center py-16 card">
            <ShoppingBag className="w-20 h-20 text-gray-400 mx-auto mb-4" />
            <p className="text-gray-600 text-lg mb-4">No products available yet</p>
            <Link to="/admin/products" className="btn btn-primary">
              Add Products
            </Link>
          </div>
        )}
      </div>
    </div>
  )
}

export default Home

