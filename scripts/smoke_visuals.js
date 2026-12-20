// Smoke test for interactive visuals. Loads each page that has a visual,
// presses every action button, plays every resulting trace to the end, and
// reports console errors or captions that show an error.
//
// Needs Playwright and a running site:
//   bundle exec jekyll serve            # in one terminal
//   node scripts/smoke_visuals.js       # in another (optional: page paths)
//
// SITE_URL overrides http://localhost:4000.
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");

const SITE = process.env.SITE_URL || "http://localhost:4000";
const ROOT = path.resolve(__dirname, "..");

function pagesWithVisuals() {
  const out = [];
  const walk = (dir) => {
    for (const name of fs.readdirSync(dir)) {
      const full = path.join(dir, name);
      if (fs.statSync(full).isDirectory()) walk(full);
      else if (name.endsWith(".md") && fs.readFileSync(full, "utf8").includes("include viz.html")) {
        const rel = path.relative(path.join(ROOT, "_docs"), full).replace(/\.md$/, "");
        out.push(`/${rel.replace(/\/index$/, "")}/`);
      }
    }
  };
  walk(path.join(ROOT, "_docs"));
  return out;
}

(async () => {
  const pages = process.argv.slice(2).length ? process.argv.slice(2) : ["/", ...pagesWithVisuals()];
  const browser = await chromium.launch();
  let failures = 0;
  for (const url of pages) {
    const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
    const errors = [];
    page.on("pageerror", (e) => errors.push(String(e)));
    page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
    await page.goto(SITE + url, { waitUntil: "networkidle" });
    const vizCount = await page.locator("[data-viz]").count();
    for (let v = 0; v < vizCount; v++) {
      const viz = page.locator("[data-viz]").nth(v);
      await viz.scrollIntoViewIfNeeded();
      await viz.locator(".viz-ready, .viz-transport").first().waitFor({ timeout: 5000 }).catch(() => {});
      if (!(await viz.evaluate((n) => n.classList.contains("viz-ready")))) {
        errors.push(`visual ${v + 1} (${await viz.getAttribute("data-viz")}) never loaded`);
        continue;
      }
      // Every select option combination is too many; try each option of each select once.
      const selects = viz.locator(".viz-inputs select");
      for (let s = 0; s < (await selects.count()); s++) {
        const opts = await selects.nth(s).locator("option").evaluateAll((os) => os.map((o) => o.value));
        for (const o of opts) {
          await selects.nth(s).selectOption(o);
          await viz.locator(".viz-scrub").evaluate((r) => {
            r.value = r.max;
            r.dispatchEvent(new Event("input"));
          });
        }
        await selects.nth(s).selectOption(opts[0]);
      }
      const buttons = viz.locator(".viz-action");
      for (let b = 0; b < (await buttons.count()); b++) {
        await buttons.nth(b).click();
        await viz.locator(".viz-scrub").evaluate((r) => {
          r.value = r.max;
          r.dispatchEvent(new Event("input"));
        });
        const cap = await viz.locator(".viz-caption").evaluate((n) => (n.classList.contains("is-error") ? "" : n.textContent));
        if (!cap.trim()) {
          const text = await viz.locator(".viz-caption").textContent();
          // Friendly input errors are fine; anything else is a bug.
          if (!/Type|empty|holds up to|Add at least|nothing|not in|already|Pick|between|must|at most|least|only/i.test(text)) {
            errors.push(`visual ${v + 1}, button "${await buttons.nth(b).textContent()}": ${text}`);
          }
        }
      }
    }
    if (errors.length) {
      failures++;
      console.log(`FAIL ${url}\n  ${errors.join("\n  ")}`);
    } else {
      console.log(`ok   ${url} (${vizCount} visual${vizCount === 1 ? "" : "s"})`);
    }
    await page.close();
  }
  await browser.close();
  process.exit(failures ? 1 : 0);
})();
