<script setup lang="ts">
import { useMutation } from "@tanstack/vue-query"
import { computed } from "vue"
import { RouterLink } from "vue-router"
import { z } from "zod"

import { LoginService } from "@/client"
import AuthLayout from "@/components/layout/AuthLayout.vue"
import Input from "@/components/ui/Input.vue"
import Label from "@/components/ui/Label.vue"
import LoadingButton from "@/components/ui/LoadingButton.vue"
import useCustomToast from "@/composables/useCustomToast"
import { useZodForm } from "@/lib/form"
import { handleError } from "@/utils"

const schema = z.object({
  email: z.email({ message: "Invalid email address" }),
})

const form = useZodForm(schema, { email: "" })
const { showSuccessToast, showErrorToast } = useCustomToast()

const mutation = useMutation({
  mutationFn: async (data: { email: string }) => {
    await LoginService.recoverPassword({
      path: { email: data.email },
    })
  },
  onSuccess: () => {
    showSuccessToast("Password recovery email sent successfully")
    form.reset()
  },
  onError: (err) => handleError(showErrorToast, err),
})
const isPending = computed(() => mutation.isPending.value)

function onSubmit() {
  if (isPending.value) return
  if (!form.validate()) return
  mutation.mutate({ email: form.values.email })
}
</script>

<template>
  <AuthLayout>
    <form class="flex flex-col gap-6" novalidate @submit.prevent="onSubmit">
      <div class="flex flex-col items-center gap-2 text-center">
        <h1 class="text-2xl font-bold">Password Recovery</h1>
      </div>

      <div class="grid gap-4">
        <div class="grid gap-2">
          <Label for="recover-email">Email</Label>
          <Input
            id="recover-email"
            v-model="form.values.email"
            data-testid="email-input"
            placeholder="user@example.com"
            type="email"
            :aria-invalid="!!form.errors.email"
            @blur="form.validateField('email')"
          />
          <p v-if="form.errors.email" class="text-sm text-destructive">
            {{ form.errors.email }}
          </p>
        </div>

        <LoadingButton type="submit" class="w-full" :loading="isPending">
          Continue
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
