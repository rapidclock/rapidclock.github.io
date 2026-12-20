// Shared helpers for binary-tree visualizations (not a visual on its own).
// Nodes are plain objects: { id, v, l, r, ...extra }.
import { layoutBinaryTree, trimLine } from "./engine.js";

let uid = 0;
export const tnode = (v, extra = {}) => ({ id: `t${uid++}`, v, l: null, r: null, ...extra });

/** Build a tree from a level-order list where null means "no node". */
export function fromLevelOrder(values) {
  if (!values.length || values[0] == null) return null;
  const root = tnode(values[0]);
  const queue = [root];
  let i = 1;
  while (queue.length && i < values.length) {
    const n = queue.shift();
    if (i < values.length && values[i] != null) {
      n.l = tnode(values[i]);
      queue.push(n.l);
    }
    i++;
    if (i < values.length && values[i] != null) {
      n.r = tnode(values[i]);
      queue.push(n.r);
    }
    i++;
  }
  return root;
}

export function parseLevelOrder(text, limit = 15) {
  return String(text)
    .split(/[\s,]+/)
    .filter(Boolean)
    .slice(0, limit * 2)
    .map((t) => (/^(null|nil|none|-|_)$/i.test(t) ? null : Number.isFinite(Number(t)) ? Math.round(Number(t)) : null));
}

export function height(n) {
  return n ? 1 + Math.max(height(n.l), height(n.r)) : 0;
}

export function size(n) {
  return n ? 1 + size(n.l) + size(n.r) : 0;
}

export function inorder(n, out = []) {
  if (n) {
    inorder(n.l, out);
    out.push(n);
    inorder(n.r, out);
  }
  return out;
}

/**
 * Scene primitives for a binary tree.
 * opts: { states, subs, notes, edgeStates (keyed by child id), width, top, gap, r, left, nodeState(n) }
 */
export function drawTree(root, opts = {}) {
  const { states = {}, subs = {}, notes = {}, edgeStates = {}, width = 720, top = 40, r = 20, left = 0 } = opts;
  const depth = height(root);
  const gap = opts.gap ?? Math.min(70, depth > 1 ? (opts.maxHeight ?? 280) / (depth - 1) : 70);
  const pos = layoutBinaryTree(root, { children: (n) => [n.l, n.r], key: (n) => n.id, width, top, levelGap: gap, left });
  const scene = [];
  for (const { node, x, y } of pos.values()) {
    for (const c of [node.l, node.r]) {
      if (!c) continue;
      const p = pos.get(c.id);
      scene.push({ k: "edge", id: `te-${c.id}`, ...trimLine(x, y, p.x, p.y, r, r), state: edgeStates[c.id] });
    }
  }
  for (const { node, x, y } of pos.values()) {
    const state = states[node.id] ?? opts.nodeState?.(node);
    scene.push({ k: "node", id: node.id, x, y, r, label: node.v, state, sub: subs[node.id] ?? "", note: notes[node.id] ?? "" });
  }
  return { scene, pos };
}

/** Find the path of nodes from root to the node with value v (BST order). */
export function bstPath(root, v) {
  const path = [];
  let n = root;
  while (n) {
    path.push(n);
    if (v === n.v) break;
    n = v < n.v ? n.l : n.r;
  }
  return path;
}
