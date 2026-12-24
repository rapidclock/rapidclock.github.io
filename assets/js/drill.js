// Click exercises of the workshops (_includes/drill.html, texts in
// _data/drills.yml). Every choice gets an answer that says why it is right, or
// what kind of mistake it is.
//   pick   choose the one line that is right
//   flaw   the same the other way round: find the first line that is wrong
//   order  build an argument, sentence by sentence
//   sort   give every line the group that it belongs to
// The page works without this file: then the answers are folded.
const SOLVED = "cs_drills";

const make = (tag, className, text) => {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text) node.textContent = text;
  return node;
};

const load = () => {
  try {
    return JSON.parse(localStorage.getItem(SOLVED)) || {};
  } catch (_) {
    return {};
  }
};

const boxes = [...document.querySelectorAll(".drill")];
const solved = load();
const badges = new Map();

function paint() {
  for (const [box, badge] of badges) {
    const done = Boolean(solved[box.dataset.id]);
    box.classList.toggle("is-solved", done);
    badge.textContent = done ? "✓ solved" : "";
  }
  const score = document.querySelector(".drill-score");
  if (score) {
    const n = boxes.filter((b) => solved[b.dataset.id]).length;
    score.textContent = n ? `You have solved ${n} of the ${boxes.length} click exercises on this page.` : "";
  }
}

function solve(box) {
  solved[box.dataset.id] = true;
  try {
    localStorage.setItem(SOLVED, JSON.stringify(solved));
  } catch (_) {
    // A browser that stores nothing only forgets the marks.
  }
  paint();
}

// Turns a line into a button with room for an answer below it.
function clickable(li, onClick) {
  const button = make("button", "drill-line");
  button.type = "button";
  button.append(...li.childNodes);
  const reply = make("p", "drill-reply");
  reply.setAttribute("aria-live", "polite");
  li.append(button, reply);
  button.addEventListener("click", () => onClick(reply, button));
  return { li, button, reply };
}

function mark({ li, reply }, state, nodes) {
  li.classList.remove("is-right", "is-wrong", "is-early");
  if (state) li.classList.add(`is-${state}`);
  reply.replaceChildren(...nodes);
}

const copyOf = (node) => [...node.cloneNode(true).childNodes];

// The last words of an exercise, and a way to do it again.
function ending(box, done, again) {
  const end = make("div", "drill-end");
  const button = make("button", "drill-again", "Again from the start");
  button.type = "button";
  button.addEventListener("click", () => {
    end.hidden = true;
    again();
  });
  end.append(...done.childNodes, button);
  end.hidden = true;
  box.append(end);
  return end;
}

function pick(box) {
  const answers = [...box.querySelectorAll(".drill-replies > li")];
  const gap = box.querySelector(".drill-gap");
  const empty = gap ? copyOf(gap) : [];
  const end = ending(box, box.querySelector(".drill-done"), () => {
    lines.forEach((line) => mark(line, "", []));
    gap?.classList.remove("is-filled");
    gap?.replaceChildren(...empty.map((n) => n.cloneNode(true)));
    lines[0].button.focus();
  });
  const lines = [...box.querySelectorAll(".drill-lines > li")].map((li, i) =>
    clickable(li, (_, button) => {
      const right = answers[i].hasAttribute("data-right");
      mark(lines[i], right ? "right" : "wrong", copyOf(answers[i]));
      if (!right) return;
      if (gap) {
        gap.classList.add("is-filled");
        gap.replaceChildren(...copyOf(button));
      }
      end.hidden = false;
      solve(box);
    }));
  box.querySelector("details").remove();
}

function order(box) {
  const pool = box.querySelector(".drill-lines");
  const items = [...pool.children];
  const replies = Object.fromEntries([...box.querySelectorAll(".drill-replies > li")].map((li) => {
    li.querySelector(".drill-quote").remove();
    return [li.dataset.for, li];
  }));
  const built = make("ol", "drill-built");
  built.setAttribute("aria-label", "Your order so far");
  built.setAttribute("aria-live", "polite");
  const { first, early } = box.dataset;
  const placeholder = make("p", "drill-empty", first ?? "Your argument grows here. Which sentence comes first?");
  pool.before(placeholder, built);

  const placed = new Set();
  const needed = items.filter((li) => !("never" in li.dataset));
  const end = ending(box, box.querySelector(".drill-done"), () => {
    placed.clear();
    built.replaceChildren();
    placeholder.hidden = false;
    lines.forEach((line) => {
      line.li.hidden = false;
      mark(line, "", []);
    });
    lines[0].button.focus();
  });

  const lines = items.map((li) => {
    const { id, after = "" } = li.dataset;
    const line = clickable(li, () => {
      if ("never" in li.dataset) {
        mark(line, "wrong", copyOf(replies[id]));
        return;
      }
      if (after.split(" ").some((other) => other && !placed.has(other))) {
        mark(line, "early", [early ?? "Not yet. Something has to be said before this one. What does it build on?"]);
        return;
      }
      placed.add(id);
      placeholder.hidden = true;
      const sentence = make("li");
      sentence.append(...copyOf(line.button));
      built.append(sentence);
      li.hidden = true;
      // "Not yet" is no longer true for the others.
      lines.forEach((l) => l.li.classList.contains("is-early") && mark(l, "", []));
      if (placed.size === needed.length) {
        lines.forEach((l) => "never" in l.li.dataset && mark(l, "wrong", copyOf(replies[l.li.dataset.id])));
        end.hidden = false;
        solve(box);
      } else {
        lines.find((l) => !l.li.hidden)?.button.focus({ preventScroll: true });
      }
    });
    return line;
  });
  box.querySelector("details").remove();
}

function sort(box) {
  const bins = Object.entries(JSON.parse(box.querySelector(".drill-bins").textContent));
  const answers = [...box.querySelectorAll(".drill-replies > li")];
  let wrong = new Set();
  let open = 0;
  const result = make("p", "drill-result");
  const end = ending(box, box.querySelector(".drill-done"), () => {
    wrong = new Set();
    lines.forEach(({ li, reply, buttons }) => {
      li.classList.remove("is-right", "is-wrong");
      reply.replaceChildren();
      buttons.forEach((b) => {
        b.disabled = false;
        b.className = "drill-bin";
      });
    });
    open = lines.length;
    lines[0].buttons[0].focus();
  });
  end.prepend(result);

  const lines = [...box.querySelectorAll(".drill-lines > li")].map((li, i) => {
    const text = make("span", "drill-item");
    text.append(...li.childNodes);
    const reply = make("p", "drill-reply");
    reply.setAttribute("aria-live", "polite");
    const row = make("span", "drill-bins-row");
    const why = answers[i].querySelector(".drill-why");
    const hint = answers[i].querySelector(".drill-hint");
    const buttons = bins.map(([key, name]) => {
      const button = make("button", "drill-bin", name);
      button.type = "button";
      button.addEventListener("click", () => {
        const right = key === li.dataset.bin;
        button.classList.add(right ? "is-right" : "is-wrong");
        li.classList.toggle("is-right", right);
        li.classList.toggle("is-wrong", !right);
        if (!right) {
          wrong.add(i);
          button.disabled = true;
          reply.replaceChildren(...(hint ? copyOf(hint) : ["No. Read it once more. What exactly goes wrong here?"]));
          return;
        }
        buttons.forEach((b) => (b.disabled = true));
        reply.replaceChildren(...copyOf(why));
        open -= 1;
        if (open) return;
        const first = lines.length - wrong.size;
        result.textContent = `${first} of ${lines.length} at the first try.`;
        end.hidden = false;
        solve(box);
      });
      return button;
    });
    row.append(...buttons);
    li.append(text, row, reply);
    return { li, reply, buttons };
  });
  open = lines.length;
  box.querySelector("details").remove();
}

const KINDS = { order, sort, pick, flaw: pick };

for (const box of boxes) {
  const badge = make("span", "drill-badge");
  box.querySelector(".drill-ask").append(badge);
  badges.set(box, badge);
  KINDS[box.dataset.kind](box);
  box.classList.add("is-ready");
}
paint();
