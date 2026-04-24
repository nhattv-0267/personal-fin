import { defineStore } from 'pinia'
import {
  getCategories,
  getCategory,
  createCategory,
  updateCategory,
  deleteCategory,
} from '../api/category'

export const useCategoryStore = defineStore('category', {
  state: () => ({
    items: [],
    loading: false,
    error: null,
  }),
  actions: {
    async fetchCategories() {
      this.loading = true
      this.error = null
      try {
        const { data } = await getCategories()
        this.items = data.items
      } catch (e) {
        this.error = e.response?.data?.detail || 'Lỗi tải danh mục'
      } finally {
        this.loading = false
      }
    },
    async addCategory(payload) {
      await createCategory(payload)
      await this.fetchCategories()
    },
    async updateCategory(id, payload) {
      await updateCategory(id, payload)
      await this.fetchCategories()
    },
    async removeCategory(id) {
      await deleteCategory(id)
      await this.fetchCategories()
    },
  },
})
