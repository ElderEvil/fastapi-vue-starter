<script setup lang="ts">
defineProps<{ title: string; action?: string }>()
</script>

<template>
  <Html lang="en">
    <Head>
      <title>{{ title }}</title>
      <style>
        @import "@maizzle/tailwindcss";
      </style>
    </Head>
    <Body class="m-0 bg-[#1e1e2e] py-8 font-sans text-[#cdd6f4]">
      <Preheader>{{ title }}</Preheader>
      <Container width="540" class="px-3">
        <div
          class="rounded-lg border-0 border-t-4 border-solid border-[#b4befe] bg-[#181825] px-6 py-8 text-base leading-6"
        >
          <div v-pre class="text-sm font-bold tracking-wide text-[#b4befe]">
            {{ project_name }}
          </div>
          <h1 class="mt-3 mb-5 text-2xl leading-8 text-[#cdd6f4]">
            {{ title }}
          </h1>
          <slot />
          <template v-if="action">
            <Button
              href="{{ link }}"
              class="mt-5 bg-[#b4befe] font-bold text-[#1e1e2e]"
              >{{ action }}</Button
            >
            <p class="mt-5 mb-1 text-sm text-[#a6adc8]">
              Or open this link in your browser
            </p>
            <a v-pre href="{{ link }}" class="text-sm break-all text-[#b4befe]"
              >{{ link }}</a
            >
          </template>
          <div
            class="mt-6 border-0 border-t border-solid border-[#45475a] pt-4 text-sm leading-5 text-[#a6adc8]"
          >
            <slot name="note" />
          </div>
        </div>
      </Container>
    </Body>
  </Html>
</template>
