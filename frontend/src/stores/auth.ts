import { useMutation, useQuery, useQueryClient } from "@tanstack/vue-query"
import { computed } from "vue"
import { useRouter } from "vue-router"

import {
  type Body_login_login_access_token as AccessToken,
  LoginService,
  type UserPublic,
  type UserRegister,
  UsersService,
} from "@/client"
import useCustomToast from "@/composables/useCustomToast"
import { handleError } from "@/utils"

export const isLoggedIn = () => {
  return localStorage.getItem("access_token") !== null
}

export function useAuth() {
  const router = useRouter()
  const queryClient = useQueryClient()
  const { showSuccessToast, showErrorToast } = useCustomToast()

  const userQuery = useQuery<UserPublic | null, Error>({
    queryKey: ["currentUser"],
    queryFn: async () => (await UsersService.readUserMe()).data,
    enabled: isLoggedIn(),
  })
  const user = computed(() => userQuery.data.value ?? null)

  const signUpMutation = useMutation({
    mutationFn: (data: UserRegister) =>
      UsersService.registerUser({ body: data }),
    onSuccess: () => {
      showSuccessToast("User registered successfully")
      void router.push("/login")
    },
    onError: (err) => handleError(showErrorToast, err),
    onSettled: () => {
      void queryClient.invalidateQueries({ queryKey: ["users"] })
    },
  })

  const login = async (data: AccessToken) => {
    const response = await LoginService.loginAccessToken({
      body: data,
    })
    localStorage.setItem("access_token", response.data.access_token)
  }

  const loginMutation = useMutation({
    mutationFn: login,
    onSuccess: () => {
      queryClient.removeQueries({ queryKey: ["currentUser"] })
      void router.push("/")
    },
    onError: (err) => handleError(showErrorToast, err),
  })

  const logout = () => {
    localStorage.removeItem("access_token")
    queryClient.clear()
    void router.push("/login")
  }

  return {
    signUpMutation,
    loginMutation,
    logout,
    user,
  }
}
