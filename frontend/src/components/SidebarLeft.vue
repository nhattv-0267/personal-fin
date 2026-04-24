<template>
  <v-navigation-drawer app permanent>
    <v-list>
      <v-list-item>
        <v-list-item-title>Danh mục</v-list-item-title>
      </v-list-item>
      <v-divider />
      <v-list-item v-for="cat in categories" :key="cat.id">
        <v-icon class="mr-2" color="primary">mdi-folder</v-icon>
        <v-list-item-title>{{ cat.name }}</v-list-item-title>
      </v-list-item>
      <v-list-item>
        <v-btn block color="primary" variant="tonal">Thêm danh mục</v-btn>
      </v-list-item>
    </v-list>
  </v-navigation-drawer>
</template>

<script setup>
const props = defineProps({
  categories: { type: Array, default: () => [] }
})
</script>
