<script setup lang="ts">
import { useMutation, useQueryClient } from "@tanstack/vue-query"
import { Plus } from "lucide-vue-next"
import { computed, ref } from "vue"
import { z } from "zod"

import { type UserCreate, UsersService } from "@/client"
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

const schema = z
  .object({
    email: z.email({ message: "Invalid email address" }),
    full_name: z.string().optional(),
    password: z
      .string()
      .min(1, { message: "Password is required" })
      .min(8, { message: "Password must be at least 8 characters" }),
    confirm_password: z
      .string()
      .min(1, { message: "Please confirm your password" }),
    is_superuser: z.boolean(),
    is_active: z.boolean(),
  })
  .refine((data) => data.password === data.confirm_password, {
    message: "The passwords don't match",
    path: ["confirm_password"],
  })

const isOpen = ref(false)
const queryClient = useQueryClient()
const { showSuccessToast, showErrorToast } = useCustomToast()
const form = useZodForm(schema, {
  email: "",
  full_name: "",
  password: "",
  confirm_password: "",
  is_superuser: false,
  is_active: false,
})

const mutation = useMutation({
  mutationFn: (data: UserCreate) => UsersService.createUser({ body: data }),
  onSuccess: () => {
    showSuccessToast("User created successfully")
    form.reset()
    isOpen.value = false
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
  const { confirm_password: _confirm, ...rest } = form.values
  mutation.mutate({
    email: rest.email,
    password: rest.password,
    full_name: rest.full_name || null,
    is_superuser: rest.is_superuser,
    is_active: rest.is_active,
  })
}
</script>

<template>
  <Button class="my-4" @click="isOpen = true">
    <Plus class="mr-2 size-4" />
    Add User
  </Button>

  <Dialog v-model:open="isOpen">
    <DialogContent class="sm:max-w-md">
      <form novalidate @submit.prevent="onSubmit">
        <DialogHeader>
          <DialogTitle>Add User</DialogTitle>
          <DialogDescription>
            Fill in the form below to add a new user to the system.
          </DialogDescription>
        </DialogHeader>

        <div class="grid gap-4 py-4">
          <div class="grid gap-2">
            <Label for="add-user-email">
              Email <span class="text-destructive">*</span>
            </Label>
            <Input
              id="add-user-email"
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
            <Label for="add-user-full-name">Full Name</Label>
            <Input
              id="add-user-full-name"
              v-model="form.values.full_name"
              placeholder="Full name"
              type="text"
            />
          </div>

          <div class="grid gap-2">
            <Label for="add-user-password">
              Set Password <span class="text-destructive">*</span>
            </Label>
            <Input
              id="add-user-password"
              v-model="form.values.password"
              placeholder="Password"
              type="password"
              required
              :aria-invalid="!!form.errors.password"
              @blur="form.validateField('password')"
            />
            <p v-if="form.errors.password" class="text-sm text-destructive">
              {{ form.errors.password }}
            </p>
          </div>

          <div class="grid gap-2">
            <Label for="add-user-confirm-password">
              Confirm Password <span class="text-destructive">*</span>
            </Label>
            <Input
              id="add-user-confirm-password"
              v-model="form.values.confirm_password"
              placeholder="Password"
              type="password"
              required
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
              id="add-user-superuser"
              v-model="form.values.is_superuser"
            />
            <Label for="add-user-superuser" class="font-normal">
              Is superuser?
            </Label>
          </div>

          <div class="flex items-center gap-3">
            <Checkbox id="add-user-active" v-model="form.values.is_active" />
            <Label for="add-user-active" class="font-normal">Is active?</Label>
          </div>
        </div>

        <DialogFooter>
          <Button
            variant="outline"
            :disabled="isPending"
            @click="isOpen = false"
          >
            Cancel
          </Button>
          <LoadingButton type="submit" :loading="isPending">Save</LoadingButton>
        </DialogFooter>
      </form>
    </DialogContent>
  </Dialog>
</template>
