// Durable execution: a workflow whose steps are journaled. After a crash
// the code runs again from line 1; steps found in the journal return their
// recorded result instead of running. Same rules as the page's Context.step.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const H = 400;
const KEY = "signup-42";

const CODE = {
  det: [
    "def signup(ctx):",
    '  receipt = ctx.step("charge", charge_card)',
    '  account = ctx.step("account", create_account)',
    '  ctx.step("email", send_email)',
    '  return "done"',
  ],
  nondet: [
    "def signup(ctx):",
    '  receipt = ctx.step("charge", charge_card)',
    '  plan = "account" if now() < noon else "trial"',
    "  ctx.step(plan, create_account_or_trial)",
    '  ctx.step("email", send_email)',
  ],
};

const EFFECT = { charge: "card charged", account: "account created", trial: "trial started", email: "welcome email sent" };

function newState(params) {
  return {
    idem: params.steps === "idempotent",
    nondet: params.code === "nondet",
    journal: [], // { name, result }
    world: [], // { text, dup, ignored }
    crash: null, // "after2" | "between"
    life: 1, // process incarnation
    clock: "11:59",
    line: 0,
    pos: 0,
    status: "ready", // ready | crashed | done | failed
    executed: 0,
    replayed: 0,
    lifeExecuted: 0,
    lifeReplayed: 0,
    flash: {},
    keys: new Set(),
  };
}

function code(s) {
  return s.nondet ? CODE.nondet : CODE.det;
}

function draw(s) {
  const scene = [];
  const lines = code(s);
  scene.push({ k: "text", id: "code-t", x: 20, y: 40, text: `workflow code (process life ${s.life}, clock ${s.clock})`, anchor: "start", size: 12, variant: "muted" });
  lines.forEach((ln, i) => {
    const cur = i === s.line && s.status !== "done";
    scene.push({ k: "text", id: `ln${i}`, x: 20, y: 70 + i * 28, text: `${cur ? "▶" : "\u00a0"} ${i + 1}\u00a0\u00a0${ln.replace(/^ +/, (m) => "\u00a0".repeat(m.length * 2))}`, anchor: "start", size: 11, variant: "mono", state: cur ? (s.status === "failed" ? "warn" : s.status === "crashed" ? "muted" : "active") : undefined });
  });
  if (s.status === "crashed") scene.push({ k: "node", id: "dead", shape: "rect", x: 160, y: 250, w: 190, h: 40, label: "process crashed", sub: "local variables lost", state: "warn" });
  if (s.status === "failed") scene.push({ k: "node", id: "dead", shape: "rect", x: 160, y: 250, w: 240, h: 40, label: "replay failed", sub: "code asked for a different step", state: "warn" });
  // The journal.
  scene.push({ k: "text", id: "j-t", x: 460, y: 40, text: "journal (durable)", size: 12, variant: "muted" });
  s.journal.forEach((j, i) => scene.push({ k: "node", id: `j${i}`, shape: "rect", x: 460, y: 75 + i * 56, w: 150, h: 34, label: `${j.name}: ${j.result}`, state: s.flash[`j${i}`] ?? "done" }));
  if (!s.journal.length) scene.push({ k: "text", id: "j-empty", x: 460, y: 80, text: "empty", size: 12, variant: "muted" });
  // The outside world.
  scene.push({ k: "text", id: "w-t", x: 628, y: 40, text: "outside world", size: 12, variant: "muted" });
  s.world.forEach((e, i) => scene.push({ k: "node", id: `e${i}`, shape: "rect", x: 628, y: 75 + i * 56, w: 172, h: 34, label: e.text, sub: e.ignored ? "duplicate ignored (same key)" : e.dup ? "happened twice" : "", state: e.dup ? "warn" : e.ignored ? "muted" : s.flash[`e${i}`] ?? "path" }));
  return scene;
}

function panels(s) {
  return [
    { label: "Steps executed", value: s.executed },
    { label: "Steps replayed from the journal", value: s.replayed },
    { label: "Side effects in the outside world", value: s.world.filter((e) => !e.ignored).length, state: s.world.some((e) => e.dup) ? "warn" : undefined },
  ];
}

// The step name the code asks for at a given line, or null for a non-step line.
function stepAt(s, line) {
  const ln = code(s)[line];
  if (!ln.includes("ctx.step(")) return null;
  if (ln.includes("ctx.step(plan")) return s.clock < "12:00" ? "account" : "trial";
  return ln.match(/ctx\.step\("(\w+)"/)[1];
}

function doEffect(s, name) {
  const text = EFFECT[name];
  const seen = s.world.find((e) => e.text === text && !e.ignored);
  if (seen && s.idem) {
    s.world.push({ text, ignored: true });
    return "ignored";
  }
  s.world.push({ text, dup: !!seen });
  if (seen) seen.dup = true;
  s.flash[`e${s.world.length - 1}`] = "new";
  return seen ? "dup" : "ok";
}

// Run from the current line until the end, a crash or a replay failure.
function run(s, rec) {
  const lines = code(s);
  while (s.line < lines.length) {
    s.flash = {};
    const name = stepAt(s, s.line);
    if (name == null) {
      if (s.line === 0) {
        rec.snap(s.life === 1 ? "The workflow starts at line 1." : `The process restarts (life ${s.life}) and runs the workflow again from line 1, with the same journal. It is ${s.clock} now.`, { panels: panels(s) });
      } else if (lines[s.line].includes("plan =")) {
        rec.snap(`The code reads the wall clock: ${s.clock}, so plan = "${stepAt(s, s.line + 1)}". This is not a step, so the result is not journaled.`, { panels: panels(s) });
      } else {
        s.status = "done";
        const dup = s.world.some((e) => e.dup);
        rec.snap(`The workflow returns.${s.life > 1 ? ` In this life ${s.lifeReplayed} ${s.lifeReplayed === 1 ? "step came" : "steps came"} from the journal and ${s.lifeExecuted} ran for real.` : ""} ${dup ? "But one side effect happened twice." : "Every side effect happened exactly once."}`, { panels: panels(s) });
        return;
      }
      s.line++;
      continue;
    }
    if (s.pos < s.journal.length) {
      const j = s.journal[s.pos];
      if (j.name !== name) {
        s.status = "failed";
        s.flash[`j${s.pos}`] = "warn";
        rec.snap(`Replay asks for step "${name}" at position ${s.pos + 1}, but the journal recorded "${j.name}" there. The clock said ${s.clock} this time, so the code took the other branch. The engine stops: replay only works if the code makes the same requests in the same order. Put now() inside a step, so its result is journaled too.`, { panels: panels(s) });
        return;
      }
      s.flash[`j${s.pos}`] = "path";
      s.replayed++;
      s.lifeReplayed++;
      s.pos++;
      rec.snap(`Step "${name}": the journal already has this step, so the code gets the recorded result, "${j.result}", and the step does not run again. Nothing new happens in the outside world.`, { panels: panels(s) });
      s.line++;
      continue;
    }
    // A new step: run it for real.
    const result = "ok";
    const fx = doEffect(s, name);
    s.executed++;
    s.lifeExecuted++;
    const keyNote = s.idem ? ` It carries idempotency key ${KEY}/${name}.` : "";
    if (fx === "ignored") {
      rec.snap(`Step "${name}" runs again: its journal row was never written. It carries the same key, ${KEY}/${name}, so the outside world recognises the request and ignores it. Idempotent steps make this gap harmless.`, { panels: panels(s) });
    } else if (fx === "dup") {
      rec.snap(`Step "${name}" runs again, because its journal row was never written. The outside world now shows "${EFFECT[name]}" twice. The engine cannot close this gap by itself; the step has to be idempotent.`, { panels: panels(s) });
    } else {
      rec.snap(`Step "${name}" is new, so it runs for real: ${EFFECT[name]}.${keyNote}`, { panels: panels(s) });
    }
    if (s.crash === "between" && s.pos === 1) {
      s.crash = null;
      s.status = "crashed";
      rec.snap(`The process dies after "${name}" happened in the outside world and before its journal row was written. The journal has no record that it ran.`, { panels: panels(s) });
      return;
    }
    s.journal.push({ name, result });
    s.flash = { [`j${s.journal.length - 1}`]: "new" };
    s.pos++;
    rec.snap(`The result is written to the journal before moving on.`, { panels: panels(s) });
    s.line++;
    if (s.crash === "after2" && s.journal.length === 2) {
      s.crash = null;
      s.status = "crashed";
      rec.snap(`The process dies after step 2 was journaled. Its local variables are gone. The journal survives.`, { panels: panels(s) });
      return;
    }
  }
}

export default {
  title: "Durable execution: journal and replay",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "current line"],
    ["new", "just happened"],
    ["path", "replayed from the journal"],
    ["warn", "duplicate effect or failed replay"],
  ],
  fields: [
    { name: "steps", label: "Steps", type: "select", value: "plain", options: [{ value: "plain", label: "Plain steps" }, { value: "idempotent", label: "Idempotent steps" }] },
    { name: "code", label: "Code", type: "select", value: "det", options: [{ value: "det", label: "Deterministic code" }, { value: "nondet", label: "Non-deterministic code" }] },
  ],
  actions: [
    { id: "go", label: "Run", primary: true },
    { id: "after2", label: "Crash after step 2" },
    { id: "between", label: "Crash between effect and journal" },
    { id: "restart", label: "Restart" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(`A signup workflow with three steps. Each step's result goes into a durable journal. Press Run, or one of the crash buttons to run until that crash.${s.nondet ? " This version branches on the wall clock." : ""}`, { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    if (id === "after2" || id === "between") {
      if (s.status !== "ready" || s.journal.length) throw inputError("Crash buttons start a fresh run. Press Reset first.");
      // Arm the crash and run straight into it.
      s.crash = id;
      run(s, rec);
      return rec.frames;
    }
    if (id === "go") {
      if (s.status === "crashed") throw inputError("The process is down. Press Restart.");
      if (s.status === "done" || s.status === "failed") throw inputError("This run is over. Press Reset.");
      if (s.journal.length || s.line) throw inputError("Already running. Press Reset.");
      run(s, rec);
      return rec.frames;
    }
    if (id === "restart") {
      if (s.status !== "crashed") throw inputError(s.status === "done" ? "The workflow finished. Restart would replay everything and add nothing: try it after Reset and a crash." : "Nothing has crashed. Press one of the crash buttons first.");
      s.life++;
      s.lifeExecuted = 0;
      s.lifeReplayed = 0;
      s.status = "ready";
      s.line = 0;
      s.pos = 0;
      if (s.nondet) s.clock = "12:01";
      run(s, rec);
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
