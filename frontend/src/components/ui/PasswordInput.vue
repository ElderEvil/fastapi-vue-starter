<script setup lang="ts">
import Input from "./Input.vue"

const model = defineModel<string>()
</script>

<template>
  <Input v-model="model" type="password" />
</template>
