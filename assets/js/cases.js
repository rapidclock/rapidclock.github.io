// Case files (networking/diagnosis/case-files and
// distributed-systems/putting-it-together/when-it-breaks): the reader gets a
// complaint, looks at recorded output of their choice, and names the cause.
// Texts: _data/netcases.yml or _data/dscases.yml, printed into the page. Outputs:
// one file per case in assets/data/net-cases/ or ds-cases/, loaded when the case
// is opened. A set of cases may bring its own `groups` for the menu, its own
// `words`, and `signs`: what one would see if a wrongly chosen cause were right.
// A page may hold several desks, each with its own set.
const DESKS = document.querySelectorAll(".cases");
const BASE = DESKS[0]?.dataset.base || "";
const WORDS = {
  one: "command",
  many: "commands",
  label: "Output of your commands",
  empty: "Nothing yet. Choose a command on the left. Which question do you want answered first?",
  break: "CAUSE",
  check: "",
  tryit: "To feel it with your own hands, run `sudo ./netlab.sh break CAUSE` in the lab.",
};

const make = (tag, props = {}, kids = []) => {
  const n = Object.assign(document.createElement(tag), props);
  n.append(...[].concat(kids));
  return n;
};

// Our own short texts hold `code`, **bold**, *emphasis* and [links](/path/).
function rich(text) {
  const out = document.createDocumentFragment();
  for (const s of text.split(/(`[^`]+`|\*\*[^*]+\*\*|\*[^*]+\*|\[[^\]]+\]\([^)]+\))/)) {
    if (!s) continue;
    const link = s.match(/^\[(.+)\]\((.+)\)$/);
    if (s.startsWith("`")) out.append(make("code", { textContent: s.slice(1, -1) }));
    else if (s.startsWith("**")) out.append(make("strong", { textContent: s.slice(2, -2) }));
    else if (s.startsWith("*")) out.append(make("em", { textContent: s.slice(1, -1) }));
    else if (link) out.append(make("a", { href: BASE + link[2], textContent: link[1] }));
    else out.append(s);
  }
  return out;
}

const GROUPS = [
  ["This laptop", ["addr", "route", "neigh", "routefiles", "date"]],
  ["Ask the network", ["pinggw", "pingdesk", "arping", "pingfiles", "pingweb", "pingdns", "ping6web", "ping50", "pinggw50", "pingisp50", "pingload", "ping1300", "pingbig", "trace", "trace6", "mtr"]],
  ["Names", ["dig", "digint", "digdirect", "digtcp"]],
  ["Knock and ask", ["nc443ip", "nc80", "ncssh", "curl4", "curl6", "curlip", "timing", "big", "cert", "iperfr", "iperf"]],
  ["The desk next door", ["deskroute", "deskping", "deskcurl"]],
  ["On our router", ["gwroute", "gwrules"]],
  ["On the web server", ["ss", "websvc", "tcpdumpweb"]],
  ["Listen at the laptop", ["tcpdump"]],
  ["Ask the provider for", ["isp1route", "isp2route"]],
];

const load = (key) => {
  try {
    return JSON.parse(localStorage.getItem(key)) || {};
  } catch (_) {
    return {};
  }
};

function start(root, number) {
  const DONE = root.dataset.key || "cs_net_cases";
  const LEVEL = Number(root.dataset.level) || 2; // of the heading above a case
  const data = JSON.parse(root.querySelector("script[type='application/json']").textContent);
  const cases = data.cases;
  const words = { ...WORDS, ...data.words };
  const amount = (n) => `${n} ${n === 1 ? words.one : words.many}`;
  const solved = load(DONE);
  const list = make("ol", { className: "case-list" });
  const desk = make("div", { className: "case-desk" });
  const score = make("p", { className: "case-score" });

  const paintList = () => {
    list.replaceChildren(...cases.map((c, i) => {
      const b = make("button", { type: "button", className: "case-pick" }, [
        make("span", { className: "case-no", textContent: solved[c.id] ? "✓" : String(i + 1) }),
        make("span", { className: "case-name", textContent: c.title }),
        make("span", { className: "case-level", textContent: ["", "easy", "medium", "hard"][c.level] }),
      ]);
      if (solved[c.id]) b.classList.add("is-solved");
      b.setAttribute("aria-current", String(desk.dataset.id === c.id));
      b.addEventListener("click", () => {
        history.replaceState(null, "", `#${c.id}`);
        open(i, true);
      });
      return make("li", {}, b);
    }));
    const n = cases.filter((c) => solved[c.id]).length;
    score.textContent = n ? `${n} of ${cases.length} solved.` : "";
  };

  let asked = 0;  // counts the cases opened, so that a slow answer for an earlier one is ignored
  async function open(i, move) {
    const c = cases[i];
    const mine = ++asked;
    desk.dataset.id = c.id;
    paintList();
    let outputs = {};
    try {
      outputs = await (await fetch(`${root.dataset.src}${c.id}.json?v=${root.dataset.v}`)).json();
    } catch (_) {
      if (mine !== asked) return;
      desk.replaceChildren(make("p", { textContent: "The recordings of this case could not be loaded. Reload the page to try again." }));
      return;
    }
    if (mine !== asked) return;
    const used = [];
    const term = make("div", { className: "case-term", tabIndex: 0 });
    term.setAttribute("role", "log");
    term.setAttribute("aria-label", words.label);
    const empty = make("p", { className: "case-empty", textContent: words.empty });
    term.append(empty);
    const count = make("span", { className: "case-count", textContent: `${amount(0)} so far` });

    const show = (id, btn) => {
      const [cmd, out] = outputs[id];
      empty.remove();
      const old = term.querySelector(`[data-cmd="${id}"]`);
      if (!old) {
        used.push(id);
        term.append(make("pre", {}, make("code", {}, [make("b", { textContent: cmd }), `\n${out}`])));
        term.lastChild.dataset.cmd = id;
      }
      const at = old || term.lastChild;
      term.scrollTo({ top: at.offsetTop - term.offsetTop - 8, behavior: "smooth" });
      btn?.classList.add("is-used");
      count.textContent = `${amount(used.length)} so far`;
    };

    const menu = make("div", { className: "case-menu" });
    for (const [name, ids] of data.groups || GROUPS) {
      const here = ids.filter((id) => outputs[id]);
      if (!here.length) continue;
      menu.append(make("p", { className: "case-group", textContent: name }));
      for (const id of here) {
        const b = make("button", { type: "button", className: "case-cmd", textContent: outputs[id][0].replace(/^\S+\$ /, "") });
        b.addEventListener("click", () => show(id, b));
        menu.append(b);
      }
    }

    // Naming the cause.
    const pickId = `case-cause-${number}`;
    const select = make("select", { id: pickId }, [make("option", { value: "", textContent: "Choose…" }), ...Object.entries(data.causes).map(([k, v]) => make("option", { value: k, textContent: v }))]);
    const say = make("div", { className: "case-verdict" });
    say.setAttribute("aria-live", "polite");
    // The same fault in the lab: the reader repairs it, and then compares.
    const repair = (cause) => {
      const lines = data.repairs?.[cause];
      if (!lines) return [];
      const theirs = data.provider?.includes(cause) ? " In real life, only the provider can do this. In the lab, you are the provider too." : "";
      return [
        make("p", {}, [make("strong", { textContent: "Now with your own hands. " }), "Cause it in the lab with ", make("code", { textContent: `sudo ./netlab.sh break ${words.break.replace("CAUSE", cause)}` }), ". On which machine will you type what? Do it, and prove it with ", make("code", { textContent: `sudo ./netlab.sh check ${words.check}`.trim() }), `.${theirs}`]),
        make("details", { className: "case-repair" }, [make("summary", { textContent: "Compare your commands" }), make("pre", {}, make("code", { textContent: lines.join("\n") }))]),
      ];
    };
    const solution = () => {
      const n = c.proof.length;
      return [
        make(`h${LEVEL + 1}`, { textContent: "How to see it" }),
        make("ol", {}, c.proof.map(([id, text]) => {
          const b = make("button", { type: "button", className: "case-cmd", textContent: outputs[id] ? outputs[id][0].replace(/^\S+\$ /, "") : id });
          b.addEventListener("click", () => show(id));
          return make("li", {}, [b, make("p", {}, rich(text))]);
        })),
        make("p", {}, [make("strong", { textContent: "Repair it. " }), rich(c.fix)]),
        ...repair(c.cause),
        make("p", { className: "case-lesson" }, [make("strong", { textContent: "Remember. " }), rich(c.lesson)]),
        make("p", { className: "case-try" }, [`These ${amount(n)} were enough to find it.`, ...(data.repairs?.[c.cause] ? [] : [" ", rich(words.tryit.replace("CAUSE", c.cause))])]),
        ...(i + 1 < cases.length ? [nextButton(i)] : []),
      ];
    };
    const check = make("button", { type: "button", className: "btn btn-primary", textContent: "This is it" });
    check.addEventListener("click", () => {
      if (!select.value) return;
      if (select.value !== c.cause) {
        const sign = data.signs?.[select.value];
        say.className = "case-verdict is-wrong";
        say.replaceChildren(make("p", {}, !used.length ? "No. That was a guess, wasn't it? Look at something first." : sign ? ["No. If that were the cause, ", rich(sign)] : "No. Go through your outputs once more: one of them speaks against it. Which one?"));
        return;
      }
      solved[c.id] = true;
      localStorage.setItem(DONE, JSON.stringify(solved));
      paintList();
      say.className = "case-verdict is-right";
      const par = c.proof.length;
      const how = !used.length ? "Right, although you have not looked at anything. Would you have bet your weekend on it?" : used.length <= par + 1 ? `Right, with ${amount(used.length)}. Excellent.` : `Right, with ${amount(used.length)}. ${par} can be enough.`;
      say.replaceChildren(make("p", { className: "case-result", textContent: how }), ...solution());
    });
    let hint = 0;
    const hints = make("ul", { className: "case-hints" });
    const hintBtn = make("button", { type: "button", className: "btn", textContent: "Give me a hint" });
    hintBtn.addEventListener("click", () => {
      if (hint < c.hints.length) hints.append(make("li", {}, rich(c.hints[hint++])));
      else {
        say.className = "case-verdict";
        say.replaceChildren(make("p", { className: "case-result", textContent: `It was this: ${data.causes[c.cause]}.` }), ...solution());
      }
      hintBtn.textContent = hint < c.hints.length ? "Another hint" : "Show me the answer";
    });

    desk.replaceChildren(
      make(`h${LEVEL}`, { textContent: c.title }),
      make("blockquote", { className: "case-says" }, [make("p", { textContent: c.says }), make("footer", { textContent: c.who })]),
      make("div", { className: "case-work" }, [menu, make("div", { className: "case-screen" }, [term, count])]),
      make("div", { className: "case-answer" }, [make("label", { htmlFor: pickId, textContent: "What is the cause?" }), select, check, hintBtn]),
      hints,
      say,
    );
    if (move) desk.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function nextButton(i) {
    const b = make("button", { type: "button", className: "btn", textContent: `Next: ${cases[i + 1].title}` });
    b.addEventListener("click", () => {
      history.replaceState(null, "", `#${cases[i + 1].id}`);
      open(i + 1, true);
    });
    return b;
  }

  root.querySelector(".cases-plain")?.remove();
  root.append(list, score, desk);
  const wanted = cases.findIndex((c) => `#${c.id}` === location.hash);
  const first = cases.findIndex((c) => !solved[c.id]);
  open(wanted >= 0 ? wanted : Math.max(0, first), wanted >= 0);
}

DESKS.forEach(start);
