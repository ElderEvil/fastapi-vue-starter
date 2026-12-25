<script setup lang="ts">
import { Menu } from "lucide-vue-next"
import { ref } from "vue"
import { RouterView } from "vue-router"

import Footer from "@/components/common/Footer.vue"
import Appearance from "@/components/layout/Appearance.vue"
import AppSidebar from "@/components/layout/AppSidebar.vue"
import UserMenu from "@/components/layout/UserMenu.vue"
import Button from "@/components/ui/Button.vue"

const mobileOpen = ref(false)
</script>

<template>
  <div class="flex min-h-svh w-full bg-background">
    <aside
      class="fixed inset-y-0 left-0 hidden w-64 flex-col border-r bg-sidebar md:flex"
    >
      <AppSidebar />
    </aside>

    <button
      v-if="mobileOpen"
      type="button"
      aria-label="Close menu"
      class="fixed inset-0 z-40 bg-black/50 md:hidden"
      @click="mobileOpen = false"
    />
    <aside
      v-if="mobileOpen"
      class="fixed inset-y-0 left-0 z-50 flex w-72 flex-col border-r bg-sidebar md:hidden"
    >
      <AppSidebar />
    </aside>

    <div class="flex min-h-svh flex-1 flex-col md:pl-64">
      <header
        class="sticky top-0 z-10 flex h-16 shrink-0 items-center gap-2 border-b bg-background px-4"
      >
        <Button
          variant="ghost"
          size="icon"
          class="-ml-1 text-muted-foreground md:hidden"
          aria-label="Open sidebar"
          @click="mobileOpen = true"
        >
          <Menu class="size-5" />
        </Button>
        <div class="ml-auto flex items-center gap-2">
          <Appearance />
          <UserMenu />
        </div>
      </header>
      <main class="flex-1 p-6 md:p-8">
        <div class="mx-auto max-w-7xl">
          <RouterView />
        </div>
      </main>
      <Footer />
    </div>
  </div>
</template>
