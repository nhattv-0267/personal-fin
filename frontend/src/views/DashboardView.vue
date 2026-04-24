<template>
  <v-container fluid class="dashboard-bg py-8">
    <v-row>
      <v-col cols="12">
        <h1 class="text-h3 font-weight-bold mb-6 primary--text">Tổng quan tài chính</h1>
      </v-col>
    </v-row>
    <v-row>
      <v-col cols="12" md="6">
        <v-card class="mb-6 elevation-12" color="primary" dark>
          <v-card-title class="text-h5">Thu nhập & Chi tiêu</v-card-title>
          <v-card-text>
            <div class="text-center">
              <v-icon size="48">mdi-chart-donut</v-icon>
              <div class="text-subtitle-1 mt-2">Biểu đồ tổng quan sẽ hiển thị ở đây</div>
            </div>
          </v-card-text>
        </v-card>
      </v-col>
      <v-col cols="12" md="6">
        <v-card class="mb-6 elevation-12 accent-card" color="secondary" dark>
          <v-card-title class="text-h5">Số dư hiện tại</v-card-title>
          <v-card-text>
            <div class="display-1 font-weight-bold">0₫</div>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup>
// Có thể import store/dashboard để lấy dữ liệu thực tế
</script>

<style scoped>
.dashboard-bg {
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  min-height: 90vh;
}
.primary--text {
  color: #1976d2 !important;
}
.accent-card {
  background: linear-gradient(135deg, #ffb300 0%, #ff7043 100%) !important;
}
</style>
