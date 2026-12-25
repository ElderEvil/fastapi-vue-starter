<script setup lang="ts">
import { cn } from "@/lib/utils"

defineProps<{ class?: string }>()
</script>

<template>
  <th
    data-slot="table-head"
    :class="
      cn(
        'text-foreground h-10 px-4 text-left align-middle font-medium whitespace-nowrap',
        $props.class,
      )
    "
  >
    <slot />
  </th>
</template>
