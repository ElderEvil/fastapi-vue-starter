<script setup lang="ts">
import { computed } from "vue"
import { RouterLink } from "vue-router"

import { cn } from "@/lib/utils"
import { useTheme } from "@/lib/theme"

const props = withDefaults(
  defineProps<{
    variant?: "full" | "icon" | "responsive"
    class?: string
    asLink?: boolean
  }>(),
  { variant: "full", asLink: true },
)

const { resolvedTheme } = useTheme()
const isDark = computed(() => resolvedTheme.value === "dark")
const fullLogo = computed(() =>
  isDark.value
    ? "/assets/images/fastapi-logo-light.svg"
    : "/assets/images/fastapi-logo.svg",
)
const iconLogo = computed(() =>
  isDark.value
    ? "/assets/images/fastapi-icon-light.svg"
    : "/assets/images/fastapi-icon.svg",
)
</script>

<template>
  <RouterLink v-if="props.asLink" to="/">
    <template v-if="props.variant === 'responsive'">
      <img
        :src="fullLogo"
        alt="FastAPI"
        :class="cn('h-6 w-auto', props.class)"
      />
      <img
        :src="iconLogo"
        alt="FastAPI"
        :class="cn('hidden size-5', props.class)"
      />
    </template>
    <img
      v-else
      :src="props.variant === 'full' ? fullLogo : iconLogo"
      alt="FastAPI"
      :class="
        cn(props.variant === 'full' ? 'h-6 w-auto' : 'size-5', props.class)
      "
    />
  </RouterLink>
  <template v-else>
    <img
      v-if="props.variant === 'responsive'"
      :src="fullLogo"
      alt="FastAPI"
      :class="cn('h-6 w-auto', props.class)"
    />
    <img
      v-else
      :src="props.variant === 'full' ? fullLogo : iconLogo"
      alt="FastAPI"
      :class="
        cn(props.variant === 'full' ? 'h-6 w-auto' : 'size-5', props.class)
      "
    />
  </template>
</template>
