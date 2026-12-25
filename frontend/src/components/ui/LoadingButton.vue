<script setup lang="ts">
import { Loader2 } from "lucide-vue-next"

import Button from "./Button.vue"

type Props = {
  loading?: boolean
  variant?:
    | "default"
    | "destructive"
    | "outline"
    | "secondary"
    | "ghost"
    | "link"
  size?: "default" | "sm" | "lg" | "icon" | "icon-sm" | "icon-lg"
  type?: "button" | "submit" | "reset"
  disabled?: boolean
  class?: string
}

const props = withDefaults(defineProps<Props>(), {
  loading: false,
  type: "submit",
})
</script>

<template>
  <Button
    :variant="props.variant"
    :size="props.size"
    :type="props.type"
    :disabled="props.disabled || props.loading"
    :class="props.class"
  >
    <Loader2 v-if="props.loading" class="size-4 animate-spin" aria-hidden="true" />
    <slot />
  </Button>
</template>
