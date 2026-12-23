// Aho-Corasick: a trie of all words, the ways back between its nodes, and one
// walk through the text that finds every word.
import { Recorder, cellRow, pointer, trimLine, inputError } from "./engine.js";
import { newNode, insertWord, kidsOf, eachNode, parseWords, layoutTrie, drawTrie } from "./trie-core.js";

const W = 760;
const H = 500;
const R = 17;

const CODE = {
  links: ["connect():", "  line = children of the root", "  for node in line:", "    for letter, child in node:", "      n = back[node]", "      while n has no letter:", "        n = back[n]", "      back[child] = n's child", "      line.append(child)"],
  search: ["find_all(text):", "  node = root", "  for letter in text:", "    while no way for letter:", "      node = back[node]", "    node = node's child", "    report the words", "    that end here"],
};

const spell = (n) => {
  let s = "";
  for (; n.parent; n = n.parent) s = n.ch + s;
  return s;
};
const say = (n) => (n.parent ? `"${spell(n)}"` : "the root");

/** Nodes level by level, without the root. */
function byLevel(root) {
  const line = [...kidsOf(root)];
  for (let i = 0; i < line.length; i++) line.push(...kidsOf(line[i]));
  return line;
}

/** The step of the algorithm: follow the ways back until `ch` fits. */
export function step(root, node, ch) {
  while (node !== root && !node.kids.has(ch)) node = node.back;
  return node.kids.get(ch) ?? root;
}

/** Sets `back` on every node at once, and `also`: the next word end on the way back. */
export function connect(root) {
  root.back = root;
  root.also = null;
  for (const n of byLevel(root)) {
    n.back = n.parent === root ? root : step(root, n.parent.back, n.ch);
    n.also = n.back.word != null ? n.back : (n.back.also ?? null);
  }
}

/** Every word that ends at this node, longest first. */
export function endingAt(node) {
  const out = [];
  for (let n = node.word != null ? node : node.also; n; n = n.also) out.push(n);
  return out;
}

function painter(root, { text = "" } = {}) {
  const depth = Math.max(...byLevel(root).map((n) => n.depth), 1);
  const top = 168;
  const pos = layoutTrie(root, { width: W, top, gap: Math.min(78, (H - top - 40) / depth) });
  return ({ states = {}, edges = {}, back = {}, at = null, letters = {} } = {}) => {
    const scene = [];
    eachNode(root, (n) => {
      if (!n.back || n.back === root || n === root) return;
      const a = pos.get(n.id);
      const b = pos.get(n.back.id);
      const s = back[n.id];
      const bend = Math.min(46, 14 + Math.hypot(a.x - b.x, a.y - b.y) * 0.12);
      scene.push({ k: "edge", id: `b-${n.id}`, ...trimLine(a.x, a.y, b.x, b.y, R + 2, R + 5), arrow: true, bend: a.x < b.x ? -bend : bend, state: s ?? "warn" });
    });
    scene.push(...drawTrie(root, pos, { states, edgeStates: edges, r: R, subs: { [root.id]: "root" } }));
    if (text) {
      const size = Math.min(34, Math.floor((W - 60) / text.length) - 4);
      const row = cellRow([...text], { id: "t", x: (W - text.length * (size + 4)) / 2, y: 76, size, gap: 4, states: letters });
      scene.push(...row.prims);
      if (at != null) scene.push(...pointer("at", "read", (W - text.length * (size + 4)) / 2 + at * (size + 4) + size / 2, 76 - size / 2, { state: "active" }));
    }
    return scene;
  };
}

function parse(params) {
  const words = parseWords(params.words, { limit: 7, maxLen: 6 });
  if (!words.length) throw inputError("Type a few words made of the letters a to z.");
  const text = String(params.text ?? "").toLowerCase().replace(/[^a-z]/g, "").slice(0, 18);
  if (!text) throw inputError("Type a text made of the letters a to z.");
  const root = newNode();
  words.forEach((w) => insertWord(root, w));
  let nodes = -1;
  eachNode(root, () => nodes++);
  if (nodes > 24) throw inputError("That is too many letters for this drawing. Use fewer or shorter words.");
  return { root, words, text };
}

export default {
  title: "Aho-Corasick: many words, one walk",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "where we are"],
    ["compare", "trying here"],
    ["warn", "way back"],
    ["done", "end of a word (dot)"],
  ],
  code: CODE,
  runLabel: "Start",
  fields: [
    { name: "words", label: "Words", value: "he, she, his, hers", size: 24, keep: true, action: "view" },
    { name: "text", label: "Text", value: "ushers", size: 16, keep: true, action: "view" },
  ],
  actions: [
    { id: "links", label: "Find the ways back", primary: true },
    { id: "search", label: "Search the text" },
  ],

  setup(params) {
    const state = parse(params);
    const rec = new Recorder((view) => painter(state.root, { text: state.text })(view));
    rec.snap("A trie of all the words. A dot marks the end of a word. What is missing is an answer to the question: where do we go on when the next letter does not fit?", { code: "links" });
    return { state, frames: rec.frames };
  },

  act(id, state, params) {
    Object.assign(state, parse(params));
    const { root, words, text } = state;
    const rec = new Recorder((view) => painter(root, { text })(view));

    if (id === "view") {
      rec.snap("A trie of all the words. Now find the ways back, or search the text.", { code: "links" });
      return rec.frames;
    }

    if (id === "links") {
      root.back = root;
      const kids = kidsOf(root);
      kids.forEach((n) => (n.back = root));
      rec.snap(`First the nodes with one letter: ${kids.map(say).join(", ")}. Their only way back is the root. To keep the picture clear, ways to the root are not drawn.`, {
        code: "links",
        line: 2,
        states: Object.fromEntries(kids.map((n) => [n.id, "done"])),
      });
      for (const n of byLevel(root)) {
        if (n.parent === root) continue;
        const start = n.parent.back;
        let m = start;
        rec.snap(`Where does ${say(n)} lead back to? Its parent ${say(n.parent)} leads back to ${say(m)}. Is there a way on from there with "${n.ch}"?`, {
          code: "links",
          line: 5,
          states: { [n.id]: "active", [n.parent.id]: "path", [m.id]: "compare" },
          back: { [n.parent.id]: "compare" },
        });
        while (m !== root && !m.kids.has(n.ch)) {
          const from = m;
          m = m.back;
          rec.snap(`No "${n.ch}" below ${say(from)}. Follow its own way back, to ${say(m)}.`, {
            code: "links",
            line: 7,
            states: { [n.id]: "active", [m.id]: "compare" },
            back: { [from.id]: "compare" },
          });
        }
        n.back = m.kids.get(n.ch) ?? root;
        n.also = n.back.word != null ? n.back : (n.back.also ?? null);
        rec.snap(
          n.back === root
            ? `No word begins with "${n.ch}" either, so ${say(n)} leads back to the root.`
            : `Yes: ${say(n.back)}. The end of "${spell(n)}" is the beginning of another word, so draw the way back.${n.back.word != null ? ` And "${n.back.word}" is a whole word. Whoever stands at "${spell(n)}" has found it as well.` : ""}`,
          { code: "links", line: 8, states: { [n.id]: "active", [n.back.id]: n.back === root ? "compare" : "done" }, back: { [n.id]: "active" } },
        );
      }
      rec.snap("Finished. Every node knows its way back, and the text has not been touched yet.", { code: "links", line: 9 });
      return rec.frames;
    }

    // search
    connect(root);
    const found = [];
    let node = root;
    let backs = 0;
    const naive = words.reduce((sum, w) => {
      for (let s = 0; s + w.length <= text.length; s++) for (let k = 0; k < w.length; k++) { sum++; if (text[s + k] !== w[k]) break; }
      return sum;
    }, 0);
    const letters = {};
    const panels = (i) => [
      { label: "Found", value: found.length ? found.join(", ") : "nothing yet" },
      { label: "Letters read", value: i },
      { label: "Ways back taken", value: backs },
      { label: "Comparisons, word by word", value: naive },
    ];
    const pathOf = (n) => {
      const states = {};
      const edges = {};
      for (let p = n; p; p = p.parent) {
        states[p.id] = "path";
        if (p.parent) edges[p.id] = "path";
      }
      return { states, edges };
    };
    rec.snap(`Start at the root and read "${text}" from left to right. Each letter is read exactly once.`, { code: "search", line: 2, states: { [root.id]: "active" }, at: 0, panels: panels(0) });
    for (let i = 0; i < text.length; i++) {
      const ch = text[i];
      const mark = (s) => Object.fromEntries([...text].map((_, k) => [k, k === i ? "active" : k < i && k >= i - s.depth ? "path" : undefined]));
      while (node !== root && !node.kids.has(ch)) {
        const from = node;
        node = node.back;
        backs++;
        const p = pathOf(node);
        rec.snap(`After ${say(from)} there is no "${ch}". Take the way back to ${say(node)}. ${node === root ? "Nothing of what we have read can still be a beginning." : `The last ${node.depth} letter${node.depth === 1 ? "" : "s"} still count.`}`, {
          code: "search",
          line: 5,
          ...p,
          states: { ...p.states, [from.id]: "compare", [node.id]: "active" },
          back: { [from.id]: "active" },
          letters: { ...mark(node), ...letters },
          at: i,
          panels: panels(i),
        });
      }
      const next = node.kids.get(ch) ?? root;
      const ends = endingAt(next);
      ends.forEach((n) => found.push(`${n.word} at ${i + 1 - n.word.length}`));
      const p = pathOf(next);
      const st = { ...p.states, [next.id]: "active" };
      const bk = {};
      ends.forEach((n) => (st[n.id] = "done"));
      for (let n = next; ends.some((e) => e !== next) && n !== root && n !== ends[ends.length - 1]; n = n.back) bk[n.id] = "done";
      const lit = { ...mark(next) };
      if (ends.length) for (let k = i + 1 - ends[0].word.length; k <= i; k++) lit[k] = "done";
      rec.snap(
        (next === root ? `No word begins with "${ch}". Stay at the root.` : `Read "${ch}" and go to ${say(next)}.`) +
          (ends.length ? ` Found: ${ends.map((n) => `"${n.word}"`).join(" and ")}.${ends.some((e) => e !== next) ? " The shorter one comes from following the ways back." : ""}` : ""),
        { code: "search", line: ends.length ? 7 : 6, ...p, states: st, back: bk, letters: lit, at: i, panels: panels(i + 1) },
      );
      node = next;
    }
    rec.snap(`${text.length} letters read, ${backs} way${backs === 1 ? "" : "s"} back taken, and all ${words.length} words searched for at once. ${found.length ? `Found: ${found.join(", ")}.` : "None of them is in the text."}`, { code: "search", panels: panels(text.length) });
    return rec.frames;
  },
};
