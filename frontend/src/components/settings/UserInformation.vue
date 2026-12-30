<script setup lang="ts">
import { useMutation, useQueryClient } from "@tanstack/vue-query"
import { computed, ref, watch } from "vue"
import { toast } from "vue-sonner"
import { z } from "zod"

import { UsersService, type UserUpdateMe } from "@/client"
import Button from "@/components/ui/Button.vue"
import Input from "@/components/ui/Input.vue"
import Label from "@/components/ui/Label.vue"
import LoadingButton from "@/components/ui/LoadingButton.vue"
import useCustomToast from "@/composables/useCustomToast"
import { useZodForm } from "@/lib/form"
import { cn } from "@/lib/utils"
import { useAuth } from "@/stores/auth"
import { handleError } from "@/utils"

const schema = z.object({
  full_name: z.string().max(30).optional(),
  email: z.email({ message: "Invalid email address" }),
})

const queryClient = useQueryClient()
const { showSuccessToast, showErrorToast } = useCustomToast()
const { user: currentUser } = useAuth()
const editMode = ref(false)

const form = useZodForm(schema, {
  full_name: currentUser.value?.full_name ?? "",
  email: currentUser.value?.email ?? "",
})

watch(currentUser, (user) => {
  if (user && !editMode.value) {
    form.setBaseline({
      full_name: user.full_name ?? "",
      email: user.email,
    })
  }
})

function toggleEditMode() {
  editMode.value = !editMode.value
}

const mutation = useMutation({
  mutationFn: (data: UserUpdateMe) => UsersService.updateUserMe({ body: data }),
  onSuccess: (_data, variables) => {
    showSuccessToast("User updated successfully")
    if (variables.email) {
      toast.info("Please check your email to confirm your new email address.", {
        description: "A confirmation email is required to change your email.",
      })
    }
    editMode.value = false
  },
  onError: (err) => handleError(showErrorToast, err),
  onSettled: () => {
    queryClient.invalidateQueries()
  },
})
const isPending = computed(() => mutation.isPending.value)

function onSubmit() {
  if (isPending.value) return
  if (!form.validate()) return
  const updateData: UserUpdateMe = {}
  if (form.values.full_name !== (currentUser.value?.full_name ?? "")) {
    updateData.full_name = form.values.full_name || null
  }
  if (form.values.email !== currentUser.value?.email) {
    updateData.email = form.values.email
  }
  mutation.mutate(updateData)
}

function onCancel() {
  form.reset()
  toggleEditMode()
}
</script>

<template>
  <div class="max-w-md">
    <h3 class="py-4 text-lg font-semibold">User Information</h3>
    <form class="flex flex-col gap-4" novalidate @submit.prevent="onSubmit">
      <div class="grid gap-2">
        <Label for="profile-full-name">Full name</Label>
        <Input
          v-if="editMode"
          id="profile-full-name"
          v-model="form.values.full_name"
          type="text"
          :aria-invalid="!!form.errors.full_name"
          @blur="form.validateField('full_name')"
        />
        <p
          v-else
          :class="
            cn(
              'max-w-sm truncate py-2',
              !form.values.full_name && 'text-muted-foreground',
            )
          "
        >
          {{ form.values.full_name || "N/A" }}
        </p>
        <p v-if="form.errors.full_name" class="text-sm text-destructive">
          {{ form.errors.full_name }}
        </p>
      </div>

      <div class="grid gap-2">
        <Label for="profile-email">Email</Label>
        <Input
          v-if="editMode"
          id="profile-email"
          v-model="form.values.email"
          type="email"
          :aria-invalid="!!form.errors.email"
          @blur="form.validateField('email')"
        />
        <p v-else class="max-w-sm truncate py-2">{{ form.values.email }}</p>
        <p v-if="form.errors.email" class="text-sm text-destructive">
          {{ form.errors.email }}
        </p>
      </div>

      <div class="flex gap-3">
        <template v-if="editMode">
          <LoadingButton
            type="submit"
            :loading="isPending"
            :disabled="!form.isDirty"
          >
            Save
          </LoadingButton>
          <Button
            type="button"
            variant="outline"
            :disabled="isPending"
            @click="onCancel"
          >
            Cancel
          </Button>
        </template>
        <Button v-else type="button" @click="toggleEditMode">Edit</Button>
      </div>
    </form>
  </div>
</template>
