// How a log record travels: created by your code, checked against the
// logger's level, then by each handler's own level, then formatted
// differently for each destination (text for people, JSON for machines).
import { Recorder } from "./engine.js";

const W = 720;
const H = 340;
const LEVELS = ["DEBUG", "INFO", "WARNING", "ERROR"];
const LEVEL_STATE = { DEBUG: "muted", INFO: "path", WARNING: "active", ERROR: "warn" };
const PANE = { x: 300, w: 412 };
const CONSOLE_Y = 44;
const FILE_Y = 200;
const PANE_H = 122;
const SHOW = 4;

const MESSAGES = {
  DEBUG: [
    ["cache miss", { key: "user:42" }],
    ["sql query", { ms: 3 }],
  ],
  INFO: [
    ["order placed", { id: 17 }],
    ["user signed in", { user: "ada" }],
  ],
  WARNING: [
    ["payment retry", { attempt: 2 }],
    ["slow request", { ms: 1840 }],
  ],
  ERROR: [
    ["payment failed", { id: 17 }],
    ["db unreachable", { host: "db1" }],
  ],
};

const rank = (l) => LEVELS.indexOf(l);

function textLine(r) {
  const fields = Object.entries(r.fields)
    .map(([k, v]) => `${k}=${v}`)
    .join(" ");
  return `${r.time} ${r.level.padEnd(7)} ${r.msg} ${fields}`;
}

function jsonLine(r) {
  return JSON.stringify({ level: r.level.toLowerCase(), msg: r.msg, ...r.fields });
}

function draw(s, v) {
  const scene = [];
  const rec = v.record;
  // Pipeline column: record -> logger -> one gate per handler, each beside its pane.
  const LX = 70;
  const GX = 212;
  scene.push({ k: "text", id: "codel", x: LX, y: 30, text: "your code", variant: "muted", size: 14 });
  scene.push({ k: "node", id: "record", shape: "rect", x: LX, y: 62, w: 128, h: 40, label: rec ? `log.${rec.level.toLowerCase()}()` : "no record yet", state: rec ? LEVEL_STATE[rec.level] : "ghost" });
  scene.push({ k: "edge", id: "e1", x1: LX, y1: 82, x2: LX, y2: 160, arrow: true, state: v.stage >= 1 ? (v.loggerPass === false ? "warn" : "active") : "muted" });
  scene.push({ k: "node", id: "logger", shape: "rect", x: LX, y: 183, w: 128, h: 44, label: `logger ≥ ${s.logger}`, state: v.stage >= 1 ? (v.loggerPass ? "done" : "warn") : undefined });
  const gates = [
    { id: "console", label: "console", level: s.console, pass: v.consolePass, y: CONSOLE_Y + PANE_H / 2 },
    { id: "file", label: "app.log", level: s.file, pass: v.filePass, y: FILE_Y + PANE_H / 2 },
  ];
  for (const g of gates) {
    const reached = v.stage >= 2 && v.loggerPass;
    scene.push({ k: "edge", id: `e-${g.id}`, x1: LX + 64, y1: 183, x2: GX - 58, y2: g.y, arrow: true, state: reached ? (g.pass ? "active" : "warn") : "muted" });
    scene.push({ k: "text", id: `gl-${g.id}`, x: GX, y: g.y - 34, text: g.label, variant: "muted", size: 14 });
    scene.push({ k: "node", id: `gate-${g.id}`, shape: "rect", x: GX, y: g.y, w: 112, h: 44, label: `≥ ${g.level}`, state: reached ? (g.pass ? "done" : "warn") : undefined });
    scene.push({ k: "edge", id: `o-${g.id}`, x1: GX + 56, y1: g.y, x2: PANE.x - 2, y2: g.y, arrow: true, state: reached && g.pass && v.stage >= 3 ? "active" : "muted", dashed: !(reached && g.pass) });
  }
  // Output panes.
  const pane = (id, y, title, lines, fresh) => {
    scene.push({ k: "box", id: `pane-${id}`, x: PANE.x, y, w: PANE.w, h: PANE_H, label: title, variant: "outline" });
    const shown = lines.slice(-SHOW);
    if (!shown.length) scene.push({ k: "text", id: `${id}-empty`, x: PANE.x + 14, y: y + 26, text: "nothing written yet", variant: "muted", anchor: "start", size: 13 });
    shown.forEach((line, i) => {
      const n = lines.length - shown.length + i;
      scene.push({ k: "text", id: `${id}-l${n}`, x: PANE.x + 14, y: y + 26 + i * 26, text: line.text, variant: "mono", anchor: "start", size: 12, state: fresh && n === lines.length - 1 ? LEVEL_STATE[line.level] : undefined });
    });
  };
  pane("console", CONSOLE_Y, "console: text for people", s.consoleLines, v.freshConsole);
  pane("file", FILE_Y, "app.log: JSON lines for machines", s.fileLines, v.freshFile);
  return scene;
}

function panels(s) {
  return [
    { label: "Records created", value: s.created },
    { label: "Dropped by logger", value: s.droppedLogger, state: s.droppedLogger ? "warn" : undefined },
    { label: "Lines written", value: s.consoleLines.length + s.fileLines.length },
  ];
}

function code(s) {
  return [
    `logger.setLevel(${s.logger})`,
    `console.setLevel(${s.console})`,
    `file.setLevel(${s.file})`,
    "console.setFormatter(Text)",
    "file.setFormatter(JSON)",
    'log.info("order placed",',
    '  extra={"id": 17})',
  ];
}

export default {
  title: "Where a log line goes",
  size: [W, H],
  code: { main: code({ logger: "INFO", console: "WARNING", file: "DEBUG" }) },
  legend: [
    ["done", "passes the level check"],
    ["warn", "dropped"],
    ["active", "being written"],
  ],
  fields: [
    { name: "logger", label: "Logger level", type: "select", value: "INFO", options: LEVELS.map((l) => ({ value: l, label: l })) },
    { name: "console", label: "Console level", type: "select", value: "WARNING", options: LEVELS.map((l) => ({ value: l, label: l })) },
    { name: "file", label: "File level", type: "select", value: "DEBUG", options: LEVELS.map((l) => ({ value: l, label: l })) },
  ],
  actions: [
    { id: "DEBUG", label: "log.debug" },
    { id: "INFO", label: "log.info", primary: true },
    { id: "WARNING", label: "log.warning" },
    { id: "ERROR", label: "log.error" },
  ],
  runLabel: "Apply levels",

  setup(params) {
    const pick = (l, d) => (LEVELS.includes(params[l]) ? params[l] : d);
    const s = { logger: pick("logger", "INFO"), console: pick("console", "WARNING"), file: pick("file", "DEBUG"), consoleLines: [], fileLines: [], created: 0, droppedLogger: 0, clock: 0, used: {} };
    const v = { stage: 0 };
    const rec = new Recorder(() => draw(s, v));
    const lowest = LEVELS[Math.max(rank(s.logger), Math.min(rank(s.console), rank(s.file)))];
    rec.snap(
      `The logger lets through ${s.logger} and above. Then the console keeps ${s.console} and above, and the file keeps ${s.file} and above. Anything below ${lowest} is thrown away before it's formatted. Press a log button to send a record.`,
      { code: "main", line: null, panels: panels(s) },
    );
    return { state: { s, v }, frames: rec.frames, code: { main: code(s) } };
  },

  act(id, state) {
    const { s, v } = state;
    const rec = new Recorder(() => draw(s, v));
    const level = LEVELS.includes(id) ? id : "INFO";
    const list = MESSAGES[level];
    const k = (s.used[level] = ((s.used[level] ?? -1) + 1) % list.length);
    const [msg, fields] = list[k];
    s.clock++;
    const time = `12:00:${String(s.clock).padStart(2, "0")}`;
    const record = { level, msg, fields, time };
    Object.assign(v, { record, stage: 0, loggerPass: null, consolePass: null, filePass: null, freshConsole: false, freshFile: false });
    s.created++;
    const fieldText = Object.entries(fields)
      .map(([f, val]) => `${f}=${JSON.stringify(val)}`)
      .join(", ");
    rec.snap(`Your code calls log.${level.toLowerCase()}("${msg}") with ${fieldText}. That creates a record: a level, a message, a time and some fields. Nothing has been formatted yet.`, { code: "main", line: 6, panels: panels(s) });

    v.stage = 1;
    v.loggerPass = rank(level) >= rank(s.logger);
    if (!v.loggerPass) {
      s.droppedLogger++;
      rec.snap(`${level} is below the logger's level (${s.logger}), so the record is dropped here, before any handler sees it. Even the file handler set to ${s.file} never gets it. Dropping early is cheap: no formatting, no I/O.`, { code: "main", line: 1, panels: panels(s) });
      return rec.frames;
    }
    rec.snap(`${level} is at or above the logger's level (${s.logger}), so the record is passed to every handler attached to the logger.`, { code: "main", line: 1, panels: panels(s) });

    v.stage = 2;
    v.consolePass = rank(level) >= rank(s.console);
    v.filePass = rank(level) >= rank(s.file);
    const verdict = (name, pass, lvl) => `${name} ${pass ? "keeps it" : `drops it (it wants ${lvl} and above)`}`;
    rec.snap(`Each handler has its own level: the ${verdict("console", v.consolePass, s.console)}, and the ${verdict("file", v.filePass, s.file)}.`, { code: "main", line: v.consolePass ? 2 : 3, panels: panels(s) });

    if (!v.consolePass && !v.filePass) return rec.frames;
    v.stage = 3;
    if (v.consolePass) s.consoleLines.push({ text: textLine(record), level });
    if (v.filePass) s.fileLines.push({ text: jsonLine(record), level });
    v.freshConsole = v.consolePass;
    v.freshFile = v.filePass;
    rec.snap(
      v.consolePass && v.filePass
        ? "Both handlers format the same record their own way: a readable line for the console, a JSON object for the file, where a log search tool can filter on level or id."
        : v.consolePass
          ? "The console formats it as a readable line of text."
          : "The file handler writes it as one JSON object per line. Nothing appears on the console, but it's searchable later.",
      { code: "main", line: v.filePass ? 5 : 4, panels: panels(s) },
    );
    return rec.frames;
  },
};
