<script setup lang="ts">
import { inject } from "vue"

import { cn } from "@/lib/utils"
import { TABS_KEY } from "./tabs-context"

const props = defineProps<{ value: string; class?: string }>()
const ctx = inject(TABS_KEY)!
</script>

<template>
  <button
    type="button"
    role="tab"
    :aria-selected="ctx.active.value === props.value"
    :data-state="ctx.active.value === props.value ? 'active' : 'inactive'"
    data-slot="tabs-trigger"
    :class="
      cn(
        'inline-flex h-[calc(100%-1px)] items-center justify-center gap-1.5 rounded-md border border-transparent px-2 py-1 text-sm font-medium whitespace-nowrap transition-all disabled:pointer-events-none disabled:opacity-50 cursor-pointer',
        ctx.active.value === props.value
          ? 'bg-background text-foreground shadow-sm'
          : 'text-muted-foreground hover:text-foreground',
        props.class,
      )
    "
    @click="ctx.setActive(props.value)"
  >
    <slot />
  </button>
</template>
