<template>
  <v-app-bar app color="primary" dark>
    <v-toolbar-title>Personal Finance</v-toolbar-title>
    <v-spacer />
    <template v-if="user">
      <v-btn icon @click="$emit('logout')">
        <v-icon>mdi-logout</v-icon>
      </v-btn>
      <v-avatar>
        <v-icon>mdi-account</v-icon>
      </v-avatar>
    </template>
    <template v-else>
      <router-link to="/login">
        <v-btn text>Đăng nhập</v-btn>
      </router-link>
    </template>
  </v-app-bar>
</template>

<script setup>
const props = defineProps({
  user: Object
})
</script>
