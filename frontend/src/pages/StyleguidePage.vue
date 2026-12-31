<script setup lang="ts">
import { ref } from "vue"
import { toast } from "vue-sonner"

import Alert from "@/components/ui/Alert.vue"
import Badge from "@/components/ui/Badge.vue"
import Button from "@/components/ui/Button.vue"
import Card from "@/components/ui/Card.vue"
import CardContent from "@/components/ui/CardContent.vue"
import CardDescription from "@/components/ui/CardDescription.vue"
import CardFooter from "@/components/ui/CardFooter.vue"
import CardHeader from "@/components/ui/CardHeader.vue"
import CardTitle from "@/components/ui/CardTitle.vue"
import Input from "@/components/ui/Input.vue"
import Label from "@/components/ui/Label.vue"
import Separator from "@/components/ui/Separator.vue"
import Skeleton from "@/components/ui/Skeleton.vue"

type Swatch = { name: string; token: string; hex: string }

const paletteGroups: { title: string; swatches: Swatch[] }[] = [
  {
    title: "Accents",
    swatches: [
      { name: "Rosewater", token: "rosewater", hex: "#f5e0dc" },
      { name: "Flamingo", token: "flamingo", hex: "#f2cdcd" },
      { name: "Pink", token: "pink", hex: "#f5c2e7" },
      { name: "Mauve", token: "mauve", hex: "#cba6f7" },
      { name: "Red", token: "red", hex: "#f38ba8" },
      { name: "Maroon", token: "maroon", hex: "#eba0ac" },
      { name: "Peach", token: "peach", hex: "#fab387" },
      { name: "Yellow", token: "yellow", hex: "#f9e2af" },
      { name: "Green", token: "green", hex: "#a6e3a1" },
      { name: "Teal", token: "teal", hex: "#94e2d5" },
      { name: "Sky", token: "sky", hex: "#89dceb" },
      { name: "Sapphire", token: "sapphire", hex: "#74c7ec" },
      { name: "Blue", token: "blue", hex: "#89b4fa" },
      { name: "Lavender", token: "lavender", hex: "#b4befe" },
    ],
  },
  {
    title: "Text & overlays",
    swatches: [
      { name: "Text", token: "text", hex: "#cdd6f4" },
      { name: "Subtext 1", token: "subtext1", hex: "#bac2de" },
      { name: "Subtext 0", token: "subtext0", hex: "#a6adc8" },
      { name: "Overlay 2", token: "overlay2", hex: "#9399b2" },
      { name: "Overlay 1", token: "overlay1", hex: "#7f849c" },
      { name: "Overlay 0", token: "overlay0", hex: "#6c7086" },
    ],
  },
  {
    title: "Surfaces",
    swatches: [
      { name: "Surface 2", token: "surface2", hex: "#585b70" },
      { name: "Surface 1", token: "surface1", hex: "#45475a" },
      { name: "Surface 0", token: "surface0", hex: "#313244" },
      { name: "Base", token: "base", hex: "#1e1e2e" },
      { name: "Mantle", token: "mantle", hex: "#181825" },
      { name: "Crust", token: "crust", hex: "#11111b" },
    ],
  },
]

const semanticTokens = [
  { name: "background", cls: "bg-background text-foreground border-border" },
  { name: "card", cls: "bg-card text-card-foreground border-border" },
  {
    name: "primary",
    cls: "bg-primary text-primary-foreground border-transparent",
  },
  {
    name: "secondary",
    cls: "bg-secondary text-secondary-foreground border-transparent",
  },
  { name: "muted", cls: "bg-muted text-muted-foreground border-transparent" },
  {
    name: "accent",
    cls: "bg-accent text-accent-foreground border-transparent",
  },
  { name: "destructive", cls: "bg-destructive text-white border-transparent" },
]

const inputValue = ref("https://example.com")
const email = ref("")

function notify() {
  toast.success("Profile saved", {
    description: "FastAPI Vue — Theme preview",
  })
}
</script>

<template>
  <div class="space-y-10" data-testid="styleguide-page">
    <header class="space-y-2">
      <p class="font-mono text-xs uppercase tracking-[0.2em] text-lavender">
        FastAPI Vue · Design system
      </p>
      <h1 class="text-3xl font-semibold tracking-tight">Styleguide</h1>
      <p class="max-w-2xl text-muted-foreground">
        Switch between Catppuccin, Blood, Hemo and Hetzner in the appearance
        menu. Every colour is a CSS variable: the palette below feeds the
        semantic tokens, and the shadcn-style primitives in
        <code class="text-lavender">components/ui</code> consume those tokens.
      </p>
    </header>

    <section class="space-y-4">
      <h2 class="text-xl font-semibold">Palette</h2>
      <div v-for="group in paletteGroups" :key="group.title" class="space-y-2">
        <h3 class="text-sm font-medium text-subtext1">{{ group.title }}</h3>
        <div class="grid grid-cols-2 gap-3 sm:grid-cols-4 lg:grid-cols-7">
          <div
            v-for="swatch in group.swatches"
            :key="swatch.token"
            class="overflow-hidden rounded-lg border bg-card"
          >
            <div class="h-14 w-full" :style="{ backgroundColor: swatch.hex }" />
            <div class="space-y-0.5 px-3 py-2">
              <p class="text-sm font-medium">{{ swatch.name }}</p>
              <p class="font-mono text-[11px] text-muted-foreground">
                --ctp-{{ swatch.token }} · {{ swatch.hex }}
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl font-semibold">Semantic tokens</h2>
      <div class="flex flex-wrap gap-3">
        <div
          v-for="token in semanticTokens"
          :key="token.name"
          :class="[
            'flex h-20 w-40 items-end rounded-lg border p-2 font-mono text-xs',
            token.cls,
          ]"
        >
          --{{ token.name }}
        </div>
      </div>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl font-semibold">Typography</h2>
      <Card>
        <CardContent class="space-y-2 pt-0">
          <p class="text-3xl font-semibold tracking-tight">Heading 3xl</p>
          <p class="text-2xl font-semibold">Heading 2xl</p>
          <p class="text-xl font-semibold">Heading xl</p>
          <p class="text-base">
            Body text in the active palette —
            <span class="text-subtext0">subtext</span>,
            <span class="text-lavender">lavender link</span>,
            <span class="text-mauve">mauve accent</span>.
          </p>
          <p class="text-sm text-muted-foreground">
            Muted supporting copy for descriptions and helper text.
          </p>
          <p class="font-mono text-sm text-teal">
            SELECT * FROM item ORDER BY created_at DESC;
          </p>
        </CardContent>
      </Card>
    </section>

    <Separator />

    <section class="space-y-4">
      <h2 class="text-xl font-semibold">Buttons & badges</h2>
      <div class="flex flex-wrap items-center gap-2">
        <Button>Primary</Button>
        <Button variant="secondary">Secondary</Button>
        <Button variant="outline">Outline</Button>
        <Button variant="ghost">Ghost</Button>
        <Button variant="destructive">Destructive</Button>
        <Button variant="link">Link</Button>
        <Button size="sm">Small</Button>
        <Button size="lg">Large</Button>
      </div>
      <div class="flex flex-wrap items-center gap-2">
        <Badge>Default</Badge>
        <Badge variant="secondary">Secondary</Badge>
        <Badge variant="outline">Outline</Badge>
        <Badge variant="destructive">Destructive</Badge>
        <Badge class="border-green/40 bg-green/15 text-green">PostgreSQL</Badge>
        <Badge class="border-mauve/40 bg-mauve/15 text-mauve">Redis</Badge>
      </div>
      <div class="flex flex-wrap gap-2">
        <Alert class="w-full sm:w-auto sm:min-w-80">
          <p class="font-medium">Profile updated</p>
          <p class="text-muted-foreground">
            Your changes are visible to the team.
          </p>
        </Alert>
        <Alert variant="destructive" class="w-full sm:w-auto sm:min-w-80">
          <p class="font-medium">Update failed</p>
          <p>Check the website address and try again.</p>
        </Alert>
      </div>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl font-semibold">Form controls</h2>
      <Card class="max-w-xl">
        <CardHeader>
          <CardTitle>Edit profile</CardTitle>
          <CardDescription
            >Inputs follow the muted surface tokens.</CardDescription
          >
        </CardHeader>
        <CardContent class="space-y-4 pt-0">
          <div class="space-y-2">
            <Label for="styleguide-url">Website URL</Label>
            <Input id="styleguide-url" v-model="inputValue" />
          </div>
          <div class="space-y-2">
            <Label for="styleguide-email">Notification email</Label>
            <Input
              id="styleguide-email"
              v-model="email"
              placeholder="you@example.com"
            />
          </div>
          <div class="flex items-center gap-2">
            <Skeleton class="h-9 w-28" />
            <Skeleton class="h-9 w-40" />
          </div>
        </CardContent>
        <CardFooter class="flex gap-2 pt-0">
          <Button @click="notify">Save & toast</Button>
          <Button
            variant="outline"
            @click="
              inputValue = '';
              email = ''
            "
            >Clear</Button
          >
        </CardFooter>
      </Card>
    </section>
  </div>
</template>
