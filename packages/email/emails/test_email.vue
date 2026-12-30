<template>
  <MailLayout title="Email delivery test">
    <p v-pre>This test message was sent to {{ email }}.</p>
    <template #note
      >If you didn't request a test, you can ignore this email.</template
    >
  </MailLayout>
</template>
