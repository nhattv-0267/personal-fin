
<template>
  <v-container class="fill-height" fluid>
    <v-row align="center" justify="center">
      <v-col cols="12" sm="8" md="4">
        <v-card class="pa-4">
          <v-card-title class="text-h5">Đăng nhập</v-card-title>
          <v-card-text>
            <v-form @submit.prevent="onLogin">
              <v-text-field
                v-model="email"
                label="Email"
                type="email"
                required
                :disabled="loading"
                prepend-inner-icon="mdi-email"
                class="mb-3"
                autocomplete="username"
              />
              <v-text-field
                v-model="password"
                label="Mật khẩu"
                type="password"
                required
                :disabled="loading"
                prepend-inner-icon="mdi-lock"
                class="mb-3"
                autocomplete="current-password"
              />
              <v-btn :loading="loading" color="primary" block class="mt-2" type="submit">Đăng nhập</v-btn>
              <v-alert v-if="error" type="error" class="mt-3">{{ error }}</v-alert>
            </v-form>
          </v-card-text>
          <v-card-actions>
            <v-spacer></v-spacer>
            <router-link to="/register">Chưa có tài khoản? Đăng ký</router-link>
          </v-card-actions>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../store/auth'

const email = ref('')
const password = ref('')
const router = useRouter()
const auth = useAuthStore()
const loading = computed(() => auth.loading)
const error = computed(() => auth.error)

async function onLogin() {
  try {
    await auth.loginAction({ email: email.value, password: password.value })
    router.push('/dashboard')
  } catch (e) {
    // error handled in store
  }
}
</script>
