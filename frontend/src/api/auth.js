import http from './http'

export const login = (data) => http.post('/users/login', data)
export const register = (data) => http.post('/users/register', data)
export const getMe = () => http.get('/users/me')
// Logout: backend chưa có, có thể xoá token phía client nếu cần
