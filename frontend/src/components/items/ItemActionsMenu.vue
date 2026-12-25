<script setup lang="ts">
import { EllipsisVertical, Pencil, Trash2 } from "lucide-vue-next"
import { ref } from "vue"

import type { ItemPublic } from "@/client"
import DeleteItem from "@/components/items/DeleteItem.vue"
import EditItem from "@/components/items/EditItem.vue"
import DropdownMenu from "@/components/ui/DropdownMenu.vue"
import DropdownMenuContent from "@/components/ui/DropdownMenuContent.vue"
import DropdownMenuItem from "@/components/ui/DropdownMenuItem.vue"
import DropdownMenuTrigger from "@/components/ui/DropdownMenuTrigger.vue"

const props = defineProps<{ item: ItemPublic }>()

const editOpen = ref(false)
const deleteOpen = ref(false)
</script>

<template>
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
        Edit Item
      </DropdownMenuItem>
      <DropdownMenuItem variant="destructive" @click="deleteOpen = true">
        <Trash2 class="size-4" />
        Delete Item
      </DropdownMenuItem>
    </DropdownMenuContent>
  </DropdownMenu>

  <EditItem v-model:open="editOpen" :item="props.item" />
  <DeleteItem v-model:open="deleteOpen" :id="props.item.id" />
</template>
