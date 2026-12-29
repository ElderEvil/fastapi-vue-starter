<script setup lang="ts">
import { useQuery } from "@tanstack/vue-query"
import { computed } from "vue"

import { UsersService } from "@/client"
import AddUser from "@/components/admin/AddUser.vue"
import UserActionsMenu from "@/components/admin/UserActionsMenu.vue"
import DataTable from "@/components/common/DataTable.vue"
import PendingUsers from "@/components/common/PendingUsers.vue"
import type { DataTableColumn } from "@/components/common/data-table"
import Alert from "@/components/ui/Alert.vue"
import Badge from "@/components/ui/Badge.vue"
import { cn } from "@/lib/utils"
import { useAuth } from "@/stores/auth"

const columns: DataTableColumn[] = [
  { id: "full_name", header: "Full Name" },
  { id: "email", header: "Email" },
  { id: "is_superuser", header: "Role" },
  { id: "is_active", header: "Status" },
  { id: "actions", header: "Actions", srOnlyHeader: true },
]

const { user: currentUser } = useAuth()

const { data, isPending, isError } = useQuery({
  queryKey: ["users"],
  queryFn: async () =>
    (await UsersService.readUsers({ query: { skip: 0, limit: 100 } })).data,
})

const users = computed(() =>
  (data.value?.data ?? []).map((user) => ({
    ...user,
    isCurrentUser: currentUser.value?.id === user.id,
  })),
)
</script>

<template>
  <div class="flex flex-col gap-6">
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold tracking-tight">Users</h1>
        <p class="text-muted-foreground">
          Manage user accounts and permissions
        </p>
      </div>
      <AddUser />
    </div>

    <PendingUsers v-if="isPending" />
    <Alert v-else-if="isError" variant="destructive">
      Failed to load users. Please try again.
    </Alert>
    <DataTable v-else :columns="columns" :data="users">
      <template #cell-full_name="{ row }">
        <div class="flex items-center gap-2">
          <span
            :class="
              cn('font-medium', !row.full_name && 'text-muted-foreground')
            "
          >
            {{ row.full_name || "N/A" }}
          </span>
          <Badge v-if="row.isCurrentUser" variant="outline" class="text-xs">
            You
          </Badge>
        </div>
      </template>
      <template #cell-email="{ row }">
        <span class="text-muted-foreground">{{ row.email }}</span>
      </template>
      <template #cell-is_superuser="{ row }">
        <Badge :variant="row.is_superuser ? 'default' : 'secondary'">
          {{ row.is_superuser ? "Superuser" : "User" }}
        </Badge>
      </template>
      <template #cell-is_active="{ row }">
        <div class="flex items-center gap-2">
          <span
            :class="[
              'size-2 rounded-full',
              row.is_active ? 'bg-green-500' : 'bg-gray-400',
            ]"
          />
          <span :class="row.is_active ? '' : 'text-muted-foreground'">
            {{ row.is_active ? "Active" : "Inactive" }}
          </span>
        </div>
      </template>
      <template #cell-actions="{ row }">
        <div class="flex justify-end">
          <UserActionsMenu :user="row" />
        </div>
      </template>
    </DataTable>
  </div>
</template>
