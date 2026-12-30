import { readFile, writeFile } from "node:fs/promises"
import { basename } from "node:path"
import { build } from "@maizzle/framework"

// Maizzle clears its output directory. Only copy successful renders into the backend.
const { files } = await build({
  output: { path: "dist" },
  html: { format: true },
})
if (!files.length) throw new Error("No email templates were rendered")
for (const file of files) {
  const html = await readFile(file, "utf8")
  await writeFile(
    `../../backend/app/email-templates/${basename(file)}`,
    html.trimEnd().replace(/[ \t]+$/gm, "") + "\n",
  )
}
