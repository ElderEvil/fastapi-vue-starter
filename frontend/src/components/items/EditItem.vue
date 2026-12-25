<script setup lang="ts">
import { useMutation, useQueryClient } from "@tanstack/vue-query"
import { computed, watch } from "vue"
import { z } from "zod"

import { type ItemPublic, ItemsService } from "@/client"
import Button from "@/components/ui/Button.vue"
import Dialog from "@/components/ui/Dialog.vue"
import DialogContent from "@/components/ui/DialogContent.vue"
import DialogDescription from "@/components/ui/DialogDescription.vue"
import DialogFooter from "@/components/ui/DialogFooter.vue"
import DialogHeader from "@/components/ui/DialogHeader.vue"
import DialogTitle from "@/components/ui/DialogTitle.vue"
import Input from "@/components/ui/Input.vue"
import Label from "@/components/ui/Label.vue"
import LoadingButton from "@/components/ui/LoadingButton.vue"
import useCustomToast from "@/composables/useCustomToast"
import { useZodForm } from "@/lib/form"
import { handleError } from "@/utils"

const props = defineProps<{ item: ItemPublic }>()
const open = defineModel<boolean>("open", { default: false })

const schema = z.object({
  title: z.string().min(1, { message: "Title is required" }),
  description: z.string().optional(),
})

const queryClient = useQueryClient()
const { showSuccessToast, showErrorToast } = useCustomToast()
const form = useZodForm(schema, {
  title: props.item.title,
  description: props.item.description ?? "",
})

watch(open, (value) => {
  if (value) {
    form.reset({
      title: props.item.title,
      description: props.item.description ?? "",
    })
  }
})

const mutation = useMutation({
  mutationFn: (data: { title: string; description?: string | null }) =>
    ItemsService.updateItem({ path: { id: props.item.id }, body: data }),
  onSuccess: () => {
    showSuccessToast("Item updated successfully")
    open.value = false
  },
  onError: (err) => handleError(showErrorToast, err),
  onSettled: () => {
    queryClient.invalidateQueries({ queryKey: ["items"] })
  },
})
const isPending = computed(() => mutation.isPending.value)

function onSubmit() {
  if (isPending.value) return
  if (!form.validate()) return
  mutation.mutate({
    title: form.values.title,
    description: form.values.description || null,
  })
}
</script>

<template>
  <Dialog v-model:open="open">
    <DialogContent class="sm:max-w-md">
      <form novalidate @submit.prevent="onSubmit">
        <DialogHeader>
          <DialogTitle>Edit Item</DialogTitle>
          <DialogDescription>
            Update the item details below.
          </DialogDescription>
        </DialogHeader>

        <div class="grid gap-4 py-4">
          <div class="grid gap-2">
            <Label for="edit-item-title">
              Title <span class="text-destructive">*</span>
            </Label>
            <Input
              id="edit-item-title"
              v-model="form.values.title"
              placeholder="Title"
              type="text"
              :aria-invalid="!!form.errors.title"
              @blur="form.validateField('title')"
            />
            <p v-if="form.errors.title" class="text-sm text-destructive">
              {{ form.errors.title }}
            </p>
          </div>

          <div class="grid gap-2">
            <Label for="edit-item-description">Description</Label>
            <Input
              id="edit-item-description"
              v-model="form.values.description"
              placeholder="Description"
              type="text"
            />
          </div>
        </div>

        <DialogFooter>
          <Button variant="outline" :disabled="isPending" @click="open = false">
            Cancel
          </Button>
          <LoadingButton type="submit" :loading="isPending">Save</LoadingButton>
        </DialogFooter>
      </form>
    </DialogContent>
  </Dialog>
</template>
