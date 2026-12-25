<script setup lang="ts">
import { onErrorCaptured, ref } from "vue"
import { RouterView } from "vue-router"
import { Toaster } from "vue-sonner"
import ErrorComponent from "@/components/common/ErrorComponent.vue"
import { useTheme } from "@/lib/theme"

const { theme } = useTheme()
const hasError = ref(false)

onErrorCaptured((err) => {
  console.error(err)
  hasError.value = true
  return false
})
</script>

<template>
  <ErrorComponent v-if="hasError" />
  <RouterView v-else />
  <Toaster
    :theme="theme"
    position="top-right"
    rich-colors
    close-button
  />
</template>
