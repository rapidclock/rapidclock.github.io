// Site chrome: navigation, theme, search, code tabs, copy buttons, table of
// contents, and lazy Mermaid. Visualizations live in assets/js/viz/.
(function () {
  "use strict";

  const base = document.documentElement.dataset.baseurl || "";
  const LANG_KEY = "cs_cookbook_language";

  /* Theme ---------------------------------------------------------- */
  function setupTheme() {
    const btn = document.getElementById("theme-toggle");
    if (!btn) return;
    btn.addEventListener("click", () => {
      const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
      document.documentElement.dataset.theme = next;
      localStorage.setItem("cs_theme", next);
      document.dispatchEvent(new CustomEvent("themechange", { detail: next }));
    });
  }

  /* Sidebar -------------------------------------------------------- */
  function setupNav() {
    const sidebar = document.getElementById("sidebar");
    const toggle = document.getElementById("nav-toggle");
    if (!sidebar) return;

    sidebar.querySelectorAll(".nav-toggle").forEach((btn) => {
      btn.addEventListener("click", () => {
        const open = btn.getAttribute("aria-expanded") === "true";
        btn.setAttribute("aria-expanded", String(!open));
        const list = btn.closest(".nav-item").querySelector(":scope > .nav-children");
        if (list) list.hidden = open;
      });
    });

    const active = sidebar.querySelector('[aria-current="page"]');
    if (active) active.scrollIntoView({ block: "center" });

    if (toggle) {
      // Wide screens: the button shows or hides the sidebar, remembered in
      // localStorage (head.html applies it before first paint). Narrow
      // screens: it opens the sidebar as a drawer over the page.
      const narrow = window.matchMedia("(max-width: 880px)");
      const root = document.documentElement;
      const sync = () => {
        const shown = narrow.matches ? document.body.classList.contains("nav-open") : !root.classList.contains("nav-collapsed");
        toggle.setAttribute("aria-expanded", String(shown));
        const label = narrow.matches ? (shown ? "Close the topic list" : "Open the topic list") : shown ? "Hide the topic list" : "Show the topic list";
        toggle.setAttribute("aria-label", label);
        toggle.title = label;
      };
      const close = () => {
        document.body.classList.remove("nav-open");
        sync();
      };
      toggle.addEventListener("click", () => {
        if (narrow.matches) {
          document.body.classList.toggle("nav-open");
        } else {
          const collapsed = root.classList.toggle("nav-collapsed");
          localStorage.setItem("cs_nav_collapsed", collapsed ? "1" : "0");
        }
        sync();
      });
      narrow.addEventListener?.("change", () => {
        document.body.classList.remove("nav-open");
        sync();
      });
      document.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && document.body.classList.contains("nav-open")) close();
      });
      document.addEventListener("click", (e) => {
        if (document.body.classList.contains("nav-open") && !sidebar.contains(e.target) && !toggle.contains(e.target)) close();
      });
      sync();
    }
  }

  /* Track switcher ------------------------------------------------- */
  function setupTrackMenu() {
    const btn = document.getElementById("track-menu-btn");
    const list = document.getElementById("track-menu-list");
    if (!btn || !list) return;
    const items = () => Array.from(list.querySelectorAll("a"));
    const open = (focusItem) => {
      list.hidden = false;
      btn.setAttribute("aria-expanded", "true");
      if (focusItem) (list.querySelector('[aria-current="true"]') || items()[0])?.focus();
    };
    const close = (refocus) => {
      if (list.hidden) return;
      list.hidden = true;
      btn.setAttribute("aria-expanded", "false");
      if (refocus) btn.focus();
    };
    btn.addEventListener("click", () => (list.hidden ? open(false) : close(false)));
    btn.addEventListener("keydown", (e) => {
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        open(true);
      }
    });
    list.addEventListener("keydown", (e) => {
      const all = items();
      const i = all.indexOf(document.activeElement);
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        const d = e.key === "ArrowDown" ? 1 : -1;
        all[(i + d + all.length) % all.length].focus();
      } else if (e.key === "Home" || e.key === "End") {
        e.preventDefault();
        all[e.key === "Home" ? 0 : all.length - 1].focus();
      } else if (e.key === "Escape") {
        e.preventDefault();
        close(true);
      } else if (e.key === "Tab") {
        close(false);
      }
    });
    document.addEventListener("click", (e) => {
      if (!btn.contains(e.target) && !list.contains(e.target)) close(false);
    });
  }

  /* Code tabs ------------------------------------------------------ */
  const LANG_NAMES = { pseudocode: "Pseudocode", python: "Python", rust: "Rust", go: "Go", javascript: "JavaScript", typescript: "TypeScript", bash: "Shell", linux: "Linux", macos: "macOS and BSD" };

  function setupCodeTabs() {
    const groups = Array.from(document.querySelectorAll(".code-tabs"));
    const setters = [];
    groups.forEach((group, gi) => {
      const panels = Array.from(group.querySelectorAll(":scope > .tab-panel[data-lang]"));
      if (!panels.length) return;
      // Pseudocode/Python groups remember their choice separately from the
      // Python/Rust/Go groups, so picking Pseudocode on one page does not
      // hide the programs on another.
      // Linux/macOS groups follow the operating system switch (nettool.js).
      const family = panels.some((p) => p.dataset.lang === "pseudocode") ? "pseudo" : panels.some((p) => p.dataset.lang === "macos") ? "os" : "lang";
      const key = family === "pseudo" ? `${LANG_KEY}_pseudo` : family === "os" ? "cs_os" : LANG_KEY;
      group.classList.add("is-enhanced");
      const list = document.createElement("div");
      list.className = "code-tab-list";
      list.setAttribute("role", "tablist");
      const buttons = panels.map((panel, pi) => {
        const lang = panel.dataset.lang;
        const id = `tab-${gi}-${pi}`;
        panel.id = `${id}-panel`;
        panel.setAttribute("role", "tabpanel");
        panel.setAttribute("aria-labelledby", id);
        const b = document.createElement("button");
        b.type = "button";
        b.id = id;
        b.className = "code-tab-btn";
        b.setAttribute("role", "tab");
        b.setAttribute("aria-controls", panel.id);
        b.dataset.lang = lang;
        b.textContent = LANG_NAMES[lang] || lang;
        b.addEventListener("click", () => {
          localStorage.setItem(key, lang);
          setters.forEach((fn) => fn.family === family && fn(lang));
          if (family === "os") document.dispatchEvent(new CustomEvent("oschange", { detail: lang }));
        });
        b.addEventListener("keydown", (e) => {
          if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
          const dir = e.key === "ArrowRight" ? 1 : -1;
          const nb = buttons[(pi + dir + buttons.length) % buttons.length];
          nb.focus();
          nb.click();
        });
        list.appendChild(b);
        return b;
      });
      group.prepend(list);
      const set = (lang) => {
        if (!panels.some((p) => p.dataset.lang === lang)) return;
        panels.forEach((p) => p.classList.toggle("is-active", p.dataset.lang === lang));
        buttons.forEach((b) => {
          const on = b.dataset.lang === lang;
          b.classList.toggle("is-active", on);
          b.setAttribute("aria-selected", String(on));
          b.tabIndex = on ? 0 : -1;
        });
      };
      set.family = family;
      setters.push(set);
      const preferred = family === "os" ? document.documentElement.dataset.os : localStorage.getItem(key);
      set(panels.some((p) => p.dataset.lang === preferred) ? preferred : panels[0].dataset.lang);
    });
    document.addEventListener("oschange", (e) => setters.forEach((fn) => fn.family === "os" && fn(e.detail)));
  }

  /* Copy buttons --------------------------------------------------- */
  function setupCopy() {
    document.querySelectorAll(".prose pre").forEach((pre) => {
      const code = pre.querySelector("code");
      if (!code || pre.closest(".mermaid-wrap")) return;
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "copy-btn";
      btn.textContent = "Copy";
      btn.addEventListener("click", async () => {
        try {
          await navigator.clipboard.writeText(code.innerText);
          btn.textContent = "Copied";
        } catch (_) {
          btn.textContent = "Press Ctrl+C";
        }
        setTimeout(() => (btn.textContent = "Copy"), 1400);
      });
      pre.appendChild(btn);
    });
  }

  /* Wide programs and tables ---------------------------------------- */
  // What is wider than the screen gets a shadow on the side where it goes on,
  // and the keyboard can reach it, so that the arrow keys move it.
  function setupWide() {
    const paint = (el) => {
      const rest = el.scrollWidth - el.clientWidth - el.scrollLeft;
      el.classList.toggle("has-more", rest > 1);
      if (el.scrollWidth > el.clientWidth + 1) el.tabIndex = 0;
      else el.removeAttribute("tabindex");
    };
    const watch = new ResizeObserver((entries) => entries.forEach((e) => paint(e.target)));
    document.querySelectorAll(".prose pre, .prose table").forEach((el) => {
      watch.observe(el);
      el.addEventListener("scroll", () => paint(el), { passive: true });
    });
  }

  /* Table of contents ---------------------------------------------- */
  function slugify(text) {
    return (
      text
        .toLowerCase()
        .trim()
        .replace(/[^\w\s-]/g, "")
        .replace(/\s+/g, "-")
        .replace(/-+/g, "-") || "section"
    );
  }

  function setupToc() {
    const toc = document.getElementById("toc");
    const list = document.getElementById("toc-list");
    const doc = document.querySelector(".doc");
    if (!toc || !list || !doc) return;
    const used = new Set();
    const heads = Array.from(doc.querySelectorAll(".prose > h2, .prose > h3, .prose .all-tool > h2, .up-next > h2, .reference-hub > h2"));
    if (heads.length < 3) return;
    heads.forEach((h) => {
      let id = h.id || slugify(h.textContent);
      let n = 2;
      while (used.has(id)) id = `${h.id || slugify(h.textContent)}-${n++}`;
      used.add(id);
      h.id = id;
      if (h.tagName === "H2" || h.tagName === "H3") {
        const anchor = document.createElement("a");
        anchor.className = "heading-anchor";
        anchor.href = `#${id}`;
        anchor.setAttribute("aria-label", `Link to ${h.textContent}`);
        anchor.textContent = "#";
        h.appendChild(anchor);
      }
    });
    const links = new Map();
    heads.forEach((h) => {
      const li = document.createElement("li");
      li.className = h.tagName === "H3" ? "toc-sub" : "";
      const a = document.createElement("a");
      a.href = `#${h.id}`;
      a.textContent = h.textContent.replace(/#$/, "").trim();
      li.appendChild(a);
      list.appendChild(li);
      links.set(h.id, a);
    });
    toc.hidden = false;
    trackSection(toc, doc, heads, links);
  }

  // Highlights the section being read. That is the last one whose heading has
  // passed a line near the top of the window, but the final sections are often
  // too short to scroll up that far. So over the last stretch of the page the
  // line moves down, just far enough to reach the last heading at the bottom.
  function trackSection(toc, doc, heads, links) {
    const root = document.documentElement;
    let current = null;
    let picked = null; // the section last jumped to, until the reader scrolls on

    const setActive = (h) => {
      if (h === current) return;
      links.get(current?.id)?.classList.remove("is-active");
      current = h;
      const link = links.get(h.id);
      link.classList.add("is-active");
      // Keep the entry in view when the list itself is long enough to scroll.
      const box = toc.getBoundingClientRect();
      const row = link.getBoundingClientRect();
      if (row.top < box.top || row.bottom > box.bottom) {
        toc.scrollTop += (row.top + row.bottom - box.top - box.bottom) / 2;
      }
    };

    // How far down the window a heading sits after a jump to it.
    const landing = (h) =>
      (parseFloat(getComputedStyle(root).scrollPaddingTop) || 0) + (parseFloat(getComputedStyle(h).scrollMarginTop) || 0);

    const update = () => {
      const max = root.scrollHeight - window.innerHeight;
      const left = max - window.scrollY;
      if (picked) {
        const top = picked.getBoundingClientRect().top;
        const past = top - landing(picked);
        const atEnd = left < 2 && past > 0 && top < window.innerHeight;
        if (picked.getClientRects().length && (Math.abs(past) < 4 || atEnd)) return setActive(picked);
        picked = null;
      }
      const shown = heads.filter((h) => h.getClientRects().length);
      if (!shown.length) return;
      // How far each heading still is from the line.
      const gaps = shown.map((h) => h.getBoundingClientRect().top - landing(h) - 42);
      const short = Math.max(0, gaps[gaps.length - 1] - left + 2);
      const stretch = Math.min(short, max);
      const shift = stretch > 0 ? short * Math.min(1, Math.max(0, 1 - (left - 1) / stretch)) : 0;
      let active = shown[0];
      shown.forEach((h, i) => {
        if (gaps[i] < shift) active = h;
      });
      setActive(active);
    };

    const pick = (hash) => {
      const h = heads.find((x) => `#${x.id}` === hash || `#${encodeURIComponent(x.id)}` === hash);
      if (!h) return;
      picked = h;
      setActive(h);
    };
    document.addEventListener("click", (e) => {
      const a = e.target.closest?.('a[href^="#"]');
      if (a && !e.defaultPrevented && !e.metaKey && !e.ctrlKey && !e.shiftKey) pick(a.hash);
    });
    window.addEventListener("hashchange", () => pick(location.hash));
    window.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update);
    // Tabs, diagrams and folded sections change the height without a scroll.
    if ("ResizeObserver" in window) new ResizeObserver(update).observe(doc);
    // The page can open part-way down, at a link to one of its sections.
    const start = () => {
      pick(location.hash);
      update();
    };
    start();
    window.addEventListener("load", start);
  }

  /* Search --------------------------------------------------------- */
  function setupSearch() {
    const dialog = document.getElementById("search-dialog");
    const input = document.getElementById("search-input");
    const results = document.getElementById("search-results");
    const openBtn = document.getElementById("search-open");
    if (!dialog || !input || !results) return;

    let index = null;
    let loading = null;
    let selected = 0;
    let lastFocus = null;

    const norm = (s) =>
      String(s || "")
        .toLowerCase()
        .normalize("NFKD")
        .replace(/[\u0300-\u036f]/g, "")
        .replace(/[^a-z0-9+#]+/g, " ")
        .trim();

    function load() {
      if (index) return Promise.resolve(index);
      if (!loading) {
        loading = fetch(`${base}/search.json`)
          .then((r) => r.json())
          .then((docs) => {
            index = docs.map((d) => ({
              ...d,
              t: norm(d.title),
              d: norm(d.description),
              h: norm((d.headings || []).join(" ")),
              c: norm(d.content),
            }));
            return index;
          });
      }
      return loading;
    }

    function score(doc, terms, phrase) {
      let s = 0;
      for (const term of terms) {
        let hit = false;
        if (doc.t.includes(term)) {
          s += doc.t.split(" ").some((w) => w.startsWith(term)) ? 12 : 8;
          hit = true;
        }
        if (doc.d.includes(term)) {
          s += 4;
          hit = true;
        }
        if (doc.h.includes(term)) {
          s += 3;
          hit = true;
        }
        if (doc.c.includes(term)) {
          const count = Math.min(10, doc.c.split(term).length - 1);
          s += 1 + Math.log2(1 + count);
          hit = true;
        }
        if (!hit) return 0;
      }
      if (doc.t === phrase) s += 30;
      else if (doc.t.startsWith(phrase)) s += 10;
      if (doc.c.includes(phrase) && terms.length > 1) s += 4;
      return s;
    }

    function snippet(doc, terms) {
      const raw = doc.content || "";
      const lower = raw.toLowerCase();
      let at = -1;
      for (const t of terms) {
        at = lower.indexOf(t);
        if (at >= 0) break;
      }
      if (at < 0) return doc.description || "";
      const start = Math.max(0, at - 50);
      return (start ? "…" : "") + raw.slice(start, start + 140).replace(/\s+/g, " ") + "…";
    }

    function esc(s) {
      return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
    }

    function highlight(text, terms) {
      let out = esc(text);
      for (const t of terms) {
        if (t.length < 2) continue;
        out = out.replace(new RegExp(`(${t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")})`, "ig"), "<mark>$1</mark>");
      }
      return out;
    }

    function render() {
      const q = norm(input.value);
      results.innerHTML = "";
      selected = 0;
      if (!q) {
        results.innerHTML = '<li class="search-empty">Try "heap", "shortest path", "tokio", or "sliding window".</li>';
        return;
      }
      const terms = q.split(" ").filter(Boolean);
      const hits = index
        .map((doc) => ({ doc, s: score(doc, terms, q) }))
        .filter((x) => x.s > 0)
        .sort((a, b) => b.s - a.s)
        .slice(0, 12);
      if (!hits.length) {
        results.innerHTML = `<li class="search-empty">No topics match "${esc(input.value)}". Try a shorter or more general word.</li>`;
        return;
      }
      hits.forEach(({ doc }, i) => {
        const li = document.createElement("li");
        li.setAttribute("role", "option");
        li.id = `sr-${i}`;
        li.innerHTML = `<a href="${esc(doc.url)}"><span class="sr-section">${esc(doc.section || "")}</span><span class="sr-title">${highlight(doc.title, terms)}</span><span class="sr-snippet">${highlight(snippet(doc, terms), terms)}</span></a>`;
        li.addEventListener("mousemove", () => select(i));
        results.appendChild(li);
      });
      select(0);
    }

    function select(i) {
      const items = results.querySelectorAll("[role=option]");
      if (!items.length) return;
      selected = (i + items.length) % items.length;
      items.forEach((it, n) => it.setAttribute("aria-selected", String(n === selected)));
      input.setAttribute("aria-activedescendant", items[selected].id);
      items[selected].scrollIntoView({ block: "nearest" });
    }

    function open() {
      lastFocus = document.activeElement;
      dialog.hidden = false;
      document.body.classList.add("search-open");
      input.focus();
      input.select();
      load().then(render);
    }

    function close() {
      dialog.hidden = true;
      document.body.classList.remove("search-open");
      if (lastFocus) lastFocus.focus();
    }

    openBtn?.addEventListener("click", open);
    dialog.addEventListener("click", (e) => {
      if (e.target === dialog) close();
    });
    input.addEventListener("input", () => load().then(render));
    input.addEventListener("keydown", (e) => {
      if (e.key === "ArrowDown") {
        e.preventDefault();
        select(selected + 1);
      } else if (e.key === "ArrowUp") {
        e.preventDefault();
        select(selected - 1);
      } else if (e.key === "Enter") {
        const a = results.querySelector('[aria-selected="true"] a');
        if (a) window.location.href = a.href;
      } else if (e.key === "Escape") {
        e.preventDefault();
        close();
      }
    });
    document.addEventListener("keydown", (e) => {
      const typing = e.target.closest?.("input, textarea, select, [contenteditable]");
      if (!dialog.hidden) return;
      if ((e.key === "/" && !typing) || (e.key.toLowerCase() === "k" && (e.metaKey || e.ctrlKey))) {
        e.preventDefault();
        open();
      }
    });
  }

  /* Mermaid (only loaded when a page has a diagram) ---------------- */
  function setupMermaid() {
    const blocks = document.querySelectorAll("pre > code.language-mermaid");
    if (!blocks.length) return;
    const nodes = [];
    blocks.forEach((code) => {
      const div = document.createElement("div");
      div.className = "mermaid-wrap";
      const m = document.createElement("div");
      m.className = "mermaid";
      m.textContent = code.textContent;
      div.appendChild(m);
      code.parentElement.replaceWith(div);
      nodes.push(m);
    });
    import("https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs")
      .then(({ default: mermaid }) => {
        const dark = document.documentElement.dataset.theme === "dark";
        mermaid.initialize({ startOnLoad: false, theme: dark ? "dark" : "neutral", fontFamily: "IBM Plex Sans, sans-serif" });
        mermaid.run({ nodes });
      })
      .catch(() => nodes.forEach((n) => n.classList.add("mermaid-failed")));
  }

  setupTheme();
  setupNav();
  setupTrackMenu();
  setupCodeTabs();
  setupCopy();
  setupWide();
  setupToc();
  setupSearch();
  setupMermaid();
})();
