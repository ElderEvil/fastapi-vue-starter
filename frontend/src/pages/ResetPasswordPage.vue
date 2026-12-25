<script setup lang="ts">
import { useMutation } from "@tanstack/vue-query"
import { computed } from "vue"
import { RouterLink, useRoute, useRouter } from "vue-router"
import { z } from "zod"

import { LoginService } from "@/client"
import AuthLayout from "@/components/layout/AuthLayout.vue"
import Alert from "@/components/ui/Alert.vue"
import Label from "@/components/ui/Label.vue"
import LoadingButton from "@/components/ui/LoadingButton.vue"
import PasswordInput from "@/components/ui/PasswordInput.vue"
import useCustomToast from "@/composables/useCustomToast"
import { useZodForm } from "@/lib/form"
import { handleError } from "@/utils"

const route = useRoute()
const router = useRouter()
const token = computed(() =>
  typeof route.query.token === "string" ? route.query.token : "",
)

const schema = z
  .object({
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

const form = useZodForm(schema, { new_password: "", confirm_password: "" })
const { showSuccessToast, showErrorToast } = useCustomToast()

const mutation = useMutation({
  mutationFn: (data: { new_password: string; token: string }) =>
    LoginService.resetPassword({ body: data }),
  onSuccess: () => {
    showSuccessToast("Password updated successfully")
    form.reset()
    router.push("/login")
  },
  onError: (err) => handleError(showErrorToast, err),
})
const isPending = computed(() => mutation.isPending.value)

function onSubmit() {
  if (isPending.value) return
  if (!token.value) return
  if (!form.validate()) return
  mutation.mutate({
    new_password: form.values.new_password,
    token: token.value,
  })
}
</script>

<template>
  <AuthLayout>
    <div v-if="!token" class="flex flex-col gap-6">
      <div class="flex flex-col items-center gap-2 text-center">
        <h1 class="text-2xl font-bold">Reset Password</h1>
      </div>
      <Alert variant="destructive">
        Invalid or missing reset token. Please request a new password recovery
        email.
      </Alert>
      <div class="text-center text-sm">
        <RouterLink to="/recover-password" class="underline underline-offset-4">
          Recover password
        </RouterLink>
      </div>
    </div>

    <form
      v-else
      class="flex flex-col gap-6"
      novalidate
      @submit.prevent="onSubmit"
    >
      <div class="flex flex-col items-center gap-2 text-center">
        <h1 class="text-2xl font-bold">Reset Password</h1>
      </div>

      <div class="grid gap-4">
        <div class="grid gap-2">
          <Label for="reset-new-password">New Password</Label>
          <PasswordInput
            id="reset-new-password"
            v-model="form.values.new_password"
            data-testid="new-password-input"
            placeholder="New Password"
            :aria-invalid="!!form.errors.new_password"
            @blur="form.validateField('new_password')"
          />
          <p v-if="form.errors.new_password" class="text-sm text-destructive">
            {{ form.errors.new_password }}
          </p>
        </div>

        <div class="grid gap-2">
          <Label for="reset-confirm-password">Confirm Password</Label>
          <PasswordInput
            id="reset-confirm-password"
            v-model="form.values.confirm_password"
            data-testid="confirm-password-input"
            placeholder="Confirm Password"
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

        <LoadingButton type="submit" class="w-full" :loading="isPending">
          Reset Password
        </LoadingButton>
      </div>

      <div class="text-center text-sm">
        Remember your password?
        <RouterLink to="/login" class="underline underline-offset-4">
          Log in
        </RouterLink>
      </div>
    </form>
  </AuthLayout>
</template>
