<script setup lang="ts">
import { ChevronsUpDown, LogOut, Settings } from "lucide-vue-next"
import { useRouter } from "vue-router"

import Avatar from "@/components/ui/Avatar.vue"
import AvatarFallback from "@/components/ui/AvatarFallback.vue"
import DropdownMenu from "@/components/ui/DropdownMenu.vue"
import DropdownMenuContent from "@/components/ui/DropdownMenuContent.vue"
import DropdownMenuItem from "@/components/ui/DropdownMenuItem.vue"
import DropdownMenuLabel from "@/components/ui/DropdownMenuLabel.vue"
import DropdownMenuSeparator from "@/components/ui/DropdownMenuSeparator.vue"
import DropdownMenuTrigger from "@/components/ui/DropdownMenuTrigger.vue"
import { useAuth } from "@/stores/auth"
import { getInitials } from "@/utils"

const router = useRouter()
const { user, logout } = useAuth()

function handleSettings() {
  router.push("/settings")
}

function handleLogout() {
  logout()
}
</script>

<template>
  <DropdownMenu v-if="user">
    <DropdownMenuTrigger
      data-testid="user-menu"
      class="flex h-9 items-center gap-2 rounded-md px-2 text-left hover:bg-accent hover:text-accent-foreground"
    >
      <Avatar class="size-8">
        <AvatarFallback class="bg-zinc-600 text-white">
          {{ getInitials(user.full_name || "User") }}
        </AvatarFallback>
      </Avatar>
      <div class="hidden min-w-0 flex-col items-start sm:flex">
        <p class="w-full truncate text-sm font-medium">{{ user.full_name }}</p>
        <p class="w-full truncate text-xs text-muted-foreground">
          {{ user.email }}
        </p>
      </div>
      <ChevronsUpDown class="ml-auto size-4 text-muted-foreground" />
    </DropdownMenuTrigger>
    <DropdownMenuContent class="min-w-56 rounded-lg" align="end">
      <DropdownMenuLabel class="p-0 font-normal">
        <div class="flex items-center gap-2.5 p-1">
          <Avatar class="size-8">
            <AvatarFallback class="bg-zinc-600 text-white">
              {{ getInitials(user.full_name || "User") }}
            </AvatarFallback>
          </Avatar>
          <div class="flex min-w-0 flex-col items-start">
            <p class="w-full truncate text-sm font-medium">
              {{ user.full_name }}
            </p>
            <p class="w-full truncate text-xs text-muted-foreground">
              {{ user.email }}
            </p>
          </div>
        </div>
      </DropdownMenuLabel>
      <DropdownMenuSeparator />
      <DropdownMenuItem @click="handleSettings">
        <Settings class="size-4" />
        User Settings
      </DropdownMenuItem>
      <DropdownMenuItem @click="handleLogout">
        <LogOut class="size-4" />
        Log Out
      </DropdownMenuItem>
    </DropdownMenuContent>
  </DropdownMenu>
</template>
