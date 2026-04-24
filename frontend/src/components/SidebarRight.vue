<template>
  <v-card flat class="pa-2">
    <v-list>
      <v-list-item>
        <v-list-item-title>Thông tin người dùng</v-list-item-title>
      </v-list-item>
      <v-divider />
      <v-list-item v-if="user">
        <v-icon class="mr-2" color="primary">mdi-account</v-icon>
        <v-list-item-title>{{ user.email }}</v-list-item-title>
      </v-list-item>
      <v-list-item v-else>
        <v-list-item-title>Chưa đăng nhập</v-list-item-title>
      </v-list-item>
      <v-divider />
      <v-list-item>
        <v-list-item-title>Tips quản lý tài chính</v-list-item-title>
      </v-list-item>
      <v-list-item>
        <v-list-item-subtitle>Ghi chú chi tiêu mỗi ngày để kiểm soát tốt hơn!</v-list-item-subtitle>
      </v-list-item>
    </v-list>
  </v-card>
</template>

<script setup>
const props = defineProps({
  user: Object
})
</script>
