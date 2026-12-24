// Smoke test for interactive visuals. Loads each page that has a visual,
// presses every action button, plays every resulting trace to the end, and
// reports console errors or captions that show an error. In the click exercises
// (.drill), it clicks every line: each click must get an answer, and in the end
// the exercise must be solved.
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
      else if (name.endsWith(".md") && /include (viz|drill)\.html/.test(fs.readFileSync(full, "utf8"))) {
        const rel = path.relative(path.join(ROOT, "_docs"), full).replace(/\.md$/, "");
        out.push(`/${rel.replace(/\/index$/, "")}/`);
      }
    }
  };
  walk(path.join(ROOT, "_docs"));
  return out;
}

// Runs in the page. Returns what went wrong with one click exercise, or "".
function clickThrough(drill) {
  if (!drill.classList.contains("is-ready")) return "never loaded";
  const finished = () => drill.classList.contains("is-solved") && !drill.querySelector(".drill-end").hidden;
  if (drill.dataset.kind === "sort") {
    for (const li of drill.querySelectorAll(".drill-lines > li")) {
      const bins = [...li.querySelectorAll(".drill-bin")];
      for (let i = 0; i < bins.length && !li.classList.contains("is-right"); i++) {
        bins[i].click();
        if (!li.querySelector(".drill-reply").textContent.trim()) return `no answer to "${li.textContent}"`;
      }
      if (!li.classList.contains("is-right")) return `no group is right for "${li.textContent}"`;
    }
    return finished() ? "" : "not solved in the end";
  }
  const lines = () => [...drill.querySelectorAll(".drill-line")].filter((b) => !b.closest("[hidden]"));
  const all = lines().length;
  const answered = new Set();
  // In an argument that is put in order, a sentence may have to wait for the others.
  for (let round = 0; round < all; round++) {
    for (const line of lines()) {
      line.click();
      const moved = line.closest("[hidden]");
      if (!moved && !line.nextElementSibling.textContent.trim()) return `no answer to "${line.textContent}"`;
      if (moved || !line.parentElement.classList.contains("is-early")) answered.add(line);
    }
  }
  if (answered.size < all) return `${all - answered.size} lines never fit in`;
  return finished() ? "" : "not solved in the end";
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
      // Every select option combination is too many. For each option of each
      // select (others at their defaults), press every action visible for it,
      // twice round, playing each trace to the end. Then move every slider
      // to its minimum and maximum.
      const toEnd = () => viz.locator(".viz-scrub").evaluate((r) => {
        r.value = r.max;
        r.dispatchEvent(new Event("input"));
      });
      const checkCaption = async (what) => {
        const kind = await viz.locator(".viz-caption").getAttribute("data-error");
        if (kind === "bug") errors.push(`visual ${v + 1}, ${what}: ${await viz.locator(".viz-caption").textContent()}`);
      };
      const pressAll = async (what) => {
        const buttons = viz.locator(".viz-action:visible");
        const n = await buttons.count();
        for (let round = 0; round < 2; round++) {
          for (let b = 0; b < n; b++) {
            const label = await buttons.nth(b).textContent();
            if (/^Reset$/.test(label.trim()) && round === 0) continue;
            await buttons.nth(b).click();
            await toEnd();
            await checkCaption(`${what}, button "${label}"`);
          }
        }
      };
      const selects = viz.locator(".viz-inputs select");
      const nSel = await selects.count();
      const defaults = [];
      for (let s = 0; s < nSel; s++) defaults.push(await selects.nth(s).inputValue());
      // Fields with `when` may be hidden, so options are set directly.
      const choose = (s, value) => selects.nth(s).evaluate((el, v) => {
        el.value = v;
        el.dispatchEvent(new Event("change"));
      }, value);
      const shown = (s) => selects.nth(s).evaluate((el) => !el.closest("[hidden]"));
      const visibleAtDefaults = [];
      for (let s = 0; s < nSel; s++) visibleAtDefaults.push(await shown(s));
      await pressAll("defaults");
      for (let s = 0; s < nSel; s++) {
        const opts = await selects.nth(s).locator("option").evaluateAll((os) => os.map((o) => o.value));
        for (const o of opts) {
          await choose(s, o);
          await toEnd();
          await checkCaption(`option ${o}`);
          await pressAll(`option ${o}`);
          // Selects this option reveals get their own options tried too.
          for (let t = 0; t < nSel; t++) {
            if (t === s || visibleAtDefaults[t] || !(await shown(t))) continue;
            const inner = await selects.nth(t).locator("option").evaluateAll((os) => os.map((x) => x.value));
            for (const io of inner) {
              await choose(t, io);
              await toEnd();
              await checkCaption(`option ${o}, then ${io}`);
              await pressAll(`option ${o}, then ${io}`);
            }
            await choose(t, defaults[t]);
          }
        }
        await choose(s, defaults[s]);
      }
      const ranges = viz.locator(".viz-inputs input[type=range]");
      for (let r = 0; r < (await ranges.count()); r++) {
        for (const end of ["min", "max"]) {
          await ranges.nth(r).evaluate((el, which) => {
            el.value = el[which];
            el.dispatchEvent(new Event("input"));
            el.dispatchEvent(new Event("change"));
          }, end);
          await toEnd();
          await checkCaption(`slider ${r + 1} at ${end}`);
          await pressAll(`slider ${r + 1} at ${end}`);
        }
      }
    }
    const drills = page.locator(".drill");
    const drillCount = await drills.count();
    for (let d = 0; d < drillCount; d++) {
      const wrong = await drills.nth(d).evaluate(clickThrough);
      if (wrong) errors.push(`exercise ${await drills.nth(d).getAttribute("data-id")}: ${wrong}`);
    }
    if (errors.length) {
      failures++;
      console.log(`FAIL ${url}\n  ${errors.join("\n  ")}`);
    } else {
      const counts = [[vizCount, "visual"], [drillCount, "click exercise"]].filter(([n]) => n).map(([n, what]) => `${n} ${what}${n === 1 ? "" : "s"}`);
      console.log(`ok   ${url} (${counts.join(", ")})`);
    }
    await page.close();
  }
  await browser.close();
  process.exit(failures ? 1 : 0);
})();
