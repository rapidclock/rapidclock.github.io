// Singly and doubly linked list playground. data-variant="doubly" adds prev
// links and O(1) removal from the back.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const W = 760;
const Y = 170;
const NW = 60;
const NH = 46;
const MAX = 8;

let uid = 0;
const mk = (v) => ({ id: `n${uid++}`, v });

function xs(count) {
  const gap = Math.min(104, (W - 120) / Math.max(count, 1));
  const total = gap * (count - 1);
  const start = Math.max(60, (W - 60 - total) / 2);
  return (i) => start + i * gap;
}

/**
 * view = {
 *   list: [{id,v}], doubly,
 *   pos: {id: {x,y}} overrides, states: {id: state},
 *   links: optional explicit [{from,to,kind:"next"|"prev",state}] (null target = null pointer)
 *   ptr: {label: id}, extra: [] additional nodes not in list (e.g. new node)
 * }
 */
function draw(view) {
  const scene = [];
  const { list, doubly } = view;
  const all = [...list, ...(view.extra || [])];
  const xAt = xs(list.length);
  const pos = {};
  list.forEach((n, i) => (pos[n.id] = { x: xAt(i), y: Y }));
  Object.assign(pos, view.pos || {});

  for (const n of all) {
    const p = pos[n.id];
    scene.push({ k: "node", id: n.id, shape: "rect", x: p.x, y: p.y, w: NW, h: NH, label: n.v, state: view.states?.[n.id] });
  }

  let links = view.links;
  if (!links) {
    links = [];
    list.forEach((n, i) => {
      links.push({ from: n.id, to: list[i + 1]?.id ?? null, kind: "next" });
      if (doubly) links.push({ from: n.id, to: list[i - 1]?.id ?? null, kind: "prev" });
    });
  }
  for (const l of links) {
    const a = pos[l.from];
    if (!a) continue;
    const off = doubly ? (l.kind === "next" ? -10 : 10) : 0;
    const dir = l.kind === "next" ? 1 : -1;
    if (l.to == null) {
      if (l.kind === "prev" && !doubly) continue;
      // Short stub to a "null" marker.
      const x1 = a.x + (dir * NW) / 2;
      scene.push({ k: "edge", id: `${l.from}-${l.kind}`, x1, y1: a.y + off, x2: x1 + dir * 22, y2: a.y + off, arrow: true, state: l.state || "muted" });
      scene.push({ k: "text", id: `${l.from}-${l.kind}-null`, x: x1 + dir * 36, y: a.y + off, text: "∅", variant: "muted" });
      continue;
    }
    const b = pos[l.to];
    if (!b) continue;
    const sameRow = Math.abs(a.y - b.y) < 2;
    const x1 = sameRow ? a.x + (Math.sign(b.x - a.x) * NW) / 2 : a.x;
    const y1 = sameRow ? a.y + off : a.y + (Math.sign(b.y - a.y) * NH) / 2;
    const x2 = sameRow ? b.x - (Math.sign(b.x - a.x) * NW) / 2 : b.x + (a.x < b.x ? -NW / 2 : a.x > b.x ? NW / 2 : 0);
    const y2 = sameRow ? b.y + off : b.y;
    scene.push({ k: "edge", id: `${l.from}-${l.kind}`, x1, y1, x2, y2, arrow: true, state: l.state, bend: l.bend || 0 });
  }

  // Pointer labels above (or below) their node, stacked when they share one.
  const stack = {};
  for (const [label, id] of Object.entries(view.ptr || {})) {
    const below = label === "tail" || label === "prev";
    const key = `${id}-${below}`;
    const level = (stack[key] = (stack[key] ?? -1) + 1);
    if (id == null) {
      scene.push({ k: "text", id: `p-${label}`, x: 30, y: below ? Y + 70 : Y - 70, text: `${label} = ∅`, variant: "pointer", anchor: "start", state: "muted" });
      continue;
    }
    const p = pos[id];
    if (!p) continue;
    const dy = below ? 1 : -1;
    const state = label === "head" || label === "tail" ? "path" : label === "cur" ? "active" : "compare";
    scene.push({ k: "edge", id: `p-${label}-arrow`, x1: p.x, y1: p.y + dy * (NH / 2 + 30 + level * 18), x2: p.x, y2: p.y + dy * (NH / 2 + 4), arrow: true, state });
    scene.push({ k: "text", id: `p-${label}`, x: p.x, y: p.y + dy * (NH / 2 + 40 + level * 18), text: label, variant: "pointer", state });
  }
  if (!list.length && !(view.extra || []).length) {
    scene.push({ k: "text", id: "empty", x: W / 2, y: Y, text: "Empty list: head points to nothing", variant: "muted" });
  }
  return scene;
}

const CODE = {
  push_front: ["push_front(x):", "  node = Node(x)", "  node.next = head", "  head = node", "  if tail is null: tail = node"],
  push_back: ["push_back(x):", "  node = Node(x)", "  if head is null: head = tail = node", "  else:", "    tail.next = node", "    tail = node"],
  find: ["find(x):", "  cur = head", "  while cur is not null:", "    if cur.value == x: return cur", "    cur = cur.next", "  return null"],
  delete: [
    "delete(x):",
    "  prev, cur = null, head",
    "  while cur and cur.value != x:",
    "    prev, cur = cur, cur.next",
    "  if cur is null: return",
    "  if prev is null: head = cur.next",
    "  else: prev.next = cur.next",
  ],
  reverse: ["reverse():", "  prev, cur = null, head", "  while cur is not null:", "    nxt = cur.next", "    cur.next = prev", "    prev, cur = cur, nxt", "  head = prev"],
  pop_back: ["pop_back():", "  cur = head", "  while cur.next is not tail:", "    cur = cur.next", "  cur.next = null", "  tail = cur"],
};

const D_POP = {
  pop_back: ["pop_back():", "  node = tail", "  tail = node.prev", "  if tail: tail.next = null", "  else: head = null", "  return node.value"],
};

const D_CODE = {
  ...CODE,
  ...D_POP,
  push_front: ["push_front(x):", "  node = Node(x)", "  node.next = head", "  if head: head.prev = node", "  head = node", "  if tail is null: tail = node"],
  delete: [
    "delete(x):",
    "  cur = find(x)",
    "  if cur is null: return",
    "  if cur.prev: cur.prev.next = cur.next",
    "  else: head = cur.next",
    "  if cur.next: cur.next.prev = cur.prev",
    "  else: tail = cur.prev",
  ],
};

export default {
  title: "Linked list playground",
  size: [W, 300],
  legend: [
    ["active", "current node"],
    ["compare", "being compared"],
    ["new", "new node"],
    ["path", "head / tail"],
  ],
  fields: [{ name: "value", label: "Value", type: "number", value: "7", action: "push_back" }],

  get actions() {
    return [
      { id: "push_front", label: "Push front", primary: true },
      { id: "push_back", label: "Push back" },
      { id: "find", label: "Find" },
      { id: "delete", label: "Delete" },
      { id: "reverse", label: "Reverse" },
      { id: "pop_back", label: "Pop back" },
    ];
  },
  runLabel: "Reset",

  setup(params, options) {
    const doubly = options.variant === "doubly" || params.variant === "doubly";
    const values = parseNumbers(params.start || "3, 8, 5", { limit: MAX });
    const state = { list: values.map(mk), doubly };
    const rec = new Recorder(() => draw({ list: state.list, doubly, ptr: { head: state.list[0]?.id, tail: state.list.at(-1)?.id } }));
    rec.snap(
      doubly
        ? "Each node holds a value and two pointers: <code>next</code> (top arrow) and <code>prev</code> (bottom arrow). The list itself only remembers head and tail."
        : "Each node holds a value and a pointer to the next node. The list itself only remembers where the chain starts (head) and, here, where it ends (tail).",
      { code: "push_front" },
    );
    return { state, frames: rec.frames, code: doubly ? D_CODE : CODE };
  },

  act(id, state, params) {
    const { list, doubly } = state;
    let view = {};
    const rec = new Recorder(() => draw({ list, doubly, ...view, ptr: { head: list[0]?.id, tail: list.at(-1)?.id, ...(view.ptr || {}) } }));
    const snap = (caption, line, code = id) => rec.snap(caption, { code, line, panels: [{ label: "Length", value: list.length }] });
    const value = () => {
      const v = parseNumbers(params.value, { limit: 1 })[0];
      if (v == null) throw inputError("Type a number in the Value box first.");
      return v;
    };
    const xAt = xs(list.length + 1);

    if (id === "push_front") {
      if (list.length >= MAX) throw inputError(`This demo holds up to ${MAX} nodes. Delete or pop one first.`);
      const n = mk(value());
      view = { extra: [n], pos: { [n.id]: { x: xs(list.length)(0), y: Y - 95 } }, states: { [n.id]: "new" }, links: null };
      snap(`Create a new node holding ${n.v}. Nothing points to it yet.`, 2);
      const baseLinks = () => {
        const ls = [];
        list.forEach((m, i) => {
          ls.push({ from: m.id, to: list[i + 1]?.id ?? null, kind: "next" });
          if (doubly) ls.push({ from: m.id, to: list[i - 1]?.id ?? null, kind: "prev" });
        });
        return ls;
      };
      view.links = [...baseLinks(), { from: n.id, to: list[0]?.id ?? null, kind: "next", state: "new" }];
      snap(`Point its <code>next</code> at the current head${list.length ? ` (${list[0].v})` : ", which is null"}. The old list is untouched so far.`, 3);
      if (doubly && list.length) {
        view.links = view.links.map((l) => (l.from === list[0].id && l.kind === "prev" ? { ...l, to: n.id, state: "new" } : l));
        snap(`Point the old head's <code>prev</code> back at the new node.`, 4);
      }
      list.unshift(n);
      view = { states: { [n.id]: "new" } };
      snap(`Move head to the new node. That is the whole operation: a constant number of pointer changes, no matter how long the list is. O(1).`, doubly ? 5 : 4);
      return rec.frames;
    }

    if (id === "push_back") {
      if (list.length >= MAX) throw inputError(`This demo holds up to ${MAX} nodes. Delete or pop one first.`);
      const n = mk(value());
      if (!list.length) {
        list.push(n);
        view = { states: { [n.id]: "new" } };
        snap(`The list was empty, so the new node is both head and tail.`, 3);
        return rec.frames;
      }
      view = { extra: [n], pos: { [n.id]: { x: xAt(list.length), y: Y - 95 } }, states: { [n.id]: "new" } };
      snap(`Create a node holding ${n.v}. Because the list keeps a tail pointer, we can jump straight to the end without walking.`, 2);
      const tail = list.at(-1);
      list.push(n);
      view = { states: { [n.id]: "new", [tail.id]: "active" }, ptr: { tail: tail.id } };
      snap(`Set the old tail's <code>next</code> to the new node${doubly ? ", and the new node's <code>prev</code> to the old tail" : ""}.`, 5);
      view = { states: { [n.id]: "new" } };
      snap(`Move tail to the new node. O(1). Without a tail pointer this would need a walk through all ${list.length - 1} nodes first.`, 6);
      return rec.frames;
    }

    if (id === "find") {
      const v = value();
      view = { ptr: { cur: list[0]?.id ?? null } };
      snap(`Start at head. A linked list has no index, so the only way to reach a node is to follow pointers from the front.`, 2);
      for (let i = 0; i < list.length; i++) {
        view = { ptr: { cur: list[i].id }, states: { [list[i].id]: "compare" } };
        if (list[i].v === v) {
          view.states = { [list[i].id]: "done" };
          snap(`${list[i].v} matches. Found after visiting ${i + 1} node${i ? "s" : ""}. Searching is O(n).`, 4);
          return rec.frames;
        }
        snap(`${list[i].v} is not ${v}. Follow <code>next</code>.`, 5);
      }
      view = { ptr: { cur: null } };
      snap(`Reached the end (null) without finding ${v}. Every node was checked.`, 6);
      return rec.frames;
    }

    if (id === "delete") {
      const v = value();
      let i = 0;
      for (; i < list.length; i++) {
        view = { ptr: { cur: list[i].id, ...(i && !doubly ? { prev: list[i - 1].id } : {}) }, states: { [list[i].id]: "compare" } };
        if (list[i].v === v) break;
        snap(`${list[i].v} is not ${v}. ${doubly ? "Move on." : "Move both prev and cur one step forward."}`, doubly ? 2 : 4);
      }
      if (i === list.length) {
        view = {};
        snap(`${v} is not in the list, so there is nothing to delete.`, doubly ? 3 : 5);
        return rec.frames;
      }
      const target = list[i];
      view.states = { [target.id]: "warn" };
      snap(`Found ${v}. To remove it we never move data, we only reroute the pointers around it.`, doubly ? 3 : 5);
      const before = list[i - 1];
      const after = list[i + 1];
      const links = [];
      list.forEach((m, j) => {
        if (m === target) return;
        const nextId = list[j + 1] === target ? after?.id ?? null : list[j + 1]?.id ?? null;
        links.push({ from: m.id, to: nextId, kind: "next", state: list[j + 1] === target ? "active" : undefined, bend: list[j + 1] === target && after ? -40 : 0 });
        if (doubly) {
          const prevId = list[j - 1] === target ? before?.id ?? null : list[j - 1]?.id ?? null;
          links.push({ from: m.id, to: prevId, kind: "prev", state: list[j - 1] === target ? "active" : undefined, bend: list[j - 1] === target && before ? -40 : 0 });
        }
      });
      view = { links, states: { [target.id]: "warn" }, pos: { [target.id]: { x: xs(list.length)(i), y: Y + 80 } } };
      if (!before) {
        view.ptr = { head: after?.id ?? null };
        snap(`It was the head, so just move head to the next node.`, doubly ? 5 : 6);
      } else {
        snap(
          doubly
            ? `Its neighbors are reachable through its own <code>prev</code> and <code>next</code>, so no search for the previous node is needed. Point ${before.v}.next past it${after ? ` and ${after.v}.prev back past it` : ""}.`
            : `Point the previous node (${before.v}) past it. This is why singly linked deletion needs the <em>previous</em> node: only it holds the pointer to change.`,
          doubly ? 4 : 7,
        );
      }
      list.splice(i, 1);
      view = {};
      snap(`The node is unreachable now and its memory can be freed. The pointer surgery was O(1); finding the node was the O(n) part.`, doubly ? 7 : 7);
      return rec.frames;
    }

    if (id === "reverse") {
      if (list.length < 2) throw inputError("Add at least two nodes to see a reversal.");
      if (doubly) {
        list.reverse();
        view = {};
        snap(`In a doubly linked list, reversing just swaps every node's <code>next</code> and <code>prev</code>, then swaps head and tail. Same O(n) walk.`, null);
        return rec.frames;
      }
      const order = [...list];
      const flipped = new Set();
      const linksFor = () =>
        order.map((m, j) => {
          if (flipped.has(m.id)) return { from: m.id, to: order[j - 1]?.id ?? null, kind: "next", state: "done", bend: 28 };
          return { from: m.id, to: order[j + 1]?.id ?? null, kind: "next" };
        });
      view = { links: linksFor(), ptr: { prev: null, cur: order[0].id } };
      snap(`Walk the list once with three pointers. <code>prev</code> starts at null, <code>cur</code> at head.`, 2);
      for (let j = 0; j < order.length; j++) {
        const nxt = order[j + 1];
        view = { links: linksFor(), ptr: { prev: order[j - 1]?.id ?? null, cur: order[j].id, ...(nxt ? { nxt: nxt.id } : {}) }, states: { [order[j].id]: "active" } };
        snap(`Save <code>nxt</code> = ${nxt ? nxt.v : "null"} first, because we are about to overwrite <code>cur.next</code> and would lose the rest of the list.`, 4);
        flipped.add(order[j].id);
        view = { ...view, links: linksFor() };
        snap(`Flip ${order[j].v}'s arrow to point backwards at ${order[j - 1] ? order[j - 1].v : "null"}.`, 5);
      }
      list.reverse();
      view = {};
      snap(`Head now points at the old last node. Reversed in one pass, O(n) time and O(1) extra space.`, 7);
      return rec.frames;
    }

    if (id === "pop_back") {
      if (!list.length) throw inputError("The list is empty.");
      const tail = list.at(-1);
      if (!doubly) {
        for (let i = 0; i < list.length - 1; i++) {
          view = { ptr: { cur: list[i].id }, states: { [list[i].id]: "compare", [tail.id]: "warn" } };
          snap(
            i === 0
              ? `To remove the tail we must change the <em>second-to-last</em> node's pointer. A singly linked node has no way back, so we walk from the head to find it.`
              : `Is ${list[i].v}.next the tail? Not yet, keep walking.`,
            i === 0 ? 2 : 4,
            "pop_back",
          );
        }
        list.pop();
        view = {};
        snap(`Found it, cut the link and move tail. That walk makes pop_back O(n) in a singly linked list, which is why stacks built on them push and pop at the front.`, 6, "pop_back");
        return rec.frames;
      }
      view = { states: { [tail.id]: "warn" }, ptr: { prev: list.at(-2)?.id ?? null } };
      snap(`The tail knows its predecessor through <code>prev</code>. No walk needed.`, 3, "pop_back");
      list.pop();
      view = {};
      snap(`Clear the new tail's <code>next</code>. Removed ${tail.v} in O(1). This is the main thing the extra pointer buys you.`, 4, "pop_back");
      return rec.frames;
    }
    return [];
  },
};
