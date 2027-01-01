// Two lanes: Python on the CPU writes orders, the GPU works through them.
// A tiny simulation decides when each side works and when it waits.
import { Recorder } from "./engine.js";

const W = 720;
const H = 262;
const X0 = 92;
const UNITS = 31; // the longest case has 30
const px = (t) => X0 + (t * (W - X0 - 16)) / UNITS;
const LANE = { cpu: 74, gpu: 158 };
const TALL = 46;

// order: Python writes one order. job: the GPU works on it. trip: a number comes back.
const CASES = {
  end: { name: "Look once, at the end", order: 1, job: 3, trip: 2, n: 5, look: "end" },
  each: { name: "Look after every step", order: 1, job: 3, trip: 2, n: 5, look: "each" },
  tiny: { name: "Tiny jobs", order: 1, job: 0.3, trip: 2, n: 5, look: "end" },
  loader: { name: "A slow data loader", order: 1, job: 3, trip: 2, n: 3, look: "end", load: 6 },
  clock: { name: "A stopwatch without synchronize()", order: 1, job: 3, trip: 2, n: 5, look: "clock" },
};

function draw(c, v) {
  const scene = [
    { k: "text", id: "lc", x: 12, y: LANE.cpu, text: "Python", variant: "title", anchor: "start", size: 15 },
    { k: "text", id: "lc2", x: 12, y: LANE.cpu + 17, text: "on the CPU", variant: "muted", anchor: "start", size: 12 },
    { k: "text", id: "lg", x: 12, y: LANE.gpu, text: "GPU", variant: "title", anchor: "start", size: 15 },
    { k: "box", id: "bc", x: X0, y: LANE.cpu - TALL / 2, w: W - X0 - 16, h: TALL, variant: "outline" },
    { k: "box", id: "bg", x: X0, y: LANE.gpu - TALL / 2, w: W - X0 - 16, h: TALL, variant: "outline" },
    { k: "path", id: "axis", points: [[X0, 210], [W - 16, 210]], arrow: true, width: 1.5, state: "muted" },
  ];
  for (let t = 0; t <= 30; t += 5) scene.push({ k: "text", id: `a${t}`, x: px(t), y: 226, text: String(t), size: 12, variant: "muted" });
  scene.push({ k: "text", id: "time", x: W - 16, y: 246, text: "time", size: 12, variant: "muted", anchor: "end" });
  for (const b of v.blocks) {
    const wide = px(b.to) - px(b.from);
    scene.push({ k: "node", id: b.id, shape: "rect", x: px(b.from) + wide / 2, y: LANE[b.lane], w: Math.max(wide - 2, 4), h: TALL - 10, label: wide > 11 ? b.label : "", state: b.state, hatched: b.wait });
  }
  for (const e of v.edges) scene.push({ k: "edge", id: e.id, x1: px(e.x1), y1: e.down ? LANE.cpu + 18 : LANE.gpu - 18, x2: px(e.x2), y2: e.down ? LANE.gpu - 20 : LANE.cpu + 20, arrow: true, state: e.state });
  if (v.mark) {
    scene.push({ k: "path", id: "mark", points: [[px(v.mark.t), 34], [px(v.mark.t), 206]], dashed: true, width: 2, state: "warn" });
    scene.push({ k: "text", id: "markt", x: px(v.mark.t) + 6, y: 28, text: v.mark.text, state: "warn", anchor: "start", variant: "pointer", size: 14 });
  }
  return scene;
}

const OPEN = {
  end: "Five matrix products, one after the other. Python only writes the orders. We look at the result once, at the end.",
  each: "The same five products. But now there is a print(loss.item()) after each of them.",
  tiny: "Five very small jobs, such as adding 1 to a few numbers. Writing an order takes as long as before.",
  loader: "Three training steps. Before each of them, Python has to fetch and decode the pictures itself.",
  clock: "The five products again. Somebody wants to know how long they take, and reads the clock right after the last line.",
};

function run(id) {
  const c = CASES[id];
  const v = { blocks: [], edges: [], mark: null };
  const rec = new Recorder(() => draw(c, v));
  let t = 0;
  let free = 0;
  let busy = 0;
  let waited = 0;
  const panels = (end) => [
    { label: "Python has got to", value: t.toFixed(1) },
    { label: "GPU busy", value: `${Math.round((100 * busy) / Math.max(end ?? Math.max(t, free), 0.1))}%`, state: end && busy / end < 0.6 ? "warn" : undefined },
    { label: "Python waited", value: waited.toFixed(1) },
  ];
  const look = (i) => {
    const until = free + c.trip;
    waited += until - t;
    v.blocks.push({ id: `w${i}`, lane: "cpu", from: t, to: until, label: "wait", wait: true, state: "warn" });
    v.edges.push({ id: `e${i}`, x1: free, x2: until, down: false, state: "warn" });
    t = until;
  };
  rec.snap(OPEN[id], { panels: panels() });
  for (let i = 1; i <= c.n; i++) {
    if (c.load) {
      v.blocks.push({ id: `l${i}`, lane: "cpu", from: t, to: t + c.load, label: "load pictures", state: "compare" });
      t += c.load;
      rec.snap(
        i === 1 ? "Python loads the first batch. The GPU has nothing to do." : `The GPU finished at ${free.toFixed(0)} and is idle again. Python is still loading batch ${i}.`,
        { panels: panels() },
      );
    }
    v.blocks.push({ id: `o${i}`, lane: "cpu", from: t, to: t + c.order, label: String(i), state: "active" });
    t += c.order;
    const start = Math.max(free, t);
    v.edges.push({ id: `d${i}`, x1: t - c.order / 2, x2: start + Math.min(c.job, 1) / 2, down: true, state: "active" });
    v.blocks.push({ id: `g${i}`, lane: "gpu", from: start, to: start + c.job, label: `job ${i}`, state: "done" });
    free = start + c.job;
    busy += c.job;
    if (c.look === "each") {
      look(i);
      rec.snap(`Order ${i} is written, and then item() asks for the number. Python has to stand still until the job is done and the number has come back, at ${t}. The GPU stands still too, because nobody has written the next order.`, { panels: panels() });
    } else {
      rec.snap(
        id === "tiny"
          ? `Order ${i} takes 1, the job itself 0.3. The GPU has finished before the next order arrives.`
          : c.load
            ? `One order, and the GPU works from ${start} to ${free}.`
            : start > t
              ? `Order ${i} is written at ${t}. The GPU is still busy with job ${i - 1}, so this one waits on the pile, and Python goes straight on.`
              : `Order ${i} is written. The GPU starts, and Python doesn't wait for it.`,
        { panels: panels() },
      );
    }
  }
  if (c.look === "end") {
    look("z");
    const end = t;
    rec.snap(
      id === "end"
        ? `Only now somebody wants to see a number. Python waits until ${end}. The GPU was busy nearly all the time. That is what you want.`
        : id === "tiny"
          ? `Done at ${end.toFixed(1)}, and the GPU was idle for most of it. The CPU alone would have done these jobs in less time than it takes to write the orders. Make the jobs larger, or stay on the CPU.`
          : `Done at ${end}. A faster GPU would change almost nothing here: it already waits most of the time. Let other processes load the next batches in the background, with num_workers.`,
      { panels: panels(end) },
    );
  } else if (c.look === "each") {
    rec.snap(`Done at ${t}. Looking once at the end took 18. The jobs are the same, only the waiting is new.`, { panels: panels(t) });
  } else {
    v.mark = { t, text: `clock read here: ${t}` };
    rec.snap(`Python has written all its orders and reads the clock: ${t}. The GPU has only just begun.`, { panels: panels() });
    v.mark = { t: free, text: `really done: ${free}` };
    rec.snap(`The work is done at ${free}. Call torch.accelerator.synchronize() before you read the clock, and it shows the true time.`, { panels: panels(free) });
  }
  return rec.frames;
}

export default {
  title: "Who waits for whom",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "Python writes an order"],
    ["done", "the GPU works"],
    ["warn", "Python waits"],
    ["compare", "Python loads data"],
  ],
  fields: [
    {
      name: "case",
      label: "What happens",
      type: "select",
      value: "end",
      options: Object.entries(CASES).map(([value, { name }]) => ({ value, label: name })),
    },
  ],
  runLabel: "Run",

  setup(params) {
    return { state: {}, frames: run(CASES[params.case] ? params.case : "end") };
  },
};
