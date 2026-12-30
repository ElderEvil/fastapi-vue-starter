<script setup lang="ts">
import { useMutation, useQueryClient } from "@tanstack/vue-query"
import { computed } from "vue"

import { UsersService } from "@/client"
import Button from "@/components/ui/Button.vue"
import Dialog from "@/components/ui/Dialog.vue"
import DialogContent from "@/components/ui/DialogContent.vue"
import DialogDescription from "@/components/ui/DialogDescription.vue"
import DialogFooter from "@/components/ui/DialogFooter.vue"
import DialogHeader from "@/components/ui/DialogHeader.vue"
import DialogTitle from "@/components/ui/DialogTitle.vue"
import LoadingButton from "@/components/ui/LoadingButton.vue"
import useCustomToast from "@/composables/useCustomToast"
import { handleError } from "@/utils"

const props = defineProps<{ id: string }>()
const open = defineModel<boolean>("open", { default: false })

const queryClient = useQueryClient()
const { showSuccessToast, showErrorToast } = useCustomToast()

const mutation = useMutation({
  mutationFn: (id: string) =>
    UsersService.deleteUser({ path: { user_id: id } }),
  onSuccess: () => {
    showSuccessToast("The user was deleted successfully")
    open.value = false
  },
  onError: (err) => handleError(showErrorToast, err),
  onSettled: () => {
    queryClient.invalidateQueries()
  },
})
const isPending = computed(() => mutation.isPending.value)

function onSubmit() {
  if (isPending.value) return
  mutation.mutate(props.id)
}
</script>

<template>
  <Dialog v-model:open="open">
    <DialogContent class="sm:max-w-md">
      <form novalidate @submit.prevent="onSubmit">
        <DialogHeader>
          <DialogTitle>Delete User</DialogTitle>
          <DialogDescription>
            All items associated with this user will also be
            <strong>permanently deleted.</strong> Are you sure? You will not be
            able to undo this action.
          </DialogDescription>
        </DialogHeader>

        <DialogFooter class="mt-4">
          <Button variant="outline" :disabled="isPending" @click="open = false">
            Cancel
          </Button>
          <LoadingButton
            variant="destructive"
            type="submit"
            :loading="isPending"
          >
            Delete
          </LoadingButton>
        </DialogFooter>
      </form>
    </DialogContent>
  </Dialog>
</template>
