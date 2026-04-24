<template>
  <v-container fluid>
    <h1 class="text-h4 mb-4">Giao dịch</h1>
    <v-card>
      <v-card-title>
        Danh sách giao dịch
        <v-spacer></v-spacer>
        <v-btn color="primary">Thêm giao dịch</v-btn>
      </v-card-title>
      <v-data-table :headers="headers" :items="[]" class="elevation-1">
        <template #item.amount="{ item }">
          <span>{{ item.amount }}₫</span>
        </template>
      </v-data-table>
    </v-card>
  </v-container>
</template>

<script setup>
import { ref } from 'vue'
const headers = ref([
  { text: 'Ngày', value: 'date' },
  { text: 'Danh mục', value: 'category' },
  { text: 'Ghi chú', value: 'note' },
  { text: 'Số tiền', value: 'amount' },
])
</script>
