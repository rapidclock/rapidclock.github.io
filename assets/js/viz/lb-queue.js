// Three servers, one of them slow. How should the balancer choose?
import { Recorder } from "./engine.js";

const W = 760;
const H = 300;
const NAMES = ["a", "b", "c"];
const TICKS = 48;

function run(how, slow) {
  const speed = [2, 2, slow ? 6 : 2]; // ticks per request
  const s = NAMES.map((n, i) => ({ n, need: speed[i], queue: [], left: 0, done: 0 }));
  let turn = 0;
  const waits = [];
  const log = [];
  for (let t = 0; t < TICKS; t++) {
    const came = t % 4 === 3 ? 0 : 1; // three requests in four ticks
    let to = null;
    if (came) {
      if (how === "turn") to = turn++ % 3;
      else if (how === "least") { // a draw: the next one in turn, as nginx and HAProxy do it
        const few = Math.min(...s.map((x) => x.queue.length));
        while (s[turn % 3].queue.length > few) turn++;
        to = turn++ % 3;
      }
      else to = [0, 1, 1, 1, 1, 2, 1, 1, 1, 1][turn++ % 10]; // the same users again and again
      s[to].queue.push(t);
    }
    for (const x of s) {
      if (!x.queue.length) continue;
      if (!x.left) x.left = x.need;
      if (--x.left === 0) { waits.push([t + 1 - x.queue.shift(), x.n]); x.done += 1; }
    }
    log.push({ t, to, s: s.map((x) => ({ n: x.n, need: x.need, q: x.queue.length, done: x.done })), avg: waits.length ? waits.reduce((p, q) => p + q[0], 0) / waits.length : 0, max: Math.max(0, ...waits.map((w) => w[0]), ...s.flatMap((x) => x.queue.map((q) => t - q))) });
  }
  return log;
}

function draw(f, slow) {
  const out = [{ k: "node", id: "lb", shape: "rect", x: 90, y: 140, w: 92, h: 40, label: "balancer", state: "active" }];
  f.s.forEach((x, i) => {
    const y = 60 + i * 80;
    out.push({ k: "edge", id: `e${i}`, x1: 140, y1: 140, x2: 226, y2: y, arrow: true, state: f.to === i ? "active" : undefined });
    out.push({ k: "node", id: `s${i}`, shape: "rect", x: 280, y, w: 92, h: 40, label: `server ${x.n}`, sub: slow && i === 2 ? "slow today" : "", state: x.q > 6 ? "warn" : undefined });
    const shown = Math.min(x.q, 14);
    for (let j = 0; j < shown; j++) out.push({ k: "box", id: `q${i}-${j}`, x: 344 + j * 21, y: y - 11, w: 17, h: 22, state: x.q > 6 ? "warn" : "compare" });
    if (x.q > shown) out.push({ k: "text", id: `more${i}`, x: 344 + shown * 21 + 4, y, text: `+${x.q - shown}`, anchor: "start", size: 13, variant: "mono" });
    out.push({ k: "text", id: `d${i}`, x: 740, y, text: `${x.done} done`, anchor: "end", size: 13, variant: "mono" });
  });
  out.push({ k: "text", id: "wt", x: 344, y: 22, text: "waiting, one box for each request", anchor: "start", size: 12.5, variant: "muted" });
  return out;
}

export default {
  title: "Who gets the next request?",
  size: [W, H],
  layout: "wide",
  legend: [["active", "goes here"], ["compare", "waiting"], ["warn", "a long queue"]],
  fields: [
    { name: "how", label: "Choose", type: "select", value: "turn", options: [{ value: "turn", label: "in turn (round robin)" }, { value: "least", label: "fewest open requests" }, { value: "sticky", label: "always the same server per user" }] },
    { name: "slow", label: "Server c", type: "select", value: "yes", options: [{ value: "no", label: "as fast as the others" }, { value: "yes", label: "three times slower" }] },
  ],
  setup(p) {
    const slow = p.slow === "yes";
    const log = run(p.how, slow);
    let f = log[0];
    const rec = new Recorder(() => draw(f, slow));
    const facts = () => ({ panels: [{ label: "Average time of a request", value: f.avg.toFixed(1) }, { label: "Longest", value: f.max }] });
    const idea = { turn: "One after the other: a, b, c, a, b, c. The balancer does not look at how they are doing.", least: "The balancer counts the open requests of each server, and gives the next one to whoever has the fewest.", sticky: "Each user always goes to the same server, for example because their shopping basket is kept there. Some users ask much more than others." }[p.how];
    rec.snap(`${idea} Three requests arrive in every four time steps.`, facts());
    for (let i = 3; i < log.length; i += 4) {
      f = log[i];
      const long = f.s.filter((x) => x.q > 3).map((x) => x.n);
      rec.snap(long.length ? `Requests are piling up at server ${long.join(" and ")}, while the others have time.` : "The queues are short.", facts());
    }
    const end = {
      turn: slow ? "A third of all users have been waiting longer and longer, although the two others had nothing to do half of the time. Taking turns is fair to the servers and not to the users." : "With equal servers and equal requests, taking turns is perfect. And it is simple.",
      least: slow ? "The slow server gets less work, because its requests stay open longer. Nobody had to tell the balancer that it is slow." : "It makes no difference to taking turns here. The advantage shows when something is not equal.",
      sticky: slow ? "Two problems at once: b gets too much because of its busy users, and c is slow." : "Server b gets eight out of ten requests, because its users are the busy ones. With sticky users, the balancer can no longer balance.",
    }[p.how];
    rec.snap(end, facts());
    return { state: {}, frames: rec.frames };
  },
};
