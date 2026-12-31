import { expect, test } from "@playwright/test"

test("Styleguide shows the palette and interactive controls", async ({
  page,
}) => {
  await page.goto("/styleguide")
  await expect(page.getByRole("heading", { name: "Palette" })).toBeVisible()
  await page.getByTestId("theme-button").click()
  await page.getByTestId("dark-mode").click()
  await page.getByTestId("theme-button").click()
  await page.getByTestId("palette-hemo").click()
  await expect(page.getByText(/--ctp-base · #161127/)).toBeVisible()
  await page.getByRole("button", { name: "Clear", exact: true }).click()
  await expect(page.getByLabel("Website URL")).toHaveValue("")
})
