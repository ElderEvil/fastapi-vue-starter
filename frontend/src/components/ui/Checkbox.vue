<script setup lang="ts">
import { cn } from "@/lib/utils"

const model = defineModel<boolean>({ default: false })

defineProps<{
  id?: string
  class?: string
}>()
</script>

<template>
  <input
    :id="id"
    v-model="model"
    type="checkbox"
    data-slot="checkbox"
    :class="
      cn(
        'size-4 shrink-0 rounded-[4px] border border-input accent-primary cursor-pointer disabled:cursor-not-allowed disabled:opacity-50',
        $props.class,
      )
    "
  />
</template>
