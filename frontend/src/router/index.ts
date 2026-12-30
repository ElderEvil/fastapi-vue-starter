import { createRouter, createWebHistory } from "vue-router"

import { UsersService } from "@/client"
import { isLoggedIn } from "@/stores/auth"

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: "/login",
      name: "login",
      component: () => import("@/pages/LoginPage.vue"),
      meta: { guestOnly: true, title: "Log In - FastAPI Template" },
    },
    {
      path: "/signup",
      name: "signup",
      component: () => import("@/pages/SignupPage.vue"),
      meta: { guestOnly: true, title: "Sign Up - FastAPI Template" },
    },
    {
      path: "/recover-password",
      name: "recover-password",
      component: () => import("@/pages/RecoverPasswordPage.vue"),
      meta: { guestOnly: true, title: "Recover Password - FastAPI Template" },
    },
    {
      path: "/reset-password",
      name: "reset-password",
      component: () => import("@/pages/ResetPasswordPage.vue"),
      meta: { guestOnly: true, title: "Reset Password - FastAPI Template" },
    },
    {
      path: "/",
      component: () => import("@/components/layout/AppLayout.vue"),
      meta: { requiresAuth: true },
      children: [
        {
          path: "styleguide",
          name: "styleguide",
          component: () => import("@/pages/StyleguidePage.vue"),
          meta: { title: "Styleguide - FastAPI Template" },
        },
        {
          path: "",
          name: "dashboard",
          component: () => import("@/pages/DashboardPage.vue"),
          meta: { title: "Dashboard - FastAPI Template" },
        },
        {
          path: "items",
          name: "items",
          component: () => import("@/pages/ItemsPage.vue"),
          meta: { title: "Items - FastAPI Template" },
        },
        {
          path: "settings",
          name: "settings",
          component: () => import("@/pages/SettingsPage.vue"),
          meta: { title: "Settings - FastAPI Template" },
        },
        {
          path: "admin",
          name: "admin",
          component: () => import("@/pages/AdminPage.vue"),
          meta: { title: "Admin - FastAPI Template" },
          beforeEnter: async () => {
            try {
              const { data } = await UsersService.readUserMe()
              if (!data.is_superuser) {
                return "/"
              }
              return true
            } catch {
              localStorage.removeItem("access_token")
              return "/login"
            }
          },
        },
      ],
    },
    {
      path: "/:pathMatch(.*)*",
      name: "not-found",
      component: () => import("@/pages/NotFoundPage.vue"),
    },
  ],
})

router.beforeEach((to) => {
  if (to.meta.guestOnly && isLoggedIn()) {
    return "/"
  }
  if (to.matched.some((record) => record.meta.requiresAuth) && !isLoggedIn()) {
    return "/login"
  }
  return true
})

router.afterEach((to) => {
  const title = to.meta.title as string | undefined
  if (title) {
    document.title = title
  }
})

export { router }
