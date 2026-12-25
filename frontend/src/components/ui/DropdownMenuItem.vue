<script setup lang="ts">
import { inject } from "vue"

import { cn } from "@/lib/utils"
import { DROPDOWN_KEY } from "./dropdown-context"

const props = defineProps<{
  class?: string
  variant?: "default" | "destructive"
  disabled?: boolean
}>()

const emit = defineEmits<{ (e: "click", event: MouseEvent): void }>()
const ctx = inject(DROPDOWN_KEY)!

function onClick(e: MouseEvent) {
  if (props.disabled) return
  emit("click", e)
  ctx.setOpen(false)
}
</script>

<template>
  <button
    type="button"
    role="menuitem"
    :disabled="props.disabled"
    :class="
      cn(
        'flex w-full items-center gap-2 rounded-sm px-2 py-1.5 text-left text-sm hover:bg-accent hover:text-accent-foreground [&_svg]:size-4 [&_svg]:shrink-0 cursor-pointer disabled:pointer-events-none disabled:opacity-50',
        props.variant === 'destructive' &&
          'text-destructive hover:bg-destructive/10',
        props.class,
      )
    "
    @click="onClick"
  >
    <slot />
  </button>
</template>
