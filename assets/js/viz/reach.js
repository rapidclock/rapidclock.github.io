// The fewest jumps: the dynamic program looks back from every stone. The
// greedy one only needs to know how far the present wave can get.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const W = 760;
const H = 300;

const CODE = {
  wave: ["count = end = furthest = 0", "for each stone before goal:", "  furthest = max(furthest,", "    here + jump[here])", "  if here == end:", "    count += 1", "    end = furthest", "return count"],
  table: ["fewest[0] = 0", "for each stone:", "  for each earlier stone", "    that can reach it:", "    1 + fewest[earlier]", "  keep the smallest", "return the last one"],
};

export default {
  title: "The wave of stones",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "standing here"],
    ["path", "in reach with one more jump"],
    ["done", "already in reach"],
    ["compare", "looked at"],
  ],
  code: CODE,
  runLabel: "Run",
  fields: [
    {
      name: "how",
      label: "Solve it",
      type: "select",
      value: "wave",
      options: [
        { value: "table", label: "With a table (looks back)" },
        { value: "wave", label: "Greedy (looks ahead)" },
      ],
    },
    { name: "jumps", label: "Longest jump from each stone", value: "2, 3, 1, 1, 4, 1, 1, 0", size: 24 },
  ],

  setup(params) {
    const jumps = parseNumbers(params.jumps, { min: 0, max: 12, limit: 12 });
    if (jumps.length < 2) throw inputError("Type at least two numbers.");
    const n = jumps.length;
    const how = CODE[params.how] ? params.how : "wave";
    const step = Math.min(84, (W - 80) / n);
    const X = (i) => 56 + i * step;
    let states = {};
    let under = {};
    let arcs = [];
    let waves = [];
    const rec = new Recorder(() => {
      const scene = [];
      waves.forEach((w, i) => scene.push({ k: "box", id: `w${i}`, x: X(w.from) - step / 2 + 2, y: 124, w: X(w.to) - X(w.from) + step - 4, h: 74, label: `${i} ${i === 1 ? "jump" : "jumps"}`, variant: "outline", state: i === waves.length - 1 ? "path" : undefined }));
      jumps.forEach((j, i) => {
        scene.push({ k: "node", id: `s${i}`, x: X(i), y: 162, r: 20, label: String(j), state: states[i] });
        scene.push({ k: "text", id: `i${i}`, x: X(i), y: 216, text: i === n - 1 ? "goal" : String(i), anchor: "middle", variant: "muted", size: 13 });
        if (under[i] !== undefined) scene.push({ k: "text", id: `u${i}`, x: X(i), y: 250, text: String(under[i]), anchor: "middle", size: 18 });
      });
      if (how === "table") scene.push({ k: "text", id: "ut", x: 14, y: 280, text: "fewest jumps to each stone, above this line", anchor: "start", variant: "muted", size: 13 });
      arcs.forEach(([a, b, best], i) => {
        const h = 30 + Math.min(70, Math.abs(X(b) - X(a)) * 0.35);
        const points = Array.from({ length: 13 }, (_, k) => [X(a) + ((X(b) - X(a)) * k) / 12, 140 - h * 4 * (k / 12) * (1 - k / 12)]);
        scene.push({ k: "path", id: `a${i}`, points, arrow: true, dashed: !best, width: best ? 3 : 1.6, state: best ? "path" : "compare" });
      });
      return scene;
    });
    let looks = 0;
    const snap = (text, line, panels = []) => rec.snap(text, { line, code: how, panels: [...panels, { label: "Looks", value: looks }] });

    if (how === "table") {
      const fewest = [0];
      under = { 0: 0 };
      states = { 0: "done" };
      snap("Field i: the fewest jumps to stone i. We begin on stone 0, so that is 0.", 1);
      for (let i = 1; i < n; i++) {
        const from = [];
        for (let j = 0; j < i; j++) {
          looks++;
          if (j + jumps[j] >= i && fewest[j] < Infinity) from.push(j);
        }
        fewest.push(from.length ? 1 + Math.min(...from.map((j) => fewest[j])) : Infinity);
        const best = from.find((j) => fewest[j] + 1 === fewest[i]);
        arcs = from.map((j) => [j, i, j === best]);
        under[i] = from.length ? fewest[i] : "–";
        states = { ...Object.fromEntries(from.map((j) => [j, j === best ? "path" : "compare"])), [i]: "active" };
        snap(from.length ? `Stone ${i} can be reached from ${from.length === 1 ? "stone" : "the stones"} ${from.join(", ")}. The best of them needs ${fewest[best]}, so this one needs ${fewest[i]}.` : `No earlier stone reaches stone ${i}.`, 5);
      }
      arcs = [];
      states = { [n - 1]: "done" };
      snap(`${fewest[n - 1] < Infinity ? `The goal needs ${fewest[n - 1]} jumps.` : "The goal is out of reach."} Look at the row of answers: ${fewest.map((v) => (v < Infinity ? v : "–")).join(" ")}. It never goes down again. So it falls into blocks of equal numbers, and a block is all we have to know.`, 7);
      return { state: {}, frames: rec.frames };
    }

    let count = 0;
    let end = 0;
    let furthest = 0;
    waves = [{ from: 0, to: 0 }];
    states = { 0: "active" };
    snap("With 0 jumps we can stand on one stone only: the first. Where can ONE more jump take us?", 1);
    for (let here = 0; here < n - 1; here++) {
      looks++;
      const reach = Math.min(n - 1, here + jumps[here]);
      const before = furthest;
      furthest = Math.max(furthest, reach);
      arcs = reach > here ? [[here, reach, reach > before]] : [];
      states = {};
      for (let i = 0; i <= end; i++) states[i] = "done";
      for (let i = end + 1; i <= furthest; i++) states[i] = "path";
      states[here] = "active";
      snap(`From stone ${here}, a jump reaches stone ${reach}. ${reach > before ? `That is a new record: everything up to stone ${furthest} is possible with ${count + 1} ${count ? "jumps" : "jump"}.` : `The record of this wave is still ${furthest}.`}`, 3, [{ label: "Furthest", value: furthest }]);
      if (here === end) {
        if (furthest === here) {
          arcs = [];
          states[here] = "warn";
          snap(`All stones up to here have been tried, and nobody gets further than stone ${here}. The goal is out of reach.`, 5, [{ label: "Furthest", value: furthest }]);
          return { state: {}, frames: rec.frames };
        }
        waves.push({ from: end + 1, to: furthest });
        count++;
        end = furthest;
        arcs = [];
        for (let i = 0; i <= end; i++) states[i] = "done";
        snap(`The wave is used up, so now one more jump is really needed. With ${count} ${count === 1 ? "jump" : "jumps"} we can stand anywhere up to stone ${end}. We never had to decide on WHICH stone.`, 6, [{ label: "Furthest", value: furthest }]);
        if (end >= n - 1) break;
      }
    }
    states = { [n - 1]: "done" };
    snap(`The goal is in the wave with ${count} jumps. One look at each stone was enough.`, 8);
    return { state: {}, frames: rec.frames };
  },
};
