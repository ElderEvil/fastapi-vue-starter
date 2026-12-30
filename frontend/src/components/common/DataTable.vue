<script setup lang="ts">
import {
  ChevronLeft,
  ChevronRight,
  ChevronsLeft,
  ChevronsRight,
} from "lucide-vue-next"
import { computed, ref, watch } from "vue"

import Button from "@/components/ui/Button.vue"
import Table from "@/components/ui/Table.vue"
import TableBody from "@/components/ui/TableBody.vue"
import TableCell from "@/components/ui/TableCell.vue"
import TableHead from "@/components/ui/TableHead.vue"
import TableHeader from "@/components/ui/TableHeader.vue"
import TableRow from "@/components/ui/TableRow.vue"
import { cn } from "@/lib/utils"
import type { DataTableColumn } from "./data-table"

const props = defineProps<{
  columns: DataTableColumn[]
  data: any[]
}>()

const pageSize = ref(10)
const pageIndex = ref(0)

const pageCount = computed(() =>
  Math.max(1, Math.ceil(props.data.length / pageSize.value)),
)

const rows = computed(() =>
  props.data.slice(
    pageIndex.value * pageSize.value,
    (pageIndex.value + 1) * pageSize.value,
  ),
)

const canPrevious = computed(() => pageIndex.value > 0)
const canNext = computed(() => pageIndex.value < pageCount.value - 1)
const from = computed(() =>
  props.data.length === 0 ? 0 : pageIndex.value * pageSize.value + 1,
)
const to = computed(() =>
  Math.min((pageIndex.value + 1) * pageSize.value, props.data.length),
)

watch([() => props.data.length, pageSize], () => {
  if (pageIndex.value >= pageCount.value) {
    pageIndex.value = Math.max(0, pageCount.value - 1)
  }
})

function setPage(index: number) {
  pageIndex.value = Math.min(Math.max(0, index), pageCount.value - 1)
}
</script>

<template>
  <div class="flex flex-col gap-4">
    <Table>
      <TableHeader>
        <TableRow class="hover:bg-transparent">
          <TableHead
            v-for="column in props.columns"
            :key="column.id"
            :class="column.class"
          >
            <span v-if="column.srOnlyHeader" class="sr-only">
              {{ column.header }}
            </span>
            <template v-else>{{ column.header }}</template>
          </TableHead>
        </TableRow>
      </TableHeader>
      <TableBody>
        <template v-if="rows.length">
          <TableRow v-for="(row, index) in rows" :key="row.id ?? index">
            <TableCell
              v-for="column in props.columns"
              :key="column.id"
              :class="cn(column.class)"
            >
              <slot
                :name="`cell-${column.id}`"
                :row="row"
                :value="row[column.id]"
              >
                {{ row[column.id] }}
              </slot>
            </TableCell>
          </TableRow>
        </template>
        <TableRow v-else class="hover:bg-transparent">
          <TableCell
            :colspan="props.columns.length"
            class="h-32 text-center text-muted-foreground"
          >
            No results found.
          </TableCell>
        </TableRow>
      </TableBody>
    </Table>

    <div
      v-if="pageCount > 1"
      class="flex flex-col items-start justify-between gap-4 border-t bg-muted/20 p-4 sm:flex-row sm:items-center"
    >
      <div class="flex flex-col gap-4 sm:flex-row sm:items-center">
        <div class="text-sm text-muted-foreground">
          Showing {{ from }} to {{ to }} of
          <span class="font-medium text-foreground">{{
            props.data.length
          }}</span>
          entries
        </div>
        <div class="flex items-center gap-x-2">
          <p class="text-sm text-muted-foreground">Rows per page</p>
          <select
            v-model.number="pageSize"
            class="h-8 w-[70px] rounded-md border border-input bg-transparent px-2 text-sm"
            aria-label="Rows per page"
          >
            <option v-for="size in [5, 10, 25, 50]" :key="size" :value="size">
              {{ size }}
            </option>
          </select>
        </div>
      </div>

      <div class="flex items-center gap-x-6">
        <div class="flex items-center gap-x-1 text-sm text-muted-foreground">
          <span>Page</span>
          <span class="font-medium text-foreground">{{ pageIndex + 1 }}</span>
          <span>of</span>
          <span class="font-medium text-foreground">{{ pageCount }}</span>
        </div>

        <div class="flex items-center gap-x-1">
          <Button
            variant="outline"
            size="sm"
            class="h-8 w-8 p-0"
            :disabled="!canPrevious"
            @click="setPage(0)"
          >
            <span class="sr-only">Go to first page</span>
            <ChevronsLeft class="h-4 w-4" />
          </Button>
          <Button
            variant="outline"
            size="sm"
            class="h-8 w-8 p-0"
            :disabled="!canPrevious"
            @click="setPage(pageIndex - 1)"
          >
            <span class="sr-only">Go to previous page</span>
            <ChevronLeft class="h-4 w-4" />
          </Button>
          <Button
            variant="outline"
            size="sm"
            class="h-8 w-8 p-0"
            :disabled="!canNext"
            @click="setPage(pageIndex + 1)"
          >
            <span class="sr-only">Go to next page</span>
            <ChevronRight class="h-4 w-4" />
          </Button>
          <Button
            variant="outline"
            size="sm"
            class="h-8 w-8 p-0"
            :disabled="!canNext"
            @click="setPage(pageCount - 1)"
          >
            <span class="sr-only">Go to last page</span>
            <ChevronsRight class="h-4 w-4" />
          </Button>
        </div>
      </div>
    </div>
  </div>
</template>
