import { defineConfig, devices } from "@playwright/test";

export default defineConfig({
  testDir: "./cases",
  workers: 1,
  retries: 0,
  timeout: 60_000,
  expect: { timeout: 10_000 },
  reporter: "list",
  use: {
    baseURL: process.env.CATRACA_E2E_URL ?? "http://frontend:8080",
    trace: "off",
    screenshot: "off",
    video: "off",
  },
  projects: [{ name: "chromium", use: { ...devices["Desktop Chrome"] } }],
});
