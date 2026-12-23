// Shared helpers for tries (not a visual on its own). A node is a plain
// object: { id, ch, parent, kids: Map(letter -> node), word }.
import { trimLine } from "./engine.js";

let uid = 0;
export const newNode = (ch = "", parent = null) => ({ id: `tr${uid++}`, ch, parent, kids: new Map(), word: null, depth: parent ? parent.depth + 1 : 0 });

/** Children in alphabetical order, so the drawing is stable. */
export const kidsOf = (n) => [...n.kids.values()].sort((a, b) => (a.ch < b.ch ? -1 : 1));

export function eachNode(root, fn) {
  fn(root);
  kidsOf(root).forEach((k) => eachNode(k, fn));
}

export function insertWord(root, word) {
  let n = root;
  for (const ch of word) {
    if (!n.kids.has(ch)) n.kids.set(ch, newNode(ch, n));
    n = n.kids.get(ch);
  }
  n.word = word;
  return n;
}

export function parseWords(text, { limit = 9, maxLen = 7 } = {}) {
  const words = String(text)
    .toLowerCase()
    .split(/[^a-z]+/)
    .filter(Boolean)
    .map((w) => w.slice(0, maxLen));
  return [...new Set(words)].slice(0, limit);
}

/** Leaves get equal slots; every parent sits over the middle of its children. */
export function layoutTrie(root, { width = 720, top = 40, gap = 62, left = 0 } = {}) {
  const pos = new Map();
  let leaves = 0;
  const count = (n) => (n.kids.size ? kidsOf(n).forEach(count) : leaves++);
  count(root);
  const slot = width / Math.max(leaves, 1);
  let next = 0;
  const place = (n, depth) => {
    const kids = kidsOf(n).map((k) => place(k, depth + 1));
    const x = kids.length ? (kids[0] + kids[kids.length - 1]) / 2 : left + slot * (next++ + 0.5);
    pos.set(n.id, { node: n, x, y: top + depth * gap });
    return x;
  };
  place(root, 0);
  return pos;
}

/** Scene for a trie. A teal ring dot under a node marks the end of a word. */
export function drawTrie(root, pos, { states = {}, edgeStates = {}, r = 17, subs = {} } = {}) {
  const scene = [];
  for (const { node, x, y } of pos.values()) {
    if (node.parent) {
      const p = pos.get(node.parent.id);
      scene.push({ k: "edge", id: `e-${node.id}`, ...trimLine(p.x, p.y, x, y, r, r), state: edgeStates[node.id] });
    }
    scene.push({ k: "node", id: node.id, x, y, r, label: node.parent ? node.ch : "", state: states[node.id], sub: subs[node.id] ?? "", subPos: "right" });
    if (node.word != null) scene.push({ k: "dot", id: `end-${node.id}`, x: x + r * 0.72, y: y + r * 0.72, r: 5, state: "done" });
  }
  return scene;
}
