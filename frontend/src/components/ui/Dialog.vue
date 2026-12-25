<script setup lang="ts">
import { provide, ref, watch } from "vue"

import { DIALOG_KEY } from "./dialog-context"

const props = defineProps<{ open?: boolean }>()
const emit = defineEmits<{ (e: "update:open", value: boolean): void }>()

const internal = ref(props.open ?? false)

watch(
  () => props.open,
  (value) => {
    if (value !== undefined) {
      internal.value = value
    }
  },
)

const setOpen = (value: boolean) => {
  internal.value = value
  emit("update:open", value)
}

provide(DIALOG_KEY, { open: internal, setOpen })
</script>

<template>
  <slot />
</template>
