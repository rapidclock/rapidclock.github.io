// The cleaning funnel of /ai/capstone/the-data/. Counts are what the page's
// program printed: the rehearsal with its planted defects, in three variants
// (as written, without normalising first, without the filter on violent words).
import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

const STAGES = [
  { key: "strange characters", short: "strange characters", why: "A character outside plain English text, or the mark that a file leaves where it could not decode a byte." },
  { key: "too short or too long", short: "too short or long", why: "Under 20 words is a fragment. Over 400 is rare: fewer than 2 real stories in 100 are that long." },
  { key: "no proper ending", short: "no ending", why: "The story stops in the middle of a sentence: the download was cut, or the writer ran out of room." },
  { key: "copy of an earlier story", short: "copies", why: "The same letters and digits as a story already kept. The second copy teaches nothing and invites learning by heart." },
  { key: "also in the test file", short: "also in the test", why: "A story the model will be tested on. Left in, the test would measure memory." },
  { key: "violent words", short: "violent words", why: "A word from a short list. Blunt, and the first safeguard of the project: these stories are set aside for the tests of Stage 7." },
];

// arrived, removed at each stage in order, kept
const RUNS = {
  rehearsal: {
    arrived: 3257,
    plain: [1, 5, 1, 200, 30, 20],
    raw: [103, 5, 1, 200, 30, 20],
    examples: [
      "One day, Mia took a yellow cake to the park. … Mia was säd.",
      "Tom had a ball.",
      "One day, Mia took a green drum to the beach. … Mia was sad. A duck found the",
      "Once upon a time, Max had a blue boat. … (word for word, a second time)",
      "One day, Ben took a green cake to the forest. … (one of the 300 test stories)",
      "Once upon a time, Max had a yellow hat. … Max was sad. A bad man had a gun.",
    ],
  },
};

// The zoom buttons sit over the top right corner of the stage, so everything is drawn a little lower.
const down = (dy) => (e) => ({ ...e, ...(e.y != null && { y: e.y + dy }), ...(e.y1 != null && { y1: e.y1 + dy, y2: e.y2 + dy }), ...(e.points && { points: e.points.map(([x, y]) => [x, y + dy]) }) });

const W = 470;

export default {
  title: "A funnel that counts",
  size: [760, 394],
  layout: "wide",
  legend: [["path", "still in"], ["warn", "removed at this stage"], ["done", "kept for training"]],
  fields: [
    { name: "normalise", label: "One spelling per character first", type: "select", value: "yes", options: [{ value: "yes", label: "Yes" }, { value: "no", label: "No" }] },
    { name: "gentle", label: "Filter on violent words", type: "select", value: "on", options: [{ value: "on", label: "On" }, { value: "off", label: "Off" }] },
  ],
  runLabel: "Pour the file in",
  setup(params) {
    const run = RUNS.rehearsal;
    const removed = (params.normalise === "no" ? run.raw : run.plain).slice();
    if (params.gentle === "off") removed[5] = 0;
    const left = [];
    removed.reduce((n, r, i) => (left[i] = n - r), run.arrived);
    const kept = left[left.length - 1];
    const sx = (n) => (n / run.arrived) * W;
    const rec = new Recorder(({ at }) => {
      const out = [label("t0", 150, 34, "arrived", { anchor: "end", size: 13 })];
      out.push({ k: "box", id: "b-in", x: 160, y: 22, w: sx(run.arrived), h: 20, state: "path" });
      out.push(label("c-in", 160 + sx(run.arrived) + 8, 37, run.arrived.toLocaleString("en-US"), { anchor: "start", size: 13, variant: "mono" }));
      STAGES.forEach((s, i) => {
        const y = 62 + i * 40;
        const shown = at >= i;
        const before = i ? left[i - 1] : run.arrived;
        out.push(label(`t${i + 1}`, 150, y + 14, s.short, { anchor: "end", size: 13, state: at === i ? "active" : null }));
        out.push({ k: "box", id: `b${i}`, x: 160, y, w: sx(shown ? left[i] : before), h: 20, state: shown ? "path" : "ghost" });
        if (shown && removed[i]) out.push({ k: "box", id: `r${i}`, x: 160 + sx(left[i]), y, w: Math.max(3, sx(removed[i])), h: 20, state: "warn" });
        out.push(label(`c${i}`, 160 + sx(before) + 8, y + 15, shown ? `−${removed[i].toLocaleString("en-US")}` : "", { anchor: "start", size: 13, variant: "mono", state: shown && removed[i] ? "warn" : null }));
      });
      const y = 62 + STAGES.length * 40 + 8;
      out.push(label("tk", 150, y + 14, "kept", { anchor: "end", size: 13 }));
      out.push({ k: "box", id: "b-out", x: 160, y, w: sx(kept), h: 20, state: at >= STAGES.length ? "done" : "ghost" });
      out.push(label("ck", 160 + sx(kept) + 8, y + 15, at >= STAGES.length ? kept.toLocaleString("en-US") : "", { anchor: "start", size: 13, variant: "mono" }));
      return out.map(down(34));
    });
    const panels = (at) => [
      { label: "still in", value: (at < 0 ? run.arrived : left[Math.min(at, left.length - 1)]).toLocaleString("en-US") },
      { label: "removed so far", value: (run.arrived - (at < 0 ? run.arrived : left[Math.min(at, left.length - 1)])).toLocaleString("en-US") },
    ];
    rec.snap(`${run.arrived.toLocaleString("en-US")} made-up stories arrive. We planted the defects ourselves, so we know what each stage should find: 1, 5, 1, 200, 30 and 20.`, { at: -1, panels: panels(-1) });
    STAGES.forEach((s, i) => {
      let text;
      if (i === 0 && params.normalise === "no") text = `Without normalising first, ${removed[0]} stories are thrown out for strange characters. 102 of them are good stories whose only fault is a curly quotation mark.`;
      else if (i === 5 && params.gentle === "off") text = "The filter is off, so the 20 stories with a violent word go into training. In Stage 7 you can measure what difference that makes.";
      else text = `${s.why} Removed here: ${removed[i]}. For example: “${run.examples[i]}”`;
      rec.snap(text, { at: i, panels: panels(i) });
    });
    const right = kept === 3000;
    const good = kept - (params.gentle === "off" ? run.plain[5] : 0);  // the violent stories are not among the 3,000 good ones
    rec.snap(
      right
        ? "3,000 stories are kept, exactly the number of good ones we put in. Every stage caught what was planted for it and nothing else. Now the funnel can be trusted with a file whose defects nobody counted."
        : good < 3000
          ? `Only ${good.toLocaleString("en-US")} of the 3,000 good stories are kept${good < kept ? `, along with the ${kept - good} that the filter would have set aside` : ""}. The order of the steps matters: repair what can be repaired before you judge.`
          : `${kept.toLocaleString("en-US")} stories are kept: the 3,000 good ones and 20 that the filter would have set aside.`,
      { at: STAGES.length, panels: [{ label: "kept", value: kept.toLocaleString("en-US"), state: right ? "done" : "warn" }, { label: "good stories put in", value: "3,000" }] },
    );
    return { frames: rec.frames };
  },
};
