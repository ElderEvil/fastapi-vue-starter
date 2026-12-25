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

const schema = z.object({
  username: z.email({ message: "Invalid email address" }),
  password: z
    .string()
    .min(1, { message: "Password is required" })
    .min(8, { message: "Password must be at least 8 characters" }),
})

const form = useZodForm(schema, { username: "", password: "" })
const { loginMutation } = useAuth()
const isPending = computed(() => loginMutation.isPending.value)

function onSubmit() {
  if (isPending.value) return
  if (!form.validate()) return
  loginMutation.mutate({
    username: form.values.username,
    password: form.values.password,
  })
}
</script>

<template>
  <AuthLayout>
    <form class="flex flex-col gap-6" novalidate @submit.prevent="onSubmit">
      <div class="flex flex-col items-center gap-2 text-center">
        <h1 class="text-2xl font-bold">Login to your account</h1>
      </div>

      <div class="grid gap-4">
        <div class="grid gap-2">
          <Label for="login-email">Email</Label>
          <Input
            id="login-email"
            v-model="form.values.username"
            data-testid="email-input"
            placeholder="user@example.com"
            type="email"
            :aria-invalid="!!form.errors.username"
            @blur="form.validateField('username')"
          />
          <p v-if="form.errors.username" class="text-xs text-destructive">
            {{ form.errors.username }}
          </p>
        </div>

        <div class="grid gap-2">
          <div class="flex items-center">
            <Label for="login-password">Password</Label>
            <RouterLink
              to="/recover-password"
              class="ml-auto text-sm underline-offset-4 hover:underline"
            >
              Forgot your password?
            </RouterLink>
          </div>
          <PasswordInput
            id="login-password"
            v-model="form.values.password"
            data-testid="password-input"
            placeholder="Password"
            :aria-invalid="!!form.errors.password"
            @blur="form.validateField('password')"
          />
          <p v-if="form.errors.password" class="text-xs text-destructive">
            {{ form.errors.password }}
          </p>
        </div>

        <LoadingButton type="submit" class="w-full" :loading="isPending">
          Log In
        </LoadingButton>
      </div>

      <div class="text-center text-sm">
        Don't have an account yet?
        <RouterLink to="/signup" class="underline underline-offset-4">
          Sign up
        </RouterLink>
      </div>
    </form>
  </AuthLayout>
</template>
