<script setup lang="ts">
import { Check, Monitor, Moon, Sun } from "lucide-vue-next"

import DropdownMenu from "@/components/ui/DropdownMenu.vue"
import DropdownMenuContent from "@/components/ui/DropdownMenuContent.vue"
import DropdownMenuItem from "@/components/ui/DropdownMenuItem.vue"
import DropdownMenuTrigger from "@/components/ui/DropdownMenuTrigger.vue"
import DropdownMenuLabel from "@/components/ui/DropdownMenuLabel.vue"
import DropdownMenuSeparator from "@/components/ui/DropdownMenuSeparator.vue"
import { palettes, useTheme } from "@/lib/theme"

const { palette, resolvedTheme, setPalette, setTheme } = useTheme()
</script>

<template>
  <div class="flex items-center justify-center">
    <DropdownMenu>
      <DropdownMenuTrigger
        data-testid="theme-button"
        aria-label="Toggle theme"
        class="inline-flex size-9 items-center justify-center rounded-md border bg-background shadow-xs hover:bg-accent hover:text-accent-foreground outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50"
      >
        <Sun
          class="h-[1.2rem] w-[1.2rem] rotate-0 scale-100 transition-all dark:-rotate-90 dark:scale-0"
        />
        <Moon
          class="absolute h-[1.2rem] w-[1.2rem] rotate-90 scale-0 transition-all dark:rotate-0 dark:scale-100"
        />
        <span class="sr-only">Toggle theme</span>
      </DropdownMenuTrigger>
      <DropdownMenuContent
        align="end"
        class="w-48 max-h-[calc(100dvh-6rem)] overflow-y-auto"
      >
        <DropdownMenuLabel class="text-xs text-muted-foreground"
          >Mode</DropdownMenuLabel
        >
        <DropdownMenuItem data-testid="light-mode" @click="setTheme('light')">
          <Sun class="mr-2 h-4 w-4" />
          Light
        </DropdownMenuItem>
        <DropdownMenuItem data-testid="dark-mode" @click="setTheme('dark')">
          <Moon class="mr-2 h-4 w-4" />
          Dark
        </DropdownMenuItem>
        <DropdownMenuItem @click="setTheme('system')">
          <Monitor class="mr-2 h-4 w-4" />
          System
        </DropdownMenuItem>
        <DropdownMenuSeparator />
        <DropdownMenuLabel class="text-xs text-muted-foreground"
          >Palette</DropdownMenuLabel
        >
        <DropdownMenuItem
          v-for="item in palettes"
          :key="item.id"
          :data-testid="`palette-${item.id}`"
          :aria-current="palette === item.id"
          @click="setPalette(item.id)"
        >
          <span
            class="palette-preview size-5 shrink-0 rounded-full ring-1 ring-current/20"
            :data-theme="item.id"
            :class="resolvedTheme"
            aria-hidden="true"
          />
          {{ item.label }}
          <Check
            v-if="palette === item.id"
            class="ml-auto"
            aria-hidden="true"
          />
        </DropdownMenuItem>
      </DropdownMenuContent>
    </DropdownMenu>
  </div>
</template>
