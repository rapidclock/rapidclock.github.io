// Durable execution: one function, several lives. The reader takes every
// step, and may pull the plug at any moment. After a restart the function
// begins at its first line, and the journal gives back the old answers.
// The three rules are added one by one, as on the page.
import { Recorder, inputError } from "./engine.js";

const W = 560;
const H = 440;

const RULES = [
  { value: "1", label: "1: write the answers down" },
  { value: "2", label: "1 and 2: a key for each step" },
  { value: "3", label: "1, 2 and 3: write down a no, too" },
];

const DONE = { charge: "card charged", account: "account", trial: "trial account", mail: "mail sent", reserve: "guitar reserved", refund: "money back", release: "guitar free" };

// Each program is a list of lines, and a generator that asks for one step
// after the other. It gets "yes" or "no" back, or true/false for the clock.
const PROGRAMS = {
  signup: {
    label: "a sign-up",
    lines: ["def sign_up(ctx):", "  ctx.step(charge)", "  ctx.step(account)", "  ctx.step(mail)", "  return \"done\""],
    *run() {
      yield { line: 1, step: "charge" };
      yield { line: 2, step: "account" };
      yield { line: 3, step: "mail" };
      return { line: 4, says: "done" };
    },
  },
  clock: {
    label: "a sign-up that looks at the clock",
    lines: ["def sign_up(ctx):", "  ctx.step(charge)", "  if hour() < 12:", "    ctx.step(account)", "  else:", "    ctx.step(trial)", "  ctx.step(mail)", "  return \"done\""],
    *run() {
      yield { line: 1, step: "charge" };
      if (yield { line: 2, clock: true }) yield { line: 3, step: "account" };
      else yield { line: 5, step: "trial" };
      yield { line: 6, step: "mail" };
      return { line: 7, says: "done" };
    },
  },
  order: {
    label: "an order, and the courier says no",
    lines: ["def order(ctx):", "  try:", "    ctx.step(reserve)", "    ctx.step(charge)", "    ctx.step(courier)", "  except Refused:", "    ctx.step(refund)", "    ctx.step(release)", "  return \"cancelled\""],
    *run() {
      yield { line: 2, step: "reserve" };
      yield { line: 3, step: "charge" };
      if ((yield { line: 4, step: "courier" }) === "no") {
        yield { line: 6, step: "refund" };
        yield { line: 7, step: "release" };
      }
      return { line: 8, says: "cancelled" };
    },
  },
};

function newState(params) {
  const s = {
    program: PROGRAMS[params.program] ?? PROGRAMS.signup,
    rules: Number(params.rules) || 1,
    journal: [], // { name, answer }
    world: [], // { name, key, times }
    life: 0,
    hour: 11,
    status: "alive", // alive | dead | stuck | over
    undone: null, // a step that is done, but not written down
    flash: null,
  };
  begin(s);
  return s;
}

/** A new life: the function starts at its first line and knows nothing. */
function begin(s) {
  s.life++;
  s.place = 0;
  s.run = s.program.run();
  s.status = "alive";
  s.undone = null;
  s.last = false;
  s.want = s.run.next().value;
}

function advance(s, answer) {
  const next = s.run.next(answer);
  s.want = next.value;
  if (next.done) s.last = true;
  else s.last = false;
}

const twice = (s) => s.world.filter((e) => e.times > 1).length;

function draw(s) {
  const scene = [];
  const alive = s.status === "alive" || s.status === "over";
  scene.push({ k: "text", id: "life", x: 14, y: 40, text: `life ${s.life}`, anchor: "start", variant: "title", size: 17 });
  if (s.program === PROGRAMS.clock) scene.push({ k: "text", id: "hour", x: 74, y: 40, text: `it is ${s.hour} o'clock`, anchor: "start", size: 16 });

  s.program.lines.forEach((text, i) => {
    const here = i === s.want.line;
    const indent = text.length - text.trimStart().length;
    const state = here ? (s.status === "dead" ? "muted" : s.status === "stuck" ? "warn" : "active") : s.status === "dead" ? "muted" : undefined;
    if (here && s.status !== "dead") scene.push({ k: "text", id: "marker", x: 12, y: 84 + i * 27, text: "▶", anchor: "start", size: 13, state });
    scene.push({ k: "text", id: `line-${i}`, x: 30 + indent * 9, y: 84 + i * 27, text: text.trimStart(), anchor: "start", size: 16, variant: "mono", state });
  });

  const left = 312;
  scene.push({ k: "text", id: "journal", x: left, y: 88, text: "the journal", anchor: "start", variant: "title", size: 17 });
  s.journal.forEach((j, i) => {
    const state = s.status === "stuck" && i === s.place ? "warn" : s.flash === `j${i}` ? "path" : s.flash === `w${i}` ? "new" : "done";
    scene.push({ k: "node", id: `j-${i}`, shape: "rect", x: left + 116, y: 118 + i * 34, w: 232, h: 28, label: `${i}  ${j.name}: ${j.answer}`, state });
  });
  if (!s.journal.length) scene.push({ k: "text", id: "empty", x: left, y: 116, text: "still empty", anchor: "start", size: 16, variant: "muted" });
  if (!alive) {
    const label = s.status === "dead" ? "no power" : "stuck";
    scene.push({ k: "node", id: "end", shape: "rect", x: 214, y: 40, w: 110, h: 30, label, state: "warn" });
  }

  scene.push({ k: "text", id: "world", x: 14, y: 338, text: "what has happened in the world", anchor: "start", variant: "title", size: 17 });
  s.world.forEach((e, i) => {
    const x = 78 + i * 134;
    scene.push({ k: "node", id: `w-${i}`, shape: "rect", x, y: 370, w: 126, h: 30, label: DONE[e.name], state: e.times > 1 ? "warn" : s.flash === e.name ? "new" : "done" });
    if (e.times > 1) scene.push({ k: "text", id: `t-${i}`, x, y: 400, text: `${e.times} times!`, size: 16, state: "warn" });
  });
  return scene;
}

function panels(s) {
  const n = twice(s);
  return [
    { label: "Lives", value: s.life },
    { label: "Happened more than once", value: n, state: n ? "warn" : undefined },
  ];
}

export default {
  title: "One function, several lives",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "the function is here"],
    ["path", "answer from the journal"],
    ["new", "just now"],
    ["warn", "something is wrong"],
  ],
  fields: [
    { name: "program", label: "Function", type: "select", value: "signup", options: Object.entries(PROGRAMS).map(([value, p]) => ({ value, label: p.label })) },
    { name: "rules", label: "Rules of the engine", type: "select", value: "1", options: RULES },
  ],
  actions: [
    { id: "next", label: "Next", primary: true },
    { id: "plug", label: "Pull the plug" },
    { id: "again", label: "Start again" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap("The function asks for one step after the other. On the right is the journal, and below is the world. Press Next to go on by a little, and pull the plug whenever you like.", { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    const snap = (text) => {
      rec.snap(text, { panels: panels(s) });
      return rec.frames;
    };
    s.flash = null;

    if (id === "plug") {
      if (s.status === "dead") throw inputError("The power is off already. Press Start again.");
      if (s.status === "over") throw inputError("The function has ended. There is nothing left to break. Press Reset.");
      if (s.status === "stuck") throw inputError("The function is stuck, and that stays so after a restart. Press Reset.");
      const undone = s.undone;
      s.status = "dead";
      return snap(undone
        ? `The power is gone. "${undone.name}" is done in the world, but it isn't in the journal. Nobody here knows about it any more.`
        : "The power is gone. The function has forgotten where it was, and all that it knew. The journal is still there.");
    }
    if (id === "again") {
      if (s.status === "stuck") throw inputError("It would get stuck at the same line again, however often you start it. Press Reset.");
      if (s.status !== "dead") throw inputError("It is running already. Pull the plug first.");
      s.hour++;
      begin(s);
      return snap(`Life ${s.life}. The function starts at its first line, as if it had never run. ${s.journal.length ? `But the journal has ${s.journal.length} ${s.journal.length === 1 ? "answer" : "answers"}.` : "The journal is empty."}`);
    }
    if (id !== "next") throw inputError("Unknown action.");

    if (s.status === "dead") throw inputError("The power is off. Press Start again.");
    if (s.status !== "alive") throw inputError("There is nothing more to do. Press Reset.");

    // The step is done in the world. Now its answer goes into the journal.
    if (s.undone) {
      const { name, answer } = s.undone;
      s.undone = null;
      if (answer === "no" && s.rules < 3) {
        advance(s, "no");
        return snap("The engine writes down only what has worked. So this no is in no journal, but the function knows it. It goes to the way back.");
      }
      s.journal.push({ name, answer });
      s.flash = `w${s.journal.length - 1}`;
      s.place++;
      advance(s, answer);
      return snap(`Now it is in the journal, at place ${s.journal.length - 1}: ${name}, ${answer}. Only now does the function hear about it.`);
    }

    if (s.last) {
      s.status = "over";
      const n = twice(s);
      return snap(`The function ends after ${s.life} ${s.life === 1 ? "life" : "lives"} and says "${s.want.says}". ${n ? "But something has happened twice." : "Everything has happened once."}`);
    }

    if (s.want.clock) {
      const morning = s.hour < 12;
      const words = `It is ${s.hour} o'clock, so the function goes on with "${morning ? "account" : "trial"}". It hasn't asked for this through the gate, so the journal knows nothing about it.`;
      advance(s, morning);
      return snap(words);
    }

    const { step } = s.want;
    const old = s.journal[s.place];
    if (old) {
      if (old.name !== step) {
        s.status = "stuck";
        return snap(`The function wants "${step}". But at place ${s.place}, the journal says "${old.name}". The function has gone another way than in its earlier life, so the old answers don't fit any more. The engine can't know what is right, and stops.`);
      }
      s.flash = `j${s.place}`;
      const words = `The function wants "${step}". The journal has an answer at place ${s.place}: ${old.answer}. So the function gets it at once, and nothing happens in the world.`;
      s.place++;
      advance(s, old.answer);
      return snap(words);
    }

    // Nothing is written at this place, so the step is really done.
    if (step === "courier") {
      s.undone = { name: step, answer: "no" };
      return snap(`Nothing is written at place ${s.place}. So the engine asks the courier, and the courier says no: the guitar is too long.`);
    }
    const key = `17/${s.place}`;
    const seen = s.world.find((e) => e.name === step);
    let words;
    if (seen && s.rules >= 2) {
      words = `Nothing is written at place ${s.place}. So the engine asks for "${step}" again, with the key ${key}, as in the last life. The world knows this key. It does nothing, and only gives the old answer.`;
    } else if (seen) {
      seen.times++;
      words = `Nothing is written at place ${s.place}. So the engine asks for "${step}", and the world does it a second time. How should it know that it is the same request?`;
    } else {
      s.world.push({ name: step, times: 1 });
      s.flash = step;
      words = `Nothing is written at place ${s.place}. So the engine asks for "${step}"${s.rules >= 2 ? `, with the key ${key}` : ""}, and it is done. The answer isn't written down yet.`;
    }
    s.undone = { name: step, answer: "yes" };
    return snap(words);
  },
};
