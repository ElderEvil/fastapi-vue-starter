<script setup lang="ts">
import { inject, nextTick, ref, watch } from "vue"

import { cn } from "@/lib/utils"
import { DROPDOWN_KEY } from "./dropdown-context"

const props = defineProps<{
  class?: string
  align?: "start" | "end"
}>()

const ctx = inject(DROPDOWN_KEY)!
const style = ref<Record<string, string>>({})

function position() {
  const rect = ctx.triggerEl.value?.getBoundingClientRect()
  if (!rect) return
  const width = 200
  const left =
    props.align === "start"
      ? rect.left
      : Math.max(8, rect.right - width)
  style.value = {
    position: "fixed",
    top: `${Math.min(rect.bottom + 4, window.innerHeight - 20)}px`,
    left: `${left}px`,
    minWidth: `${Math.max(rect.width, 160)}px`,
    zIndex: "100",
  }
}

watch(ctx.open, (value) => {
  if (value) {
    nextTick(position)
  }
})
</script>

<template>
  <Teleport to="body">
    <div
      v-if="ctx.open.value"
      data-dropdown-content
      data-slot="dropdown-menu-content"
      role="menu"
      :style="style"
      :class="
        cn(
          'bg-popover text-popover-foreground border rounded-md shadow-md p-1 min-w-44',
          props.class,
        )
      "
    >
      <slot />
    </div>
  </Teleport>
</template>
