// Photos that the model of "Project: Build a Vision-Language Model" never saw in training,
// and what it wrote about them, with and without the picture. Made by the finished models.
import { Recorder } from "./engine.js";
import { label, num } from "./ml-common.js";
import { picture } from "./image-common.js";

const DATA = await fetch(new URL("../../data/reader-gallery.json", import.meta.url)).then((r) => r.json());
const SHEET = new URL("../../data/reader-gallery.webp", import.meta.url).href;
const WIDE = 224;
const ACROSS = 6;

/** Break a sentence into lines of at most `most` letters, and at most `rows` lines. */
function lines(text, most, rows) {
  const out = [""];
  for (const word of text.split(/\s+/)) {
    const next = out[out.length - 1] ? `${out[out.length - 1]} ${word}` : word;
    if (next.length <= most) out[out.length - 1] = next;
    else if (out.length === rows) return [...out.slice(0, -1), `${out[rows - 1]} …`];
    else out.push(word);
  }
  return out;
}

export default {
  title: "What our model says about photos it never saw",
  size: [760, 440],
  layout: "wide",
  legend: [["done", "right"], ["warn", "wrong"]],
  fields: [
    { name: "n", label: "Photo", type: "range", min: 1, max: DATA.length, step: 1, value: 1, live: true },
    { name: "who", label: "Model", type: "select", value: "reader", options: [{ value: "reader", label: "Sees the photo" }, { value: "blind", label: "Blind" }] },
  ],
  setup(params) {
    const i = Math.round(num(params.n, 1, 1, DATA.length)) - 1;
    const who = params.who === "blind" ? "blind" : "reader";
    const photo = DATA[i];
    const right = photo.ask.filter((q) => (q[who] === "yes") === q.there).length;
    const rec = new Recorder(() => {
      const out = [
        picture("photo", SHEET, [WIDE * ACROSS, WIDE * Math.ceil(DATA.length / ACROSS)], 20, 16, 290, {
          h: 290, crop: [WIDE * (i % ACROSS), WIDE * Math.floor(i / ACROSS), WIDE, WIDE], smooth: true, state: who === "blind" ? "muted" : undefined,
        }),
        label("by", 20, 320, `Photo: ${photo.by}, CC BY 2.0`, { anchor: "start", size: 11, variant: "muted" }),
        label("mt", 335, 26, who === "blind" ? "The blind model's description" : "The model's description", { anchor: "start", size: 12, variant: "muted" }),
        label("pt", 335, 186, "What a person said about it", { anchor: "start", size: 12, variant: "muted" }),
      ];
      lines(photo[who], 56, 7).forEach((t, j) => out.push(label(`m${j}`, 335, 48 + 19 * j, t, { anchor: "start", size: 14 })));
      lines(photo.person, 66, 7).forEach((t, j) => out.push(label(`p${j}`, 335, 206 + 17 * j, t, { anchor: "start", size: 12 })));
      photo.ask.forEach((q, j) => {
        const x = 20 + 122 * j;
        const good = (q[who] === "yes") === q.there;
        out.push({ k: "box", id: `q${j}`, x, y: 352, w: 114, h: 62, state: good ? "done" : "warn" });
        out.push(label(`qt${j}`, x + 57, 370, `${q.thing}?`, { size: 12 }));
        out.push(label(`qa${j}`, x + 57, 390, q[who], { size: 15 }));
        out.push(label(`qr${j}`, x + 57, 406, good ? "right" : `wrong: ${q.there ? "it is there" : "not there"}`, { size: 10, variant: "muted" }));
      });
      return out;
    });
    rec.snap(who === "blind" ? "This model was trained without pictures and gets none now. It writes the most ordinary sentence it knows." : "Read the sentence and look at the photo. What is right, what is wrong, and what was made up?", {
      panels: [{ label: "yes-or-no questions right", value: `${right} of ${photo.ask.length}` }],
    });
    return { frames: rec.frames };
  },
};
