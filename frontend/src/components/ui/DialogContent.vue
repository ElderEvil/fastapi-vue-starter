<script setup lang="ts">
import { X } from "lucide-vue-next"
import { inject, onBeforeUnmount, watch } from "vue"

import { cn } from "@/lib/utils"
import { DIALOG_KEY } from "./dialog-context"

const props = defineProps<{ class?: string }>()
const ctx = inject(DIALOG_KEY)!

function onKey(e: KeyboardEvent) {
  if (e.key === "Escape") {
    ctx.setOpen(false)
  }
}

watch(
  ctx.open,
  (value) => {
    if (value) {
      document.addEventListener("keydown", onKey)
    } else {
      document.removeEventListener("keydown", onKey)
    }
  },
  { immediate: true },
)

onBeforeUnmount(() => document.removeEventListener("keydown", onKey))
</script>

<template>
  <Teleport to="body">
    <div
      v-if="ctx.open.value"
      data-slot="dialog-root"
      class="fixed inset-0 z-50 flex items-center justify-center p-4"
    >
      <div
        data-slot="dialog-overlay"
        class="fixed inset-0 bg-black/50"
        @click="ctx.setOpen(false)"
      />
      <div
        role="dialog"
        aria-modal="true"
        data-slot="dialog-content"
        :class="
          cn(
            'relative z-50 grid w-full max-w-lg gap-4 rounded-lg border bg-background p-6 shadow-lg',
            props.class,
          )
        "
      >
        <slot />
        <button
          type="button"
          class="absolute top-4 right-4 rounded-xs opacity-70 transition-opacity hover:opacity-100"
          @click="ctx.setOpen(false)"
        >
          <X class="size-4" />
          <span class="sr-only">Close</span>
        </button>
      </div>
    </div>
  </Teleport>
</template>
