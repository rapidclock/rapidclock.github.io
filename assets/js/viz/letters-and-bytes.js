// What you see, what the text is made of, and what is stored: three rows for the
// same word. Turning it round or cutting it shows what happens when a program
// takes bytes for letters.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const H = 344;
const ROWS = { seen: 58, chars: 140, bytes: 222, result: 306 };

const decoder = new TextDecoder("utf-8");
const encoder = new TextEncoder();

function parts(text) {
  const split = typeof Intl !== "undefined" && Intl.Segmenter
    ? [...new Intl.Segmenter("en", { granularity: "grapheme" }).segment(text)].map((x) => x.segment)
    : [...text];
  const seen = [];
  const chars = [];
  const bytes = [];
  for (const sign of split) {
    const s = { sign, chars: [] };
    seen.push(s);
    for (const char of sign) {
      const c = { char, code: char.codePointAt(0), bytes: [] };
      s.chars.push(c);
      chars.push(c);
      for (const byte of encoder.encode(char)) {
        const b = { byte, first: c.bytes.length === 0 };
        c.bytes.push(b);
        bytes.push(b);
      }
    }
  }
  return { seen, chars, bytes };
}

function draw(s) {
  const { seen, chars, bytes } = s.parts;
  const step = Math.min(44, (W - 130) / bytes.length);
  const x0 = 112;
  bytes.forEach((b, i) => (b.x = x0 + (i + 0.5) * step));
  for (const c of chars) c.x = (c.bytes[0].x + c.bytes.at(-1).x) / 2;
  for (const g of seen) g.x = (g.chars[0].x + g.chars.at(-1).x) / 2;
  const scene = [
    { k: "text", id: "l1", x: 8, y: ROWS.seen + 4, text: "you see", anchor: "start", size: 13 },
    { k: "text", id: "l2", x: 8, y: ROWS.chars - 2, text: "characters", anchor: "start", size: 13 },
    { k: "text", id: "l3", x: 8, y: ROWS.bytes + 4, text: "bytes", anchor: "start", size: 13 },
  ];
  seen.forEach((g, i) => {
    g.chars.forEach((c) => scene.push({ k: "edge", id: `eg${c.bytes[0].x}`, x1: g.x, y1: ROWS.seen + 18, x2: c.x, y2: ROWS.chars - 20 }));
    scene.push({ k: "node", id: `g${i}`, x: g.x, y: ROWS.seen, shape: "rect", w: Math.max(28, step - 6), h: 36, label: g.sign, state: g.state });
  });
  chars.forEach((c, i) => {
    c.bytes.forEach((b) => scene.push({ k: "edge", id: `ec${b.x}`, x1: c.x, y1: ROWS.chars + 20, x2: b.x, y2: ROWS.bytes - 16 }));
    scene.push({ k: "node", id: `c${i}`, x: c.x, y: ROWS.chars, shape: "rect", w: Math.max(26, Math.min(56, c.bytes.length * step - 6)), h: 40, label: String(c.code), state: c.state });
  });
  bytes.forEach((b, i) => {
    scene.push({ k: "node", id: `b${i}`, x: b.x, y: ROWS.bytes, shape: "rect", w: step - 5, h: 32, label: String(b.byte), state: b.state });
  });
  if (s.result != null) {
    scene.push(
      { k: "text", id: "l4", x: 8, y: ROWS.result + 4, text: s.resultName, anchor: "start", size: 13 },
      { k: "text", id: "res", x: x0, y: ROWS.result + 5, text: s.result === "" ? "(nothing)" : s.result, anchor: "start", size: 20, state: s.bad ? "bad" : "done" },
    );
  }
  return scene;
}

const plural = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;

export default {
  title: "One word, three lengths",
  size: [W, H],
  legend: [
    ["active", "looked at"],
    ["compare", "belongs to the character before it"],
    ["bad", "broken"],
  ],
  fields: [
    {
      name: "word", label: "Example", type: "select", value: "one",
      options: [
        { value: "one", label: "ë as one character", sets: { text: "Zo\u00eb" } },
        { value: "two", label: "ë as e and two dots", sets: { text: "Zoe\u0308" } },
        { value: "plain", label: "only plain letters", sets: { text: "otto" } },
        { value: "signs", label: "a price and a smile", sets: { text: "5 \u20ac \u{1f642}" } },
        { value: "thumb", label: "a thumb with a colour", sets: { text: "ok\u{1f44d}\u{1f3fd}" } },
      ],
    },
    { name: "text", label: "Text", value: "Zo\u00eb", size: 12 },
    {
      name: "job", label: "Job", type: "select", value: "count",
      options: [
        { value: "count", label: "how long is it?" },
        { value: "chars", label: "turn the characters round" },
        { value: "bytes", label: "turn the bytes round" },
        { value: "cut", label: "keep only the first bytes" },
      ],
    },
    { name: "keep", label: "Bytes", type: "number", value: 3, when: { job: "cut" } },
  ],
  runLabel: "Show",

  setup(params) {
    const text = String(params.text ?? "");
    if (!text) throw inputError("Type a short word.");
    const p = parts(text);
    if (p.bytes.length > 20) throw inputError("That is too long for this picture. Take a text with at most 20 bytes.");
    const s = { parts: p, result: null, resultName: "", bad: false };
    const rec = new Recorder(() => draw(s));
    const panels = [
      { label: "You see", value: p.seen.length },
      { label: "Characters", value: p.chars.length },
      { label: "Bytes", value: p.bytes.length },
    ];
    const snap = (caption) => rec.snap(caption, { panels });
    const clear = () => [...p.seen, ...p.chars, ...p.bytes].forEach((x) => (x.state = undefined));

    if (params.job === "chars" || params.job === "bytes") {
      const byBytes = params.job === "bytes";
      snap(byBytes ? "Now take the bytes, beginning with the last one, and write them down in that order." : "Now take the characters, beginning with the last one. The bytes of each one stay together.");
      s.resultName = "result";
      if (byBytes) {
        p.bytes.forEach((b) => (b.state = "active"));
        s.result = decoder.decode(Uint8Array.from(p.bytes.map((b) => b.byte).reverse()));
      } else {
        p.chars.forEach((c) => (c.state = "active"));
        s.result = p.chars.map((c) => c.char).reverse().join("");
      }
      const right = p.seen.map((g) => g.sign).reverse().join("");
      s.bad = s.result !== right;
      if (!s.bad) snap(byBytes ? "It is right. <strong>That was luck</strong>: every character in this word is a single byte." : "It is right.");
      else snap(byBytes ? "The bytes of one character have changed their order as well. That is no character any more, and � says so." : "The two parts of one sign have changed places. Now the second part belongs to the wrong letter, or to none.");
      return { state: s, frames: rec.frames };
    }

    if (params.job === "cut") {
      const keep = Math.max(0, Math.min(p.bytes.length, Math.round(Number(params.keep)) || 0));
      p.bytes.slice(0, keep).forEach((b) => (b.state = "active"));
      s.resultName = "result";
      const raw = decoder.decode(Uint8Array.from(p.bytes.slice(0, keep).map((b) => b.byte)));
      s.result = raw;
      const next = p.bytes[keep];
      s.bad = Boolean(next && !next.first);
      snap(`Keep the first ${plural(keep, "byte")}, and throw away the others. ${s.bad ? "The cut goes <strong>through the middle of a character</strong>." : "The cut lies between two characters, so all is well."}`);
      if (s.bad) {
        let end = keep;
        while (end > 0 && !p.bytes[end].first) {
          p.bytes[end].state = "compare";
          end--;
        }
        p.bytes.forEach((b, i) => (b.state = i < end ? "active" : b.state));
        s.result = decoder.decode(Uint8Array.from(p.bytes.slice(0, end).map((b) => b.byte)));
        s.bad = false;
        const torn = p.seen.some((g) => g.chars.some((c, i) => i > 0 && c.bytes[0] === p.bytes[end]));
        snap(`So go back until a character begins. A byte from 128 to 191 is never a beginning. Then ${plural(end, "byte")} are left, and no character is broken.${torn ? " But one sign consisted of two characters, and has <strong>lost the second one</strong>." : ""}`);
      }
      return { state: s, frames: rec.frames };
    }

    snap("This is what you see. Below it is the same word as the computer knows it: numbers for the characters, and below them the bytes in which they are stored.");
    for (const g of p.seen) {
      clear();
      g.state = "active";
      g.chars.forEach((c) => { c.state = "active"; c.bytes.forEach((b) => (b.state = "active")); });
      const numbers = g.chars.map((c) => c.code).join(" and ");
      const n = g.chars.reduce((sum, c) => sum + c.bytes.length, 0);
      const name = g.sign === " " ? "The space" : `<strong>${g.sign}</strong>`;
      if (g.chars.length > 1) snap(`${name} looks like one sign. But it consists of <strong>${g.chars.length} characters</strong>, ${numbers}, in ${plural(n, "byte")}.`);
      else snap(`${name} is character number ${numbers}. ${n === 1 ? "Numbers up to 127 fit into one byte." : `That needs ${plural(n, "byte")}.`}`);
    }
    clear();
    const same = p.seen.length === p.chars.length && p.chars.length === p.bytes.length;
    snap(same ? `Here, all three lengths are ${p.bytes.length}. That is why so many programs work in the test, and break with the first é.` : `So how long is this text? <strong>${p.seen.length}</strong> signs that you see, <strong>${p.chars.length}</strong> characters, or <strong>${p.bytes.length}</strong> bytes. All three are right. They answer different questions.`);
    return { state: s, frames: rec.frames };
  },
};
