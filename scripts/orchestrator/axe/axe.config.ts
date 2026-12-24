import { defineConfig, devices } from "@playwright/test";

/**
 * The nightly's axe check (`nightly_watch.py`; master audit HA-21). It is copied into a throwaway clone of the
 * Dashboard and run there: the suite's own Playwright, its dev server with the mock worker, a port of its own.
 */
const URL = "http://localhost:5184";

export default defineConfig({
  testDir: ".",
  timeout: 60_000,
  retries: 0,
  workers: 4,
  fullyParallel: true,
  reporter: [["list"]],
  outputDir: "../.tmp/axe-results",
  use: { ...devices["Desktop Chrome"], baseURL: URL },
  webServer: {
    command: "npx vite --port 5184 --strictPort",
    cwd: "..",
    url: URL,
    reuseExistingServer: false,
    timeout: 120_000,
    env: { VITE_USE_MOCKS: "true", VITE_DEV_BYPASS_AUTH: "true" },
  },
});
