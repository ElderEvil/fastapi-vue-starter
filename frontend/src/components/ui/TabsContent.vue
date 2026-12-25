<script setup lang="ts">
import { inject } from "vue"

import { TABS_KEY } from "./tabs-context"

const props = defineProps<{ value: string }>()
const ctx = inject(TABS_KEY)!
</script>

<template>
  <div
    v-if="ctx.active.value === props.value"
    role="tabpanel"
    data-slot="tabs-content"
  >
    <slot />
  </div>
</template>
