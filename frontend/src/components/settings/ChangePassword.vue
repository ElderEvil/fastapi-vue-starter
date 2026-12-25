<script setup lang="ts">
import { useMutation } from "@tanstack/vue-query"
import { computed } from "vue"
import { z } from "zod"

import { type UpdatePassword, UsersService } from "@/client"
import Label from "@/components/ui/Label.vue"
import LoadingButton from "@/components/ui/LoadingButton.vue"
import PasswordInput from "@/components/ui/PasswordInput.vue"
import useCustomToast from "@/composables/useCustomToast"
import { useZodForm } from "@/lib/form"
import { handleError } from "@/utils"

const schema = z
  .object({
    current_password: z
      .string()
      .min(1, { message: "Password is required" })
      .min(8, { message: "Password must be at least 8 characters" }),
    new_password: z
      .string()
      .min(1, { message: "Password is required" })
      .min(8, { message: "Password must be at least 8 characters" }),
    confirm_password: z
      .string()
      .min(1, { message: "Password confirmation is required" }),
  })
  .refine((data) => data.new_password === data.confirm_password, {
    message: "The passwords don't match",
    path: ["confirm_password"],
  })

const { showSuccessToast, showErrorToast } = useCustomToast()
const form = useZodForm(schema, {
  current_password: "",
  new_password: "",
  confirm_password: "",
})

const mutation = useMutation({
  mutationFn: (data: UpdatePassword) =>
    UsersService.updatePasswordMe({ body: data }),
  onSuccess: () => {
    showSuccessToast("Password updated successfully")
    form.reset()
  },
  onError: (err) => handleError(showErrorToast, err),
})
const isPending = computed(() => mutation.isPending.value)

function onSubmit() {
  if (isPending.value) return
  if (!form.validate()) return
  mutation.mutate({
    current_password: form.values.current_password,
    new_password: form.values.new_password,
  })
}
</script>

<template>
  <div class="max-w-md">
    <h3 class="py-4 text-lg font-semibold">Change Password</h3>
    <form class="flex flex-col gap-4" novalidate @submit.prevent="onSubmit">
      <div class="grid gap-2">
        <Label for="current-password">Current Password</Label>
        <PasswordInput
          id="current-password"
          v-model="form.values.current_password"
          data-testid="current-password-input"
          placeholder="••••••••"
          :aria-invalid="!!form.errors.current_password"
          @blur="form.validateField('current_password')"
        />
        <p v-if="form.errors.current_password" class="text-sm text-destructive">
          {{ form.errors.current_password }}
        </p>
      </div>

      <div class="grid gap-2">
        <Label for="new-password">New Password</Label>
        <PasswordInput
          id="new-password"
          v-model="form.values.new_password"
          data-testid="new-password-input"
          placeholder="••••••••"
          :aria-invalid="!!form.errors.new_password"
          @blur="form.validateField('new_password')"
        />
        <p v-if="form.errors.new_password" class="text-sm text-destructive">
          {{ form.errors.new_password }}
        </p>
      </div>

      <div class="grid gap-2">
        <Label for="confirm-password">Confirm Password</Label>
        <PasswordInput
          id="confirm-password"
          v-model="form.values.confirm_password"
          data-testid="confirm-password-input"
          placeholder="••••••••"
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

      <LoadingButton
        type="submit"
        :loading="isPending"
        class="self-start"
      >
        Update Password
      </LoadingButton>
    </form>
  </div>
</template>
