<template>
  <MailLayout title="Your account is ready" action="Sign in">
    <p>Use these credentials to sign in for the first time.</p>
    <div v-pre>Username <strong>{{ username }}</strong></div>
    <div v-pre>Password <code>{{ password }}</code></div>
    <template #note>Change your password after signing in.</template>
  </MailLayout>
</template>
