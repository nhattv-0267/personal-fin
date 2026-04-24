import axios from 'axios'


const http = axios.create({
  baseURL: '/api',
  timeout: 10000,
})


// Add a request interceptor to attach the Bearer token if present
http.interceptors.request.use(
  (config) => {
    // Lấy token mới nhất từ localStorage
    const token = localStorage.getItem('token')
    if (token) {
      config.headers = config.headers || {}
      config.headers['Authorization'] = `Bearer ${token}`
    }
    // Log toàn bộ config trước khi gửi request
    if (config.url && config.url.includes('/categories')) {
      console.log('DEBUG axios request config:', config)
    }
    return config
  },
  (error) => Promise.reject(error)
)

export default http
