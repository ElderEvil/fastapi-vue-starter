<script setup lang="ts">
import { inject } from "vue"

import { DROPDOWN_KEY } from "./dropdown-context"

const ctx = inject(DROPDOWN_KEY)!

function setRef(el: any) {
  ctx.triggerEl.value = el as HTMLElement | null
}
</script>

<template>
  <button
    :ref="setRef"
    type="button"
    :aria-expanded="ctx.open.value"
    @click="ctx.setOpen(!ctx.open.value)"
  >
    <slot />
  </button>
</template>
