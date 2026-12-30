<template>
  <MailLayout title="Reset your password" action="Reset password">
    <p v-pre>We received a password reset request for {{ username }}.</p>
    <p v-pre>This link expires in {{ valid_hours }} hours.</p>
    <template #note
      >If you didn't request this, ignore this email. Your password will stay
      the same.</template
    >
  </MailLayout>
</template>
