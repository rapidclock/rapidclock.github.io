// Tool pages (kind: tool) and other command output on the Networking track:
// the Learn and Reference views, the Linux / macOS switch, the reference
// filter, and "what does this command do" for any command in the reference.
import { explain, tokenise } from "./explain-core.js";

const root = document.documentElement;
const OS_KEY = "cs_os";
const $$ = (sel, from = document) => Array.from(from.querySelectorAll(sel));

/* Linux or macOS ----------------------------------------------------- */

// head.html sets data-os before the first paint; site.js owns the os tabs in
// the text and calls document "oschange" when the reader picks one there.
function setOs(os) {
  root.dataset.os = os;
  localStorage.setItem(OS_KEY, os);
  $$("[data-os-btn]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.osBtn === os)));
}

function setupOs() {
  setOs(root.dataset.os === "macos" ? "macos" : "linux");
  $$("[data-os-btn]").forEach((b) => b.addEventListener("click", () => {
    setOs(b.dataset.osBtn);
    document.dispatchEvent(new CustomEvent("oschange", { detail: b.dataset.osBtn }));
  }));
  document.addEventListener("oschange", (e) => {
    setOs(e.detail);
    runExplainer();
    $$(".explained.is-inline").forEach((n) => n.remove());
    $$(".task-open[aria-expanded=true]").forEach((button) => button.setAttribute("aria-expanded", "false"));
  });
}

/* Learn or Reference -------------------------------------------------- */

function setupViews() {
  const bar = document.querySelector(".tool-switches");
  const views = $$(".tool-view");
  if (!bar || views.length < 2) return;
  bar.hidden = false;
  const show = (view) => {
    views.forEach((v) => (v.hidden = v.dataset.view !== view));
    $$("[data-view-btn]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.viewBtn === view)));
    $$("#toc-list a").forEach((a) => {
      const target = document.getElementById(decodeURIComponent(a.hash.slice(1)));
      const inView = target?.closest(".tool-view");
      a.parentElement.hidden = Boolean(inView && inView.dataset.view !== view);
    });
  };
  const viewOf = (hash) => {
    const id = decodeURIComponent(hash.slice(1));
    return (id && document.getElementById(id)?.closest(".tool-view")?.dataset.view) || null;
  };
  const fromHash = () => {
    const view = viewOf(location.hash);
    if (!view) return;
    show(view);
    if (location.hash !== "#reference") document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView();
  };
  $$("[data-view-btn]").forEach((b) => b.addEventListener("click", () => {
    const view = b.dataset.viewBtn;
    show(view);
    history.replaceState(null, "", view === "reference" ? "#reference" : location.pathname + location.search);
    // The bar is sticky, so once it is stuck its own position says nothing about where the view starts.
    const shown = views.find((v) => !v.hidden);
    const top = shown.getBoundingClientRect().top + window.scrollY - bar.offsetHeight - 82;
    if (window.scrollY > top) window.scrollTo({ top });
  }));
  show("learn");
  fromHash();
  window.addEventListener("hashchange", fromHash);
}

/* Filter --------------------------------------------------------------- */

// Words of a question that say nothing about the subject.
const FILLER = new Set("a an and are at by can do does for from has have how i in is it me my of on or our that the there this to use uses using was what when where which who whose why with you your".split(" "));

// expired, expires and expire should find the same lines.
const stem = (w) => w.replace(/^([a-z]{4,}?)(?:ing|ed|es|s|e)$/, "$1");

function setupFilter() {
  // The page with every command has the search box inside the sticky bar.
  if (document.querySelector(".tool-all")) document.querySelector(".tool-switches").hidden = false;
  const box = document.querySelector(".ref-search");
  const input = document.getElementById("ref-filter");
  if (!box || !input) return;
  box.hidden = false;
  const rows = $$(".tool-ref .task, .tool-ref .opt, .tool-ref .diff:not(.diff-head)").map((n) => ({ n, tool: (n.closest(".all-tool")?.dataset.name || "").split(" "), text: n.textContent.toLowerCase(), codes: $$("code", n).map((c) => c.textContent.trim()) }));
  const heads = $$(".tool-ref .task-group, .tool-ref .opt-group");
  const sections = $$(".tool-all .all-tool");
  const all = sections.length > 0;
  const run = () => {
    const q = input.value.trim();
    const words = q.toLowerCase().split(/\s+/).filter((w) => w && !(all && FILLER.has(w))).map((w) => (all ? stem(w) : w));
    let shown = 0;
    for (const r of rows) {
      // A flag is matched exactly and by case: -w and -W are different options.
      const ok = words.every((w, i) => r.tool.includes(w) || (!all && q.startsWith("-") && i === 0 ? r.codes.some((c) => c.split(/[\s,]+/).includes(q.split(/\s+/)[0])) : r.text.includes(w)));
      r.n.hidden = !ok;
      if (ok) shown++;
    }
    for (const h of heads) {
      let n = h.nextElementSibling;
      let any = false;
      while (n && !n.matches("h2, h3, h4")) {
        if (!n.hidden) any = true;
        n = n.nextElementSibling;
      }
      h.hidden = !any;
    }
    for (const s of sections) s.hidden = s.classList.contains("explainer") ? words.length > 0 : !s.querySelector(".task:not([hidden])");
    document.querySelector(".ref-empty").hidden = shown > 0;
  };
  input.addEventListener("input", run);
}

/* Explain --------------------------------------------------------------- */

let tools = {};

function render(cmd, tool, os) {
  const wrap = document.createElement("dl");
  for (const part of explain(cmd, tool, os, Object.values(tools))) {
    const row = document.createElement("div");
    row.className = `piece is-${part.kind}`;
    const dt = document.createElement("dt");
    const code = document.createElement("code");
    code.textContent = part.text;
    dt.append(code);
    const dd = document.createElement("dd");
    // Notes are our own text with `code` and **bold** in them.
    part.note.split(/(`[^`]+`|\*\*[^*]+\*\*)/).forEach((s) => {
      if (s.startsWith("`")) dd.append(Object.assign(document.createElement("code"), { textContent: s.slice(1, -1) }));
      else if (s.startsWith("**")) dd.append(Object.assign(document.createElement("strong"), { textContent: s.slice(2, -2) }));
      else dd.append(s);
    });
    row.append(dt, dd);
    wrap.append(row);
  }
  return wrap;
}

let runExplainer = () => {};

// A tool page carries its own data. The page with every command loads one file with all of them.
async function loadTools() {
  const own = document.getElementById("tool-data");
  if (own) return { [document.querySelector(".tool-strip").dataset.tool]: JSON.parse(own.textContent) };
  const all = document.querySelector(".tool-all");
  if (!all) return {};
  try {
    return await (await fetch(all.dataset.src)).json();
  } catch (_) {
    return {}; // The commands still show. Only the explanations are missing.
  }
}

// The tool whose command comes first in the line, or null.
function toolIn(cmd) {
  const list = Object.values(tools);
  if (list.length === 1) return list[0];
  const tokens = tokenise(cmd);
  for (const w of tokens) {
    // The ip page covers netstat routing and interface reports, ss covers sockets.
    if (w === "netstat" && tools.ss && !tokens.some((t) => /^-[a-z]*[rI]/.test(t))) return tools.ss;
    const hit = list.find((t) => t.name === w || (t.aliases || []).includes(w));
    if (hit) return hit;
  }
  return null;
}

async function setupExplain() {
  tools = await loadTools();
  if (!Object.keys(tools).length) return;
  $$(".ref-hint").forEach((n) => (n.hidden = false));
  $$(".task-cmd").forEach((cmd) => {
    const tool = tools[cmd.closest(".task").dataset.tool];
    if (!tool) return;
    const code = cmd.querySelector("code");
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "task-open";
    btn.setAttribute("aria-expanded", "false");
    code.replaceWith(btn);
    btn.append(code);
    btn.title = "Explain this command";
    btn.addEventListener("click", () => {
      const next = cmd.nextElementSibling;
      if (next?.classList.contains("explained")) {
        next.remove();
        btn.setAttribute("aria-expanded", "false");
        return;
      }
      const box = document.createElement("div");
      box.className = `explained is-inline os-${cmd.dataset.os}`;
      box.append(render(code.textContent, tool, cmd.dataset.os));
      cmd.after(box);
      btn.setAttribute("aria-expanded", "true");
    });
    const copy = document.createElement("button");
    copy.type = "button";
    copy.className = "task-copy";
    copy.textContent = "Copy";
    copy.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(code.textContent);
        copy.textContent = "Copied";
      } catch (_) {
        copy.textContent = "Select it";
      }
      setTimeout(() => (copy.textContent = "Copy"), 1400);
    });
    cmd.append(copy);
  });

  const input = document.getElementById("explain-input");
  const out = document.getElementById("explain-output");
  if (!input || !out) return;
  document.querySelector(".explainer").hidden = false;
  runExplainer = () => {
    const cmd = input.value.trim();
    const tool = cmd && toolIn(cmd);
    out.replaceChildren(tool ? render(cmd, tool, root.dataset.os) : cmd ? "None of the tools on this page is in this line." : "");
  };
  input.addEventListener("input", runExplainer);
  runExplainer();
}

/* Numbered output ------------------------------------------------------ */

function setupAnatomy() {
  $$(".anatomy").forEach((fig) => {
    const parts = $$(".anatomy-part", fig);
    const notes = $$(".anatomy-notes > ol > li", fig);
    const light = (i, on) => {
      parts[i]?.classList.toggle("is-lit", on);
      notes[i]?.classList.toggle("is-lit", on);
    };
    [parts, notes].forEach((list) => list.forEach((n, i) => {
      n.addEventListener("mouseenter", () => light(i, true));
      n.addEventListener("mouseleave", () => light(i, false));
      n.addEventListener("focus", () => light(i, true));
      n.addEventListener("blur", () => light(i, false));
    }));
  });
}

setupOs();
setupViews();
setupFilter();
setupExplain();
setupAnatomy();
