import { Navigate } from 'react-router-dom'
import useAuthStore from '../store/authStore'

function AdminRoute({ children }) {
  const { isAuthenticated, user } = useAuthStore()

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />
  }

  if (user?.role !== 'ADMIN') {
    return (
      <div className="text-center py-12">
        <h2 className="text-2xl font-bold text-gray-900 mb-4">Access Denied</h2>
        <p className="text-gray-600 mb-6">You need admin privileges to access this page.</p>
        <a href="/" className="btn btn-primary">
          Go Home
        </a>
      </div>
    )
  }

  return children
}

export default AdminRoute

