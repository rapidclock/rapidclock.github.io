// Ring buffer (circular queue): a fixed array with read and write indexes
// that wrap around. Shown as a ring and as the flat array it really is.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const W = 720;
const CX = 180;
const CY = 182;
const R = 118;

function draw(s, marks = {}) {
  const scene = [];
  const n = s.cap;
  const cellXY = (i) => {
    const a = -Math.PI / 2 + (2 * Math.PI * i) / n;
    return [CX + R * Math.cos(a), CY + R * Math.sin(a), a];
  };
  const occupied = (i) => {
    const off = (i - s.head + n) % n;
    return off < s.count;
  };
  for (let i = 0; i < n; i++) {
    const [x, y] = cellXY(i);
    const val = occupied(i) ? s.buf[i] : "";
    let state = marks[i] || (occupied(i) ? undefined : "ghost");
    scene.push({ k: "node", id: `ring${i}`, shape: "rect", x, y, w: 50, h: 44, label: val, state, sub: "" });
    scene.push({ k: "text", id: `ri${i}`, x: CX + (R - 46) * Math.cos(cellXY(i)[2]), y: CY + (R - 46) * Math.sin(cellXY(i)[2]), text: String(i), variant: "muted" });
    // flat array
    const fx = 392 + i * 42;
    scene.push({ k: "node", id: `flat${i}`, shape: "rect", x: fx, y: 182, w: 38, h: 38, label: val, state, sub: String(i) });
  }
  const ptr = (label, i, below, state) => {
    const [x, y, a] = cellXY(i);
    const ox = x + 66 * Math.cos(a);
    const oy = y + 52 * Math.sin(a);
    scene.push({ k: "text", id: `rp-${label}`, x: ox, y: oy + (below ? 9 : -9), text: label, variant: "pointer", state });
    const fx = 392 + i * 42;
    const fy = below ? 182 + 52 : 182 - 48;
    scene.push({ k: "edge", id: `fp-${label}`, x1: fx, y1: fy + (below ? 14 : -14), x2: fx, y2: fy + (below ? -26 : 26), arrow: true, state });
    scene.push({ k: "text", id: `fpl-${label}`, x: fx, y: fy + (below ? 24 : -22), text: label, variant: "pointer", state });
  };
  ptr("read", s.head, false, "path");
  ptr("write", (s.head + s.count) % n, true, "new");
  scene.push({ k: "text", id: "flat-title", x: 373, y: 100, text: "The same slots as they sit in memory", anchor: "start", variant: "muted" });
  return scene;
}

const CODE = {
  push: ["push(x):", "  if count == capacity:", "    full: reject, or overwrite oldest", "  buf[(head + count) % capacity] = x", "  count += 1"],
  pop: ["pop():", "  if count == 0: empty", "  x = buf[head]", "  head = (head + 1) % capacity", "  count -= 1", "  return x"],
};

export default {
  title: "Ring buffer playground",
  size: [W, 360],
  legend: [
    ["new", "just written"],
    ["done", "just read"],
    ["warn", "overwritten"],
    ["ghost", "free slot"],
  ],
  code: CODE,
  fields: [
    { name: "value", label: "Value", type: "number", value: "1", action: "push" },
    {
      name: "full",
      label: "When full",
      type: "select",
      value: "reject",
      options: [
        { value: "reject", label: "Reject new items" },
        { value: "overwrite", label: "Overwrite oldest" },
      ],
    },
  ],
  actions: [
    { id: "push", label: "Push", primary: true },
    { id: "pop", label: "Pop" },
    { id: "fill", label: "Push 3 more" },
  ],
  runLabel: "Reset",

  setup() {
    const cap = 8;
    const state = { cap, buf: Array(cap).fill(null), head: 0, count: 0, next: 1 };
    for (const v of [1, 2, 3, 4]) state.buf[state.count++] = v;
    state.next = 5;
    const rec = new Recorder(() => draw(state));
    rec.snap("A fixed array of 8 slots, bent into a ring. <code>read</code> marks the oldest item and <code>write</code> the next free slot. Push and pop to watch them chase each other around.", { code: "push" });
    return { state, frames: rec.frames };
  },

  act(id, s, params) {
    const rec = new Recorder(({ marks } = {}) => draw(s, marks));
    const panels = () => [{ label: "Used", value: `${s.count} of ${s.cap}` }, { label: "head", value: s.head }];
    const snap = (c, code, line, marks) => rec.snap(c, { code, line, marks, panels: panels() });
    const push = (v) => {
      const w = (s.head + s.count) % s.cap;
      if (s.count === s.cap) {
        if (params.full !== "overwrite") {
          snap(`The buffer is full. With "reject", the push fails and the producer must wait or drop ${v}. Nothing moves.`, "push", 3, { [w]: "warn" });
          return false;
        }
        const lost = s.buf[s.head];
        s.buf[s.head] = v;
        s.head = (s.head + 1) % s.cap;
        snap(`Full, so overwrite the oldest item (${lost}) with ${v} and advance read. Logs and metrics buffers often work this way: the newest data matters most.`, "push", 3, { [w]: "warn" });
        return true;
      }
      s.buf[w] = v;
      s.count++;
      snap(`Write ${v} at index ${w} = (head ${s.head} + count ${s.count - 1}) mod ${s.cap}.${w === s.cap - 1 ? " The next write wraps back to index 0." : ""}`, "push", 4, { [w]: "new" });
      return true;
    };
    if (id === "push") {
      const v = parseNumbers(params.value, { limit: 1 })[0];
      if (v == null) throw inputError("Type a number to push.");
      push(v);
      return rec.frames;
    }
    if (id === "fill") {
      for (let k = 0; k < 3; k++) if (!push(s.next++)) break;
      return rec.frames;
    }
    if (id === "pop") {
      if (!s.count) throw inputError("The buffer is empty: read and write point at the same slot and count is 0.");
      const i = s.head;
      const v = s.buf[i];
      snap(`Read the oldest item, ${v}, at index ${i}.`, "pop", 3, { [i]: "done" });
      s.head = (s.head + 1) % s.cap;
      s.count--;
      snap(`Advance read to ${s.head}${i === s.cap - 1 ? " (wrapped around)" : ""}. The old slot is not cleared or shifted; it is simply free to be overwritten. Nothing else moved, so this is O(1).`, "pop", 4);
      return rec.frames;
    }
    return [];
  },
};
