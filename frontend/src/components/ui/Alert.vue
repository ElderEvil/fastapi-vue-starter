<script setup lang="ts">
import { cn } from "@/lib/utils"

const props = withDefaults(
  defineProps<{
    class?: string
    variant?: "default" | "destructive"
  }>(),
  { variant: "default" },
)
</script>

<template>
  <div
    role="alert"
    data-slot="alert"
    :class="
      cn(
        'relative w-full rounded-lg border px-4 py-3 text-sm grid gap-1',
        props.variant === 'destructive'
          ? 'border-destructive/50 text-destructive'
          : 'bg-card text-card-foreground',
        props.class,
      )
    "
  >
    <slot />
  </div>
</template>
