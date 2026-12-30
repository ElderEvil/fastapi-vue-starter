import {
  MutationCache,
  QueryCache,
  QueryClient,
  VueQueryPlugin,
} from "@tanstack/vue-query"
import { AxiosError } from "axios"
import { createApp } from "vue"
import "vue-sonner/style.css"
import App from "./App.vue"
import { client } from "./client/client.gen"
import "./index.css"
import { initTheme } from "./lib/theme"
import { router } from "./router"

client.setConfig({
  baseURL: import.meta.env.VITE_API_URL ?? "",
  auth: () => localStorage.getItem("access_token") || "",
})

const isUnauthorized = (error: unknown) =>
  error instanceof AxiosError && error.response?.status === 401

const handleApiError = (error: unknown) => {
  if (isUnauthorized(error) && localStorage.getItem("access_token")) {
    localStorage.removeItem("access_token")
    window.location.replace("/login")
  }
}

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: (attempt, error) => !isUnauthorized(error) && attempt < 3,
    },
  },
  queryCache: new QueryCache({
    onError: (error) => handleApiError(error),
  }),
  mutationCache: new MutationCache({
    onError: (error) => handleApiError(error),
  }),
})

initTheme()

createApp(App).use(VueQueryPlugin, { queryClient }).use(router).mount("#app")
