// Two server clocks drifting apart, NTP's sawtooth, a write lost to
// last-write-wins, and how an asymmetric network fools NTP. Drift is
// exaggerated so the effect shows in seconds: A gains 40 ms a second and B
// loses 30 ms a second.
import { Recorder, inputError, plot } from "./engine.js";

const W = 680;
const H = 340;
const DRIFT = { A: 40, B: -30 }; // ms of error gained per second of true time
const SYNC_EVERY = 4;
const DELAY = { symmetric: [20, 20], asymmetric: [10, 50] }; // request, reply (ms)
const VIEW = 40;

const CODE = ["t0 = my clock; send request", "t1, t2 = server's clock", "t3 = my clock on reply", "offset = ((t1-t0)+(t2-t3))/2", "my clock += offset"];

function newState(params) {
  return {
    sync: params.sync === "ntp",
    network: params.network === "asymmetric" ? "asymmetric" : "symmetric",
    t: 0,
    err: { A: 0, B: 0 },
    hist: [{ t: 0, A: 0, B: 0 }],
    lastSync: 0,
    estimate: null,
    trueOffset: null,
    register: null,
    lost: null,
    writes: 0,
  };
}

function advance(s, dt) {
  // Move true time forward, syncing every SYNC_EVERY seconds if NTP is on.
  const end = s.t + dt;
  while (s.t < end - 1e-9) {
    const nextSync = s.sync ? s.lastSync + SYNC_EVERY : Infinity;
    const stepTo = Math.min(end, nextSync);
    const d = stepTo - s.t;
    s.err.A += DRIFT.A * d;
    s.err.B += DRIFT.B * d;
    s.t = stepTo;
    s.hist.push({ t: s.t, A: s.err.A, B: s.err.B });
    if (s.sync && Math.abs(s.t - nextSync) < 1e-9) {
      s.lastSync = s.t;
      const [d1, d2] = DELAY[s.network];
      for (const k of ["A", "B"]) {
        const e = s.err[k];
        const est = -e + (d1 - d2) / 2; // the four-timestamp formula, worked through
        if (k === "A") {
          s.estimate = est;
          s.trueOffset = -e;
        }
        s.err[k] = e + est;
      }
      s.hist.push({ t: s.t, A: s.err.A, B: s.err.B });
    }
  }
}

function draw(s) {
  const t1 = Math.max(VIEW, Math.ceil(s.t / 10) * 10);
  const t0 = t1 - VIEW;
  const maxErr = s.sync ? 300 : Math.max(400, Math.ceil(Math.max(Math.abs(s.err.A), Math.abs(s.err.B)) / 400) * 400);
  const pl = plot({ id: "pl", x: 70, y: 30, w: 560, h: 180, xDomain: [t0, t1], yDomain: [-maxErr, maxErr], xLabel: "true time (seconds)", yLabel: "clock error (ms)", ticks: 4, format: (v) => String(Math.round(v)) });
  const scene = [...pl.prims];
  scene.push({ k: "edge", id: "zero", x1: pl.sx(t0), y1: pl.sy(0), x2: pl.sx(t1), y2: pl.sy(0), state: "muted", dashed: true });
  const pts = s.hist.filter((h) => h.t >= t0);
  for (const k of ["A", "B"]) {
    const line = pts.map((h) => [pl.sx(h.t), pl.sy(Math.max(-maxErr, Math.min(maxErr, h[k])))]);
    if (line.length < 2) line.push(line[0]);
    scene.push({ k: "path", id: `line-${k}`, points: line, state: k === "A" ? "active" : "path", width: 2.5 });
    const last = line[line.length - 1];
    scene.push({ k: "text", id: `tag-${k}`, x: last[0] + 6, y: last[1], text: k, anchor: "start", state: k === "A" ? "active" : "path", variant: "title" });
  }
  // The register
  const reg = s.register;
  scene.push({ k: "node", id: "reg", shape: "rect", x: 250, y: 290, w: 230, h: 44, label: reg ? `${reg.value} @ ${reg.stamp.toFixed(3)} s` : "empty", sub: "stored value and timestamp", state: reg ? "done" : undefined });
  if (s.lost) scene.push({ k: "node", id: "lost", shape: "rect", x: 510, y: 290, w: 190, h: 44, label: `${s.lost.value} @ ${s.lost.stamp.toFixed(3)} s`, sub: "thrown away", state: "warn" });
  return scene;
}

function panels(s) {
  const p = [
    { label: "Clock A error", value: `${Math.round(s.err.A)} ms` },
    { label: "Clock B error", value: `${Math.round(s.err.B)} ms` },
    { label: "Gap between them", value: `${Math.round(Math.abs(s.err.A - s.err.B))} ms`, state: Math.abs(s.err.A - s.err.B) > 200 ? "warn" : undefined },
  ];
  if (s.sync && s.estimate != null) {
    p.push({ label: "A: estimated offset", value: `${Math.round(s.estimate)} ms` });
    p.push({ label: "A: true offset", value: `${Math.round(s.trueOffset)} ms`, state: Math.round(s.estimate) !== Math.round(s.trueOffset) ? "warn" : "done" });
  }
  return p;
}

export default {
  title: "Two clocks drifting apart",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "server A (fast)"],
    ["path", "server B (slow)"],
    ["warn", "write lost"],
  ],
  code: CODE,
  fields: [
    { name: "sync", label: "Sync", type: "select", value: "none", options: [{ value: "none", label: "No sync" }, { value: "ntp", label: "NTP sync" }] },
    { name: "network", label: "Network", type: "select", value: "symmetric", options: [{ value: "symmetric", label: "Symmetric" }, { value: "asymmetric", label: "Asymmetric (slow replies)" }] },
  ],
  actions: [
    { id: "advance", label: "Run 10 seconds", primary: true },
    { id: "wa", label: "Write via A" },
    { id: "wb", label: "Write via B" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(`Both clocks start correct. A gains 40 ms every second and B loses 30 ms. ${s.sync ? "NTP corrects them every 4 seconds." : "Nothing corrects them."} Press Run.`, { panels: panels(s) });
    return { state: s, frames: rec.frames, code: CODE };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    if (id === "advance") {
      if (s.t >= 200) throw inputError("That is enough time to see the pattern. Press Reset to start again.");
      for (let i = 0; i < 5; i++) {
        advance(s, 2);
        let cap = `True time ${s.t.toFixed(0)} s. A is ${Math.round(s.err.A)} ms ${s.err.A >= 0 ? "ahead" : "behind"}, B is ${Math.round(Math.abs(s.err.B))} ms ${s.err.B >= 0 ? "ahead" : "behind"}.`;
        if (s.sync && Math.abs(s.lastSync - s.t) < 1e-9) {
          cap = s.network === "symmetric"
            ? `NTP sync at ${s.t.toFixed(0)} s: the request and reply took equally long, so the estimate is exact and both errors drop to zero. Then the drift starts again: a sawtooth.`
            : `NTP sync at ${s.t.toFixed(0)} s: the reply took 50 ms and the request 10 ms. NTP assumes they were equal, so its estimate is off by half the difference, 20 ms. Both clocks settle 20 ms behind, every time.`;
        }
        rec.snap(cap, { panels: panels(s), line: s.sync && Math.abs(s.lastSync - s.t) < 1e-9 ? 5 : null });
      }
      return rec.frames;
    }
    const k = id === "wa" ? "A" : "B";
    advance(s, 0.2); // a write takes a moment, so a later click is a later write
    const stamp = s.t + s.err[k] / 1000;
    s.writes++;
    const value = `${k}${s.writes}`;
    const old = s.register;
    if (!old || stamp > old.stamp) {
      s.register = { value, stamp, at: s.t };
      s.lost = null;
      rec.snap(`Write ${value} via ${k} at true time ${s.t.toFixed(1)} s, stamped ${stamp.toFixed(3)} s by ${k}'s clock. ${old ? "Its timestamp is larger, so last-write-wins keeps it." : "The register stores it."}`, { panels: panels(s) });
    } else {
      s.lost = { value, stamp };
      rec.snap(`${k}'s write happened later, but ${k}'s clock is behind, so its timestamp (${stamp.toFixed(3)} s) is smaller than the stored one (${old.stamp.toFixed(3)} s) and last-write-wins throws it away.`, { panels: panels(s) });
    }
    return rec.frames;
  },
};
