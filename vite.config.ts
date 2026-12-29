import { defineConfig } from "vite-plus"

const ignored = [
  "**/node_modules/**",
  "**/dist/**",
  ".agents/**",
  ".claude/**",
  ".github/**",
  ".vscode/**",
  "backend/**",
  "hooks/**",
  "img/**",
  "scripts/**",
  "**/*.md",
  "**/*.yml",
  "**/*.yaml",
  "**/*.toml",
  "frontend/src/client/**",
  "frontend/src/components/ui/**",
  "frontend/playwright-report/**",
  "frontend/test-results/**",
  "frontend/blob-report/**",
]

export default defineConfig({
  fmt: {
    printWidth: 80,
    semi: false,
    sortImports: false,
    sortPackageJson: false,
    ignorePatterns: ignored,
  },
  lint: {
    ignorePatterns: ignored,
    categories: {
      correctness: "error",
    },
    options: {
      typeAware: true,
      typeCheck: true,
    },
    env: {
      browser: true,
      node: true,
      es2024: true,
    },
    plugins: [
      "typescript",
      "oxc",
      "unicorn",
      "import",
      "promise",
      "vue",
      "react",
      "jsx-a11y",
    ],
    rules: {
      "typescript/no-explicit-any": "off",
      "typescript/no-non-null-assertion": "off",
      "react/no-array-index-key": "off",
      "no-param-reassign": "error",
      "no-else-return": "error",
      "react/self-closing-comp": "error",
    },
  },
})
