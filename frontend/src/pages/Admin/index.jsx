import { Routes, Route, NavLink } from 'react-router-dom'
import Dashboard from './Dashboard'
import Products from './Products'
import Users from './Users'
import { LayoutDashboard, Package, Users as UsersIcon } from 'lucide-react'

function Admin() {
  const navItems = [
    { path: '/admin', icon: LayoutDashboard, label: 'Dashboard', component: Dashboard },
    { path: '/admin/products', icon: Package, label: 'Products', component: Products },
    { path: '/admin/users', icon: UsersIcon, label: 'Users', component: Users },
  ]

  return (
    <div className="flex gap-6">
      {/* Sidebar */}
      <aside className="w-64 flex-shrink-0">
        <div className="card sticky top-24">
          <h2 className="text-lg font-bold mb-6 gradient-text">Admin Panel</h2>
          <nav className="space-y-2">
            {navItems.map((item) => {
              const Icon = item.icon
              return (
                <NavLink
                  key={item.path}
                  to={item.path}
                  end={item.path === '/admin'}
                  className={({ isActive }) =>
                    `flex items-center space-x-3 px-4 py-3 rounded-xl transition-colors ${
                      isActive
                        ? 'bg-gradient-to-r from-primary-600 to-primary-700 text-white shadow-lg'
                        : 'text-gray-700 hover:bg-gray-100'
                    }`
                  }
                >
                  <Icon className="w-5 h-5" />
                  <span className="font-medium">{item.label}</span>
                </NavLink>
              )
            })}
          </nav>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1">
        <Routes>
          {navItems.map((item) => (
            <Route key={item.path} path={item.path.replace('/admin', '')} element={<item.component />} />
          ))}
          <Route path="" element={<Dashboard />} />
        </Routes>
      </main>
    </div>
  )
}

export default Admin

