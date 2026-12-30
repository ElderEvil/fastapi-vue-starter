<script setup lang="ts">
import { cn } from "@/lib/utils"

const model = defineModel<string>()

defineProps<{
  class?: string
  placeholder?: string
  rows?: number
}>()
</script>

<template>
  <textarea
    v-model="model"
    :rows="rows ?? 6"
    :placeholder="placeholder"
    data-slot="textarea"
    :class="
      cn(
        'min-h-24 w-full rounded-md border border-input bg-transparent px-3 py-2 text-sm text-foreground shadow-xs transition-[color,box-shadow] outline-none placeholder:text-muted-foreground focus-visible:border-ring focus-visible:ring-ring/50 focus-visible:ring-[3px] disabled:cursor-not-allowed disabled:opacity-50 dark:bg-input/30',
        $props.class,
      )
    "
  />
</template>
