// Small networks with something moving through them. The stories are data, in
// net-scenes*.js: a map (nodes, links, boxes) and a list of steps. Each step may
// move packets, show the packet's layers, show one device's table, and
// change how a device or a cable looks. Things can stay hidden until a step shows them.
import { Recorder, trimLine } from "./engine.js";
import { SCENES as WIRES } from "./net-scenes.js";
import { MACHINES } from "./net-scenes-machines.js";
import { ATTACKS } from "./net-scenes-attacks.js";
import { DIAGNOSIS } from "./net-scenes-diagnosis.js";
import { SERVICES } from "./net-scenes-services.js";
import { CLOUDS } from "./net-scenes-cloud.js";

const SCENES = { ...WIRES, ...MACHINES, ...ATTACKS, ...DIAGNOSIS, ...SERVICES, ...CLOUDS };
const W = 780;

const key = (a, b) => [a, b].sort().join("~");

function drawLayers(layers, y) {
  if (!layers?.length) return [];
  const out = [{ k: "text", id: "lay-t", x: 18, y: y - 14, text: "The packet, outermost part first", anchor: "start", size: 13, variant: "title" }];
  const wide = layers.map(([n, v]) => Math.max(String(n).length * 6.6, String(v ?? "").length * 7.6) + 18);
  const total = wide.reduce((a, b) => a + b, 0) + (layers.length - 1) * 6;
  const fit = Math.min(1, (W - 36) / total);
  let x = 18;
  layers.forEach(([name, value, state], i) => {
    const w = wide[i] * fit;
    out.push(
      { k: "box", id: `lay-${i}`, x, y, w, h: 42, state, variant: state ? undefined : "outline" },
      { k: "text", id: `lay-n${i}`, x: x + 9, y: y + 12, text: name, anchor: "start", size: 11 * Math.max(0.85, fit), variant: "muted" },
      { k: "text", id: `lay-v${i}`, x: x + 9, y: y + 29, text: value ?? "", anchor: "start", size: 12.5 * Math.max(0.8, fit), variant: "mono" },
    );
    x += w + 6 * fit;
  });
  return out;
}

function drawTable(table, y) {
  if (!table) return [];
  const cols = table.cols || (table.rows.some((r) => String(r[0]).length > 44) ? 1 : 2);
  const out = [{ k: "text", id: "tab-t", x: 18, y: y - 8, text: table.title, anchor: "start", size: 13, variant: "title" }];
  table.rows.forEach(([text, state], i) => out.push({
    k: "text", id: `tab-${i}`, x: 18 + (i % cols) * (W / 2 - 10), y: y + 14 + Math.floor(i / cols) * 21,
    text, anchor: "start", size: 13, variant: "mono", state: state === true ? "active" : state || undefined,
  }));
  return out;
}

function draw(s, v) {
  const out = [];
  for (const [i, { needs, ...b }] of (s.boxes || []).entries()) if (!v.hidden.has(needs)) out.push({ k: "box", id: `box-${i}`, variant: "outline", ...b });
  const moving = new Set((v.step?.move || []).map(([a, b]) => key(a, b)));
  s.links.forEach(([a, b, label]) => {
    if (v.hidden.has(a) || v.hidden.has(b)) return;
    const A = s.nodes[a];
    const B = s.nodes[b];
    const id = key(a, b);
    const st = v.links[id];
    out.push({
      k: "edge", id: `ln-${id}`, ...trimLine(A.x, A.y, B.x, B.y, 20, 20), label,
      state: st || (moving.has(id) ? "active" : v.trail.has(id) ? "path" : undefined), dashed: st === "warn" || st === "muted",
    });
  });
  for (const [id, n] of Object.entries(s.nodes)) {
    if (v.hidden.has(id)) continue;
    const round = n.shape === "circle";
    const w = n.w || Math.max(58, String(n.label ?? id).length * 8.2 + 18);
    out.push({
      k: "node", id, x: n.x, y: n.y, shape: round ? "circle" : "rect", r: n.r || Math.max(25, String(n.label ?? id).length * 4.3 + 6), w, h: n.h || 32, label: n.label ?? id,
      sub: v.subs[id] ?? n.sub, state: v.marks[id] || (v.step?.at === id ? v.step.state || "active" : undefined),
    });
  }
  // There and back in one step: the packets on the same cable stand one below the other.
  const crowd = {};
  for (const [a, b] of v.step?.move || []) crowd[key(a, b)] = (crowd[key(a, b)] || 0) + 1;
  const placed = {};
  (v.step?.move || []).forEach(([a, b, label, state], i) => {
    const nth = (placed[key(a, b)] = (placed[key(a, b)] ?? -1) + 1);
    const shift = (nth - (crowd[key(a, b)] - 1) / 2) * 23;
    const A = s.nodes[a];
    const B = s.nodes[b];
    const f = state === "warn" ? 0.45 : 0.5;
    const text = String(label ?? "");
    out.push({ k: "node", id: `tok${i}`, shape: "rect", x: A.x + (B.x - A.x) * f, y: A.y + (B.y - A.y) * f + shift, w: Math.max(34, text.length * 7.2 + 12), h: 20, label: text, state: state || "compare" });
  });
  out.push(...drawLayers(v.step?.layers ?? v.layers, s.layersY ?? 280));
  out.push(...drawTable(v.step?.table ?? v.table, s.tableY ?? (s.hasLayers ? 352 : 286)));
  return out;
}

function heightOf(list) {
  let h = 200;
  for (const s of list) {
    const bottom = Math.max(...Object.values(s.nodes).map((n) => n.y + 46), ...(s.boxes || []).map((b) => b.y + b.h + 12));
    s.hasLayers = s.steps.some((x) => x.layers);
    const rows = Math.max(0, ...s.steps.map((x) => (x.table ? Math.ceil(x.table.rows.length / (x.table.cols || (x.table.rows.some((r) => String(r[0]).length > 44) ? 1 : 2))) : 0)));
    s.layersY = bottom + 24;
    s.tableY = s.hasLayers ? bottom + 98 : bottom + 22;
    h = Math.max(h, rows ? s.tableY + rows * 21 + 14 : s.hasLayers ? s.layersY + 54 : bottom);
  }
  return h;
}

const pick = (group) => Object.entries(SCENES).filter(([, s]) => !group || s.group === group);

export default {
  title: "Follow the packet",
  size: [W, 420],
  layout: "wide",
  legend: [["active", "at work"], ["compare", "a packet"], ["path", "already used"], ["warn", "stopped, or broken"]],
  fields: [{ name: "scene", label: "Story", type: "select", value: "", options: [] }],
  configure(params) {
    const all = pick(params.group);
    return {
      size: [W, heightOf(all.map(([, s]) => s))],
      legend: all[0][1].legend || this.legend,
      fields: [{ name: "scene", label: "Story", type: "select", value: params.scene || all[0][0], options: all.map(([value, s]) => ({ value, label: s.label })) }],
    };
  },
  setup(params) {
    const s = SCENES[params.scene] || pick(params.group)[0][1];
    const v = { step: null, trail: new Set(), marks: {}, links: {}, subs: {}, layers: null, table: null, hidden: new Set(s.hide) };
    const rec = new Recorder(() => draw(s, v));
    rec.snap(s.intro);
    for (const step of s.steps) {
      v.step = step;
      if (step.clear) v.trail.clear();
      for (const id of step.show || []) v.hidden.delete(id);
      Object.assign(v.marks, step.mark || {});
      Object.assign(v.subs, step.subs || {});
      for (const [id, st] of Object.entries(step.link || {})) v.links[key(...id.split("~"))] = st;
      if (step.layers) v.layers = step.layers;
      if (step.table) v.table = step.table;
      rec.snap(step.say, { panels: step.note ? [{ label: step.note[0], value: step.note[1], state: step.note[2] }] : undefined });
      for (const [a, b] of step.move || []) v.trail.add(key(a, b));
    }
    return { state: {}, frames: rec.frames };
  },
};
