<script setup lang="ts">
import { inject } from "vue"

import { cn } from "@/lib/utils"
import { DIALOG_KEY } from "./dialog-context"

const props = defineProps<{ class?: string }>()
const ctx = inject(DIALOG_KEY)!
</script>

<template>
  <button
    type="button"
    :class="
      cn(
        'inline-flex h-9 items-center justify-center rounded-md bg-primary px-4 text-sm font-medium text-primary-foreground hover:bg-primary/90',
        props.class,
      )
    "
    @click="ctx.setOpen(true)"
  >
    <slot />
  </button>
</template>
