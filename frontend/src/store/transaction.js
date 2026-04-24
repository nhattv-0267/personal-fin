import { defineStore } from 'pinia'
import {
  getTransactions,
  getTransaction,
  createTransaction,
  updateTransaction,
  deleteTransaction,
} from '../api/transaction'

export const useTransactionStore = defineStore('transaction', {
  state: () => ({
    items: [],
    loading: false,
    error: null,
  }),
  actions: {
    async fetchTransactions(params) {
      this.loading = true
      this.error = null
      try {
        const { data } = await getTransactions(params)
        this.items = data.items
      } catch (e) {
        this.error = e.response?.data?.detail || 'Lỗi tải giao dịch'
      } finally {
        this.loading = false
      }
    },
    async addTransaction(payload) {
      await createTransaction(payload)
      await this.fetchTransactions()
    },
    async updateTransaction(id, payload) {
      await updateTransaction(id, payload)
      await this.fetchTransactions()
    },
    async removeTransaction(id) {
      await deleteTransaction(id)
      await this.fetchTransactions()
    },
  },
})
