import type { InjectionKey, Ref } from "vue"

export interface DialogContext {
  open: Ref<boolean>
  setOpen: (value: boolean) => void
}

export const DIALOG_KEY: InjectionKey<DialogContext> = Symbol("dialog")
