
import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../store/auth'

const routes = [
  { path: '/login', name: 'Login', component: () => import('../views/LoginView.vue'), meta: { public: true } },
  { path: '/register', name: 'Register', component: () => import('../views/RegisterView.vue'), meta: { public: true } },
  { path: '/dashboard', name: 'Dashboard', component: () => import('../views/DashboardView.vue') },
  { path: '/transactions', name: 'Transactions', component: () => import('../views/TransactionsView.vue') },
  { path: '/categories', name: 'Categories', component: () => import('../views/CategoriesView.vue') },
  { path: '/export', name: 'Export', component: () => import('../views/ExportView.vue') },
  { path: '/', redirect: '/login' }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Route guard: bắt buộc login với các trang không public
router.beforeEach(async (to, from) => {
  const publicPage = to.meta.public
  const auth = useAuthStore()
  // Nếu chưa fetch user thì fetch
  if (auth.user === null && !publicPage) {
    await auth.fetchMe()
  }
  if (!publicPage && !auth.user) {
    return { path: '/login', query: { redirect: to.fullPath } }
  } else if ((to.path === '/login' || to.path === '/register') && auth.user) {
    // Nếu vừa login xong, giữ nguyên trang hiện tại nếu có redirect
    if (from.path && from.path !== '/login' && from.path !== '/register' && from.path !== '/') {
      return from.fullPath
    }
    return '/dashboard'
  }
  // return undefined để tiếp tục
})

export default router
