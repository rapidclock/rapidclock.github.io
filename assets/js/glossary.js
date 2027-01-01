// In-place definitions for glossary terms.
//
// On a page that belongs to a track with a glossary (_data/glossary/<track>.yml),
// the first use of each term in the body text gets a dotted underline. Hover,
// focus or tap shows its definition and a link to the page that explains it.
// Headings, links, code, formulas, visuals, paper cards and bold text are skipped, and
// so is the term's own home page. Entries with `auto: false` are only shown
// where an author marked them with {% include term.html t="..." %}. Forms
// listed under `local` are everyday words, matched only on pages in the same
// section as the term's home, where they take precedence over another entry's
// use of the same word. Without JavaScript nothing changes.

const SKIP = ".katex, svg, h1, h2, h3, h4, h5, h6, a, code, pre, kbd, .viz, .code-tabs, strong, b, .paper-head, .paper-notes dt, .gloss, .gloss-mark, script, style, summary, .learning-map, .glossary-list, button, label, select";

function section(path) {
  const parts = path.split("/").filter(Boolean);
  return `/${parts.slice(0, 2).join("/")}/`;
}

function escapeRe(s) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

async function main() {
  const article = document.querySelector("[data-track]");
  const prose = article?.querySelector(".prose");
  if (!article || !prose) return;
  // Formulas are plain text until math.js has rendered them on this event.
  // The timer lets the listeners that were added later finish first.
  const rendered = new Promise((done) => {
    if (document.readyState === "complete") done();
    else document.addEventListener("DOMContentLoaded", () => setTimeout(done), { once: true });
  });
  const base = document.documentElement.dataset.baseurl || "";
  let data;
  try {
    const res = await fetch(`${base}/assets/data/glossary.json`);
    data = await res.json();
  } catch (_) {
    return;
  }
  await rendered;
  const entries = data[article.dataset.track];
  if (!entries?.length) return;
  const here = location.pathname.replace(/index\.html$/, "");
  const byName = new Map();
  const forms = [];
  entries.forEach((e, i) => {
    byName.set(e.term.toLowerCase(), i);
    if (e.auto === false) return;
    const quiet = e.home === here;   // recognised, so that no shorter term is found inside it, but not marked
    const local = section(e.home) === section(here) ? e.local || [] : [];
    const global = [e.term, ...(e.also || [])].filter((f) => !(e.local || []).includes(f));
    for (const f of global) forms.push({ form: f, i, exact: /[A-Z]/.test(f), local: false, quiet });
    for (const f of local) forms.push({ form: f, i, exact: /[A-Z]/.test(f), local: true, quiet });
  });

  const pop = makePopover();
  const attach = (span, e) => {
    span.classList.add("gloss");
    span.tabIndex = 0;
    span.setAttribute("role", "button");
    span.setAttribute("aria-expanded", "false");
    span.setAttribute("aria-label", `${span.textContent}: show definition`);
    span.addEventListener("mouseenter", () => pop.show(span, e));
    span.addEventListener("mouseleave", () => pop.hideSoon());
    span.addEventListener("focus", () => pop.show(span, e));
    span.addEventListener("blur", () => pop.hideSoon());
    span.addEventListener("click", (ev) => {
      ev.preventDefault();
      if (pop.owner === span) pop.hide();
      else pop.show(span, e);
    });
  };

  // Terms an author marked by hand.
  for (const mark of prose.querySelectorAll(".gloss-mark[data-term]")) {
    const i = byName.get(mark.dataset.term.toLowerCase());
    if (i != null) attach(mark, entries[i]);
  }

  if (!forms.length) return;
  forms.sort((a, b) => b.form.length - a.form.length);
  // When two entries share a form, the page's own meaning wins, then the section's own (local) one.
  const lookup = new Map();
  for (const f of forms) {
    const key = f.form.toLowerCase();
    const old = lookup.get(key);
    if (f.quiet || !(old?.quiet || old?.local)) lookup.set(key, f);
  }
  const re = new RegExp(`(?<![\\w-])(${forms.map((f) => escapeRe(f.form)).join("|")})(?![\\w-])`, "gi");
  const used = new Set();
  const walker = document.createTreeWalker(prose, NodeFilter.SHOW_TEXT, {
    acceptNode: (n) => (!n.nodeValue.trim() || n.parentElement.closest(SKIP) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT),
  });
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  for (const node of nodes) {
    const text = node.nodeValue;
    const hits = [];
    re.lastIndex = 0;
    let m;
    while ((m = re.exec(text))) {
      const f = lookup.get(m[1].toLowerCase());
      if (!f || f.quiet || used.has(f.i) || (f.exact && m[1] !== f.form)) continue;
      used.add(f.i);
      hits.push({ at: m.index, len: m[1].length, i: f.i });
    }
    if (!hits.length) continue;
    const frag = document.createDocumentFragment();
    let pos = 0;
    for (const h of hits) {
      frag.append(text.slice(pos, h.at));
      const span = document.createElement("span");
      span.textContent = text.slice(h.at, h.at + h.len);
      attach(span, entries[h.i]);
      frag.append(span);
      pos = h.at + h.len;
    }
    frag.append(text.slice(pos));
    node.replaceWith(frag);
  }
}

function makePopover() {
  const box = document.createElement("div");
  box.className = "gloss-pop";
  box.setAttribute("role", "tooltip");
  box.id = "gloss-pop";
  box.hidden = true;
  document.body.append(box);
  let timer = null;
  const api = {
    owner: null,
    show(span, e) {
      clearTimeout(timer);
      if (api.owner) api.owner.setAttribute("aria-expanded", "false");
      api.owner = span;
      span.setAttribute("aria-expanded", "true");
      span.setAttribute("aria-describedby", box.id);
      box.replaceChildren();
      const t = document.createElement("p");
      t.className = "gloss-pop-term";
      t.textContent = e.term;
      const d = document.createElement("p");
      d.className = "gloss-pop-def";
      d.textContent = e.definition;
      box.append(t, d);
      if (e.home && e.home !== location.pathname) {
        const a = document.createElement("a");
        a.href = e.home;
        a.textContent = e.homeTitle ? `Explained in ${e.homeTitle}` : "Read more";
        box.append(a);
      }
      box.hidden = false;
      const r = span.getBoundingClientRect();
      const w = Math.min(340, window.innerWidth - 24);
      box.style.width = `${w}px`;
      box.style.left = `${Math.max(12, Math.min(window.scrollX + r.left, window.scrollX + window.innerWidth - w - 12))}px`;
      box.style.top = `${window.scrollY + r.bottom + 8}px`;
    },
    hide() {
      clearTimeout(timer);
      box.hidden = true;
      if (api.owner) {
        api.owner.setAttribute("aria-expanded", "false");
        api.owner.removeAttribute("aria-describedby");
      }
      api.owner = null;
    },
    hideSoon() {
      clearTimeout(timer);
      timer = setTimeout(() => {
        if (!box.matches(":hover") && !box.contains(document.activeElement)) api.hide();
      }, 250);
    },
  };
  box.addEventListener("mouseleave", () => api.hideSoon());
  document.addEventListener("keydown", (ev) => ev.key === "Escape" && api.hide());
  document.addEventListener("click", (ev) => {
    if (api.owner && !ev.target.closest(".gloss, .gloss-pop")) api.hide();
  });
  return api;
}

main();
