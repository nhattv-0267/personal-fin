

<template>
  <v-container class="register-bg fill-height" fluid>
    <v-row align="center" justify="center" class="fill-height">
      <v-col cols="12" sm="8" md="5" lg="4">
        <v-card class="pa-6 elevation-10 register-card">
          <v-card-title class="text-h4 font-weight-bold text-center mb-2">Đăng ký tài khoản mới</v-card-title>
          <v-card-text>
            <v-form @submit.prevent="onRegister" validate-on="submit" ref="formRef">
              <v-text-field
                v-model="email"
                label="Email"
                type="email"
                required
                :disabled="loading"
                prepend-inner-icon="mdi-email"
                class="mb-4"
                autocomplete="username"
                :rules="[rules.required, rules.email]"
              />
              <v-text-field
                v-model="password"
                label="Mật khẩu"
                type="password"
                required
                :disabled="loading"
                prepend-inner-icon="mdi-lock"
                class="mb-4"
                autocomplete="new-password"
                :rules="[rules.required, rules.min6]"
              />
              <v-text-field
                v-model="confirmPassword"
                label="Xác nhận mật khẩu"
                type="password"
                required
                :disabled="loading"
                prepend-inner-icon="mdi-lock-check"
                class="mb-4"
                autocomplete="new-password"
                :rules="[rules.required, v => v === password || 'Mật khẩu xác nhận không khớp']"
              />
              <v-btn :loading="loading" color="primary" block class="mt-2 register-btn" type="submit" size="large">
                Đăng ký
              </v-btn>
              <v-alert v-if="error" type="error" class="mt-4 text-center">{{ error }}</v-alert>
            </v-form>
          </v-card-text>
          <v-card-actions class="justify-center mt-2">
            <span>Đã có tài khoản?</span>
            <router-link to="/login" class="ml-1">Đăng nhập</router-link>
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
const confirmPassword = ref('')
const router = useRouter()
const auth = useAuthStore()
const loading = computed(() => auth.loading)
const error = computed(() => auth.error)
const formRef = ref(null)

const rules = {
  required: v => !!v || 'Trường này bắt buộc',
  email: v => /.+@.+\..+/.test(v) || 'Email không hợp lệ',
  min6: v => (v && v.length >= 6) || 'Tối thiểu 6 ký tự',
}

async function onRegister() {
  const valid = await formRef.value?.validate?.()
  if (!valid) return
  if (password.value !== confirmPassword.value) {
    auth.error = 'Mật khẩu xác nhận không khớp'
    return
  }
  try {
    await auth.registerAction({ email: email.value, password: password.value })
    router.push('/dashboard')
  } catch (e) {
    // error handled in store
  }
}
</script>

<style scoped>
.register-bg {
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
}
.register-card {
  border-radius: 18px;
  background: #fff;
}
.register-btn {
  border-radius: 8px;
  font-size: 1.1rem;
  font-weight: 600;
  letter-spacing: 1px;
}
</style>


