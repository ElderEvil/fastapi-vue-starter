<script setup lang="ts">
import { useAuth } from "@/stores/auth"

const { user } = useAuth()
</script>

<template>
  <div>
    <div>
      <h1 class="max-w-sm truncate text-2xl">
        Hi, {{ user?.full_name || user?.email }} 👋
      </h1>
      <p class="text-muted-foreground">
        Welcome back, nice to see you again!!!
      </p>
    </div>
  </div>
</template>
