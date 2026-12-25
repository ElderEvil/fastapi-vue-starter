<script setup lang="ts">
import { EllipsisVertical, Pencil, Trash2 } from "lucide-vue-next"
import { ref } from "vue"

import type { UserPublic } from "@/client"
import DeleteUser from "@/components/admin/DeleteUser.vue"
import EditUser from "@/components/admin/EditUser.vue"
import DropdownMenu from "@/components/ui/DropdownMenu.vue"
import DropdownMenuContent from "@/components/ui/DropdownMenuContent.vue"
import DropdownMenuItem from "@/components/ui/DropdownMenuItem.vue"
import DropdownMenuTrigger from "@/components/ui/DropdownMenuTrigger.vue"
import { useAuth } from "@/stores/auth"

const props = defineProps<{ user: UserPublic }>()

const { user: currentUser } = useAuth()
const editOpen = ref(false)
const deleteOpen = ref(false)
</script>

<template>
  <template v-if="props.user.id !== currentUser?.id">
    <DropdownMenu>
      <DropdownMenuTrigger
        class="inline-flex size-9 items-center justify-center rounded-md hover:bg-accent hover:text-accent-foreground"
        aria-label="Open actions menu"
      >
        <EllipsisVertical class="size-4" />
      </DropdownMenuTrigger>
      <DropdownMenuContent align="end">
        <DropdownMenuItem @click="editOpen = true">
          <Pencil class="size-4" />
          Edit User
        </DropdownMenuItem>
        <DropdownMenuItem variant="destructive" @click="deleteOpen = true">
          <Trash2 class="size-4" />
          Delete User
        </DropdownMenuItem>
      </DropdownMenuContent>
    </DropdownMenu>

    <EditUser v-model:open="editOpen" :user="props.user" />
    <DeleteUser v-model:open="deleteOpen" :id="props.user.id" />
  </template>
</template>
