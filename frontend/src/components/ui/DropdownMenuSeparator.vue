<script setup lang="ts">
import { cn } from "@/lib/utils"

defineProps<{ class?: string }>()
</script>

<template>
  <div :class="cn('bg-border -mx-1 my-1 h-px', $props.class)" />
</template>
