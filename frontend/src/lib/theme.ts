import { computed, reactive } from "vue"

export type Theme = "dark" | "light" | "system"

export const palettes = [
  { id: "blood", label: "Blood" },
  { id: "hemo", label: "Hemo" },
  { id: "hetzner", label: "Hetzner" },
  { id: "catppuccin", label: "Catppuccin" },
] as const
type ThemePalette = (typeof palettes)[number]["id"]
const PALETTE_KEY = "vite-ui-palette"
const STORAGE_KEY = "vite-ui-theme"

function systemPrefersDark() {
  return window.matchMedia("(prefers-color-scheme: dark)").matches
}

function resolve(theme: Theme): "dark" | "light" {
  if (theme === "system") {
    return systemPrefersDark() ? "dark" : "light"
  }
  return theme
}

const state = reactive({
  palette: "catppuccin" as ThemePalette,
  theme: "dark" as Theme,
  resolved: "dark" as "dark" | "light",
})

function apply(theme: Theme) {
  const resolved = resolve(theme)
  const root = document.documentElement
  root.classList.remove("light", "dark")
  root.classList.add(resolved)
  state.resolved = resolved
  root.dataset.theme = state.palette
  document
    .querySelector('meta[name="theme-color"]')
    ?.setAttribute(
      "content",
      getComputedStyle(root).getPropertyValue("--background").trim(),
    )
}

let initialized = false

export function initTheme() {
  if (initialized) return
  initialized = true
  const stored = (localStorage.getItem(STORAGE_KEY) as Theme | null) ?? "dark"
  const palette = document.documentElement.dataset.theme
  state.palette =
    palettes.find((item) => item.id === palette)?.id ?? "catppuccin"
  state.theme = stored
  apply(stored)
  window
    .matchMedia("(prefers-color-scheme: dark)")
    .addEventListener("change", () => {
      if (state.theme === "system") {
        apply("system")
      }
    })
}

export function useTheme() {
  const setTheme = (theme: Theme) => {
    localStorage.setItem(STORAGE_KEY, theme)
    state.theme = theme
    apply(theme)
  }
  const setPalette = (palette: ThemePalette) => {
    localStorage.setItem(PALETTE_KEY, palette)
    state.palette = palette
    apply(state.theme)
  }
  return {
    palette: computed(() => state.palette),
    setPalette,
    theme: computed(() => state.theme),
    resolvedTheme: computed(() => state.resolved),
    setTheme,
  }
}
