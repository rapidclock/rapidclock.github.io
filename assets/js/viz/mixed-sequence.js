// One GPT writes a sequence of words and picture tiles. The order decides whether it draws or describes.
import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

const MASKS = { square: ["####", "####", "####", "####"], ring: ["####", "#..#", "#..#", "####"], cross: ["#..#", ".##.", ".##.", "#..#"] };
// What the page's trained model does. It draws "red ring left", which it never saw, as a square.
const CASES = {
  "blue cross": { words: ["blue", "cross", "right"], drawn: "cross", side: 1, colour: "blue" },
  "gold ring": { words: ["gold", "ring", "right"], drawn: "ring", side: 1, colour: "gold" },
  "red ring": { words: ["red", "ring", "left"], drawn: "square", side: 0, colour: "red" },
};
const STATES = { red: "warn", blue: "active", gold: "done" };

export default {
  title: "Draw or describe",
  size: [760, 400],
  layout: "wide",
  legend: false,
  fields: [
    { name: "order", label: "Order", type: "select", value: "text", options: [{ value: "text", label: "Text first" }, { value: "picture", label: "Picture first" }] },
    { name: "what", label: "Content", type: "select", value: "gold ring", options: Object.keys(CASES).map((c) => ({ value: c, label: c })) },
  ],
  setup(params) {
    const c = CASES[params.what] ?? CASES["gold ring"];
    const textFirst = params.order !== "picture";
    const shape = textFirst ? c.drawn : c.words[1];
    const tiles = [];
    for (let y = 0; y < 4; y++) for (let x = 0; x < 8; x++) {
      const inside = Math.floor(x / 4) === c.side && MASKS[shape][y][x % 4] === "#";
      tiles.push({ kind: "tile", on: inside });
    }
    const text = [{ kind: "mark", name: "<text>" }, ...c.words.map((name) => ({ kind: "word", name }))];
    const image = [{ kind: "mark", name: "<image>" }, ...tiles];
    const sequence = textFirst ? [...text, ...image] : [...image, ...text];
    const given = textFirst ? text.length + 1 : image.length + 1;
    let shown = given;

    const rec = new Recorder(() => {
      const out = [label("s", 30, 30, "The sequence", { anchor: "start" })];
      let [x, y] = [30, 48];
      let tile = 0;
      const said = [];
      sequence.slice(0, shown).forEach((t, i) => {
        const w = t.kind === "tile" ? 26 : 66;
        if (x + w > 735) [x, y] = [30, y + 36];
        const fresh = i === shown - 1 && i >= given;
        const state = t.kind === "tile" ? (t.on ? STATES[c.colour] : undefined) : fresh ? "active" : undefined;
        out.push({ k: "node", id: `t${i}`, shape: "rect", x: x + w / 2, y: y + 14, w, h: 28, label: t.kind === "tile" ? (t.on ? c.colour[0].toUpperCase() : "·") : t.name, state });
        x += w + 4;
        if (t.kind === "tile") {
          const [cx, cy] = [240 + (tile % 8) * 36, 222 + Math.floor(tile / 8) * 36];
          out.push({ k: "box", id: `p${tile}`, x: cx, y: cy, w: 34, h: 34, state: t.on ? STATES[c.colour] : undefined, variant: t.on ? undefined : "outline" });
          tile++;
        }
        if (t.kind === "word") said.push(t.name);
      });
      out.push(label("pl", 384, 206, textFirst ? "drawn by the model" : "given to the model", { size: 12, variant: "muted" }));
      out.push({ k: "box", id: "frame", x: 236, y: 218, w: 294, h: 150, variant: "outline" });
      out.push(label("wl", 120, 250, textFirst ? "asked for" : "says", { size: 12, variant: "muted" }));
      out.push(label("w", 120, 280, said.join(" ") || "…", { size: 17 }));
      return out;
    });

    const panels = () => ({ panels: [{ label: "given", value: `${given} tokens` }, { label: "predicted so far", value: `${shown - given} tokens` }] });
    rec.snap(textFirst ? "The words and the marker &lt;image&gt; are given. The model predicts what comes next." : "The picture and the marker &lt;text&gt; are given. The model predicts what comes next.", panels());
    while (shown < sequence.length) {
      shown++;
      const t = sequence[shown - 1];
      const n = shown - given;
      rec.snap(
        t.kind === "word" ? `The likeliest next token is the word “${t.name}”.` : `Token ${n} of the picture: ${t.on ? `a ${c.colour} tile` : "an empty tile"}. It looks at the words and at all tiles so far.`,
        panels(),
      );
    }
    rec.snap(
      textFirst
        ? c.drawn === c.words[1] ? "A drawing, made by a next-token predictor." : "Asked for a ring, it drew a square. “Red ring left” was kept out of its training, and it fell back on something it knew."
        : "A description, made by the same weights.",
      panels(),
    );
    return { frames: rec.frames };
  },
};
