// Minimum spanning tree: always the shortest road (Kruskal), or growing from
// one place (Prim). The same map as for Dijkstra.
import { Recorder, trimLine } from "./engine.js";

const W = 760;
const H = 380;
const NODES = { A: [50, 190], B: [160, 80], C: [160, 300], D: [300, 80], E: [300, 300], F: [420, 190], G: [540, 80], H: [540, 300] };
const ROADS = [["A", "B", 4], ["A", "C", 2], ["B", "C", 1], ["B", "D", 5], ["C", "D", 8], ["C", "E", 10], ["D", "E", 2], ["D", "F", 6], ["E", "F", 3], ["D", "G", 7], ["F", "G", 1], ["F", "H", 5], ["E", "H", 9], ["G", "H", 2]];
const CODE = {
  kruskal: ["sort the roads by length", "for each road a – b:", "  same group already?", "    leave it: a circle", "  otherwise:", "    take it", "    join the two groups"],
  prim: ["inside = {start}", "while someone is outside:", "  look at all roads that", "    lead from inside to outside", "  take the shortest", "  its end is now inside"],
};
const byLength = (p, q) => p[2] - q[2] || (p[0] + p[1] < q[0] + q[1] ? -1 : 1);

export default {
  title: "Connect everything with as little as possible",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "looking at"],
    ["path", "chosen"],
    ["compare", "leads outside"],
    ["muted", "left out"],
  ],
  code: CODE,
  runLabel: "Run",
  fields: [
    {
      name: "method",
      label: "Method",
      type: "select",
      value: "kruskal",
      options: [
        { value: "kruskal", label: "Shortest road first (Kruskal)" },
        { value: "prim", label: "Grow from one place (Prim)" },
      ],
    },
    { name: "start", label: "Start, for Prim", type: "select", value: "A", options: Object.keys(NODES).map((n) => ({ value: n, label: n })) },
  ],

  setup(params) {
    const method = params.method === "prim" ? "prim" : "kruskal";
    const states = {};
    const chosen = [];
    const group = Object.fromEntries(Object.keys(NODES).map((n) => [n, n]));
    const order = [...ROADS].sort(byLength);
    const id = (r) => r[0] + r[1];
    const total = () => chosen.reduce((s, r) => s + r[2], 0);
    const rec = new Recorder(({ now = null, inside = null, out = [] } = {}) => {
      const scene = [];
      const stateOf = (r) => (now === r ? "active" : out.includes(r) ? "compare" : states[id(r)]);
      for (const r of ROADS) {
        const [x1, y1] = NODES[r[0]];
        const [x2, y2] = NODES[r[1]];
        scene.push({ k: "edge", id: id(r), ...trimLine(x1, y1, x2, y2, 22, 22), label: String(r[2]), state: stateOf(r) });
      }
      for (const [n, [x, y]] of Object.entries(NODES)) {
        const isIn = inside ? inside.has(n) : false;
        scene.push({ k: "node", id: n, x, y, r: 21, label: n, state: isIn ? "done" : now && (now[0] === n || now[1] === n) ? "active" : undefined });
        if (method === "kruskal") scene.push({ k: "text", id: `g${n}`, x, y: y < 100 ? y - 29 : y + 36, text: `group ${group[n]}`, anchor: "middle", variant: "muted" });
      }
      const shown = method === "kruskal" ? order : [...out].sort(byLength);
      scene.push({ k: "text", id: "lt", x: 615, y: 24, text: method === "kruskal" ? "sorted by length" : "roads to the outside", anchor: "start", variant: "muted" });
      shown.forEach((r, i) => scene.push({ k: "node", id: `l${id(r)}`, shape: "rect", x: 665, y: 48 + i * 23, w: 90, h: 19, label: `${r[0]}–${r[1]}: ${r[2]}`, state: stateOf(r) }));
      return scene;
    });
    const snap = (text, line, o = {}) => rec.snap(text, { code: method, line, panels: [{ label: "Roads chosen", value: chosen.length }, { label: "Total", value: `${total()} km` }], ...o });

    if (method === "kruskal") {
      snap("Eight villages. Which roads do you build, so that all are connected, and with as few kilometres as possible? Sort all 14 by length. At the start, each village is a group of its own.", 1);
      for (const r of order) {
        const [a, b, w] = r;
        if (chosen.length === 7) break;
        if (group[a] === group[b]) {
          states[id(r)] = "muted";
          snap(`${a}–${b}, ${w} km. Both belong to group ${group[a]}, so there is a way between them already. The road would only close a circle. Leave it.`, 4, { now: r });
        } else {
          const [keep, gone] = [group[a], group[b]].sort();
          chosen.push(r);
          states[id(r)] = "path";
          for (const n of Object.keys(group)) if (group[n] === gone) group[n] = keep;
          snap(`${a}–${b}, ${w} km. Two different groups. Nothing shorter can join them, so take it. Now they are one group.`, 6, { now: r });
        }
      }
      for (const r of order) states[id(r)] ??= "muted";
      snap(`Seven roads connect eight villages: ${total()} km, and not 65. The rest does not have to be looked at.`, 7);
    } else {
      const start = NODES[params.start] ? params.start : "A";
      const inside = new Set([start]);
      const outward = () => ROADS.filter((r) => inside.has(r[0]) !== inside.has(r[1]));
      snap(`Begin with ${start}. The network grows from here, one village at a time.`, 1, { inside: new Set(inside), out: outward() });
      while (inside.size < 8) {
        const out = outward();
        const best = [...out].sort(byLength)[0];
        const there = inside.has(best[0]) ? best[1] : best[0];
        snap(`${out.length} road${out.length === 1 ? " leads" : "s lead"} from inside to outside. The shortest one is ${best[0]}–${best[1]} with ${best[2]} km. Whatever else happens, somebody has to cross this border.`, 5, { inside: new Set(inside), out, now: best });
        chosen.push(best);
        states[id(best)] = "path";
        inside.add(there);
        snap(`Take it. ${there} is inside now.`, 6, { inside: new Set(inside), out: outward() });
      }
      for (const r of ROADS) states[id(r)] ??= "muted";
      snap(`All eight are inside: ${total()} km. It is the same total from wherever you begin.`, 2, { inside });
    }
    return { state: { total: total(), roads: chosen.map(id).sort() }, frames: rec.frames };
  },
};
