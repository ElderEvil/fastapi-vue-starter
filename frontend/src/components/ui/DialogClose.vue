<script setup lang="ts">
import { inject } from "vue"

import Button from "./Button.vue"
import { DIALOG_KEY } from "./dialog-context"

const props = withDefaults(
  defineProps<{ class?: string; variant?: "outline" | "default" }>(),
  { variant: "outline" },
)
const ctx = inject(DIALOG_KEY)!
</script>

<template>
  <Button :variant="props.variant" :class="props.class" @click="ctx.setOpen(false)">
    <slot />
  </Button>
</template>
