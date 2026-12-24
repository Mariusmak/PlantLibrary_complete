import { expect, test, type Page } from "@playwright/test";
import { createRequire } from "node:module";
import { appendFileSync } from "node:fs";
import { routeMap } from "../src/app/routes";

/**
 * axe-core on every route of the Dashboard's route map, in both themes, with the fixtures of its mock worker.
 * It reports and judges nothing: one JSON line a page goes to the file `AXE_OUT`, and the nightly compares the
 * counts with its baseline. A test here is red when a page could not be looked at.
 */
const AXE = createRequire(import.meta.url).resolve("axe-core/axe.min.js");
const IDS: Record<string, string> = { ":profileId": "profile-1", ":instanceId": "plant-1" };

interface Found {
  passes: unknown[];
  violations: { id: string; impact: string | null; nodes: { target: unknown[] }[] }[];
}

async function runAxe(page: Page): Promise<Found> {
  await page.addScriptTag({ path: AXE });
  return page.evaluate(() => (window as unknown as { axe: { run: () => Promise<Found> } }).axe.run());
}

test("the control: axe sees a planted fault", async ({ page }) => {
  await page.goto("/login");
  await expect(page.getByRole("heading", { level: 1 }).first()).toBeVisible();
  await page.evaluate(() => document.querySelector("main, body")!.append(document.createElement("button")));
  expect((await runAxe(page)).violations.map((v) => v.id)).toContain("button-name");
});

for (const theme of ["light", "dark"] as const) {
  for (const route of routeMap) {
    test(`${route.path} ${theme}`, async ({ page }) => {
      await page.emulateMedia({ colorScheme: theme, reducedMotion: "reduce" });
      await page.addInitScript(
        (mode) => window.localStorage.setItem("plantlibrary-theme-mode", mode),
        theme.toUpperCase(),
      );
      await page.goto(route.path.replace(/:\w+/g, (name) => IDS[name] ?? name));
      await expect(page.locator("html")).toHaveAttribute("data-theme", theme.toUpperCase());
      await expect(page.getByRole("heading", { level: 1 }).first()).toBeVisible();
      await page.waitForLoadState("networkidle");
      await expect(page.getByText("Unexpected Application Error")).toHaveCount(0);
      const found = await runAxe(page);
      expect(found.passes.length, "rules that applied to this page").toBeGreaterThan(5);
      const rules = found.violations.map((v) => ({
        id: v.id,
        impact: v.impact,
        nodes: v.nodes.length,
        targets: v.nodes.slice(0, 5).map((n) => n.target.join(" ")),
      }));
      appendFileSync(process.env.AXE_OUT!, `${JSON.stringify({ page: route.path, theme, passed: found.passes.length, rules })}\n`);
    });
  }
}
