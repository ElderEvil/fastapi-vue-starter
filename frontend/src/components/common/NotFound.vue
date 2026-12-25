<script setup lang="ts">
import { RouterLink } from "vue-router"

import Button from "@/components/ui/Button.vue"
</script>

<template>
  <div
    class="flex min-h-screen flex-col items-center justify-center p-4"
    data-testid="not-found"
  >
    <div class="z-10 flex items-center">
      <div class="ml-4 flex flex-col items-center justify-center p-4">
        <span class="mb-4 text-6xl leading-none font-bold md:text-8xl">
          404
        </span>
        <span class="mb-2 text-2xl font-bold">Oops!</span>
      </div>
    </div>
    <p class="z-10 mb-4 text-center text-lg text-muted-foreground">
      The page you are looking for was not found.
    </p>
    <div class="z-10">
      <RouterLink to="/">
        <Button class="mt-4">Go Back</Button>
      </RouterLink>
    </div>
  </div>
</template>
