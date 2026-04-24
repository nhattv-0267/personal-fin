
<script setup>
import MainLayout from './layouts/MainLayout.vue'
import { useAuthStore } from './store/auth'
import { computed } from 'vue'

const auth = useAuthStore()
const isLoggedIn = computed(() => !!auth.user)
</script>

<template>
  <MainLayout v-if="isLoggedIn" />
  <router-view v-else />
</template>
