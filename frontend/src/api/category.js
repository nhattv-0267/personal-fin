import http from './http'

export const getCategories = () => {
	// Log trước khi gửi request
	console.log('DEBUG getCategories: token in localStorage:', localStorage.getItem('token'))
	return http.get('/categories/').then(res => {
		// Log response
		console.log('DEBUG getCategories response:', res)
		return res
	})
}
export const getCategory = (id) => http.get(`/categories/${id}/`)
export const createCategory = (data) => http.post('/categories/', data)
export const updateCategory = (id, data) => http.put(`/categories/${id}/`, data)
export const deleteCategory = (id) => http.delete(`/categories/${id}/`)
