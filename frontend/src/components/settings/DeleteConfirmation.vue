<script setup lang="ts">
import { useMutation, useQueryClient } from "@tanstack/vue-query"
import { computed, ref } from "vue"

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
import { useAuth } from "@/stores/auth"
import { handleError } from "@/utils"

const isOpen = ref(false)
const queryClient = useQueryClient()
const { showSuccessToast, showErrorToast } = useCustomToast()
const { logout } = useAuth()

const mutation = useMutation({
  mutationFn: () => UsersService.deleteUserMe(),
  onSuccess: () => {
    showSuccessToast("Your account has been successfully deleted")
    logout()
  },
  onError: (err) => handleError(showErrorToast, err),
  onSettled: () => {
    queryClient.invalidateQueries({ queryKey: ["currentUser"] })
  },
})
const isPending = computed(() => mutation.isPending.value)

function onSubmit() {
  if (isPending.value) return
  mutation.mutate()
}
</script>

<template>
  <Button variant="destructive" class="mt-3" @click="isOpen = true">
    Delete Account
  </Button>

  <Dialog v-model:open="isOpen">
    <DialogContent>
      <form novalidate @submit.prevent="onSubmit">
        <DialogHeader>
          <DialogTitle>Confirmation Required</DialogTitle>
          <DialogDescription>
            All your account data will be
            <strong>permanently deleted.</strong> If you are sure, please click
            <strong>"Confirm"</strong> to proceed. This action cannot be undone.
          </DialogDescription>
        </DialogHeader>

        <DialogFooter class="mt-4">
          <Button
            variant="outline"
            :disabled="isPending"
            @click="isOpen = false"
          >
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
