<script setup lang="ts">
import { Github, Linkedin, Twitter } from "lucide-vue-next"

const socialLinks = [
  { icon: Github, href: "https://github.com/fastapi/fastapi", label: "GitHub" },
  { icon: Twitter, href: "https://x.com/fastapi", label: "X" },
  {
    icon: Linkedin,
    href: "https://linkedin.com/company/fastapi",
    label: "LinkedIn",
  },
]

const currentYear = new Date().getFullYear()
</script>

<template>
  <footer class="border-t px-6 py-4">
    <div class="flex flex-col items-center justify-between gap-4 sm:flex-row">
      <p class="text-sm text-muted-foreground">
        Full Stack FastAPI Template - {{ currentYear }}
      </p>
      <div class="flex items-center gap-4">
        <a
          v-for="link in socialLinks"
          :key="link.label"
          :href="link.href"
          target="_blank"
          rel="noopener noreferrer"
          class="text-muted-foreground transition-colors hover:text-foreground"
        >
          <component :is="link.icon" class="h-5 w-5" aria-hidden="true" />
          <span class="sr-only">{{ link.label }}</span>
        </a>
      </div>
    </div>
  </footer>
</template>
