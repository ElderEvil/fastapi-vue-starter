<script setup lang="ts">
import { useMutation, useQueryClient } from "@tanstack/vue-query"
import { computed, watch } from "vue"
import { z } from "zod"

import { type UserPublic, UsersService } from "@/client"
import Button from "@/components/ui/Button.vue"
import Checkbox from "@/components/ui/Checkbox.vue"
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

const props = defineProps<{ user: UserPublic }>()
const open = defineModel<boolean>("open", { default: false })

const schema = z
  .object({
    email: z.email({ message: "Invalid email address" }),
    full_name: z.string().optional(),
    password: z
      .union([
        z
          .string()
          .min(8, { message: "Password must be at least 8 characters" }),
        z.literal(""),
      ])
      .optional(),
    confirm_password: z.string().optional(),
    is_superuser: z.boolean().optional(),
    is_active: z.boolean().optional(),
  })
  .refine((data) => !data.password || data.password === data.confirm_password, {
    message: "The passwords don't match",
    path: ["confirm_password"],
  })

const queryClient = useQueryClient()
const { showSuccessToast, showErrorToast } = useCustomToast()

const initial = () => ({
  email: props.user.email,
  full_name: props.user.full_name ?? "",
  password: "",
  confirm_password: "",
  is_superuser: props.user.is_superuser ?? false,
  is_active: props.user.is_active ?? false,
})
const form = useZodForm(schema, initial())

watch(open, (value) => {
  if (value) {
    form.reset(initial())
  }
})

const mutation = useMutation({
  mutationFn: (data: {
    email: string
    full_name?: string | null
    password?: string
    is_superuser?: boolean
    is_active?: boolean
  }) =>
    UsersService.updateUser({ path: { user_id: props.user.id }, body: data }),
  onSuccess: () => {
    showSuccessToast("User updated successfully")
    open.value = false
  },
  onError: (err) => handleError(showErrorToast, err),
  onSettled: () => {
    queryClient.invalidateQueries({ queryKey: ["users"] })
  },
})
const isPending = computed(() => mutation.isPending.value)

function onSubmit() {
  if (isPending.value) return
  if (!form.validate()) return
  const data: {
    email: string
    full_name?: string | null
    password?: string
    is_superuser?: boolean
    is_active?: boolean
  } = {
    email: form.values.email,
    full_name: form.values.full_name || null,
    is_superuser: form.values.is_superuser,
    is_active: form.values.is_active,
  }
  if (form.values.password) {
    data.password = form.values.password
  }
  mutation.mutate(data)
}
</script>

<template>
  <Dialog v-model:open="open">
    <DialogContent class="sm:max-w-md">
      <form novalidate @submit.prevent="onSubmit">
        <DialogHeader>
          <DialogTitle>Edit User</DialogTitle>
          <DialogDescription>
            Update the user details below.
          </DialogDescription>
        </DialogHeader>

        <div class="grid gap-4 py-4">
          <div class="grid gap-2">
            <Label for="edit-user-email">
              Email <span class="text-destructive">*</span>
            </Label>
            <Input
              id="edit-user-email"
              v-model="form.values.email"
              placeholder="Email"
              type="email"
              required
              :aria-invalid="!!form.errors.email"
              @blur="form.validateField('email')"
            />
            <p v-if="form.errors.email" class="text-sm text-destructive">
              {{ form.errors.email }}
            </p>
          </div>

          <div class="grid gap-2">
            <Label for="edit-user-full-name">Full Name</Label>
            <Input
              id="edit-user-full-name"
              v-model="form.values.full_name"
              placeholder="Full name"
              type="text"
            />
          </div>

          <div class="grid gap-2">
            <Label for="edit-user-password">Set Password</Label>
            <Input
              id="edit-user-password"
              v-model="form.values.password"
              placeholder="Password"
              type="password"
              :aria-invalid="!!form.errors.password"
              @blur="form.validateField('password')"
            />
            <p v-if="form.errors.password" class="text-sm text-destructive">
              {{ form.errors.password }}
            </p>
          </div>

          <div class="grid gap-2">
            <Label for="edit-user-confirm-password">Confirm Password</Label>
            <Input
              id="edit-user-confirm-password"
              v-model="form.values.confirm_password"
              placeholder="Password"
              type="password"
              :aria-invalid="!!form.errors.confirm_password"
              @blur="form.validateField('confirm_password')"
            />
            <p
              v-if="form.errors.confirm_password"
              class="text-sm text-destructive"
            >
              {{ form.errors.confirm_password }}
            </p>
          </div>

          <div class="flex items-center gap-3">
            <Checkbox
              id="edit-user-superuser"
              v-model="form.values.is_superuser"
            />
            <Label for="edit-user-superuser" class="font-normal">
              Is superuser?
            </Label>
          </div>

          <div class="flex items-center gap-3">
            <Checkbox id="edit-user-active" v-model="form.values.is_active" />
            <Label for="edit-user-active" class="font-normal">Is active?</Label>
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
