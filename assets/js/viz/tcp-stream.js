// Numbered packets crossing a line that loses some of them. The window, the
// lost packets and the way of repairing can be chosen.
import { Recorder } from "./engine.js";

const W = 760;
const H = 330;
const N = 10;
const DELAY = 5;                                   // ticks one way
const TIMEOUT = 24;
const TOP = 84;
const LOW = 252;
const X = (n) => 116 + n * 61;

const LOSE = { none: [], one: [3], two: [3, 5], last: [10] };

function simulate(win, lose, method) {
  const s = { t: 0, acked: 0, next: 0, same: 0, timerAt: TIMEOUT, resent: new Set(), known: new Set(), have: new Set(), expect: 0, sent: 0, fly: [], queue: [], gone: [], tried: new Set() };
  const log = [];
  const push = (n, again) => s.queue.push({ n, again });
  const fill = () => { while (s.next < N && s.next - s.acked < win) push(s.next++); };
  fill();
  let guard = 0;
  while (s.acked < N && guard++ < 400) {
    const say = [];
    s.gone = [];
    // packets that arrive in this tick
    for (const p of s.fly.filter((q) => q.at === s.t)) {
      if (p.kind === "data") {
        if (p.dead) continue;
        const old = s.expect;
        const copy = s.have.has(p.n);
        s.have.add(p.n);
        while (s.have.has(s.expect)) s.expect++;
        const early = [...s.have].filter((n) => n > s.expect);
        s.fly.push({ kind: "ack", want: s.expect, early, from: s.t, at: s.t + DELAY });
        if (copy) say.push(`Packet ${p.n + 1} arrives once more. The receiver has it already and throws the copy away. It says again: "${s.expect < N ? `I want ${s.expect + 1}` : "I have everything"}".`);
        else if (s.expect === old) say.push(`Packet ${p.n + 1} arrives, but ${s.expect + 1} is missing. The receiver keeps it and says again: "I want ${s.expect + 1}"${method === "sack" ? `, and adds that it has ${early.map((n) => n + 1).join(", ")}` : ""}.`);
        else if (s.expect - old > 1) say.push(`Packet ${p.n + 1} fills the hole. The program gets ${s.expect - old} packets at once, up to ${s.expect}.`);
        else say.push(`Packet ${p.n + 1} arrives in order and goes to the program.`);
      } else {
        if (p.want > s.acked) {
          s.acked = p.want;
          s.same = 0;
          s.timerAt = s.t + TIMEOUT;
          say.push(p.want === N ? "The last packet is confirmed. Done." : `The sender hears "I want ${p.want + 1}". Everything before it has arrived, so the window moves on.`);
        } else {
          s.same++;
          say.push(`"I want ${p.want + 1}" again. That is the ${["", "first", "second", "third"][s.same] || `${s.same}th`} repetition.`);
        }
        if (method === "sack") s.known = new Set(p.early);
        if (method !== "timer" && s.same >= 3 && !s.resent.has(s.acked)) {
          const top = Math.max(s.acked, ...s.known);
          const holes = method === "sack" ? Array.from({ length: Math.max(1, top - s.acked) }, (_, i) => s.acked + i).filter((n) => !s.known.has(n) && !s.resent.has(n)) : [s.acked];
          s.queue.unshift(...holes.map((n) => ({ n, again: true })));
          holes.forEach((n) => s.resent.add(n));
          say.push(`Three later packets got through, so ${holes.map((n) => n + 1).join(" and ")} must be lost. ${holes.length > 1 ? "They are" : "It is"} sent again without waiting for the timer.`);
        }
        fill();
      }
    }
    s.fly = s.fly.filter((q) => q.at > s.t);
    if (s.t >= s.timerAt && s.acked < N) {
      say.push(`Nothing new for ${TIMEOUT} ticks. The timer runs out, and the sender starts again from packet ${s.acked + 1}.`);
      s.queue = [];
      if (method === "sack") push(s.acked, true);
      else { s.next = s.acked; const top = Math.min(N, s.acked + win); while (s.next < top) push(s.next++, true); }
      s.timerAt = s.t + TIMEOUT;
      s.same = 0;
      s.resent.clear();
    }
    // one packet may leave in each tick
    const p = s.queue.shift();
    if (p) {
      s.sent++;
      const dead = lose.includes(p.n + 1) && !s.tried.has(p.n);      // the first time only
      s.tried.add(p.n);
      s.fly.push({ kind: "data", n: p.n, from: s.t, at: s.t + DELAY, dead, again: p.again });
      if (!say.length) say.push(p.again ? `Packet ${p.n + 1} leaves once more.` : `Packet ${p.n + 1} leaves.`);
    }
    log.push({ ...s, fly: s.fly.map((q) => ({ ...q })), have: new Set(s.have), resent: new Set(s.resent), known: new Set(s.known), say: say.join(" ") });
    s.t++;
  }
  return log;
}

function draw(s, win) {
  const out = [
    { k: "text", id: "a", x: 16, y: TOP - 34, text: "Sender", anchor: "start", size: 14, variant: "title" },
    { k: "text", id: "b", x: 16, y: LOW + 40, text: "Receiver", anchor: "start", size: 14, variant: "title" },
    { k: "text", id: "tm", x: W - 16, y: TOP - 34, text: `time ${s.t}    sent ${s.sent}`, anchor: "end", size: 13, variant: "mono" },
  ];
  const lo = s.acked;
  const hi = Math.min(N, s.acked + win);
  if (hi > lo) out.push({ k: "box", id: "win", x: X(lo) - 29, y: TOP - 23, w: (hi - lo) * 61 - 3, h: 46, variant: "outline", state: "compare" });
  for (let n = 0; n < N; n++) {
    const flying = s.fly.some((p) => p.kind === "data" && p.n === n);
    out.push({ k: "box", id: `s${n}`, x: X(n) - 22, y: TOP - 16, w: 44, h: 32, state: n < s.acked ? "done" : s.known.has(n) ? "path" : flying ? "active" : undefined });
    out.push({ k: "text", id: `st${n}`, x: X(n), y: TOP, text: String(n + 1), size: 14, variant: "mono" });
    const has = s.have.has(n);
    out.push({ k: "box", id: `r${n}`, x: X(n) - 22, y: LOW - 16, w: 44, h: 32, state: n < s.expect ? "done" : has ? "path" : undefined, variant: has ? undefined : "outline" });
    out.push({ k: "text", id: `rt${n}`, x: X(n), y: LOW, text: String(n + 1), size: 14, variant: has ? "mono" : "muted" });
  }
  for (const p of s.fly) {
    const f = (s.t - p.from) / DELAY;
    if (p.kind === "data") {
      const g = p.dead ? Math.min(f, 0.5) : f;
      if (p.dead && f > 0.8) continue;
      out.push({ k: "node", id: `d${p.n}-${p.from}`, shape: "rect", x: X(p.n), y: TOP + 26 + (LOW - TOP - 52) * g, w: 30, h: 20, label: p.dead && f >= 0.5 ? "lost" : String(p.n + 1), state: p.dead && f >= 0.5 ? "warn" : p.again ? "compare" : "active" });
    } else {
      out.push({ k: "text", id: `k${p.from}`, x: 62, y: LOW - 26 - (LOW - TOP - 52) * f, text: `want ${p.want < N ? p.want + 1 : "end"}`, size: 12, variant: "mono", state: "path" });
    }
  }
  return out;
}

export default {
  title: "Packets, losses and repairs",
  size: [W, H - 20],
  layout: "wide",
  legend: [["active", "on the way"], ["compare", "sent again, and the window"], ["path", "arrived too early"], ["done", "arrived in order, confirmed"], ["warn", "lost"]],
  fields: [
    { name: "window", label: "Window", type: "select", value: "6", options: [{ value: "1", label: "1 packet" }, { value: "3", label: "3 packets" }, { value: "6", label: "6 packets" }] },
    { name: "lose", label: "Lost", type: "select", value: "one", options: [{ value: "none", label: "nothing" }, { value: "one", label: "packet 3" }, { value: "two", label: "packets 3 and 5" }, { value: "last", label: "the last one" }] },
    { name: "method", label: "Repair by", type: "select", value: "sack", options: [{ value: "timer", label: "timer only" }, { value: "acks", label: "repeated ACKs" }, { value: "sack", label: "ACKs with a list (SACK)" }] },
  ],
  runLabel: "Send 10 packets",
  setup(p) {
    const win = Number(p.window);
    const log = simulate(win, LOSE[p.lose], p.method);
    let now = log[0];
    const rec = new Recorder(() => draw(now, win));
    let last = -9;
    log.forEach((s, i) => {
      if (!s.say && s.t - last < 2 && i !== log.length - 1) return;
      last = s.t;
      now = s;
      rec.snap(s.say || "Packets and answers are on their way.");
    });
    return { state: {}, frames: rec.frames };
  },
};
