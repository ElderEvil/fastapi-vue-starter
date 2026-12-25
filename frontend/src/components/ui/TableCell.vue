<script setup lang="ts">
import { cn } from "@/lib/utils"

defineProps<{ class?: string }>()
</script>

<template>
  <td
    data-slot="table-cell"
    :class="cn('p-4 align-middle whitespace-nowrap', $props.class)"
  >
    <slot />
  </td>
</template>
