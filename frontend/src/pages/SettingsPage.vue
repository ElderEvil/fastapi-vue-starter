<script setup lang="ts">
import ChangePassword from "@/components/settings/ChangePassword.vue"
import DeleteAccount from "@/components/settings/DeleteAccount.vue"
import UserInformation from "@/components/settings/UserInformation.vue"
import Tabs from "@/components/ui/Tabs.vue"
import TabsContent from "@/components/ui/TabsContent.vue"
import TabsList from "@/components/ui/TabsList.vue"
import TabsTrigger from "@/components/ui/TabsTrigger.vue"
import { useAuth } from "@/stores/auth"

const { user } = useAuth()
</script>

<template>
  <div class="flex flex-col gap-6">
    <div>
      <h1 class="text-2xl font-bold tracking-tight">User Settings</h1>
      <p class="text-muted-foreground">
        Manage your account settings and preferences
      </p>
    </div>

    <Tabs v-if="user" default-value="my-profile">
      <TabsList>
        <TabsTrigger value="my-profile">My profile</TabsTrigger>
        <TabsTrigger value="password">Password</TabsTrigger>
        <TabsTrigger value="danger-zone">Danger zone</TabsTrigger>
      </TabsList>
      <TabsContent value="my-profile">
        <UserInformation />
      </TabsContent>
      <TabsContent value="password">
        <ChangePassword />
      </TabsContent>
      <TabsContent value="danger-zone">
        <DeleteAccount />
      </TabsContent>
    </Tabs>
  </div>
</template>
