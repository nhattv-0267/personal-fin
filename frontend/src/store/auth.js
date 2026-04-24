import { defineStore } from 'pinia'
import { login, register, getMe } from '../api/auth'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    loading: false,
    error: null,
  }),
  actions: {
    async loginAction(payload) {
      this.loading = true
      this.error = null
      try {
        const { data } = await login(payload)
        // Save all tokens and expiry info
        if (data.access_token) {
          localStorage.setItem('token', data.access_token)
        }
        if (data.refresh_token) {
          localStorage.setItem('refresh_token', data.refresh_token)
        }
        if (data.expired_at) {
          localStorage.setItem('expired_at', data.expired_at)
        }
        // Fetch user info after login
        const me = await getMe()
        this.user = me.data.user || me.data
        return data
      } catch (e) {
        this.error = e.response?.data?.detail || 'Đăng nhập thất bại'
        throw e
      } finally {
        this.loading = false
      }
    },
    async registerAction(payload) {
      this.loading = true
      this.error = null
      try {
        const { data } = await register(payload)
        this.user = data.user
        return data
      } catch (e) {
        this.error = e.response?.data?.detail || 'Đăng ký thất bại'
        throw e
      } finally {
        this.loading = false
      }
    },
    async fetchMe() {
      this.loading = true
      try {
        const { data } = await getMe()
        this.user = data.user
      } catch (e) {
        this.user = null
        // Nếu lỗi xác thực, xóa token khỏi localStorage để tránh vòng lặp
        if (e?.response?.status === 401) {
          localStorage.removeItem('token')
          localStorage.removeItem('refresh_token')
          localStorage.removeItem('expired_at')
        }
      } finally {
        this.loading = false
      }
    },
    async logoutAction() {
      await logout()
      this.user = null
    },
  },
})
