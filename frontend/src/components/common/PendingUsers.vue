<script setup lang="ts">
import Skeleton from "@/components/ui/Skeleton.vue"
import Table from "@/components/ui/Table.vue"
import TableBody from "@/components/ui/TableBody.vue"
import TableCell from "@/components/ui/TableCell.vue"
import TableHead from "@/components/ui/TableHead.vue"
import TableHeader from "@/components/ui/TableHeader.vue"
import TableRow from "@/components/ui/TableRow.vue"
</script>

<template>
  <Table>
    <TableHeader>
      <TableRow>
        <TableHead>Full Name</TableHead>
        <TableHead>Email</TableHead>
        <TableHead>Role</TableHead>
        <TableHead>Status</TableHead>
        <TableHead><span class="sr-only">Actions</span></TableHead>
      </TableRow>
    </TableHeader>
    <TableBody>
      <TableRow v-for="index in 5" :key="index">
        <TableCell><Skeleton class="h-4 w-32" /></TableCell>
        <TableCell><Skeleton class="h-4 w-40" /></TableCell>
        <TableCell><Skeleton class="h-5 w-20 rounded-full" /></TableCell>
        <TableCell>
          <div class="flex items-center gap-2">
            <Skeleton class="size-2 rounded-full" />
            <Skeleton class="h-4 w-12" />
          </div>
        </TableCell>
        <TableCell>
          <div class="flex justify-end">
            <Skeleton class="size-8 rounded-md" />
          </div>
        </TableCell>
      </TableRow>
    </TableBody>
  </Table>
</template>
