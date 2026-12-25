import type { InjectionKey, Ref } from "vue"

export interface DropdownContext {
  open: Ref<boolean>
  setOpen: (value: boolean) => void
  triggerEl: Ref<HTMLElement | null>
}

export const DROPDOWN_KEY: InjectionKey<DropdownContext> = Symbol("dropdown")
