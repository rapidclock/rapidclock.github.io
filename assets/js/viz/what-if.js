// Which kind of trouble is it? Six stories that ended badly. The reader takes
// one thing away from a story ("suppose nothing ever breaks"), plays it again,
// and sees whether the damage is still there. What makes it go away names the
// kind of trouble, and with it the tools to look at.
import { Recorder, inputError } from "./engine.js";

const W = 560;
const H = 506;
const TOP = 66;
const FIRST = 124;
const STEP = 38;

const SUPPOSE = {
  serial: { short: "one at a time", kind: "Two at once" },
  nofail: { short: "nothing breaks", kind: "Half done" },
  onecopy: { short: "only one copy", kind: "Old news" },
  tenth: { short: "a tenth of it", kind: "Too much" },
};

// run(suppose, tell) plays a story. tell.say(from, to, text) is a message,
// tell.at(who, text) something that happens at one place. A last true marks what
// went wrong. It returns the damage, or null, and one sentence about it.
const STORIES = {
  hat: {
    label: "The last hat is sold twice",
    who: ["Server 1", "Stock", "Server 2"],
    run(suppose, tell) {
      let stock = 1;
      let hats = 0;
      const look = (server) => {
        tell.say("Stock", server, `${stock} left`);
        return stock;
      };
      const sell = (server, name) => {
        hats++;
        tell.at(server, `${name} pays`, hats > 1);
      };
      const write = (server, left) => {
        stock = left;
        tell.say(server, "Stock", `now ${left} left`);
      };
      if (suppose === "serial") {
        const seen = look("Server 1");
        sell("Server 1", "Ann");
        write("Server 1", seen - 1);
        if (look("Server 2") === 0) tell.at("Server 2", "sold out");
      } else {
        const one = look("Server 1");
        const two = look("Server 2");
        sell("Server 1", "Ann");
        sell("Server 2", "Bo");
        write("Server 1", one - 1);
        write("Server 2", two - 1);
      }
      return {
        damage: hats > 1 ? "Two people have paid for one hat." : null,
        why: {
          serial: "Server 2 looks only when Server 1 has finished. So it sees what has changed.",
          nofail: "But nothing broke in this story. Every answer came, and each one was right.",
          onecopy: "But there is only one stock already, and both have asked there. What they were told was true, and a moment later it wasn't.",
          tenth: "With a tenth of the customers, two will rarely come in the same moment. Rarely isn't never.",
        }[suppose],
      };
    },
  },
  paid: {
    label: "Paid, and no ticket",
    who: ["Card company", "Shop", "Tickets"],
    run(suppose, tell) {
      tell.say("Shop", "Card company", "40 euros, please");
      tell.say("Card company", "Shop", "ok");
      if (suppose === "nofail") {
        tell.say("Shop", "Tickets", "one for Ann");
        return { damage: null, why: "The shop comes to its next line, and writes the ticket down." };
      }
      tell.at("Shop", "restarts", true);
      tell.at("Tickets", "nothing for Ann", true);
      return {
        damage: "Ann has paid, and has no ticket.",
        why: {
          serial: "But Ann was the only customer in this story. There was nobody to wait for.",
          onecopy: "But nobody looked at an old copy here. The ticket isn't out of date. It was never written.",
          tenth: "With a tenth of the customers, a restart hits somebody less often. It still hits somebody one day.",
        }[suppose],
      };
    },
  },
  picture: {
    label: "My new picture isn't there",
    who: ["Ann's phone", "Main database", "Copy"],
    run(suppose, tell) {
      tell.say("Ann's phone", "Main database", "new picture");
      tell.say("Main database", "Ann's phone", "saved");
      if (suppose === "onecopy") {
        tell.say("Ann's phone", "Main database", "show me");
        tell.say("Main database", "Ann's phone", "the new one");
        return { damage: null, why: "Now Ann asks the same machine that has her new picture." };
      }
      tell.say("Ann's phone", "Copy", "show me");
      tell.say("Copy", "Ann's phone", "the old one", true);
      tell.say("Main database", "Copy", "new picture");
      return {
        damage: "Ann sees the old picture, and saves the new one again.",
        why: {
          serial: "But Ann is alone in this story. Nobody else has touched her picture.",
          nofail: "But nothing broke. The copy hears of each change, only a little later than Ann looks.",
          tenth: "With fewer changes, the copy is behind for a shorter time. A quick Ann still sees the old picture.",
        }[suppose],
      };
    },
  },
  monday: {
    label: "Every Monday at nine, the page hangs",
    who: ["Customers", "10 workers"],
    run(suppose, tell) {
      const people = suppose === "tenth" ? 10 : 100;
      const workers = suppose === "serial" ? 1 : 10;
      const last = (people / workers) * 2;
      tell.say("Customers", "10 workers", `${people} at nine o'clock`);
      tell.at("10 workers", workers === 1 ? "one at a time, 2 s" : "10 at a time, 2 s");
      if (last > 2) tell.say("10 workers", "Customers", `the first after 2 s`);
      tell.say("10 workers", "Customers", last > 2 ? `the last after ${last} s` : "all after 2 s", last > 5);
      return {
        damage: last > 5 ? `The last customers wait for ${last} seconds. Nobody does that.` : null,
        why: {
          serial: "If each one waits for the one before, it only gets worse. They don't get in each other's way here. There are too many of them.",
          nofail: "But nothing broke. Every single step takes as long as on any other day.",
          onecopy: "But nobody has seen anything old. What they see is right, and late.",
          tenth: "Ten customers find ten free workers, and nobody waits.",
        }[suppose],
      };
    },
  },
  bills: {
    label: "The bills went out twice",
    who: ["Machine A", "Key", "Machine B"],
    run(suppose, tell) {
      let sent = 0;
      const bills = (machine, text) => {
        sent++;
        tell.at(machine, text, sent > 1);
      };
      tell.say("Key", "Machine A", "yours, for 30 s");
      if (suppose === "nofail") {
        bills("Machine A", "sends the bills");
        return { damage: null, why: "Machine A doesn't stop in the middle. It is done after ten seconds, and nobody has to take over." };
      }
      tell.at("Machine A", "stands still, 47 s", true);
      if (suppose === "serial") {
        bills("Machine A", "sends the bills");
        tell.say("Key", "Machine B", "now yours");
        tell.at("Machine B", "they are sent");
        return { damage: null, why: "Machine B waits until A has really finished, and sees that nothing is left to do. (If A had died, B would wait for ever. That is why the key runs out.)" };
      }
      tell.say("Key", "Machine B", "yours, for 30 s");
      bills("Machine B", "sends the bills");
      bills("Machine A", "wakes, sends them");
      return {
        damage: "Every customer has two bills.",
        why: {
          onecopy: "But there is only one key. Machine A was told the truth. It just slept for longer than that was true.",
          tenth: "With a tenth of the bills, the job is shorter, and a pause hits it less often. It can still hit it.",
        }[suppose],
      };
    },
  },
  euros: {
    label: "The Swiss shop shows euros",
    who: ["New version", "Shop", "Customer"],
    run(suppose, tell) {
      tell.say("New version", "Shop", "go live");
      tell.say("Shop", "Customer", "45 euros", true);
      return {
        damage: "It should be 44 francs, and every customer sees it.",
        why: {
          serial: "But every single customer sees it, also the one who comes alone.",
          nofail: "But nothing broke. The program does just what is written in it.",
          onecopy: "But all of them show the same, and it is what the program says today.",
          tenth: "The tenth that is left sees it, too.",
        }[suppose],
      };
    },
  },
};

const X = { 2: [130, 430], 3: [92, 280, 468] };

function draw(s) {
  const scene = [];
  const { who } = s.story;
  const xs = X[who.length];
  const at = (name) => xs[who.indexOf(name)];
  const title = s.suppose ? `Suppose: ${SUPPOSE[s.suppose].short}` : "As it happened";
  scene.push({ k: "text", id: "title", x: 14, y: 26, text: title, anchor: "start", variant: "title", size: 18 });
  who.forEach((name, i) => {
    scene.push({ k: "edge", id: `lane-${i}`, x1: xs[i], y1: TOP + 16, x2: xs[i], y2: FIRST + STEP * 7 - 14, state: "muted" });
    scene.push({ k: "node", id: `who-${i}`, shape: "rect", x: xs[i], y: TOP, w: 150, h: 32, label: name });
  });
  s.rows.forEach((row, i) => {
    const y = FIRST + i * STEP;
    const state = row.bad ? "warn" : i === s.rows.length - 1 && !s.over ? "active" : "path";
    if (row.at) {
      const wide = Math.max(96, row.text.length * 8.6 + 18);
      const x = Math.min(W - wide / 2 - 4, Math.max(wide / 2 + 4, at(row.at)));
      scene.push({ k: "node", id: `${s.run}-n${i}`, shape: "rect", x, y: y + 2, w: wide, h: 28, label: row.text, state });
      return;
    }
    const from = at(row.from);
    const to = at(row.to);
    const way = Math.sign(to - from);
    scene.push({ k: "edge", id: `${s.run}-e${i}`, x1: from, y1: y + 9, x2: to - way * 3, y2: y + 9, arrow: true, state });
    // Next to the sender, so that the words of a long arrow don't lie on a lane.
    const mid = from + way * (xs[1] - xs[0]) / 2;
    scene.push({ k: "text", id: `${s.run}-t${i}`, x: mid, y: y - 5, text: row.text, size: 15.5, state });
  });
  Object.entries(SUPPOSE).forEach(([key, { short }], i) => {
    const x = i % 2 ? 418 : 142;
    const y = 430 + Math.floor(i / 2) * 42;
    const tried = s.tried[key];
    const now = s.suppose === key && !s.over;
    const label = now ? `${short}: …` : tried ? `${short}: ${tried === "gone" ? "gone" : "still there"}` : `${short}: ?`;
    scene.push({ k: "node", id: `r-${key}`, shape: "rect", x, y, w: 266, h: 34, label, state: now ? "active" : tried === "gone" ? "done" : tried ? "warn" : undefined });
  });
  return scene;
}

function play(s, suppose) {
  const rec = new Recorder(() => draw(s));
  s.run++;
  s.rows = [];
  s.suppose = suppose;
  s.over = false;
  const all = [];
  const end = s.story.run(suppose, {
    say: (from, to, text, bad = false) => all.push({ from, to, text, bad, words: `${from} to ${to}: "${text}".` }),
    at: (who, text, bad = false) => all.push({ at: who, text, bad, words: `${who}: ${text}.` }),
  });
  for (const row of all) {
    s.rows.push(row);
    rec.snap(row.words);
  }
  s.over = true;
  if (!suppose) {
    rec.snap(`${end.damage} Now take one thing away from the story, and see if the damage is still there. Which of the four will help? Guess first.`);
    return rec.frames;
  }
  s.tried[suppose] = end.damage ? "there" : "gone";
  const helped = Object.keys(SUPPOSE).filter((key) => s.tried[key] === "gone");
  let last = `${end.why} ${end.damage ? "The damage is still there." : "The damage is gone."}`;
  if (Object.keys(s.tried).length === 4) {
    const kinds = helped.map((key) => `"${SUPPOSE[key].kind}"`);
    last += kinds.length === 0
      ? " None of the four has helped. So this is no trouble of a distributed system. It is a plain mistake: go back to the version from before."
      : kinds.length === 1
        ? ` You have tried all four, and one has helped. This is trouble of the kind ${kinds[0]}.`
        : ` You have tried all four, and two have helped: ${kinds.join(" and ")}. Look for tools in both places.`;
  }
  rec.snap(last);
  return rec.frames;
}

export default {
  title: "Take one thing away",
  size: [W, H],
  layout: "wide",
  legend: [
    ["path", "what happens"],
    ["warn", "went wrong, or didn't help"],
    ["done", "the damage is gone"],
  ],
  fields: [
    { name: "story", label: "What has happened", type: "select", value: "hat", options: Object.entries(STORIES).map(([value, { label }]) => ({ value, label })) },
  ],
  actions: [
    { id: "run", label: "As it happened", primary: true },
    { id: "serial", label: "One at a time" },
    { id: "nofail", label: "Nothing breaks" },
    { id: "onecopy", label: "Only one copy" },
    { id: "tenth", label: "A tenth of it" },
  ],

  setup(params) {
    const story = STORIES[params.story];
    if (!story) throw inputError("Choose one of the stories.");
    const s = { story, suppose: null, tried: {}, rows: [], run: 0, over: false };
    return { state: s, frames: play(s, null) };
  },

  act(id, s) {
    if (!(id in SUPPOSE)) throw inputError("Unknown action.");
    return play(s, id);
  },
};
