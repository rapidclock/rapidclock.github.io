// Trie playground: insert, search, prefix listing and deletion on words the
// reader types.
import { Recorder, inputError } from "./engine.js";
import { newNode, insertWord, kidsOf, eachNode, parseWords, layoutTrie, drawTrie } from "./trie-core.js";

const W = 720;
const H = 430;

const CODE = {
  insert: ["insert(word):", "  node = root", "  for letter in word:", "    if no child for letter:", "      create one", "    node = that child", "  mark node as a word end"],
  search: ["contains(word):", "  node = root", "  for letter in word:", "    if no child for letter:", "      return false", "    node = that child", "  return node is a word end"],
  prefix: ["complete(prefix):", "  node = walk(prefix)", "  if we fell off: return []", "  for every node below:", "    if it is a word end:", "      add its word"],
  delete: ["delete(word):", "  node = walk(word)", "  unmark node", "  while node has no children", "      and is not a word end:", "    remove node", "    node = its parent"],
};

const counts = (root) => {
  let nodes = -1; // the root holds no letter
  let words = 0;
  let letters = 0;
  eachNode(root, (n) => {
    nodes++;
    if (n.word != null) {
      words++;
      letters += n.word.length;
    }
  });
  return [
    { label: "Words", value: words },
    { label: "Letters in them", value: letters },
    { label: "Letters stored", value: nodes },
  ];
};

function painter(root) {
  return ({ states = {}, edges = {}, title = "" } = {}) => {
    const depth = Math.max(...[...layoutTrie(root).values()].map((p) => p.node.depth), 1);
    const pos = layoutTrie(root, { width: W, top: 62, gap: Math.min(64, 340 / depth) });
    const scene = drawTrie(root, pos, { states, edgeStates: edges });
    if (title) scene.push({ k: "text", id: "title", x: 18, y: 24, text: title, anchor: "start", variant: "title", size: 16 });
    return scene;
  };
}

/** Walk down `word`, recording a frame per letter. Returns the last node, or null. */
function walk(root, word, snap, code, line) {
  let n = root;
  const states = { [root.id]: "path" };
  const edges = {};
  for (let i = 0; i < word.length; i++) {
    const next = n.kids.get(word[i]);
    if (!next) {
      snap(`After "${word.slice(0, i)}" there is no branch for "${word[i]}". The walk falls off the tree, so nothing here starts with "${word.slice(0, i + 1)}".`, {
        code,
        line: line + 1,
        view: { states: { ...states, [n.id]: "warn" }, edges, title: word },
      });
      return null;
    }
    n = next;
    states[n.id] = "active";
    edges[n.id] = "active";
    snap(`Follow "${word[i]}". This node stands for everything read so far: "${word.slice(0, i + 1)}".`, { code, line: line + 2, view: { states: { ...states }, edges: { ...edges }, title: word } });
    states[n.id] = "path";
    edges[n.id] = "path";
  }
  return n;
}

export default {
  title: "Trie playground",
  size: [W, H],
  legend: [
    ["active", "reading this letter"],
    ["path", "already matched"],
    ["done", "end of a word (dot)"],
    ["new", "just created"],
  ],
  code: CODE,
  runLabel: "Build",
  fields: [
    { name: "words", label: "Words", value: "car, card, care, cat, do, dog", size: 26 },
    { name: "word", label: "Word or prefix", value: "care", size: 9, action: "search" },
  ],
  actions: [
    { id: "search", label: "Search", primary: true },
    { id: "prefix", label: "List prefix" },
    { id: "insert", label: "Insert" },
    { id: "delete", label: "Delete" },
  ],

  setup(params) {
    const words = parseWords(params.words);
    if (!words.length) throw inputError("Type a few words made of the letters a to z.");
    const root = newNode();
    words.forEach((w) => insertWord(root, w));
    const rec = new Recorder(({ view } = {}) => painter(root)(view));
    rec.snap("Each path down from the empty root spells a beginning. A dot marks a node where a whole word ends. Words that begin the same way share the same nodes.", { code: "search", panels: counts(root) });
    return { state: { root }, frames: rec.frames };
  },

  act(id, state, params) {
    const { root } = state;
    const word = parseWords(params.word, { limit: 1 })[0];
    if (!word) throw inputError("Type a word made of the letters a to z.");
    const rec = new Recorder(({ view } = {}) => painter(root)(view));
    const snap = (caption, o = {}) => rec.snap(caption, { panels: counts(root), ...o });

    if (id === "search" || id === "prefix") {
      const isPrefix = id === "prefix";
      snap(`Start at the root and read "${word}" one letter at a time.`, { code: id, line: 2, view: { states: { [root.id]: "active" }, title: word } });
      const n = walk(root, word, snap, isPrefix ? "prefix" : "search", isPrefix ? 1 : 3);
      if (!n) return rec.frames;
      const path = {};
      const edges = {};
      for (let p = n; p; p = p.parent) {
        path[p.id] = "path";
        if (p.parent) edges[p.id] = "path";
      }
      if (!isPrefix) {
        snap(
          n.word != null
            ? `Every letter had a branch and this node is marked, so "${word}" is in the set. That took ${word.length} steps, however many words are stored.`
            : `Every letter had a branch, but this node has no mark. "${word}" is only the beginning of other words, so the answer is no.`,
          { code: "search", line: 7, view: { states: { ...path, [n.id]: n.word != null ? "done" : "warn" }, edges, title: word } },
        );
        return rec.frames;
      }
      const found = [];
      eachNode(n, (m) => {
        const st = { ...path };
        eachNode(n, (q) => {
          if (q !== n) edges[q.id] = "path";
        });
        if (m.word != null) found.push(m);
        found.forEach((f) => (st[f.id] = "done"));
        st[m.id] = m.word != null ? "done" : "active";
        snap(m.word != null ? `"${m.word}" ends here. Collected so far: ${found.map((f) => f.word).join(", ")}.` : `"${prefixOf(m)}" is not a word itself. Keep going down.`, {
          code: "prefix",
          line: m.word != null ? 6 : 4,
          view: { states: st, edges, title: `${word}…` },
        });
      });
      return rec.frames;
    }

    if (id === "insert") {
      let total = 0;
      eachNode(root, () => total++);
      if (total > 26) throw inputError("This drawing is full. Delete a word, or build a new set.");
      let n = root;
      const states = { [root.id]: "path" };
      const edges = {};
      snap(`Insert "${word}". Walk down as if searching, and create whatever is missing.`, { code: "insert", line: 2, view: { states: { [root.id]: "active" }, title: word } });
      let made = 0;
      for (let i = 0; i < word.length; i++) {
        const had = n.kids.has(word[i]);
        if (!had) {
          n.kids.set(word[i], newNode(word[i], n));
          made++;
        }
        n = n.kids.get(word[i]);
        states[n.id] = had ? "active" : "new";
        edges[n.id] = had ? "path" : "new";
        snap(had ? `"${word.slice(0, i + 1)}" is already there, so share it.` : `No branch for "${word[i]}" yet, so create one.`, { code: "insert", line: had ? 6 : 5, view: { states: { ...states }, edges: { ...edges }, title: word } });
        states[n.id] = had ? "path" : "new";
      }
      const before = n.word != null;
      n.word = word;
      snap(before ? `"${word}" was already in the set, so nothing changed.` : `Mark this node as the end of a word. "${word}" cost ${made} new node${made === 1 ? "" : "s"}; the other ${word.length - made} letters were shared.`, {
        code: "insert",
        line: 7,
        view: { states: { ...states, [n.id]: "done" }, edges, title: word },
      });
      return rec.frames;
    }

    if (id === "delete") {
      snap(`Delete "${word}". First find it.`, { code: "delete", line: 1, view: { states: { [root.id]: "active" }, title: word } });
      let n = walk(root, word, snap, "delete", 0);
      if (!n) return rec.frames;
      if (n.word == null) {
        snap(`"${word}" is a beginning of other words, not a word in the set. There is nothing to delete.`, { code: "delete", line: 2, view: { states: { [n.id]: "warn" }, title: word } });
        return rec.frames;
      }
      n.word = null;
      snap(`Take away the mark. "${word}" is no longer a word.`, { code: "delete", line: 3, view: { states: { [n.id]: "active" }, title: word } });
      while (n.parent && !n.kids.size && n.word == null) {
        const gone = n;
        n = n.parent;
        n.kids.delete(gone.ch);
        snap(`Nothing passes through "${gone.ch}" any more, so remove it and look at its parent.`, { code: "delete", line: 6, view: { states: { [n.id]: "active" }, title: word } });
      }
      snap(
        !n.parent ? "Nothing else shared those letters, so the whole branch is gone." : n.word != null ? `Stop: "${n.word}" ends here and is still a word.` : `Stop: other words still pass through "${prefixOf(n)}" (${kidsOf(n).map((k) => prefixOf(k)).join(", ")}).`,
        { code: "delete", line: 4, view: { states: { [n.id]: "done" }, title: word } },
      );
      return rec.frames;
    }
    return [];
  },
};

function prefixOf(n) {
  let s = "";
  for (let p = n; p.parent; p = p.parent) s = p.ch + s;
  return s;
}
