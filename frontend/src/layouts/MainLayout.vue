<template>
  <v-app>
    <HeaderBar :user="user" @logout="logout" />
    <v-container fluid class="pa-0 fill-height">
      <v-row no-gutters class="fill-height">
        <v-col cols="12" md="2" class="d-none d-md-flex">
          <SidebarLeft :categories="categories" />
        </v-col>
        <v-col cols="12" md="8" class="main-content">
          <router-view />
        </v-col>
        <v-col cols="12" md="2" class="d-none d-md-flex">
          <SidebarRight :user="user" />
        </v-col>
      </v-row>
    </v-container>
    <FooterBar />
    <v-snackbar v-model="snackbar.show" :color="snackbar.color" top right>
      {{ snackbar.message }}
    </v-snackbar>
  </v-app>
</template>

<script setup>
import { computed, ref, onMounted } from 'vue'
import { useAuthStore } from '../store/auth'
import { useCategoryStore } from '../store/category'
import HeaderBar from '../components/HeaderBar.vue'
import FooterBar from '../components/FooterBar.vue'
import SidebarLeft from '../components/SidebarLeft.vue'
import SidebarRight from '../components/SidebarRight.vue'

const snackbar = ref({ show: false, message: '', color: 'success' })
const auth = useAuthStore()
const categoryStore = useCategoryStore()
const user = computed(() => auth.user)
const categories = computed(() => categoryStore.items)

async function logout() {
  await auth.logoutAction()
  snackbar.value = { show: true, message: 'Đã đăng xuất', color: 'success' }
}

onMounted(() => {
  auth.fetchMe()
  categoryStore.fetchCategories()
})
</script>

<style scoped>
.main-content {
  min-height: 80vh;
}
</style>
