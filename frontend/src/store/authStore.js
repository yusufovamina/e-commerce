import { create } from 'zustand'

const useAuthStore = create((set) => ({
      user: null,
      token: null,
      isAuthenticated: false,

      setAuth: (user, tokens) => {
        localStorage.setItem('access_token', tokens.access)
        localStorage.setItem('refresh_token', tokens.refresh)
        localStorage.setItem('user', JSON.stringify(user))
        set({
          user,
          token: tokens.access,
          isAuthenticated: true,
        })
      },

      logout: () => {
        localStorage.removeItem('access_token')
        localStorage.removeItem('refresh_token')
        localStorage.removeItem('user')
        set({
          user: null,
          token: null,
          isAuthenticated: false,
        })
      },

      initAuth: () => {
        const token = localStorage.getItem('access_token')
        const userStr = localStorage.getItem('user')
        if (token && userStr) {
          set({
            user: JSON.parse(userStr),
            token,
            isAuthenticated: true,
          })
        }
      },
    })
)

export default useAuthStore

