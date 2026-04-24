<template>
  <v-container fluid>
    <h1 class="text-h4 mb-4">Danh mục</h1>
    <v-card>
      <v-card-title>
        Danh sách danh mục
        <v-spacer></v-spacer>
        <v-btn color="primary">Thêm danh mục</v-btn>
      </v-card-title>
      <v-data-table :headers="headers" :items="categories" :loading="loading" class="elevation-1">
      </v-data-table>
      <v-alert v-if="error" type="error" class="mt-3">{{ error }}</v-alert>
    </v-card>
  </v-container>
</template>

<script setup>

// DEBUG: log token trước khi gọi API
console.log('DEBUG token in localStorage:', localStorage.getItem('token'))

const headers = ref([
  { text: 'Tên danh mục', value: 'name' },
  { text: 'Loại', value: 'type' },
])
const categories = ref([])
const loading = ref(false)
const error = ref(null)

onMounted(async () => {
  loading.value = true
  error.value = null
  try {
    const { data } = await getCategories()
    categories.value = data
  } catch (e) {
    if (e?.response?.status === 401) {
      error.value = 'Phiên đăng nhập hết hạn hoặc không hợp lệ.'
    } else {
      error.value = 'Lỗi tải danh mục.'
    }
  } finally {
    loading.value = false
  }
})
</script>
