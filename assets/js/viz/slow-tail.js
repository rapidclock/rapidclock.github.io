// One in a hundred is slow. On the left, a hundred questions to some service,
// first as they come, then sorted by how long they took: p50, p95 and p99 are
// places in this row. On the right, a hundred pages, and each of them needs
// several answers. A page is ready when the slowest of its answers is there.
import { Recorder, rng } from "./engine.js";

const W = 500;
const H = 410;
const SIZE = 22;
const LEFT = 10;
const RIGHT = 272;
const GRID = 100; // the first row of both grids
const FOOT = GRID + 10 * SIZE;

const ms = (t) => (t >= 1000 ? `${(t / 1000).toFixed(1)} s` : `${Math.round(t)} ms`);
const place = (i, x) => ({ x: x + (i % 10) * SIZE, y: GRID + Math.floor(i / 10) * SIZE });

function measure(s) {
  const sorted = [...s.questions].sort((a, b) => a.took - b.took);
  s.sorted = sorted;
  s.average = sorted.reduce((sum, q) => sum + q.took, 0) / sorted.length;
  s.p50 = sorted[49].took;
  s.p95 = sorted[94].took;
  s.p99 = sorted[98].took;
}

function draw(s) {
  const scene = [];
  const text = (id, x, y, words, extra = {}) => scene.push({ k: "text", id, x, y, text: words, size: 15, anchor: "start", ...extra });
  text("t-left", LEFT, 80, "100 questions", { variant: "title", size: 16 });
  text("t-right", RIGHT, 80, "100 pages", { variant: "title", size: 16 });
  const row = s.isSorted ? s.sorted : s.questions;
  row.forEach((q, i) => {
    const { x, y } = place(i, LEFT);
    // The shade follows the logarithm, from 20 ms to 4 seconds.
    const value = Math.max(0.04, Math.min(1, Math.log(q.took / 15) / Math.log(4000 / 15)));
    scene.push({ k: "cell", id: `q${q.id}`, x, y, w: SIZE - 2, h: SIZE - 2, value });
  });
  s.picked.forEach((id, n) => {
    const i = row.findIndex((q) => q.id === id);
    const { x, y } = place(i, LEFT);
    const [a, b, c, d] = [x - 1, y - 1, x + SIZE - 1, y + SIZE - 1];
    scene.push({ k: "path", id: `pick${n}`, points: [[a, b], [c, b], [c, d], [a, d]], closed: true, width: 2.5, state: "active" });
  });
  if (s.isSorted) {
    for (const [name, i] of [["p50", 49], ["p95", 94], ["p99", 98]]) {
      const { x, y } = place(i, LEFT);
      const middle = x + SIZE / 2 - 1;
      if (name === "p50") text(`l-${name}`, x + SIZE + 3, y + SIZE / 2 - 1, name);
      else {
        scene.push({ k: "edge", id: `mark-${name}`, x1: middle, y1: FOOT + 14, x2: middle, y2: FOOT + 1, arrow: true });
        text(`l-${name}`, middle, FOOT + 24, name, { anchor: "middle" });
      }
    }
  }
  s.pages.forEach((page, j) => {
    const { x, y } = place(j, RIGHT);
    scene.push({ k: "dot", id: `p${j}`, x: x + SIZE / 2 - 1, y: y + SIZE / 2 - 1, r: 7.5, shape: page.slow ? "square" : "circle", state: page.slow ? "warn" : "done" });
  });
  text("average", LEFT, FOOT + 50, `average ${ms(s.average)}`);
  if (s.isSorted) text("shares", LEFT, FOOT + 73, `p50 ${ms(s.p50)}, p99 ${ms(s.p99)}`);
  if (s.pages.length) {
    const slow = s.pages.filter((page) => page.slow).length;
    text("hit", RIGHT, FOOT + 50, `${slow} of ${s.pages.length} had to wait`, { state: slow ? "warn" : undefined });
    const fine = 1 - s.slow / 100;
    text("rule", RIGHT, FOOT + 73, `expected ${(100 * (1 - fine ** s.asks)).toFixed(1)} of 100`, { variant: "muted" });
  }
  return scene;
}

function load(s, rec) {
  s.pages = [];
  s.picked = [];
  const slowIds = new Set(s.questions.filter((q) => q.slow).map((q) => q.id));
  const one = () => {
    const picks = Array.from({ length: s.asks }, () => s.random.int(0, 99));
    const took = Math.max(...picks.map((id) => s.questions[id].took));
    s.pages.push({ slow: picks.some((id) => slowIds.has(id)), took });
    return picks;
  };
  s.picked = [...new Set(one())];
  const first = s.pages[0];
  rec.snap(
    s.asks === 1
      ? `The first page asks one question. The answer takes ${ms(first.took)}.`
      : `The first page asks ${s.asks} questions at the same time. It is ready when the slowest answer is there, after ${ms(first.took)}.`,
  );
  s.picked = [];
  while (s.pages.length < 100) {
    for (let n = 0; n < 20 && s.pages.length < 100; n++) one();
    if (s.pages.length < 100) rec.snap(`${s.pages.length} pages are done.`);
  }
  const slow = s.pages.filter((page) => page.slow).length;
  const times = s.asks > 1 && slow > s.slow ? ` The service would say: only ${s.slow} of 100 are slow.` : "";
  rec.snap(`${slow} of 100 pages had to wait for a slow answer.${times}`);
}

export default {
  title: "One in a hundred",
  size: [W, H],
  layout: "wide",
  legend: [
    ["done", "a page that was quick"],
    ["warn", "a page that had to wait for a slow answer"],
  ],
  fields: [
    { name: "slow", label: "Slow, of 100 questions", type: "range", min: 0, max: 20, step: 1, value: 2, live: true },
    { name: "long", label: "A slow one takes", type: "select", value: "2000", options: [["300", "0.3 s"], ["2000", "2 s"], ["10000", "10 s"]].map(([value, label]) => ({ value, label })) },
    { name: "asks", label: "Questions for one page", type: "select", value: "10", options: ["1", "2", "5", "10", "20", "50", "100"].map((v) => ({ value: v, label: v })) },
  ],
  actions: [
    { id: "load", label: "Load 100 pages", primary: true },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const random = rng(11);
    const slow = Math.max(0, Math.min(20, Math.round(Number(params.slow ?? 2))));
    const long = Number(params.long) || 2000;
    const questions = Array.from({ length: 100 }, (_, id) => ({ id, slow: false, took: 25 + 55 * random.next() ** 1.5 }));
    for (const id of random.shuffle(questions.map((q) => q.id)).slice(0, slow)) {
      questions[id] = { id, slow: true, took: long * (0.85 + 0.3 * random.next()) };
    }
    const s = { random, slow, long, asks: Number(params.asks) || 10, questions, pages: [], picked: [], isSorted: false };
    measure(s);
    const rec = new Recorder(() => draw(s));
    rec.snap(`A service has answered 100 questions. The darker the field, the longer the answer took. ${slow ? `${slow} of them ${slow === 1 ? "was" : "were"} really slow.` : "None of them was really slow."}`);
    s.isSorted = true;
    const nobody = slow && s.average > s.sorted[99 - slow].took * 1.02 ? ` Hardly anybody has waited for the average, ${ms(s.average)}: all the quick ones took less, and the slow ones far more.` : "";
    rec.snap(`Sorted by time. The p50 is number 50 in this row, and the p99 is number 99.${nobody}`);
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    s.asks = Number(params.asks) || 10;
    s.isSorted = true;
    const rec = new Recorder(() => draw(s));
    if (id === "load") load(s, rec);
    return rec.frames;
  },
};
