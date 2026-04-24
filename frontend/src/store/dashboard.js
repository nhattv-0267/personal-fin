import { defineStore } from 'pinia'
import { getDashboard } from '../api/dashboard'

export const useDashboardStore = defineStore('dashboard', {
  state: () => ({
    summary: null,
    loading: false,
    error: null,
  }),
  actions: {
    async fetchDashboard() {
      this.loading = true
      this.error = null
      try {
        const { data } = await getDashboard()
        this.summary = data
      } catch (e) {
        this.error = e.response?.data?.detail || 'Lỗi tải tổng quan'
      } finally {
        this.loading = false
      }
    },
  },
})
