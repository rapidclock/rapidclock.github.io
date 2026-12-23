// Where is the fault? Eight places in a row, seven tests between them. Each
// answer clears one side. Shows why testing in the middle beats testing from
// one end, and lets the reader hunt for a hidden fault.
import { Recorder } from "./engine.js";

const W = 840;
const PLACES = [
  ["settings", "my address"], ["cable", "and switch"], ["our router", "192.168.10.1"], ["provider", "203.0.113.1"],
  ["far router", "198.51.100.2"], ["server", "192.0.2.80"], ["door", "port 443"], ["program", "the web site"],
];
// Test k passes when everything up to place k works.
const TESTS = [
  ["ip route", "a way out is written there", "no way out is written there"],
  ["arping 192.168.10.1", "our router answers", "nobody answers on the cable"],
  ["ping 192.168.20.5", "it lies behind our router, and it answers", "nothing comes through our router"],
  ["traceroute, second line", "the provider answers", "it ends at our router"],
  ["traceroute, third line", "the far router answers", "it ends at the provider"],
  ["ping 192.0.2.80", "the server answers", "no answer from the server"],
  ["nc -vz 192.0.2.80 443", "the door is open", "refused, or silence"],
];
const BW = 78;
const GAP = 28;
const X0 = 10;
const boxX = (i) => X0 + i * (BW + GAP);
const markX = (k) => boxX(k) + BW + GAP / 2;
const Y = 34;
const ROW = 24;
const LIST = 142;

function draw({ lo, hi, done, now }) {
  const out = [];
  PLACES.forEach(([name, sub], i) => {
    const suspect = i >= lo && i <= hi;
    const found = lo === hi && i === lo;
    out.push(
      { k: "box", id: `p${i}`, x: boxX(i), y: Y, w: BW, h: 48, state: found ? "warn" : suspect ? "compare" : "muted" },
      { k: "text", id: `pn${i}`, x: boxX(i) + BW / 2, y: Y + 18, text: name, size: 13, variant: suspect ? "title" : "muted" },
      { k: "text", id: `ps${i}`, x: boxX(i) + BW / 2, y: Y + 36, text: sub, size: 10.5, variant: "muted" },
    );
  });
  TESTS.forEach(([cmd, good, bad], k) => {
    const r = done.find((d) => d.k === k);
    const state = r ? (r.ok ? "done" : "warn") : now === k ? "active" : undefined;
    const useless = !r && (k < lo || k >= hi);
    out.push(
      { k: "node", id: `m${k}`, x: markX(k), y: Y + 24, r: 11, label: String(k + 1), state: state || (useless ? "muted" : undefined) },
      { k: "text", id: `c${k}`, x: 40, y: LIST + k * ROW, text: `${k + 1}  ${cmd}`, anchor: "start", size: 13, variant: useless ? "muted" : "mono", state },
      { k: "text", id: `a${k}`, x: 330, y: LIST + k * ROW, text: r ? (r.ok ? good : bad) : useless ? "would tell us nothing new" : "", anchor: "start", size: 13, variant: r ? undefined : "muted", state: r ? state : undefined },
    );
  });
  out.push({ k: "text", id: "t", x: 24, y: LIST - 24, text: "Tests. The number shows how far along the path each one reaches.", anchor: "start", size: 13, variant: "title" });
  return out;
}

const panels = (s) => [{ label: "tests used", value: s.done.length }, { label: "places left", value: s.hi - s.lo + 1, state: s.lo === s.hi ? "done" : undefined }];

function apply(s, k) {
  const ok = s.fault > k;
  s.done.push({ k, ok });
  const before = s.hi - s.lo + 1;
  if (ok) s.lo = Math.max(s.lo, k + 1);
  else s.hi = Math.min(s.hi, k);
  const cut = before - (s.hi - s.lo + 1);
  const what = ok ? "It works up to here, so everything to the left is fine" : "It fails, so the fault is to the left of this point";
  const left = s.lo === s.hi ? `Only one place is left: ${PLACES[s.lo][0]}. Found with ${s.done.length} ${s.done.length === 1 ? "test" : "tests"}.` : `${s.hi - s.lo + 1} places are left.`;
  return cut ? `Test ${k + 1}: ${TESTS[k][ok ? 1 : 2]}. ${what}. That clears ${cut} ${cut === 1 ? "place" : "places"} at once. ${left}` : `Test ${k + 1} tells you nothing new. Its answer followed from the tests before.`;
}

const snap = (rec, s, text, now) => rec.snap(text, { lo: s.lo, hi: s.hi, done: s.done.slice(), now, panels: panels(s) });

export default {
  title: "Cut the path in half",
  size: [W, LIST + TESTS.length * ROW + 4],
  layout: "wide",
  legend: [["compare", "could be here"], ["muted", "cleared"], ["done", "test passed"], ["warn", "test failed, or fault found"]],
  clickable: true,
  fields: [
    { name: "how", label: "How you search", type: "select", value: "left", options: [{ value: "left", label: "One after the other, from my side" }, { value: "middle", label: "Always in the middle" }, { value: "me", label: "I choose the tests" }] },
    { name: "fault", label: "The fault is at", type: "select", value: "6", options: PLACES.map(([n], i) => ({ value: String(i), label: n })), when: { how: ["left", "middle"] } },
  ],
  actions: [{ id: "run", label: "Search", primary: true }],
  setup(params) {
    const rec = new Recorder(draw);
    const me = params.how === "me";
    const s = { lo: 0, hi: PLACES.length - 1, done: [], fault: me ? Math.floor(Math.random() * PLACES.length) : Number(params.fault) };
    if (me) {
      snap(rec, s, "The web site does not open. The fault is hidden in one of the eight places. Click a test. You should need three. Press Search for a new fault.");
      return { state: s, frames: rec.frames };
    }
    snap(rec, s, "The web site does not open. The fault is in one of these eight places, and you do not know which.");
    while (s.lo < s.hi) {
      const k = params.how === "left" ? s.lo : Math.floor((s.lo + s.hi - 1) / 2);
      snap(rec, s, params.how === "left" ? `Next in line: test ${k + 1}. It can clear only one place.` : `${s.hi - s.lo + 1} places are left. Test ${k + 1} cuts them in the middle.`, k);
      snap(rec, s, apply(s, k));
    }
    return { state: s, frames: rec.frames };
  },
  act(id, s, params, opts) {
    if (id !== "click" || params.how !== "me" || !s || s.lo === s.hi) return null;
    let k = TESTS.findIndex((_, i) => Math.hypot(opts.x - markX(i), opts.y - (Y + 24)) < 16);
    if (k < 0 && opts.y > LIST - 14) k = Math.floor((opts.y - LIST + ROW / 2) / ROW);
    if (k < 0 || k >= TESTS.length || s.done.some((d) => d.k === k)) return null;
    const rec = new Recorder(draw);
    snap(rec, s, apply(s, k));
    return rec.frames;
  },
};
