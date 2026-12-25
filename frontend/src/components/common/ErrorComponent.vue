<script setup lang="ts">
import { RouterLink } from "vue-router"

import Button from "@/components/ui/Button.vue"
</script>

<template>
  <div
    class="flex min-h-screen flex-col items-center justify-center p-4"
    data-testid="error-component"
  >
    <div class="z-10 flex items-center">
      <div class="ml-4 flex flex-col items-center justify-center p-4">
        <span class="mb-4 text-6xl leading-none font-bold md:text-8xl">
          Error
        </span>
        <span class="mb-2 text-2xl font-bold">Oops!</span>
      </div>
    </div>
    <p class="z-10 mb-4 text-center text-lg text-muted-foreground">
      Something went wrong. Please try again.
    </p>
    <RouterLink to="/">
      <Button>Go Home</Button>
    </RouterLink>
  </div>
</template>
