<script setup lang="ts">
import { cn } from "@/lib/utils"

defineProps<{
  class?: string
  orientation?: "horizontal" | "vertical"
}>()
</script>

<template>
  <div
    role="separator"
    :aria-orientation="$props.orientation ?? 'horizontal'"
    :class="
      cn(
        'bg-border shrink-0',
        ($props.orientation ?? 'horizontal') === 'vertical'
          ? 'h-full w-px'
          : 'h-px w-full',
        $props.class,
      )
    "
  />
</template>
