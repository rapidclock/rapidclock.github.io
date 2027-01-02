// TrueTime and hybrid logical clocks. In TrueTime mode a timestamp is an
// interval [earliest, latest]; commit wait holds the reply until the
// interval has passed, which keeps timestamp order equal to real order. In
// HLC mode a fast node and a slow node exchange messages and the slow node's
// logical part jumps to keep up, by the rules on "Hybrid Clocks and TrueTime".
import { Recorder, inputError } from "./engine.js";

const W = 700;
const H = 340;
const T0 = 10; // true time (ms) at which T1 commits
const X0 = 90;
const XW = 580;
const SPAN = 40;

const CODE = {
  tt: ["t = TT.now().latest", "commit with timestamp t", "if commit wait:", "  wait until TT.now().earliest > t", "reply to client"],
  hlc: ["send or local event:", "  l2 = max(l, physical)", "  c = c+1 if l2 == l else 0; l = l2", "receive(ml, mc):", "  l2 = max(l, ml, physical)", "  c from the larger of l, ml", "  l = l2"],
};

const sx = (t) => X0 + (t / SPAN) * XW;

function newState(params) {
  const eps = Math.max(1, Math.min(10, Number(params.uncertainty) || 7));
  const err = Math.max(0, Math.min(eps, Number(params.error) || 0));
  return {
    mode: params.mode === "hlc" ? "hlc" : "tt",
    wait: params.commit_wait === "on",
    eps,
    err,
    errClamped: (Number(params.error) || 0) > eps,
    t1: null,
    t2: null,
    // HLC
    now: 100,
    nodes: { fast: { skew: 20, l: 0, c: 0 }, slow: { skew: 0, l: 0, c: 0 } },
    token: null,
    hlcLog: [],
  };
}

function drawTT(s) {
  const scene = [];
  scene.push({ k: "edge", id: "axis", x1: X0, y1: 290, x2: X0 + XW, y2: 290, arrow: true, state: "muted" });
  scene.push({ k: "text", id: "axis-label", x: X0 + XW, y: 326, text: "true time (ms)", anchor: "end", variant: "muted", size: 12 });
  for (let t = 0; t <= SPAN; t += 10) scene.push({ k: "text", id: `tick${t}`, x: sx(t), y: 304, text: String(t), size: 11, variant: "muted" });
  for (const [row, y, label, dy] of [["dc1", 110, "data centre 1", -42], ["dc2", 215, `data centre 2 (clock ${s.err} ms behind)`, 42]]) {
    scene.push({ k: "edge", id: `row-${row}`, x1: X0, y1: y, x2: X0 + XW, y2: y, state: "muted" });
    scene.push({ k: "text", id: `rowl-${row}`, x: X0, y: y + dy, text: label, anchor: "start", variant: "title", size: 13 });
  }
  const bad = s.t1 && s.t2 && s.t2.ts < s.t1.ts;
  for (const [tx, y] of [[s.t1, 110], [s.t2, 215]]) {
    if (!tx) continue;
    scene.push({ k: "box", id: `band-${tx.name}`, x: sx(tx.lo), y: y - 14, w: sx(tx.hi) - sx(tx.lo), h: 28, state: "path" });
    scene.push({ k: "edge", id: `ts-${tx.name}`, x1: sx(tx.ts), y1: y - 24, x2: sx(tx.ts), y2: y + 24, state: bad ? "warn" : "active" });
    scene.push({ k: "text", id: `tsl-${tx.name}`, x: sx(tx.ts) + (tx.ts > 36 ? -10 : 10), y: y - 20, text: `${tx.name} = ${tx.ts.toFixed(1)}`, anchor: tx.ts > 36 ? "end" : "start", size: 12, variant: "mono", state: bad ? "warn" : "active" });
    scene.push({ k: "node", id: `start-${tx.name}`, x: sx(tx.start), y, r: 5, label: "", state: "compare" });
    if (tx.waitTo > tx.start) scene.push({ k: "box", id: `wait-${tx.name}`, x: sx(tx.start), y: y + 18, w: sx(tx.waitTo) - sx(tx.start), h: 14, hatched: true, label: "", state: "active" });
    if (tx.reply != null) scene.push({ k: "text", id: `reply-${tx.name}`, x: sx(tx.reply) + 5, y: y + 46, text: "reply ▲", anchor: "end", size: 11, state: "done" });
  }
  if (s.t1 && s.t2) scene.push({ k: "edge", id: "causal", x1: sx(s.t1.reply), y1: 128, x2: sx(s.t2.start), y2: 207, arrow: true, dashed: true, state: "done" });
  return scene;
}

function drawHLC(s) {
  const scene = [];
  const pos = { fast: { x: 170, y: 150 }, slow: { x: 530, y: 150 } };
  for (const k of ["fast", "slow"]) {
    const n = s.nodes[k];
    const pt = s.now + n.skew;
    scene.push({ k: "node", id: `n-${k}`, shape: "rect", x: pos[k].x, y: pos[k].y, w: 200, h: 96, label: `l = ${n.l}  c = ${n.c}`, sub: `physical clock ${pt} ms`, note: k === "fast" ? "fast node (20 ms ahead)" : "slow node", state: s.flash === k ? "new" : k === "fast" ? "active" : "path" });
  }
  if (s.token) scene.push({ k: "node", id: `tok${s.token.n}`, shape: "rect", x: s.token.x, y: 150, w: 110, h: 26, label: `(l=${s.token.l}, c=${s.token.c})`, state: "compare" });
  s.hlcLog.slice(-3).forEach((line, i) => scene.push({ k: "text", id: `log${s.hlcLog.length - Math.min(3, s.hlcLog.length) + i}`, x: 350, y: 270 + i * 20, text: line, size: 12, variant: "mono" }));
  return scene;
}

function panels(s) {
  if (s.mode === "hlc") {
    const n = s.nodes.slow;
    return [{ label: "Slow node: l minus its physical clock", value: `${n.l - (s.now + n.skew)} ms`, state: n.l > s.now + n.skew ? "warn" : undefined }];
  }
  return [
    { label: "T1 timestamp", value: s.t1 ? s.t1.ts.toFixed(1) : "-" },
    { label: "T2 timestamp", value: s.t2 ? s.t2.ts.toFixed(1) : "-", state: s.t1 && s.t2 ? (s.t2.ts < s.t1.ts ? "warn" : "done") : undefined },
    { label: "Commit wait", value: s.wait ? `${(2 * s.eps).toFixed(0)} ms` : "off" },
  ];
}

function hlcEvent(s, k, received) {
  const n = s.nodes[k];
  const pt = s.now + n.skew;
  const old = { l: n.l, c: n.c };
  let why;
  if (!received) {
    const l2 = Math.max(n.l, pt);
    if (l2 === n.l) {
      n.c += 1;
      why = `its physical clock (${pt}) is behind l (${n.l}), so l stays and c counts up to ${n.c}`;
    } else {
      n.c = 0;
      why = `its physical clock (${pt}) is ahead of l, so l takes the physical time and c resets to 0`;
    }
    n.l = l2;
    return why;
  }
  const { l: ml, c: mc } = received;
  const l2 = Math.max(n.l, ml, pt);
  if (l2 === n.l && l2 === ml) {
    n.c = Math.max(n.c, mc) + 1;
    why = `its own l and the message's l are equal and largest, so c becomes the larger c plus one`;
  } else if (l2 === ml) {
    n.c = mc + 1;
    why = `the message's l (${ml}) is larger than its own l (${old.l}) and its physical clock (${pt}), so l jumps to ${ml} and c becomes the sender's plus one, ${mc + 1}`;
  } else if (l2 === n.l) {
    n.c += 1;
    why = `its own l is the largest, so l stays and c counts up`;
  } else {
    n.c = 0;
    why = `its physical clock (${pt}) is the largest, so l takes it and c resets to 0`;
  }
  n.l = l2;
  return why;
}

let tokens = 0;

export default {
  title: "TrueTime intervals and hybrid clocks",
  size: [W, H],
  layout: "wide",
  legend: [
    ["path", "uncertainty band"],
    ["active", "chosen timestamp"],
    ["warn", "out of order"],
    ["compare", "message"],
  ],
  code: CODE,
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "tt", options: [{ value: "tt", label: "TrueTime" }, { value: "hlc", label: "HLC" }] },
    { name: "commit_wait", label: "Commit wait", type: "select", value: "off", options: [{ value: "off", label: "Off" }, { value: "on", label: "On" }] },
    { name: "uncertainty", label: "Uncertainty (ms)", type: "range", min: 1, max: 10, step: 1, value: 7 },
    { name: "error", label: "DC 2 clock behind (ms)", type: "range", min: 0, max: 10, step: 1, value: 3 },
  ],
  actions: [
    { id: "t1", label: "Run T1", primary: true, when: { mode: "tt" } },
    { id: "t2", label: "Run T2", when: { mode: "tt" } },
    { id: "lf", label: "Local event on fast", primary: true, when: { mode: "hlc" } },
    { id: "ls", label: "Local event on slow", when: { mode: "hlc" } },
    { id: "fs", label: "Send fast to slow", when: { mode: "hlc" } },
    { id: "sf", label: "Send slow to fast", when: { mode: "hlc" } },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => (s.mode === "hlc" ? drawHLC(s) : drawTT(s)));
    if (s.mode === "hlc") {
      rec.snap("Two nodes with hybrid logical clocks. The fast node's physical clock is 20 ms ahead. Send a message from fast to slow and watch the slow node's l jump.", { code: "hlc", panels: panels(s) });
    } else {
      rec.snap(`Each clock is right to within ±${s.eps} ms. Data centre 2's clock is actually ${s.err} ms behind${s.errClamped ? " (limited to the uncertainty)" : ""}. Run T1, then T2, which starts after T1 has replied.`, { code: "tt", panels: panels(s) });
    }
    return { state: s, frames: rec.frames, code: CODE };
  },

  act(id, s) {
    const rec = new Recorder(() => (s.mode === "hlc" ? drawHLC(s) : drawTT(s)));
    if (s.mode === "tt") {
      if (id === "t1") {
        if (s.t1) throw inputError("T1 has already run. Run T2, or Reset.");
        const ts = T0 + s.eps;
        s.t1 = { name: "T1", start: T0, lo: T0 - s.eps, hi: T0 + s.eps, ts, waitTo: T0, reply: null };
        rec.snap(`T1 asks TrueTime for the time and gets the interval [${(T0 - s.eps).toFixed(0)}, ${(T0 + s.eps).toFixed(0)}]. It takes the latest edge, ${ts}, as its timestamp: the true time cannot be later than that.`, { code: "tt", line: 1, panels: panels(s) });
        if (s.wait) {
          s.t1.waitTo = T0 + 2 * s.eps;
          s.t1.reply = s.t1.waitTo;
          rec.snap(`Commit wait: T1 holds its reply until even the earliest possible true time is past ${ts}. That takes ${2 * s.eps} ms. When the client hears back, timestamp ${ts} is certainly in the past everywhere.`, { code: "tt", line: 4, panels: panels(s) });
        } else {
          s.t1.reply = T0;
          rec.snap(`No commit wait: T1 replies at once, at true time ${T0}, with a timestamp ${s.eps} ms in the future.`, { code: "tt", line: 5, panels: panels(s) });
        }
        return rec.frames;
      }
      if (id === "t2") {
        if (!s.t1) throw inputError("Run T1 first. T2 starts only after T1 has replied.");
        if (s.t2) throw inputError("Both transactions have run. Press Reset to try other settings.");
        const start = s.t1.reply + 0.5;
        const c = start - s.err;
        const ts = c + s.eps;
        s.t2 = { name: "T2", start, lo: c - s.eps, hi: c + s.eps, ts, waitTo: start, reply: null };
        const bad = ts < s.t1.ts;
        rec.snap(`T2 starts in data centre 2 just after T1 replied, at true time ${start.toFixed(1)}. Its clock reads ${c.toFixed(1)}, so it takes timestamp ${ts.toFixed(1)}.`, { code: "tt", line: 1, panels: panels(s) });
        rec.snap(bad
          ? `T2 started after T1 finished, yet its timestamp (${ts.toFixed(1)}) is smaller than T1's (${s.t1.ts.toFixed(1)}). A reader ordering by timestamp would put T2 first. Turn commit wait on.`
          : s.wait
            ? `T2's timestamp (${ts.toFixed(1)}) is larger than T1's (${s.t1.ts.toFixed(1)}). With commit wait, the true time was past T1's timestamp before T2 began. The latest edge of T2's band is never before the true time, whatever the clock error inside the uncertainty.`
            : `This time T2's timestamp is larger, because DC 2's clock error is small. Move the error slider up and try again.`, { code: "tt", panels: panels(s) });
        return rec.frames;
      }
      throw inputError("That action belongs to HLC mode.");
    }
    if (!["lf", "ls", "fs", "sf"].includes(id)) throw inputError("That action belongs to TrueTime mode.");
    s.now += 3;
    if (id === "lf" || id === "ls") {
      const k = id === "lf" ? "fast" : "slow";
      s.flash = k;
      const why = hlcEvent(s, k, null);
      s.hlcLog.push(`${k} local: l=${s.nodes[k].l} c=${s.nodes[k].c}`);
      rec.snap(`A local event on the ${k} node: ${why}.`, { code: "hlc", line: 2, panels: panels(s) });
      s.flash = null;
      return rec.frames;
    }
    const from = id === "fs" ? "fast" : "slow";
    const to = from === "fast" ? "slow" : "fast";
    hlcEvent(s, from, null);
    const msg = { l: s.nodes[from].l, c: s.nodes[from].c };
    s.token = { n: tokens++, x: from === "fast" ? 280 : 420, ...msg };
    rec.snap(`The ${from} node sends a message stamped (l=${msg.l}, c=${msg.c}).`, { code: "hlc", line: 2, panels: panels(s) });
    s.token = { ...s.token, x: from === "fast" ? 420 : 280 };
    s.now += 3;
    rec.snap("The message crosses the network.", { code: "hlc", panels: panels(s) });
    s.token = null;
    s.flash = to;
    const why = hlcEvent(s, to, msg);
    s.hlcLog.push(`${to} receive: l=${s.nodes[to].l} c=${s.nodes[to].c}`);
    rec.snap(`The ${to} node receives it: ${why}. Its timestamp stays close to physical time but never goes backwards.`, { code: "hlc", line: 6, panels: panels(s) });
    s.flash = null;
    return rec.frames;
  },
};
