<script setup lang="ts">
import { computed } from "vue"
import { RouterLink } from "vue-router"
import { z } from "zod"

import AuthLayout from "@/components/layout/AuthLayout.vue"
import Input from "@/components/ui/Input.vue"
import Label from "@/components/ui/Label.vue"
import LoadingButton from "@/components/ui/LoadingButton.vue"
import PasswordInput from "@/components/ui/PasswordInput.vue"
import { useZodForm } from "@/lib/form"
import { useAuth } from "@/stores/auth"

const schema = z
  .object({
    email: z.email({ message: "Invalid email address" }),
    full_name: z.string().min(1, { message: "Full Name is required" }),
    password: z
      .string()
      .min(1, { message: "Password is required" })
      .min(8, { message: "Password must be at least 8 characters" }),
    confirm_password: z
      .string()
      .min(1, { message: "Password confirmation is required" }),
  })
  .refine((data) => data.password === data.confirm_password, {
    message: "The passwords don't match",
    path: ["confirm_password"],
  })

const form = useZodForm(schema, {
  full_name: "",
  email: "",
  password: "",
  confirm_password: "",
})
const { signUpMutation } = useAuth()
const isPending = computed(() => signUpMutation.isPending.value)

function onSubmit() {
  if (isPending.value) return
  if (!form.validate()) return
  const { confirm_password: _confirm, ...submitData } = form.values
  signUpMutation.mutate(submitData)
}
</script>

<template>
  <AuthLayout>
    <form class="flex flex-col gap-6" novalidate @submit.prevent="onSubmit">
      <div class="flex flex-col items-center gap-2 text-center">
        <h1 class="text-2xl font-bold">Create an account</h1>
      </div>

      <div class="grid gap-4">
        <div class="grid gap-2">
          <Label for="signup-full-name">Full Name</Label>
          <Input
            id="signup-full-name"
            v-model="form.values.full_name"
            data-testid="full-name-input"
            placeholder="User"
            type="text"
            :aria-invalid="!!form.errors.full_name"
            @blur="form.validateField('full_name')"
          />
          <p v-if="form.errors.full_name" class="text-sm text-destructive">
            {{ form.errors.full_name }}
          </p>
        </div>

        <div class="grid gap-2">
          <Label for="signup-email">Email</Label>
          <Input
            id="signup-email"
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

        <div class="grid gap-2">
          <Label for="signup-password">Password</Label>
          <PasswordInput
            id="signup-password"
            v-model="form.values.password"
            data-testid="password-input"
            placeholder="Password"
            :aria-invalid="!!form.errors.password"
            @blur="form.validateField('password')"
          />
          <p v-if="form.errors.password" class="text-sm text-destructive">
            {{ form.errors.password }}
          </p>
        </div>

        <div class="grid gap-2">
          <Label for="signup-confirm-password">Confirm Password</Label>
          <PasswordInput
            id="signup-confirm-password"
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
          Sign Up
        </LoadingButton>
      </div>

      <div class="text-center text-sm">
        Already have an account?
        <RouterLink to="/login" class="underline underline-offset-4">
          Log in
        </RouterLink>
      </div>
    </form>
  </AuthLayout>
</template>
