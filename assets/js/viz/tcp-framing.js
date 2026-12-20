// TCP delivers a byte stream, not messages. The sender's writes arrive in
// arbitrary chunks; the receiver has to find message boundaries itself.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const MAX_BYTES = 20;
const LEFT = 24;
const CELL = 26;
const GAP = 3;
const W = LEFT * 2 + MAX_BYTES * (CELL + GAP);
const H = 306;
const Y_SEND = 62;
const Y_RECV = 176;
const Y_BUF = 272;

const plural = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;
const label = (b) => (b.kind === "len" ? `#${b.value}` : b.value === "\n" ? "↵" : b.value);

function encode(messages, framing) {
  const bytes = [];
  messages.forEach((m, k) => {
    if (framing === "length") bytes.push({ kind: "len", value: m.length, msg: k });
    for (const ch of m) bytes.push({ kind: "data", value: ch, msg: k });
    if (framing === "newline") bytes.push({ kind: "data", value: "\n", msg: k, delim: true });
  });
  return bytes;
}

function x(i) {
  return LEFT + i * (CELL + GAP) + CELL / 2;
}

function draw(s, v) {
  const scene = [
    { k: "text", id: "l1", x: LEFT, y: Y_SEND - 30, text: "Sender wrote", variant: "muted", anchor: "start", size: 14 },
    { k: "text", id: "l2", x: LEFT, y: Y_RECV - 62, text: "recv() returned", variant: "muted", anchor: "start", size: 14 },
    { k: "text", id: "l3", x: LEFT, y: Y_BUF - 30, text: s.framing === "naive" ? "data: what this recv() returned, handled as one message" : "Receive buffer (waiting for the rest)", variant: "muted", anchor: "start", size: 14 },
  ];
  s.bytes.forEach((b, i) => {
    scene.push({ k: "node", id: `s${i}`, shape: "rect", x: x(i), y: Y_SEND, w: CELL, h: 30, label: label(b), state: b.kind === "len" || b.delim ? "path" : v.sent > i ? undefined : undefined });
  });
  // Delivered chunks, each outlined.
  let at = 0;
  s.chunks.slice(0, v.chunks).forEach((len, c) => {
    const from = at;
    const to = at + len - 1;
    scene.push({ k: "box", id: `ch${c}`, x: x(from) - CELL / 2 - 3, y: Y_RECV - 21, w: x(to) - x(from) + CELL + 6, h: 42, label: `#${c + 1}: ${len}B`, state: c === v.chunks - 1 ? "active" : undefined, variant: "outline" });
    for (let i = from; i <= to; i++) scene.push({ k: "node", id: `r${i}`, shape: "rect", x: x(i), y: Y_RECV, w: CELL, h: 30, label: label(s.bytes[i]), state: c === v.chunks - 1 ? "new" : undefined });
    at += len;
  });
  // Receive buffer: bytes not yet turned into messages.
  v.buffer.forEach((i, k) => {
    scene.push({ k: "node", id: `b${i}`, shape: "rect", x: x(k), y: Y_BUF, w: CELL, h: 30, label: label(s.bytes[i]), state: v.bufStates?.[i] });
  });
  if (!v.buffer.length) scene.push({ k: "text", id: "bempty", x: LEFT, y: Y_BUF, text: "empty", variant: "muted", anchor: "start", size: 13 });
  return scene;
}

export default {
  title: "Message framing over TCP",
  size: [W, H],
  legend: [
    ["new", "just received"],
    ["path", "framing bytes"],
    ["done", "complete message"],
    ["warn", "wrong boundary"],
  ],
  code: {
    naive: ["while True:", "  data = recv()", "  handle(data)", "  # one recv = one msg?"],
    newline: ["buf = b''", "while True:", "  buf += recv()", "  while b'\\n' in buf:", "    i = buf.index(b'\\n')", "    handle(buf[:i])", "    buf = buf[i+1:]"],
    length: ["buf = b''", "while True:", "  buf += recv()", "  while len(buf) > buf[0]:", "    n = buf[0]", "    handle(buf[1:1+n])", "    buf = buf[1+n:]"],
  },
  fields: [
    {
      name: "framing",
      label: "Receiver",
      type: "select",
      value: "naive",
      options: [
        { value: "naive", label: "Naive: one recv = one message" },
        { value: "newline", label: "Newline-delimited" },
        { value: "length", label: "Length-prefixed" },
      ],
    },
    { name: "messages", label: "Messages", value: "hello, hi, goodbye", size: 18, keep: true },
    { name: "chunks", label: "Network delivers chunks of", value: "4, 7, 2, 9", size: 10, keep: true },
  ],
  runLabel: "Run",

  setup(params) {
    const framing = ["naive", "newline", "length"].includes(params.framing) ? params.framing : "naive";
    const messages = String(params.messages ?? "")
      .split(",")
      .map((m) => m.trim().slice(0, 9))
      .filter(Boolean)
      .slice(0, 4);
    if (!messages.length) throw inputError("Type a few short messages, separated by commas.");
    const bytes = encode(messages, framing === "naive" ? "none" : framing);
    if (bytes.length > MAX_BYTES) throw inputError(`Keep the messages under ${MAX_BYTES} bytes in total so they fit.`);
    const sizes = parseNumbers(params.chunks, { min: 1, max: 20, limit: 10 });
    if (!sizes.length) throw inputError("Type some chunk sizes, such as 4, 7, 2.");
    const chunks = [];
    for (let left = bytes.length, k = 0; left > 0; k++) {
      const c = Math.min(left, sizes[k % sizes.length]);
      chunks.push(c);
      left -= c;
    }
    const s = { bytes, chunks, framing };
    const v = { chunks: 0, buffer: [], bufStates: {} };
    const rec = new Recorder(() => draw(s, v));
    const got = [];
    const panels = () => [{ label: "Messages handled", items: got.map((g) => ({ text: g.text, state: g.ok ? "done" : "warn" })), empty: "none yet" }];
    const code = framing;

    rec.snap(
      framing === "naive"
        ? `The sender made ${messages.length} separate writes: ${messages.map((m) => `"${m}"`).join(", ")}. TCP doesn't keep those boundaries: it's one stream of ${bytes.length} bytes.`
        : framing === "newline"
          ? `The sender ends every message with a newline (↵), so the receiver can find the ends again. ${bytes.length} bytes in total.`
          : `The sender puts each message's length (#n) in front of it, so the receiver knows how many bytes to wait for. Each #n cell is one byte holding a length. ${bytes.length} bytes in total.`,
      { code, line: 1, panels: panels() },
    );

    let at = 0;
    for (let c = 0; c < chunks.length; c++) {
      const idx = [];
      for (let i = 0; i < chunks[c]; i++) idx.push(at + i);
      at += chunks[c];
      v.chunks = c + 1;
      v.buffer.push(...idx);
      v.bufStates = Object.fromEntries(idx.map((i) => [i, "new"]));
      const text = idx.map((i) => label(bytes[i])).join("");
      rec.snap(`recv() returns ${plural(chunks[c], "byte")}: "${text}". The network decided where this chunk ends, not the sender.`, { code, line: framing === "naive" ? 2 : 3, panels: panels() });

      if (framing === "naive") {
        const msg = idx.map((i) => bytes[i].value).join("");
        const ok = messages.includes(msg) && idx.every((i) => bytes[i].msg === bytes[idx[0]].msg) && bytes[idx[0]].msg === messages.indexOf(msg);
        got.push({ text: msg, ok });
        v.bufStates = Object.fromEntries(idx.map((i) => [i, ok ? "done" : "warn"]));
        rec.snap(ok ? `Handled "${msg}", which happens to be a whole message. Lucky.` : `Handled "${msg}" as a message. It isn't one: it's ${new Set(idx.map((i) => bytes[i].msg)).size > 1 ? "pieces of different messages glued together" : "only part of a message"}.`, { code, line: 3, panels: panels() });
        v.buffer = [];
        continue;
      }

      // Pull out every complete message now in the buffer.
      for (;;) {
        let end = -1;
        if (framing === "newline") {
          const k = v.buffer.findIndex((i) => bytes[i].delim);
          if (k >= 0) end = k;
        } else if (v.buffer.length) {
          const n = bytes[v.buffer[0]].value;
          if (v.buffer.length >= 1 + n) end = n;
        }
        if (end < 0) {
          if (v.buffer.length) {
            v.bufStates = {};
            rec.snap(
              framing === "newline"
                ? `No newline in the buffer yet, so the message isn't complete. Keep the ${v.buffer.length} byte${v.buffer.length === 1 ? "" : "s"} and read more.`
                : `The prefix says ${bytes[v.buffer[0]].value} bytes, but only ${v.buffer.length - 1} ${v.buffer.length - 1 === 1 ? "has" : "have"} arrived. Keep them and read more.`,
              { code, line: 4, panels: panels() },
            );
          }
          break;
        }
        const take = v.buffer.slice(0, end + 1);
        const msg = take
          .filter((i) => bytes[i].kind === "data" && !bytes[i].delim)
          .map((i) => bytes[i].value)
          .join("");
        v.bufStates = Object.fromEntries(take.map((i) => [i, "done"]));
        got.push({ text: msg, ok: true });
        rec.snap(framing === "newline" ? `Found a newline: "${msg}" is complete. Handle it and drop it from the buffer.` : `All ${msg.length} bytes are here: "${msg}". Handle it and drop it from the buffer.`, { code, line: framing === "newline" ? 6 : 6, panels: panels() });
        v.buffer = v.buffer.slice(end + 1);
        v.bufStates = {};
      }
    }
    const bad = got.filter((g) => !g.ok).length;
    rec.snap(
      framing === "naive"
        ? bad
          ? `${got.length} "messages" handled, ${bad} of them wrong. Try other chunk sizes: the result changes every time, which is exactly what happens on a real network.`
          : "Every chunk happened to line up with a message. On a real network it won't always. Try chunk sizes of 4, 7, 2, 9."
        : `All ${got.length} messages recovered exactly, whatever the chunk sizes. Try changing them.`,
      { code, line: 1, panels: panels() },
    );
    return { frames: rec.frames };
  },
};
