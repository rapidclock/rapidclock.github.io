// Asking the children: how a recursive function works its way over a tree.
// Each node waits for two answers, combines them, and hands up one.
import { Recorder, inputError } from "./engine.js";
import { fromLevelOrder, parseLevelOrder, drawTree, size } from "./tree-common.js";

const TASKS = {
  total: {
    label: "Total size",
    empty: 0,
    code: ["total(node):", "  if there is no node: return 0", "  a = total(node.left)", "  b = total(node.right)", "  return node.size + a + b"],
    join: (n, a, b) => ({ up: n.v + a + b, text: `${n.v} + ${a} + ${b} = ${n.v + a + b}` }),
    end: (up) => `The whole tree adds up to ${up}. Every node was asked once.`,
  },
  height: {
    label: "Height",
    empty: 0,
    code: ["height(node):", "  if there is no node: return 0", "  a = height(node.left)", "  b = height(node.right)", "  return 1 + max(a, b)"],
    join: (n, a, b) => ({ up: 1 + Math.max(a, b), text: `1 + the larger of ${a} and ${b} = ${1 + Math.max(a, b)}` }),
    end: (up) => `The longest way down has ${up} nodes.`,
  },
  walk: {
    label: "Longest walk",
    empty: 0,
    code: ["reach(node):", "  if there is no node: return 0", "  a = reach(node.left)", "  b = reach(node.right)", "  best = max(best, a + 1 + b)", "  return 1 + max(a, b)"],
    join: (n, a, b) => ({ up: 1 + Math.max(a, b), best: a + 1 + b, text: `A walk that turns round here has ${a} + 1 + ${b} = ${a + 1 + b} nodes. A parent can only continue one side, so hand up 1 + ${Math.max(a, b)} = ${1 + Math.max(a, b)}` }),
    end: (up, best) => `The longest walk has ${best} nodes. The top was told ${up}, which is a different thing: the longest way <em>down</em>.`,
  },
};

const CODE = Object.fromEntries(Object.entries(TASKS).map(([k, t]) => [k, t.code]));

export default {
  title: "Ask the children",
  size: [480, 330],
  legend: [
    ["active", "working now"],
    ["path", "waiting for an answer"],
    ["done", "answer handed up"],
  ],
  code: CODE,
  fields: [
    {
      name: "task",
      label: "Question",
      type: "select",
      value: "total",
      options: Object.entries(TASKS).map(([value, t]) => ({ value, label: t.label })),
    },
    { name: "tree", label: "Tree (row by row, null for gaps)", value: "2, 5, 1, 3, 4, null, null, null, null, null, 6", size: 30 },
  ],
  runLabel: "Run",

  setup(params) {
    const root = fromLevelOrder(parseLevelOrder(params.tree || ""));
    if (!root) throw inputError("Type at least one number, for example 2, 5, 1.");
    if (size(root) > 13) throw inputError("Keep the tree to 13 nodes or fewer so it fits.");
    const code = TASKS[params.task] ? params.task : "total";
    const task = TASKS[code];
    const states = {};
    const subs = {};
    const calls = [];
    let best = 0;
    const rec = new Recorder(() => drawTree(root, { states, subs, top: 40, width: 480 }).scene);
    const snap = (c, line) =>
      rec.snap(c, {
        code,
        line,
        panels: [
          { label: "Waiting", items: calls.map((n, i) => ({ text: String(n.v), state: i === calls.length - 1 ? "active" : "path" })), empty: "nobody" },
          ...(code === "walk" ? [{ label: "Best so far", value: best }] : []),
        ],
      });

    const ask = (n) => {
      calls.push(n);
      states[n.id] = "active";
      snap(calls.length === 1 ? `Ask the top node. It cannot answer yet, so it asks its children first.` : `${n.v} is asked. It asks its own children before it answers.`, 3);
      const answers = [];
      for (const side of ["l", "r"]) {
        if (n[side]) {
          states[n.id] = "path";
          answers.push(ask(n[side]));
          states[n.id] = "active";
        } else answers.push(task.empty);
      }
      const [a, b] = answers;
      const { up, text, best: here } = task.join(n, a, b);
      if (here) best = Math.max(best, here);
      states[n.id] = "done";
      subs[n.id] = `→ ${up}`;
      const leaf = !n.l && !n.r;
      snap(`${leaf ? `${n.v} has no children, so both answers are ${task.empty}. ` : `Both answers are in. `}${text}.`, task.code.length);
      calls.pop();
      return up;
    };
    const up = ask(root);
    snap(task.end(up, best), null);
    return { frames: rec.frames };
  },
};
