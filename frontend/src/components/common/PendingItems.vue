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
        <TableHead>ID</TableHead>
        <TableHead>Title</TableHead>
        <TableHead>Description</TableHead>
        <TableHead><span class="sr-only">Actions</span></TableHead>
      </TableRow>
    </TableHeader>
    <TableBody>
      <TableRow v-for="index in 5" :key="index">
        <TableCell><Skeleton class="h-4 w-64 font-mono" /></TableCell>
        <TableCell><Skeleton class="h-4 w-32" /></TableCell>
        <TableCell><Skeleton class="h-4 w-48" /></TableCell>
        <TableCell>
          <div class="flex justify-end">
            <Skeleton class="size-8 rounded-md" />
          </div>
        </TableCell>
      </TableRow>
    </TableBody>
  </Table>
</template>
