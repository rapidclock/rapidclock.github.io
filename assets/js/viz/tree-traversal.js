// Pre-, in-, post- and level-order traversal of a binary tree you can edit.
import { Recorder, inputError } from "./engine.js";
import { fromLevelOrder, parseLevelOrder, drawTree, size } from "./tree-common.js";

const CODE = {
  pre: ["preorder(node):", "  if node is null: return", "  visit(node)", "  preorder(node.left)", "  preorder(node.right)"],
  in: ["inorder(node):", "  if node is null: return", "  inorder(node.left)", "  visit(node)", "  inorder(node.right)"],
  post: ["postorder(node):", "  if node is null: return", "  postorder(node.left)", "  postorder(node.right)", "  visit(node)"],
  level: ["level_order(root):", "  queue = [root]", "  while queue is not empty:", "    node = queue.pop_front()", "    visit(node)", "    if node.left: queue.push(node.left)", "    if node.right: queue.push(node.right)"],
};

const NAMES = { pre: "Pre-order", in: "In-order", post: "Post-order", level: "Level-order" };

export default {
  title: "Tree traversal",
  size: [720, 330],
  legend: [
    ["active", "current call"],
    ["path", "on the call stack"],
    ["done", "visited"],
  ],
  code: CODE,
  fields: [
    {
      name: "order",
      label: "Order",
      type: "select",
      value: "in",
      options: [
        { value: "pre", label: "Pre-order (node, left, right)" },
        { value: "in", label: "In-order (left, node, right)" },
        { value: "post", label: "Post-order (left, right, node)" },
        { value: "level", label: "Level-order (breadth-first)" },
      ],
    },
    { name: "tree", label: "Tree (level order, null for gaps)", value: "8, 4, 12, 2, 6, 10, 14, 1, null, 5, 7", size: 30 },
  ],
  runLabel: "Run",

  setup(params) {
    const values = parseLevelOrder(params.tree || "8, 4, 12, 2, 6, 10, 14, 1, null, 5, 7");
    const root = fromLevelOrder(values);
    if (!root) throw inputError("Type at least one value, for example 8, 4, 12.");
    if (size(root) > 15) throw inputError("Keep the tree to 15 nodes or fewer so it fits.");
    const order = CODE[params.order] ? params.order : "in";
    const states = {};
    const subs = {};
    const out = [];
    const stack = [];
    const rec = new Recorder(() => drawTree(root, { states, subs, top: 36 }).scene);
    const panels = () => [
      order === "level"
        ? { label: "Queue", items: stack.map((n) => ({ text: n.v, state: "new" })), empty: "empty" }
        : { label: "Call stack", items: stack.map((n, i) => ({ text: n.v, state: i === stack.length - 1 ? "active" : undefined })), empty: "empty" },
      { label: "Output", items: out.map((v) => ({ text: v, state: "done" })), empty: "none yet" },
    ];
    const snap = (c, line) => rec.snap(c, { code: order, line, panels: panels() });
    const visit = (n) => {
      out.push(n.v);
      states[n.id] = "done";
      subs[n.id] = `#${out.length}`;
    };

    if (order === "level") {
      stack.push(root);
      snap("Level-order uses a queue instead of recursion: it reads the tree top to bottom, left to right, like lines of text.", 2);
      while (stack.length) {
        const n = stack.shift();
        states[n.id] = "active";
        snap(`Take ${n.v} from the front of the queue.`, 4);
        visit(n);
        if (n.l) stack.push(n.l);
        if (n.r) stack.push(n.r);
        snap(`Visit ${n.v}, then queue its children${n.l || n.r ? ` (${[n.l, n.r].filter(Boolean).map((c) => c.v).join(", ")})` : " (none)"}.`, 6);
      }
      snap(`Done: ${out.join(", ")}. This is the same idea as breadth-first search on a graph.`, null);
      return { frames: rec.frames, code: CODE };
    }

    const lines = { pre: [3, 4, 5], in: [4, 3, 5], post: [5, 3, 4] }[order]; // visit, left, right
    snap(`${NAMES[order]} traversal. Every node is handled by the same three steps; only the moment we "visit" it changes.`, 1);
    const go = (n, from) => {
      if (!n) return;
      stack.push(n);
      states[n.id] = "active";
      for (const s of stack.slice(0, -1)) if (states[s.id] !== "done") states[s.id] = "path";
      snap(`Call on ${n.v}${from ? `, the ${from} child` : ", the root"}.`, 2);
      const steps = order === "pre" ? ["visit", "l", "r"] : order === "in" ? ["l", "visit", "r"] : ["l", "r", "visit"];
      for (const step of steps) {
        if (step === "visit") {
          visit(n);
          states[n.id] = "done";
          snap(`Visit ${n.v}. Output so far: ${out.join(", ")}.`, lines[0]);
        } else {
          const child = step === "l" ? n.l : n.r;
          if (!child) {
            if (states[n.id] !== "done") states[n.id] = "active";
            snap(`${n.v} has no ${step === "l" ? "left" : "right"} child. That call returns immediately.`, step === "l" ? lines[1] : lines[2]);
            continue;
          }
          if (states[n.id] !== "done") states[n.id] = "path";
          go(child, step === "l" ? "left" : "right");
          if (states[n.id] !== "done") states[n.id] = "active";
        }
      }
      stack.pop();
      if (stack.length) snap(`Finished ${n.v}. Return to ${stack[stack.length - 1].v}.`, null);
    };
    go(root, null);
    const note = {
      pre: "Parents come before their children, so this order is how you copy or serialize a tree.",
      in: "On a binary search tree this is sorted order.",
      post: "Children come before their parents, so this order is how you delete a tree or total up sizes.",
    }[order];
    snap(`Done: ${out.join(", ")}. ${note}`, null);
    return { frames: rec.frames, code: CODE };
  },
};
