import http from './http'

export const getTransactions = (params) => http.get('/transactions', { params })
export const getTransaction = (id) => http.get(`/transactions/${id}`)
export const createTransaction = (data) => http.post('/transactions', data)
export const updateTransaction = (id, data) => http.put(`/transactions/${id}`, data)
export const deleteTransaction = (id) => http.delete(`/transactions/${id}`)
