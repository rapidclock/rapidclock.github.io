// Where written bytes actually are: your program's buffer, the operating
// system's page cache, or the disk. Flush, fsync, and what a crash loses.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const H = 360;
const BUF = 16;
const SHOW = 22;
const ROWS = {
  buf: { y: 120, label: "program buffer" },
  cache: { y: 215, label: "OS page cache" },
  disk: { y: 305, label: "disk" },
};
const LEFT = 150;

const show = (ch) => (ch === "\n" ? "↵" : ch);

function row(id, bytes, y, cap, states, fresh) {
  const size = 22;
  const gap = 3;
  const prims = [];
  const start = Math.max(0, bytes.length - SHOW);
  const n = cap ?? Math.min(SHOW, bytes.length);
  for (let i = 0; i < n; i++) {
    const b = bytes[start + i];
    prims.push({
      k: "node",
      id: `${id}${start + i}`,
      shape: "rect",
      x: LEFT + i * (size + gap) + size / 2,
      y,
      w: size,
      h: 30,
      label: b == null ? "" : show(b),
      state: b == null ? "ghost" : states ?? (fresh && start + i >= bytes.length - fresh ? "new" : undefined),
    });
  }
  if (!n) prims.push({ k: "text", id: `${id}empty`, x: LEFT, y, text: "nothing yet", variant: "muted", anchor: "start", size: 13 });
  if (start > 0) prims.push({ k: "text", id: `${id}more`, x: LEFT - 8, y: y + 26, text: `+${start} earlier`, variant: "muted", anchor: "end", size: 11 });
  return prims;
}

function draw(s, v) {
  const scene = [];
  for (const [key, r] of Object.entries(ROWS)) {
    if (key === "buf" && s.mode === "unbuffered") continue;
    scene.push({ k: "text", id: `l${key}`, x: LEFT - 14, y: r.y, text: r.label, variant: "muted", anchor: "end", size: 14 });
  }
  if (v.call) scene.push({ k: "text", id: "call", x: LEFT, y: 46, text: v.call, variant: "mono", anchor: "start", size: 15, state: "active" });
  if (s.mode === "buffered") scene.push(...row("b", s.buf, ROWS.buf.y, BUF, v.bufState, v.freshBuf));
  scene.push(...row("c", s.cache, ROWS.cache.y, null, v.cacheState, v.freshCache));
  scene.push(...row("d", s.disk, ROWS.disk.y, null, v.diskState, v.freshDisk));
  if (s.mode === "buffered") scene.push({ k: "text", id: "cap", x: LEFT + BUF * 25 + 8, y: ROWS.buf.y, text: `${s.buf.length}/${BUF} bytes`, variant: "muted", anchor: "start", size: 13 });
  return scene;
}

function panels(s) {
  return [
    { label: "write() system calls", value: s.syscalls },
    { label: "fsync() calls", value: s.fsyncs },
    { label: "Bytes lost so far", value: s.lost, state: s.lost ? "warn" : undefined },
  ];
}

function syscallFlush(s, rec, v, why) {
  if (!s.buf.length) return;
  const n = s.buf.length;
  s.cache.push(...s.buf);
  s.buf = [];
  s.syscalls++;
  v.freshCache = n;
  v.freshBuf = 0;
  rec.snap(`${why} One write() system call hands all ${n} buffered bytes to the operating system. They're in its page cache now: other programs can read them, but they're still only in memory.`, { line: 3, panels: panels(s) });
  v.freshCache = 0;
}

function writeLine(s, rec, v, text) {
  const bytes = [...(text + "\n")];
  v.call = `write(${JSON.stringify(text + "\n")})`;
  if (s.mode === "unbuffered") {
    s.cache.push(...bytes);
    s.syscalls++;
    v.freshCache = bytes.length;
    rec.snap(`Unbuffered: every write is its own system call, straight into the OS page cache. Each call costs a switch into the kernel, which adds up fast for small writes.`, { line: 3, panels: panels(s) });
    v.freshCache = 0;
    return;
  }
  if (s.buf.length + bytes.length > BUF) syscallFlush(s, rec, v, `"${text}" doesn't fit in the buffer's free space.`);
  if (bytes.length > BUF) {
    s.cache.push(...bytes);
    s.syscalls++;
    v.freshCache = bytes.length;
    rec.snap(`This write is bigger than the whole buffer, so it goes straight to the OS in one call.`, { line: 3, panels: panels(s) });
    v.freshCache = 0;
    return;
  }
  s.buf.push(...bytes);
  v.freshBuf = bytes.length;
  rec.snap(`Buffered: the ${bytes.length} bytes are copied into the program's own buffer. No system call, very cheap. Nobody else can see them yet.`, { line: 2, panels: panels(s) });
  v.freshBuf = 0;
}

export default {
  title: "Buffers, flush and fsync",
  size: [W, H],
  legend: [
    ["new", "just arrived"],
    ["done", "safe on disk"],
    ["warn", "lost"],
  ],
  code: {
    main: [
      "f.write(data)",
      "  copy into program buffer",
      "  full? write() syscall to OS",
      "f.flush()     # buffer -> OS",
      "os.fsync(fd)  # OS -> disk",
      "f.close()     # flushes only",
    ],
  },
  fields: [
    {
      name: "mode",
      label: "Writes are",
      type: "select",
      value: "buffered",
      options: [
        { value: "buffered", label: "Buffered (the default)" },
        { value: "unbuffered", label: "Unbuffered" },
      ],
    },
    { name: "lines", label: "Lines to write", value: "a=1, b=2, c=3, d=4, e=5", size: 22 },
  ],
  actions: [
    { id: "write", label: "Write a line", primary: true },
    { id: "flush", label: "Flush" },
    { id: "fsync", label: "fsync" },
    { id: "crash", label: "Program crashes" },
    { id: "power", label: "Power cut" },
  ],
  runLabel: "Run",

  setup(params) {
    const mode = params.mode === "unbuffered" ? "unbuffered" : "buffered";
    const lines = String(params.lines ?? "")
      .split(",")
      .map((l) => l.trim().slice(0, 8))
      .filter(Boolean)
      .slice(0, 6);
    if (!lines.length) throw inputError("Type a few short lines, separated by commas.");
    const s = { mode, buf: [], cache: [], disk: [], syscalls: 0, fsyncs: 0, lost: 0, n: 0 };
    const v = {};
    const rec = new Recorder(() => draw(s, v));
    rec.snap(mode === "buffered" ? `A file opened for writing, with a ${BUF}-byte buffer in the program (real buffers are a few KB). Watch where each line ends up.` : "A file opened without a buffer. Every write goes straight to the operating system.", { line: 1, panels: panels(s) });
    for (const l of lines) writeLine(s, rec, v, l);
    v.call = "";
    rec.snap(
      mode === "buffered"
        ? `${lines.length} writes cost ${s.syscalls} system call${s.syscalls === 1 ? "" : "s"}. ${s.buf.length} bytes are still sitting in the program's buffer. Try a crash now, or flush first.`
        : `${lines.length} writes cost ${lines.length} system calls. Nothing is on disk yet either: that takes fsync.`,
      { line: 1, panels: panels(s) },
    );
    s.n = lines.length;
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const v = {};
    const rec = new Recorder(() => draw(s, v));
    if (id === "write") {
      s.n++;
      writeLine(s, rec, v, `line ${s.n}`);
    } else if (id === "flush") {
      v.call = "f.flush()";
      if (s.mode === "unbuffered" || !s.buf.length) rec.snap("Nothing is waiting in the program's buffer, so flush has nothing to do.", { line: 4, panels: panels(s) });
      else syscallFlush(s, rec, v, "flush() empties the buffer now, without waiting for it to fill.");
    } else if (id === "fsync") {
      v.call = "os.fsync(fd)";
      const pending = s.cache.length - s.disk.length;
      if (s.mode === "buffered" && s.buf.length) {
        rec.snap(`Careful: fsync only pushes what the OS already has. The ${s.buf.length} bytes in the program's buffer aren't included. Flush first.`, { line: 5, panels: panels(s) });
      }
      s.disk = [...s.cache];
      s.fsyncs++;
      v.diskState = "done";
      rec.snap(pending ? `fsync asks the OS to write its cached copy to the disk and waits until the disk confirms. Slow, often milliseconds, but now ${s.disk.length} bytes survive a power cut.` : "Everything the OS has is already on disk.", { line: 5, panels: panels(s) });
    } else if (id === "crash") {
      v.call = "💥 the program dies";
      const lost = s.buf.length;
      v.bufState = lost ? "warn" : undefined;
      rec.snap(lost ? `The process is killed. Its memory, including the ${lost} buffered bytes, is gone. The OS still has its page cache, so everything that was flushed will reach the disk eventually.` : "The process is killed, but its buffer was empty. The OS keeps everything it was given.", { line: 4, panels: panels(s) });
      s.lost += lost;
      s.buf = [];
      v.bufState = undefined;
      rec.snap(`Lost: ${lost} bytes. This is why log lines vanish when a program crashes, and why closing (or flushing) files matters.`, { line: 4, panels: panels(s) });
    } else if (id === "power") {
      v.call = "⚡ power cut";
      const lost = s.buf.length + (s.cache.length - s.disk.length);
      v.bufState = s.buf.length ? "warn" : undefined;
      v.cacheState = "warn";
      v.diskState = "done";
      rec.snap(`The whole machine stops. The program's buffer and the OS page cache are both memory, so ${lost} bytes are lost. Only what was fsynced is on disk.`, { line: 5, panels: panels(s) });
      s.lost += lost;
      s.buf = [];
      s.cache = [...s.disk];
      v.bufState = undefined;
      v.cacheState = undefined;
      rec.snap(`After reboot the file holds ${s.disk.length} bytes. Databases call fsync before saying "committed" for exactly this reason.`, { line: 5, panels: panels(s) });
    }
    return rec.frames;
  },
};
