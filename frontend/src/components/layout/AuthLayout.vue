<script setup lang="ts">
import Footer from "@/components/common/Footer.vue"
import Logo from "@/components/common/Logo.vue"
import Appearance from "@/components/layout/Appearance.vue"
</script>

<template>
  <div class="grid min-h-svh lg:grid-cols-2">
    <div
      class="relative hidden items-center justify-center bg-muted dark:bg-zinc-900 lg:flex"
    >
      <Logo variant="full" class="h-16" :as-link="false" />
    </div>
    <div class="flex flex-col gap-4 p-6 md:p-10">
      <div class="flex justify-end">
        <Appearance />
      </div>
      <div class="flex flex-1 items-center justify-center">
        <div class="w-full max-w-xs">
          <slot />
        </div>
      </div>
      <Footer />
    </div>
  </div>
</template>
