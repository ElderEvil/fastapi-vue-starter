<script setup lang="ts">
import { useQuery } from "@tanstack/vue-query"
import { Search } from "lucide-vue-next"
import { computed } from "vue"

import { ItemsService } from "@/client"
import DataTable from "@/components/common/DataTable.vue"
import PendingItems from "@/components/common/PendingItems.vue"
import type { DataTableColumn } from "@/components/common/data-table"
import AddItem from "@/components/items/AddItem.vue"
import CopyId from "@/components/items/CopyId.vue"
import ItemActionsMenu from "@/components/items/ItemActionsMenu.vue"
import Alert from "@/components/ui/Alert.vue"

const columns: DataTableColumn[] = [
  { id: "id", header: "ID" },
  { id: "title", header: "Title" },
  { id: "description", header: "Description" },
  { id: "actions", header: "Actions", srOnlyHeader: true },
]

const { data, isPending, isError } = useQuery({
  queryKey: ["items"],
  queryFn: async () =>
    (await ItemsService.readItems({ query: { skip: 0, limit: 100 } })).data,
})

const items = computed(() => data.value?.data ?? [])
</script>

<template>
  <div class="flex flex-col gap-6">
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold tracking-tight">Items</h1>
        <p class="text-muted-foreground">Create and manage your items</p>
      </div>
      <AddItem />
    </div>

    <PendingItems v-if="isPending" />
    <Alert v-else-if="isError" variant="destructive">
      Failed to load items. Please try again.
    </Alert>
    <div
      v-else-if="items.length === 0"
      class="flex flex-col items-center justify-center py-12 text-center"
    >
      <div class="mb-4 rounded-full bg-muted p-4">
        <Search class="h-8 w-8 text-muted-foreground" />
      </div>
      <h3 class="text-lg font-semibold">You don't have any items yet</h3>
      <p class="text-muted-foreground">Add a new item to get started</p>
    </div>
    <DataTable v-else :columns="columns" :data="items">
      <template #cell-id="{ row }">
        <CopyId :id="row.id" />
      </template>
      <template #cell-title="{ row }">
        <span class="font-medium">{{ row.title }}</span>
      </template>
      <template #cell-description="{ row }">
        <span
          :class="[
            'block max-w-xs truncate',
            row.description
              ? 'text-muted-foreground'
              : 'italic text-muted-foreground',
          ]"
        >
          {{ row.description || "No description" }}
        </span>
      </template>
      <template #cell-actions="{ row }">
        <div class="flex justify-end">
          <ItemActionsMenu :item="row" />
        </div>
      </template>
    </DataTable>
  </div>
</template>
