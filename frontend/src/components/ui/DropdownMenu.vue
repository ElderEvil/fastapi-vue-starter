<script setup lang="ts">
import { onBeforeUnmount, provide, ref, watch } from "vue"

import { DROPDOWN_KEY } from "./dropdown-context"

const props = defineProps<{ open?: boolean }>()
const emit = defineEmits<{ (e: "update:open", value: boolean): void }>()

const internal = ref(props.open ?? false)
const triggerEl = ref<HTMLElement | null>(null)
const root = ref<HTMLElement | null>(null)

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

function onDocClick(e: MouseEvent) {
  if (!internal.value) return
  const target = e.target as Node | null
  if (!target) return
  if (root.value?.contains(target)) return
  if (triggerEl.value?.contains(target)) return
  if ((target as HTMLElement).closest?.("[data-dropdown-content]")) return
  setOpen(false)
}

function onKey(e: KeyboardEvent) {
  if (e.key === "Escape") setOpen(false)
}

watch(internal, (value) => {
  if (value) {
    document.addEventListener("mousedown", onDocClick)
    document.addEventListener("keydown", onKey)
  } else {
    document.removeEventListener("mousedown", onDocClick)
    document.removeEventListener("keydown", onKey)
  }
})

onBeforeUnmount(() => {
  document.removeEventListener("mousedown", onDocClick)
  document.removeEventListener("keydown", onKey)
})

provide(DROPDOWN_KEY, { open: internal, setOpen, triggerEl })
</script>

<template>
  <div ref="root" class="relative inline-block" data-slot="dropdown-menu">
    <slot />
  </div>
</template>
