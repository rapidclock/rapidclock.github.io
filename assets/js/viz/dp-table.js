// One dynamic program, filled in two ways: by a loop, field after field, or by
// asking the question at the top and writing every answer down. The problems
// themselves are in dp-problems.js. Pick one with problem="bag".
import { Recorder, trimLine } from "./engine.js";
import { PROBLEMS } from "./dp-problems.js";

const W = 760;

const problemOf = (params) => PROBLEMS[params.problem] || PROBLEMS.bag;
const key = ([r, c]) => `${r}-${c}`;

export default {
  title: "Fill the table",
  size: [W, 360],
  layout: "wide",
  legend: [
    ["active", "this question"],
    ["path", "the better choice"],
    ["compare", "other choice, or waiting"],
    ["done", "the best way"],
  ],
  code: { loop: ["loop"], ask: ["ask"] },
  runLabel: "Run",
  fields: [],

  configure(params) {
    const p = problemOf(params);
    const how = {
      name: "how",
      label: "Fill it",
      type: "select",
      value: Object.keys(p.orders)[0],
      options: [...Object.entries(p.orders).map(([value, o]) => ({ value, label: o.label })), { value: "ask", label: "By asking (recursive)" }],
    };
    // setup only gets the fields, so it has to be told which problem this is.
    return { setup: (values) => play(p, values), title: p.title, size: [W, p.height], fields: [how, ...p.fields], code: { ...Object.fromEntries(Object.entries(p.orders).map(([k, o]) => [k, o.code])), ask: p.ask.code } };
  },

  setup(params) {
    return play(problemOf(params), params);
  },
};

function play(p, params) {
  const t = p.build(params);
  const how = params.how === "ask" || p.orders[params.how] ? params.how : Object.keys(p.orders)[0];
  const at = how === "ask" ? p.ask.at : p.orders[how].at;

  const nr = t.rows.length;
  const nc = t.cols.length;
  const top = t.under ? 74 : 56;
  const labels = t.left ?? 110;
  const cw = Math.min(t.maxW ?? 62, (W - labels - 16) / nc);
  // A narrow table stands in the middle, with its row labels.
  const left = labels + Math.max(0, (W - labels - 16 - cw * nc) / 2 - labels / 4);
  const ch = Math.min(52, (p.height - top - 14) / nr);
  const X = (c) => left + (c + 0.5) * cw;
  const Y = (r) => top + (r + 0.5) * ch;
  const flat = nr === 1;
  const exists = t.exists || (() => true);
  const fmt = t.fmt || ((v) => (v === Infinity || v === -Infinity ? "–" : String(v)));

  const value = new Map();
  const chosen = new Map();
  const waiting = [];
  let shown = {};
  let arrows = [];
  let back = {};

  const rec = new Recorder(() => {
    const scene = [];
    if (t.corner) scene.push({ k: "text", id: "corner", x: left - 10, y: top - (t.under ? 28 : 12), text: t.corner, anchor: "end", variant: "muted", size: 13 });
    t.cols.forEach((label, c) => {
      scene.push({ k: "text", id: `col${c}`, x: X(c), y: top - (t.under ? 28 : 12), text: String(label), anchor: "middle", variant: "muted", size: 14 });
      if (t.under) scene.push({ k: "text", id: `und${c}`, x: X(c), y: top - 10, text: String(t.under[c] ?? ""), anchor: "middle", size: 14 });
    });
    if (t.under) scene.push({ k: "text", id: "underlabel", x: left - 10, y: top - 10, text: t.underLabel || "", anchor: "end", size: 13 });
    t.rows.forEach((label, r) => scene.push({ k: "text", id: `row${r}`, x: left - 10, y: Y(r) + 5, text: String(label), anchor: "end", variant: "muted", size: 14 }));
    for (let r = 0; r < nr; r++) {
      for (let c = 0; c < nc; c++) {
        if (!exists(r, c)) continue;
        const id = `${r}-${c}`;
        const v = value.get(id);
        const state = shown[id] || back[id] || (waiting.includes(id) ? "compare" : undefined);
        scene.push({ k: "node", id: `f${id}`, shape: "rect", x: X(c), y: Y(r), w: cw - 10, h: ch - (flat ? 6 : 14), label: v === undefined ? (waiting.includes(id) ? "?" : "") : fmt(v), state });
      }
    }
    arrows.forEach(({ from, to, best }, i) => {
      if (flat) {
        const x1 = X(from[1]);
        const x2 = X(to[1]);
        const y = Y(0) + ch / 2;
        const deep = y + 16 + Math.min(70, Math.abs(x2 - x1) * 0.32);
        const points = [];
        for (let k = 0; k <= 12; k++) {
          const u = k / 12;
          points.push([x1 + (x2 - x1) * u, y + (deep - y) * 4 * u * (1 - u) + 2]);
        }
        scene.push({ k: "path", id: `a${i}`, points, arrow: true, width: best ? 3 : 1.6, dashed: !best, state: best ? "path" : "compare" });
      } else {
        const { x1, y1, x2, y2 } = trimLine(X(from[1]), Y(from[0]), X(to[1]), Y(to[0]), ch / 2 - 7, ch / 2 - 6);
        scene.push({ k: "edge", id: `a${i}`, x1, y1, x2, y2, arrow: true, dashed: !best, state: best ? "path" : "compare" });
      }
    });
    return scene;
  });
  const total = t.order(how === "ask" ? Object.keys(p.orders)[0] : how).length;
  const snap = (text, line) =>
    rec.snap(text, {
      line,
      code: how,
      panels: [
        { label: "Answers written down", value: `${value.size} of ${total}` },
        ...(how === "ask" ? [{ label: "Questions waiting", value: waiting.length }] : []),
      ],
    });

  // Work out one field. Everything it needs is there already.
  const work = (r, c, line, intro) => {
    const id = `${r}-${c}`;
    const base = t.base(r, c);
    if (base) {
      value.set(id, base.v);
      shown = { [id]: "active" };
      arrows = [];
      snap(`${intro}${base.text}`, line.base);
      return;
    }
    const ways = t.ways(r, c);
    const results = ways.map((w) => w.join(...w.from.map((f) => value.get(key(f)))));
    const v = t.pick(results);
    const best = t.adds ? -1 : results.indexOf(v);
    value.set(id, v);
    if (best >= 0) chosen.set(id, ways[best]);
    shown = { [id]: "active" };
    ways.forEach((w, i) => w.from.forEach((f) => (shown[key(f)] = i === best || t.adds ? "path" : "compare")));
    shown[id] = "active";
    arrows = ways.flatMap((w, i) => w.from.map((f) => ({ from: f, to: [r, c], best: i === best || Boolean(t.adds) })));
    snap(`${intro}${ways.map((w, i) => w.say(results[i], ...w.from.map((f) => fmt(value.get(key(f)))))).join(" ")} ${t.decide(v, results, ways[best])}`, line.write);
  };

  if (how === "ask") {
    const ask = (r, c, first) => {
      const id = `${r}-${c}`;
      if (value.has(id)) {
        shown = { [id]: "path" };
        arrows = [];
        snap(`${t.question(r, c)} That is written down already: ${fmt(value.get(id))}. Nobody has to work it out again.`, at.known);
        return;
      }
      if (!t.base(r, c)) {
        const needs = t.ways(r, c).flatMap((w) => w.from);
        waiting.push(id);
        shown = { [id]: "active" };
        arrows = needs.map((f) => ({ from: f, to: [r, c], best: false }));
        snap(`${first ? "The question we really have: " : ""}${t.question(r, c)} ${needs.length > 1 ? `That needs ${needs.length} other answers first.` : "That needs one other answer first."}`, at.look);
        needs.forEach(([a, b]) => ask(a, b, false));
        waiting.pop();
        work(r, c, at, waiting.length ? "Now the answers are there. " : "");
      } else work(r, c, at, "");
    };
    t.first.forEach(([r, c], i) => ask(r, c, i === 0));
  } else {
    snap(p.orders[how].intro, at.start ?? 1);
    t.order(how).forEach(([r, c]) => work(r, c, at, ""));
  }

  // The answer, and the way back.
  arrows = [];
  shown = {};
  let end = t.first[0];
  if (t.first.length > 1) {
    const all = t.first.map((f) => value.get(key(f)));
    end = t.first[all.indexOf(t.pick(all))];
  }
  back = { [key(end)]: "done" };
  const unused = total - value.size;
  snap(`${t.answer(value.get(key(end)), end)}${how === "ask" && unused > 0 ? ` ${unused} of the ${total} fields are still empty: nobody ever asked for them.` : ""}`, at.end);
  if (!t.adds && t.back) {
    const names = [];
    const queue = [end];
    while (queue.length) {
      const at0 = queue.pop();
      back[key(at0)] = "done";
      const w = chosen.get(key(at0));
      if (!w) continue;
      if (w.name) names.push(w.name);
      queue.push(...[...w.from].reverse());
    }
    snap(t.back(names), at.end);
  }
  return { state: {}, frames: rec.frames };
}
