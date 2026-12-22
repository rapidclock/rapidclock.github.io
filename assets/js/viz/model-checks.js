// The six checks of /ai/capstone/the-model/ against bugs planted in model.py.
// Every number was printed by the page's program with that one line changed
// and the stops removed, so that all six checks report. PASS repeats the
// program's own conditions.
import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

const CHECKS = [
  { name: "1. Count the weights", asks: "built = counted by hand" },
  { name: "2. Loss before training", asks: "close to ln(300) = 5.704" },
  { name: "3. Change token 20", asks: "earlier scores must not move" },
  { name: "4. With and without a cache", asks: "the same scores and tokens" },
  { name: "5. Positions", asks: "distance counts, place does not" },
  { name: "6. Learn one batch", asks: "loss near 0, and recite it" },
];

// For each bug: what the six checks printed, and whether each passed.
const BUGS = {
  none: {
    label: "No bug",
    change: "The model as the page builds it.",
    said: ["153,280 = 153,280", "5.701", "0 before, 1.52 after", "differ by 2.4e-07, same tokens", "shifted: 2.4e-07, swapped: 0.019", "loss 0.010, recites: yes"],
    pass: [1, 1, 1, 1, 1, 1],
    notes: {},
    end: "All six pass. That does not prove the model is good. It shows that it is wired the way you meant, which is what you need before you spend hours training it.",
  },
  nomask: {
    label: "No causal mask",
    change: "Attention may look at later tokens.",
    said: ["153,280 = 153,280", "5.694", "0.03 before, 1.56 after", "differ by 0.40, same tokens", "shifted: 3.6e-07, swapped: 0.019", "loss 0.012, recites: no"],
    pass: [1, 1, 0, 0, 1, 0],
    notes: {
      2: "Token 20 was changed and the scores at positions 0 to 19 moved by 0.03. They can see the future. In training, the answer to every question is the next token, so this model is reading the answers.",
      3: "A cache holds only the past, so the cached run cannot look ahead and the full run can. Their scores differ by 0.40.",
      5: "The loss fell to 0.012, as low as the correct model's 0.010. Then it could not continue its own first 8 tokens, because when it writes there is no future to copy from.",
    },
    end: "This is the bug to fear. The loss falls as well as it does for the correct model. Only a check that asks the right question notices.",
  },
  biginit: {
    label: "Weights start ten times larger",
    change: "Starting weights are drawn with spread 0.2, not 0.02.",
    said: ["153,280 = 153,280", "7.062", "0 before, 6.98 after", "differ by 6.0e-06, same tokens", "shifted: 3.5e-05, swapped: 0.000", "loss 0.002, recites: yes"],
    pass: [1, 0, 1, 1, 0, 1],
    notes: {
      1: "A model that knows nothing should spread its bets evenly and pay ln(300) = 5.704. This one pays 7.062: it starts out confidently wrong, and the first steps of training are spent unlearning that.",
      4: "With weights this large the attention of the one-block model fixes on a single token, so swapping two others changes nothing it looks at.",
    },
    end: "On one small batch it still learns. On real data such a start costs the early steps, and with a deeper model it can blow up.",
  },
  bias: {
    label: "A bias left on",
    change: "The query layer is made without bias=False.",
    said: ["153,472 ≠ 153,280", "5.707", "0 before, 1.61 after", "differ by 6.0e-07, same tokens", "shifted: 3.6e-07, swapped: 0.759", "loss 0.011, recites: yes"],
    pass: [0, 1, 1, 1, 1, 1],
    notes: {
      0: "192 weights more than the pencil said: 64 for each of 3 blocks. The model works. It is just not the model you described, and the count is the cheapest way to find out.",
    },
    end: "Harmless here. The same check catches an embedding that was meant to be shared and is not, which costs a fifth of the weights.",
  },
  rotq: {
    label: "Only the queries are turned",
    change: "Keys are left unrotated.",
    said: ["153,280 = 153,280", "5.701", "0 before, 1.52 after", "differ by 1.5e-07, same tokens", "shifted: 6.3e-03, swapped: 0.000", "loss 0.010, recites: yes"],
    pass: [1, 1, 1, 1, 0, 1],
    notes: {
      4: "Moving the whole text 64 places changed the scores by 0.006. The distance between tokens is the same as before, so nothing should move. A query turned by its position, against a key that was not turned, depends on where the query sits.",
    },
    end: "It learns the batch, because any signal about position is enough to memorise 32 tokens. What it learns about 'two tokens back' would not carry from one place in a text to another.",
  },
  noturn: {
    label: "No positions at all",
    change: "Neither queries nor keys are turned.",
    said: ["153,280 = 153,280", "5.701", "0 before, 1.52 after", "differ by 4.8e-07, same tokens", "shifted: 0, swapped: 0.000", "loss 0.010, recites: yes"],
    pass: [1, 1, 1, 1, 0, 1],
    notes: {
      4: "Two early tokens were swapped and the last position's scores did not move at all. To this model a text is a bag of tokens: 'dog bites man' and 'man bites dog' are one and the same.",
    },
    end: "It even recites the batch, since each of these random texts is a different bag. On real language it would be badly held back, and nothing would crash.",
  },
  nokeep: {
    label: "The cache is never filled",
    change: "The line that stores keys and values is missing.",
    said: ["153,280 = 153,280", "5.701", "0 before, 1.52 after", "differ by 0.38, same tokens", "shifted: 2.4e-07, swapped: 0.019", "loss 0.010, recites: no"],
    pass: [1, 1, 1, 0, 1, 0],
    notes: {
      3: "Each piece of the text was scored as if nothing came before it. The scores differ from the full run by 0.38.",
      5: "Training does not use the cache, so the loss is fine. Writing does, and each new token is chosen from the last token alone.",
    },
    end: "Training looked perfect. The bug lives only in the path that generates text, which is why the last check also generates.",
  },
  maskoff1: {
    label: "Cached mask off by one",
    change: "With a cache, each token may see one token ahead.",
    said: ["153,280 = 153,280", "5.701", "0 before, 1.52 after", "differ by 0.31, same tokens", "shifted: 2.4e-07, swapped: 0.019", "loss 0.010, recites: yes"],
    pass: [1, 1, 1, 0, 1, 1],
    notes: {
      3: "When several tokens enter a cached run together, as a prompt does, each saw its right-hand neighbour. The scores differ by 0.31.",
    },
    end: "One token at a time there is no neighbour to see, so generation looked right. It would have been wrong for every prompt longer than one token.",
  },
  nostartcache: {
    label: "Cached positions start at zero",
    change: "With a cache, every new piece is given positions 0, 1, 2…",
    said: ["153,280 = 153,280", "5.701", "0 before, 1.52 after", "differ by 3.1e-03, same tokens", "shifted: 2.4e-07, swapped: 0.019", "loss 0.010, recites: yes"],
    pass: [1, 1, 1, 0, 1, 1],
    notes: {
      3: "The new token was turned as if it stood at the start, while the stored keys kept their true positions. Every distance is wrong, and the scores drift by 0.003. In an untrained model that is small. In a trained one it garbles the text.",
    },
    end: "The smallest number on this page that still means a real bug. Compare scores, not only the chosen tokens: the 16 tokens came out the same by luck.",
  },
  nores: {
    label: "The MLP replaces the stream",
    change: "The block returns the MLP's result without adding it to x.",
    said: ["153,280 = 153,280", "5.743", "0 before, 0.08 after", "differ by 3.6e-07, same tokens", "shifted: 3.0e-07, swapped: 0.021", "loss 3.331, recites: no"],
    pass: [1, 1, 1, 1, 1, 0],
    notes: {
      5: "After 150 steps on 62 tokens the loss is still 3.331. A healthy model of this size learns them by heart in seconds. Without the shortcut around each MLP, the token's own vector is gone after the first block.",
    },
    end: "Five checks about wiring passed, and the model cannot learn. Overfitting one batch is the oldest test in the trade for that reason.",
  },
  nonorm: {
    label: "The last norm is forgotten",
    change: "Scores are read from the stream without the final norm.",
    said: ["153,280 = 153,280", "5.703", "0 before, 0.04 after", "differ by 4.2e-09, same tokens", "shifted: 3.7e-09, swapped: 0.016", "loss 0.001, recites: yes"],
    pass: [1, 1, 1, 1, 1, 1],
    notes: {},
    end: "All six pass, and the model is not the one you meant. These checks see broken wiring. Whether a design choice makes the model better or worse is a question only a training run on real text can answer.",
  },
};

const Y = (i) => 62 + i * 50;

export default {
  title: "Six checks against planted bugs",
  size: [760, 380],
  layout: "wide",
  legend: [["active", "being checked"], ["done", "passed"], ["warn", "failed"]],
  fields: [
    { name: "bug", label: "Plant a bug", type: "select", value: "nomask", options: Object.entries(BUGS).map(([value, b]) => ({ value, label: b.label })) },
  ],
  runLabel: "Run the checks",
  setup(params) {
    const bug = BUGS[params.bug] || BUGS.none;
    const failed = bug.pass.map((p, i) => (p ? -1 : i)).filter((i) => i >= 0);
    const rec = new Recorder(({ at }) => {
      const out = [label("change", 24, 26, bug.change, { anchor: "start", size: 14 })];
      CHECKS.forEach((c, i) => {
        const shown = at >= i;
        const state = at === i ? "active" : shown ? (bug.pass[i] ? "done" : "warn") : null;
        out.push({ k: "box", id: `row${i}`, x: 20, y: Y(i) - 20, w: 720, h: 42, state: at === i ? "active" : shown && !bug.pass[i] ? "warn" : null });
        out.push(label(`n${i}`, 34, Y(i) - 4, c.name, { anchor: "start", size: 14 }));
        out.push(label(`a${i}`, 34, Y(i) + 13, c.asks, { anchor: "start", size: 11, variant: "muted" }));
        out.push(label(`v${i}`, 290, Y(i) + 3, shown ? bug.said[i] : "", { anchor: "start", size: 13, variant: "mono" }));
        out.push({ k: "dot", id: `m${i}`, x: 700, y: Y(i) + 1, r: 9, shape: shown && !bug.pass[i] ? "cross" : "circle", state: state || "ghost" });
        out.push(label(`w${i}`, 676, Y(i) + 5, shown ? (bug.pass[i] ? "pass" : "FAIL") : "", { anchor: "end", size: 12, state: shown ? (bug.pass[i] ? "done" : "warn") : null }));
      });
      return out;
    });
    const tally = (at) => [
      { label: "checks run", value: `${Math.max(0, at + 1)} of 6` },
      { label: "failed", value: String(failed.filter((i) => i <= at).length), state: failed.some((i) => i <= at) ? "warn" : undefined },
    ];
    rec.snap(`${bug.change} Nothing crashes. Before you step on: which of the six checks will notice?`, { at: -1, panels: tally(-1) });
    CHECKS.forEach((c, i) => {
      const note = bug.notes[i];
      rec.snap(bug.pass[i] ? `${c.name.slice(3)}: ${bug.said[i]}. Passed${failed.length && failed[0] > i ? ", so this check cannot see the bug" : ""}.` : note, { at: i, panels: tally(i) });
    });
    rec.snap(bug.end, { at: 6, panels: [{ label: "caught by", value: failed.length ? failed.map((i) => `check ${i + 1}`).join(", ") : "no check", state: failed.length || params.bug === "none" ? undefined : "warn" }] });
    return { frames: rec.frames };
  },
};
