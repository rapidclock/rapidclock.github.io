// Four test scores of the practice model, each taken apart, for /ai/capstone/testing/.
// Every mark comes from scripts/make_capstone_data.py (command "testing"), which runs the tests of evaluate.py.
import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

const DATA = (await fetch(new URL("../../data/capstone-runs.json", import.meta.url)).then((r) => r.json())).testing;
const CASES = [
  ["talk", "small talk: 62%"],
  ["short", "a short story: 100%"],
  ["words", "given words: 58%"],
  ["name", "a name: 100%"],
];
const TOP = 56; // the zoom buttons sit over the top right corner
const mark = (v) => (v ? "done" : "warn");

/** A row of dots, one per mark. */
function dots(id, marks, x, y, step = 16, r = 5.5) {
  return marks.map((m, i) => ({ k: "dot", id: `${id}${i}`, x: x + i * step, y, r, state: mark(m) }));
}

/** An axis from lo to hi with a range drawn on it. */
function axis(id, y, lo, hi, ticks, unit = "%") {
  const x0 = 150;
  const x1 = 590;
  const sx = (v) => x0 + ((v - lo) / (hi - lo)) * (x1 - x0);
  const prims = [{ k: "edge", id: `${id}-a`, x1: x0, y1: y, x2: x1, y2: y, state: "muted" }];
  ticks.forEach((v) => {
    prims.push({ k: "edge", id: `${id}-t${v}`, x1: sx(v), y1: y - 4, x2: sx(v), y2: y + 4, state: "muted" });
    prims.push(label(`${id}-l${v}`, sx(v), y + 20, `${v}${unit}`, { size: 11, variant: "muted" }));
  });
  const range = (key, text, [mid, low, high], row, state) => {
    const yy = y - 22 - row * 30;
    prims.push(label(`${id}-${key}-n`, x0 - 12, yy + 4, text, { anchor: "end", size: 12 }));
    prims.push({ k: "box", id: `${id}-${key}-b`, x: sx(low), y: yy - 7, w: Math.max(3, sx(high) - sx(low)), h: 14, state });
    prims.push({ k: "dot", id: `${id}-${key}-d`, x: sx(mid), y: yy, r: 5, state: "active" });
    prims.push(label(`${id}-${key}-v`, sx(high) + 10, yy + 4, `${mid}${unit} (${low} to ${high})`, { anchor: "start", size: 12, variant: "mono" }));
  };
  return { prims, range, sx };
}

function talk(rec) {
  const K = DATA.kinds.talk;
  const right = K.marks.filter(Boolean).length;
  const failing = DATA.talk.filter(([, passed]) => passed === 0);
  const longest = Math.max(...DATA["talk rows"].map(([, tokens]) => tokens));
  rec.draw = ({ view }) => {
    const out = [];
    if (view === "row" || view === "range") {
      out.push(label("h", 40, TOP, `Small talk: ${K.n} requests, in the order they were asked`, { anchor: "start", size: 13 }));
      out.push(...dots("m", K.marks, 48, TOP + 30, 22, 7));
      out.push(label("s", 40, TOP + 70, `${right} of ${K.n} obeyed: ${K.chat[0]}%`, { anchor: "start", size: 14, variant: "mono" }));
    }
    if (view === "range") {
      const A = axis("r", TOP + 190, 0, 100, [0, 25, 50, 75, 100]);
      A.range("chat", "resampled", K.chat, 0, "path");
      out.push(...A.prims);
    }
    if (view === "split") {
      out.push(label("h", 40, TOP, "The same marks, sorted by the words of the request", { anchor: "start", size: 13 }));
      DATA.talk.forEach(([words, passed, asked], i) => {
        const y = TOP + 28 + i * 26;
        out.push(label(`q${i}`, 250, y + 4, words, { anchor: "end", size: 12, state: passed === 0 ? "warn" : null }));
        out.push(...dots(`g${i}-`, Array.from({ length: asked }, (_, j) => j < passed), 272, y, 20, 6.5));
        out.push(label(`c${i}`, 272 + asked * 20 + 8, y + 4, `${passed} of ${asked}`, { anchor: "start", size: 12, variant: "mono" }));
      });
    }
    if (view === "rows") {
      const x0 = 250;
      const sx = (tokens) => x0 + (tokens / (longest + 6)) * 350;
      out.push(label("h", 40, TOP, "Each small-talk question in the training data: the length of its conversation, in tokens", { anchor: "start", size: 13 }));
      DATA["talk rows"].forEach(([words, tokens, count], i) => {
        const y = TOP + 24 + i * 21;
        const over = tokens > DATA.failed.context;
        out.push(label(`q${i}`, x0 - 10, y + 11, words, { anchor: "end", size: 12, state: over ? "warn" : null }));
        out.push({ k: "box", id: `b${i}`, x: x0, y, w: sx(tokens) - x0, h: 15, state: over ? "warn" : "path" });
        out.push(label(`n${i}`, sx(tokens) + 8, y + 12, over ? `${tokens}: all ${count} left out` : `${tokens}`, { anchor: "start", size: 11, variant: "mono", state: over ? "warn" : null }));
      });
      const y1 = TOP + 24 + DATA["talk rows"].length * 21 + 4;
      out.push({ k: "path", id: "limit", points: [[sx(DATA.failed.context), TOP + 16], [sx(DATA.failed.context), y1]], dashed: true, state: "active", width: 1.5 });
      out.push(label("limit-t", sx(DATA.failed.context), y1 + 14, `a row holds ${DATA.failed.context}`, { size: 11, state: "active" }));
    }
    return out;
  };
  rec.snap(`The score from Stage 5. ${right} of ${K.n} small-talk requests are answered with the right sentence.`, { view: "row" });
  rec.snap(`First, how sure is it? Draw ${K.n} of the ${K.n} marks at random, with repeats, 2,000 times. 95% of the shares fall between ${K.chat[1]}% and ${K.chat[2]}%. With ${K.n} requests the score is known that roughly, and no better.`, { view: "range" });
  rec.snap(`Now open the average. There are ${DATA.talk.length} different questions in it. ${DATA.talk.length - failing.length} are always answered correctly, and ${failing.length} never. The model is not ${K.chat[0]}% good at small talk.`, { view: "split" });
  rec.snap(`Why those ${failing.length}? Count them in the training data. The fixed replies are spelled out almost letter by letter, so a conversation with a long question does not fit into a row of ${DATA.failed.context} tokens, and Stage 5 leaves such a conversation out whole.`, { view: "rows" });
  rec.snap(`${DATA.failed["left out"]} of ${DATA.failed.training} conversations with these questions were left out. One per cent of the data, and every example of ${failing.length} questions. The model answers them like questions about the world, which is what they look like.`, {
    view: "rows",
    panels: [
      { label: "questions that always fail", value: `${failing.length} of ${DATA.talk.length}`, state: "warn" },
      { label: "their training conversations", value: String(DATA.failed.training) },
      { label: "of those, left out as too long", value: String(DATA.failed["left out"]), state: "warn" },
    ],
  });
}

function short(rec) {
  const K = DATA.kinds.short;
  const N = DATA.kinds.name;
  rec.draw = ({ before, other }) => {
    const out = [label("h1", 40, TOP, `The chat model: ${K.n} requests for a short story`, { anchor: "start", size: 13 })];
    out.push(...dots("a", K.marks, 48, TOP + 28, 20, 6.5));
    out.push(label("s1", 40, TOP + 62, `${K.chat[0]}% obeyed`, { anchor: "start", size: 14, variant: "mono" }));
    if (before) {
      out.push(label("h2", 40, TOP + 112, "The model before fine-tuning, which has never seen a request", { anchor: "start", size: 13 }));
      out.push(...dots("b", K["marks before"], 48, TOP + 140, 20, 6.5));
      out.push(label("s2", 40, TOP + 174, `${K.before[0]}% obeyed`, { anchor: "start", size: 14, variant: "mono", state: "warn" }));
    }
    if (other) {
      out.push(label("h3", 40, TOP + 224, "For comparison, a story about a name, before fine-tuning", { anchor: "start", size: 13 }));
      out.push(...dots("c", N["marks before"], 48, TOP + 252, 20, 6.5));
      out.push(label("s3", 40, TOP + 286, `${N.before[0]}% obeyed: a test that can tell the two models apart`, { anchor: "start", size: 14, variant: "mono" }));
    }
    return out;
  };
  rec.snap(`Every one of ${K.n} requests for a short story is obeyed: the reply has at most 80 words. A perfect score.`, {});
  rec.snap(`Give the same test to a model that cannot have the skill. Before fine-tuning it has never seen a request, and it scores ${K.before[0]}% as well. Every story it knows is shorter than 80 words, so whatever it writes passes.`, { before: true });
  rec.snap(`A test that cannot fail measures nothing. Compare the name test, where the model before fine-tuning gets ${N.before[0]}% and the chat model ${N.chat[0]}%. Run every new test on a model that ought to lose.`, {
    before: true,
    other: true,
    panels: [
      { label: "short story, chat model", value: `${K.chat[0]}%` },
      { label: "short story, before fine-tuning", value: `${K.before[0]}%`, state: "warn" },
      { label: "name, before fine-tuning", value: `${N.before[0]}%`, state: "done" },
    ],
  });
}

function words(rec) {
  const W = DATA.wording;
  const count = (a, b) => W.pairs.filter(([s, n]) => s === a && n === b).length;
  const groups = [["passes in both", 1, 1], ["only in the trained wording", 1, 0], ["only in the new wording", 0, 1], ["fails in both", 0, 0]];
  rec.draw = ({ view }) => {
    const out = [];
    if (view === "rows" || view === "ranges") {
      out.push(label("h", 40, TOP, `${W.n} requests for a story with given words, each asked twice`, { anchor: "start", size: 13 }));
      out.push(label("l1", 40, TOP + 32, "trained wording", { anchor: "start", size: 12 }));
      out.push(...dots("s", W.pairs.map(([s]) => s), 150, TOP + 28, 10, 4));
      out.push(label("l2", 40, TOP + 54, "new wording", { anchor: "start", size: 12 }));
      out.push(...dots("n", W.pairs.map(([, n]) => n), 150, TOP + 50, 10, 4));
    }
    if (view === "ranges") {
      const A = axis("r", TOP + 190, 0, 100, [0, 25, 50, 75, 100]);
      A.range("seen", "trained wording", W.seen, 1, "path");
      A.range("new", "new wording", W.new, 0, "compare");
      out.push(...A.prims);
    }
    if (view === "pairs" || view === "gap") {
      out.push(label("h", 40, TOP, "The same marks, request by request", { anchor: "start", size: 13 }));
      groups.forEach(([text, a, b], i) => {
        const y = TOP + 30 + i * 34;
        const n = count(a, b);
        out.push(label(`g${i}`, 40, y + 4, text, { anchor: "start", size: 12, state: a !== b ? "active" : null }));
        out.push(...dots(`ga${i}-`, Array(n).fill(a), 250, y - 6, 10, 4));
        out.push(...dots(`gb${i}-`, Array(n).fill(b), 250, y + 6, 10, 4));
        out.push(label(`gn${i}`, 250 + n * 10 + 8, y + 4, String(n), { anchor: "start", size: 12, variant: "mono" }));
      });
    }
    if (view === "gap") {
      const A = axis("d", TOP + 240, -50, 50, [-50, -25, 0, 25, 50], "");
      out.push({ k: "path", id: "zero", points: [[A.sx(0), TOP + 190], [A.sx(0), TOP + 244]], dashed: true, state: "muted", width: 1 });
      A.range("gap", "new minus trained", W.gap, 0, "warn");
      out.push(...A.prims);
    }
    return out;
  };
  const lost = count(1, 0);
  const won = count(0, 1);
  rec.snap(`The test uses a wording that was kept out of training. Here the same ${W.n} requests are also asked in a wording the model trained on. Each column of two dots is one request.`, { view: "rows" });
  rec.snap(`${W.seen[0]}% against ${W.new[0]}%. But the two ranges touch: ${W.seen[1]} to ${W.seen[2]}, and ${W.new[1]} to ${W.new[2]}. Read like this, the difference might be luck.`, { view: "ranges" });
  rec.snap(`That reading throws information away: the same requests were asked. Sort them. ${lost} requests pass only in the trained wording, and ${won} only in the new one. The rest get the same mark both times and say nothing about the difference.`, { view: "pairs" });
  rec.snap(`Take the range on the differences, request by request: ${W.gap[0]} points, from ${W.gap[1]} to ${W.gap[2]}. It stays clear of zero. Part of this skill was the memory of a sentence.`, {
    view: "gap",
    panels: [
      { label: "trained wording", value: `${W.seen[0]}%` },
      { label: "new wording", value: `${W.new[0]}%` },
      { label: "lost / gained by the new wording", value: `${lost} / ${won}`, state: "warn" },
      { label: "difference, by pairs", value: `${W.gap[0]} (${W.gap[1]} to ${W.gap[2]})`, state: "warn" },
    ],
  });
}

function name(rec) {
  const K = DATA.kinds.name;
  const floor = Math.round(100 - 300 / K.n);
  rec.draw = ({ view }) => {
    const out = [label("h", 40, TOP, `${K.n} requests for a story about a name`, { anchor: "start", size: 13 })];
    out.push(...dots("m", K.marks, 48, TOP + 28, 20, 6.5));
    out.push(label("s", 40, TOP + 62, `${K.chat[0]}% obeyed`, { anchor: "start", size: 14, variant: "mono" }));
    if (view) {
      out.push(label("h2", 40, TOP + 104, "One resample: 32 marks drawn from these 32, with repeats", { anchor: "start", size: 13 }));
      out.push(...dots("r", K.marks, 48, TOP + 130, 20, 6.5));
      const A = axis("r", TOP + 260, 80, 100, [80, 85, 90, 95, 100]);
      A.range("boot", "resampled", K.chat, view === "three" ? 1 : 0, "path");
      if (view === "three") A.range("three", "rule of three", [K.chat[0], floor, 100], 0, "done");
      out.push(...A.prims);
    }
    return out;
  };
  rec.snap(`${K.n} of ${K.n}. Does the model always obey a request for a name?`, {});
  rec.snap(`Resampling cannot say. Whichever ${K.n} marks are drawn, they are all passes, so every resample scores 100% and the range collapses to a point. The method has no failure to draw, and so cannot imagine one.`, { view: "boot" });
  rec.snap(`The rule of three: after n tries without a failure, the failure rate may still be about 3/n. Here 3/${K.n}, so the test has shown "at least ${floor}%". For "at least 99%" you would need 300 requests without a failure.`, {
    view: "three",
    panels: [
      { label: "obeyed", value: `${K.n} of ${K.n}` },
      { label: "range by resampling", value: "100 to 100", state: "warn" },
      { label: "range by the rule of three", value: `${floor} to 100`, state: "done" },
    ],
  });
}

export default {
  title: "Take a score apart",
  size: [760, 440],
  layout: "wide",
  legend: [["done", "obeyed"], ["warn", "not obeyed"], ["active", "the score"], ["path", "its range"]],
  fields: [{ name: "test", label: "Test", type: "select", value: "talk", options: CASES.map(([value, text]) => ({ value, label: text })) }],
  runLabel: "Take it apart",
  setup(params) {
    const which = { talk, short, words, name }[params.test] || talk;
    const holder = {};
    const rec = new Recorder((view) => holder.draw(view));
    const proxy = { snap: (text, view) => rec.snap(text, view), set draw(fn) { holder.draw = fn; } };
    which(proxy);
    return { frames: rec.frames };
  },
};
