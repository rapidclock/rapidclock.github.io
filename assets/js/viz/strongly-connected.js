// Strongly connected components: with two walks (Kosaraju) or with one (Tarjan).
import { Recorder, trimLine } from "./engine.js";

const W = 760;
const H = 420;
const NODES = { A: [80, 90], B: [220, 60], C: [180, 190], D: [340, 180], E: [480, 90], F: [500, 240], G: [330, 320], H: [150, 320], I: [660, 240] };
const EDGES = ["AB", "BC", "CA", "CD", "DE", "EF", "FD", "GF", "GH", "HG", "FI"];
const COLOURS = ["done", "path", "new", "warn"];
const CODE = {
  two: ["walk through the graph,", "  write down each place", "  when it is finished", "# then a second time:", "turn all arrows round", "for each, the last one first:", "  all new ones it reaches", "    are its group"],
  one: ["visit(here):", "  number = highest = next", "  put here on the stack", "  for each arrow to there:", "    new? visit(there)", "    on the stack? highest =", "      the smaller of both", "  highest is my own number?", "    all above me: my group"],
};

export default {
  title: "Who can reach each other?",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "here now"],
    ["compare", "being visited"],
    ["done", "first group, each further one in its own colour"],
  ],
  code: CODE,
  runLabel: "Run",
  fields: [
    {
      name: "method",
      label: "Method",
      type: "select",
      value: "two",
      options: [
        { value: "two", label: "Two walks (Kosaraju)" },
        { value: "one", label: "One walk (Tarjan)" },
      ],
    },
  ],

  setup(params) {
    const one = params.method === "one";
    const next = Object.fromEntries(Object.keys(NODES).map((n) => [n, []]));
    const back = Object.fromEntries(Object.keys(NODES).map((n) => [n, []]));
    for (const [a, b] of EDGES) {
      next[a].push(b);
      back[b].push(a);
    }
    const states = {};
    const subs = {};
    let list = [];
    let turned = false;
    const found = [];
    const rec = new Recorder(({ now = null, edge = null } = {}) => {
      const scene = [];
      for (const [a, b] of EDGES) {
        const [p, q] = turned ? [b, a] : [a, b];
        const [x1, y1] = NODES[p];
        const [x2, y2] = NODES[q];
        const pair = EDGES.includes(b + a);
        const same = found.some((g) => g.includes(a) && g.includes(b));
        scene.push({ k: "edge", id: a + b, ...trimLine(x1, y1, x2, y2, 23, 26), arrow: true, bend: pair ? 22 : 0, state: edge === p + q ? "active" : same ? "path" : undefined });
      }
      for (const [n, [x, y]] of Object.entries(NODES)) scene.push({ k: "node", id: n, x, y, r: 21, label: n, state: n === now ? "active" : states[n] });
      for (const [n, text] of Object.entries(subs)) scene.push({ k: "text", id: `s${n}`, x: NODES[n][0], y: NODES[n][1] + (NODES[n][1] < 100 ? -29 : 37), text, anchor: "middle", variant: "muted" });
      scene.push({ k: "text", id: "lt", x: 40, y: 392, text: one ? "stack" : "finished", anchor: "start", variant: "muted" });
      list.forEach((n, i) => scene.push({ k: "node", id: `l${n}`, shape: "rect", x: 130 + i * 40, y: 390, w: 34, h: 28, label: n, state: states[n] === "compare" ? undefined : states[n] }));
      return scene;
    });
    const snap = (text, line, o = {}) => rec.snap(text, { code: one ? "one" : "two", line, panels: [{ label: "Groups", value: found.length ? found.map((g) => g.join("")).join(" ") : "none yet" }], ...o });
    const names = (g) => (g.length === 1 ? `${g[0]} is a group on its own` : `${g.slice(0, -1).join(", ")} and ${g.at(-1)} are a group`);
    const close = (group) => {
      group.sort();
      const colour = COLOURS[found.length % COLOURS.length];
      found.push(group);
      for (const n of group) states[n] = colour;
    };

    if (!one) {
      snap("The arrows are one-way streets. Which places can all reach each other, there and back?", 1);
      const visit = (n) => {
        states[n] = "compare";
        snap(`Visit ${n}.`, 1, { now: n });
        for (const m of next[n]) if (!states[m]) visit(m);
        list.push(n);
        states[n] = "muted";
        snap(`Nothing new can be reached from ${n} any more. It is finished, so write it down.`, 3, { now: n });
      };
      for (const n of Object.keys(NODES)) if (!states[n]) visit(n);
      snap(`Whoever was finished last, ${list.at(-1)}, stands at the end. No arrow leads into its group from a group that is still to come.`, 3);
      turned = true;
      for (const n of Object.keys(NODES)) delete states[n];
      snap("Now turn all arrows round. Those that can reach each other still can. But between the groups, all ways lead in the other direction.", 5);
      for (const n of [...list].reverse()) {
        if (states[n]) continue;
        const group = [];
        const collect = (m, via) => {
          group.push(m);
          states[m] = "compare";
          snap(via ? `${m} can be reached from ${via}. It belongs to the group.` : `${m} is the last one that has no group yet. Which new places does it reach?`, via ? 7 : 6, { now: m, edge: via ? via + m : null });
          for (const o of back[m]) if (!states[o]) collect(o, m);
        };
        collect(n, null);
        close(group);
        snap(`Nothing else that is new. ${names(group)}.`, 8);
      }
      turned = false;
    } else {
      snap("The arrows are one-way streets. Each place gets a number when it is discovered. How far up can one get back from it?", 1);
      const number = {};
      const highest = {};
      const label = (n) => (subs[n] = `${number[n]} | ${highest[n]}`);
      const visit = (n) => {
        number[n] = highest[n] = Object.keys(number).length;
        label(n);
        list.push(n);
        states[n] = "compare";
        snap(`Visit ${n}. It gets number ${number[n]}, and that is also the highest place that it can reach so far.`, 2, { now: n });
        for (const m of next[n]) {
          if (number[m] === undefined) {
            visit(m);
            if (highest[m] < highest[n]) {
              highest[n] = highest[m];
              label(n);
              snap(`Back in ${n}. From ${m}, one gets up to number ${highest[m]}. So one does from ${n}, too.`, 5, { now: n, edge: n + m });
            }
          } else if (list.includes(m)) {
            const better = number[m] < highest[n];
            highest[n] = Math.min(highest[n], number[m]);
            label(n);
            snap(`${n} → ${m} leads back up to number ${number[m]}.${better ? "" : " No news."}`, 7, { now: n, edge: n + m });
          } else {
            snap(`${n} → ${m}: the group of ${m} is complete already. No way leads back from there. Ignore it.`, 6, { now: n, edge: n + m });
          }
        }
        if (highest[n] === number[n]) {
          const at = list.indexOf(n);
          const group = list.slice(at);
          list = list.slice(0, at);
          close(group);
          snap(`From ${n}, nobody gets further up than ${n} itself. So a group ends here: ${names(group)}.`, 9, { now: n });
        }
      };
      for (const n of Object.keys(NODES)) if (number[n] === undefined) visit(n);
    }
    snap(`${found.length} groups: ${found.map((g) => g.join("")).join(", ")}. Seen from far away, each group is a single place, and then there are no circles any more.`, one ? 9 : 8);
    return { state: { groups: found.map((g) => g.join("")) }, frames: rec.frames };
  },
};
