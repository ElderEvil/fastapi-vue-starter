<script setup lang="ts">
import { provide, ref, watch } from "vue"

import { TABS_KEY } from "./tabs-context"

const props = withDefaults(
  defineProps<{ defaultValue?: string; modelValue?: string }>(),
  { defaultValue: "" },
)

const active = ref(props.modelValue ?? props.defaultValue)
watch(
  () => props.modelValue,
  (value) => {
    if (value !== undefined) active.value = value
  },
)
const emit = defineEmits<{ (e: "update:modelValue", value: string): void }>()

const setActive = (value: string) => {
  active.value = value
  emit("update:modelValue", value)
}

provide(TABS_KEY, { active, setActive })
</script>

<template>
  <div data-slot="tabs" class="flex flex-col gap-4">
    <slot />
  </div>
</template>
