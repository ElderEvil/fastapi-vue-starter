import { computed, reactive } from "vue"

export type Theme = "dark" | "light" | "system"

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
  theme: "dark" as Theme,
  resolved: "dark" as "dark" | "light",
})

function apply(theme: Theme) {
  const resolved = resolve(theme)
  const root = document.documentElement
  root.classList.remove("light", "dark")
  root.classList.add(resolved)
  state.resolved = resolved
}

let initialized = false

export function initTheme() {
  if (initialized) return
  initialized = true
  const stored = (localStorage.getItem(STORAGE_KEY) as Theme | null) ?? "dark"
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
  return {
    theme: computed(() => state.theme),
    resolvedTheme: computed(() => state.resolved),
    setTheme,
  }
}
