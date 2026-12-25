import { computed, reactive } from "vue"

type Values = Record<string, any>

export function useZodForm<T extends Values>(schema: any, initial: T) {
  const values = reactive({ ...initial }) as T
  const baseline = reactive({ ...initial }) as T
  const errors = reactive<Record<string, string>>({})

  const isDirty = computed(
    () => JSON.stringify(values) !== JSON.stringify(baseline),
  )

  function clearErrors() {
    for (const key of Object.keys(errors)) {
      delete errors[key]
    }
  }

  function collect(data: unknown): Record<string, string> {
    const out: Record<string, string> = {}
    const result = schema.safeParse(data)
    if (!result.success) {
      for (const issue of result.error.issues) {
        const key = String(issue.path[0] ?? "")
        if (key && !out[key]) {
          out[key] = issue.message
        }
      }
    }
    return out
  }

  function validate(): boolean {
    clearErrors()
    const next = collect(values)
    Object.assign(errors, next)
    return Object.keys(next).length === 0
  }

  function validateField(name: string): boolean {
    const next = collect(values)
    if (next[name]) {
      errors[name] = next[name]
      return false
    }
    delete errors[name]
    return true
  }

  function reset(next?: Partial<T>) {
    const target = { ...baseline, ...(next ?? {}) } as T
    for (const key of Object.keys(values)) {
      delete (values as Values)[key]
    }
    Object.assign(values, target)
    Object.assign(baseline, target)
    clearErrors()
  }

  function setBaseline(next: Partial<T>) {
    for (const key of Object.keys(values)) {
      delete (values as Values)[key]
    }
    Object.assign(values, { ...baseline, ...next })
    Object.assign(baseline, { ...baseline, ...next })
    clearErrors()
  }

  return {
    values,
    errors,
    isDirty,
    validate,
    validateField,
    reset,
    setBaseline,
    clearErrors,
  }
}
