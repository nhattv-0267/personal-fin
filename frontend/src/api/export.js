import http from './http'

export const exportExcel = () => http.get('/export', { responseType: 'blob' })
