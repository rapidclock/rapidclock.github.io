// Two servers, one bucket, one list. The reader makes every move of both
// servers and adds the rules of the page one by one: replace the list only if
// it is unchanged, look for your own file first, stop when there is a newer
// writer. Without a rule, there is always a way to get a complaint.
import { Recorder, inputError } from "./engine.js";

const W = 560;
const H = 420;
const RULES = [
  { value: "0", label: "no rules" },
  { value: "1", label: "1: replace only if unchanged" },
  { value: "2", label: "1 and 2: look for your own file" },
  { value: "3", label: "1, 2 and 3: stop if there is a newer writer" },
];
const HOME = { a: { x: 104, y: 128 }, b: { x: 104, y: 292 } };

function newState(rules) {
  const server = (name) => ({ name: name.toUpperCase(), number: 1, has: null, count: 1, file: `${name}1`, stopped: false, heard: "" });
  return {
    rules,
    lists: [{ files: ["f1", "f2"], number: 1 }],
    first: 7, // the version of lists[0]
    files: ["f1", "f2", "a1", "b1"],
    confirmed: ["f1", "f2"],
    servers: { a: server("a"), b: server("b") },
    lose: false,
    old: 0,
    arrow: null,
  };
}
const version = (s) => s.first + s.lists.length - 1;
const list = (s) => s.lists.at(-1);
const times = (s, file) => list(s).files.filter((f) => f === file).length;
const gone = (s) => s.confirmed.filter((f) => !times(s, f));
const twice = (s) => [...new Set(list(s).files)].filter((f) => times(s, f) > 1);

function draw(s) {
  const scene = [];
  for (const [id, sv] of Object.entries(s.servers)) {
    const { x, y } = HOME[id];
    scene.push({ k: "box", id: `box-${id}`, x: x - 94, y: y - 52, w: 188, h: 108, state: sv.stopped ? "ghost" : s.arrow?.id === id ? "active" : undefined });
    scene.push({ k: "text", id: `name-${id}`, x, y: y - 34, text: `server ${sv.name}${sv.number > 1 ? ", writer 2" : list(s).number > 1 ? ", writer 1" : ""}`, variant: "title", size: 17 });
    const lines = sv.stopped ? ["has stopped"] : [`wants to add ${sv.file}`, sv.has ? `has read list ${sv.has.version}:` : "hasn't read the list", sv.has ? sv.has.files.join(" ") : ""];
    lines.forEach((text, i) => scene.push({ k: "text", id: `line-${id}-${i}`, x, y: y - 10 + i * 21, text, size: i === 2 ? 15 : 16, variant: i === 2 ? "mono" : undefined }));
    if (sv.heard) scene.push({ k: "text", id: `heard-${id}`, x, y: y + 72, text: sv.heard, size: 16, state: sv.heard.startsWith("done") ? "done" : "warn" });
  }

  const left = 262;
  const now = list(s);
  scene.push({ k: "box", id: "list", x: left, y: 76, w: 286, h: 118, state: s.arrow?.wrote ? "new" : "active" });
  scene.push({ k: "text", id: "list-name", x: left + 12, y: 94, text: `the list, version ${version(s)}`, anchor: "start", variant: "title", size: 17 });
  if (now.number > 1) scene.push({ k: "text", id: "list-writer", x: 536, y: 94, text: `writer ${now.number}`, anchor: "end", size: 16, state: "new" });
  now.files.forEach((f, i) => {
    const again = now.files.indexOf(f) !== i;
    scene.push({ k: "node", id: `on-${i}`, shape: "rect", x: left + 32 + (i % 6) * 44, y: 126 + Math.floor(i / 6) * 32, w: 38, h: 26, label: f, state: again ? "warn" : "done" });
  });

  scene.push({ k: "text", id: "files-name", x: left + 12, y: 226, text: "all files in the bucket", anchor: "start", variant: "title", size: 17 });
  s.files.forEach((f, i) => {
    const lost = gone(s).includes(f);
    const x = left + 32 + (i % 6) * 44;
    const y = 258 + Math.floor(i / 6) * 50;
    const n = times(s, f);
    scene.push({ k: "node", id: `file-${f}`, shape: "rect", x, y, w: 38, h: 26, label: f, state: lost ? "warn" : n ? "done" : "ghost" });
    if (lost) scene.push({ k: "text", id: `lost-${f}`, x, y: y + 22, text: "gone", size: 15, state: "warn" });
  });

  if (s.arrow) {
    const { x, y } = HOME[s.arrow.id];
    const end = { x: left - 4, y: 140 + (s.arrow.id === "b" ? 30 : 0) };
    const back = s.arrow.back ? { x1: end.x, y1: end.y, x2: x + 98, y2: y } : { x1: x + 98, y1: y, x2: end.x, y2: end.y };
    scene.push({ k: "edge", id: "arrow", ...back, arrow: true, state: s.arrow.state });
  }
  if (s.lose) scene.push({ k: "text", id: "lose", x: left + 12, y: 392, text: "The next answer will get lost.", anchor: "start", size: 16, state: "warn" });
  return scene;
}

function panels(s) {
  const items = [
    ["Gone, but confirmed", gone(s).length],
    ["On the list twice", twice(s).length],
    ["Added by the old writer", s.old],
  ];
  return items.map(([label, value]) => ({ label, value, state: value ? "warn" : undefined }));
}

export default {
  title: "Two servers, one list",
  size: [W, H],
  layout: "wide",
  legend: [
    ["done", "on the list"],
    ["ghost", "in the bucket, but on no list"],
    ["warn", "a complaint"],
  ],
  fields: [{ name: "rules", label: "Rules", type: "select", value: "0", options: RULES }],
  actions: [
    { id: "a-read", label: "A reads the list", primary: true },
    { id: "a-put", label: "A replaces the list", primary: true },
    { id: "b-read", label: "B reads the list", primary: true },
    { id: "b-put", label: "B replaces the list", primary: true },
    { id: "lose", label: "Lose the next answer" },
    { id: "over", label: "B takes over from A" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(Number(params.rules) || 0);
    const rec = new Recorder(() => draw(s));
    rec.snap("Server A has put a new file, a1, into the bucket, and server B has put b1 there. Nobody can see them yet, because they aren't on the list. To add a file, a server reads the list, and then replaces it by a longer one.", { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    const snap = (text) => rec.snap(text, { panels: panels(s) });
    s.arrow = null;
    for (const sv of Object.values(s.servers)) sv.heard = "";

    if (id === "lose") {
      s.lose = !s.lose;
      snap(s.lose ? "The next time a server replaces the list, the bucket will do it, but the answer won't arrive." : "All answers will arrive.");
      return rec.frames;
    }
    if (id === "over") {
      const { a, b } = s.servers;
      if (b.number > 1) throw inputError("B has taken over already.");
      b.number = 2;
      b.has = null;
      s.lists.push({ files: [...list(s).files], number: 2 });
      s.arrow = { id: "b", state: "new", wrote: true };
      snap(`Nobody has heard from A for a minute. So B takes over. It writes "writer 2" onto the list, which is now version ${version(s)}. ${a.has ? `But A is only slow. It still has list ${a.has.version} in its hands, and knows nothing about this.` : "But A is only slow, and knows nothing about this."}`);
      return rec.frames;
    }

    const [who, what] = id.split("-");
    const sv = s.servers[who];
    if (!sv) throw inputError("Unknown action.");
    if (sv.stopped) throw inputError(`Server ${sv.name} has stopped. Press Reset to begin again.`);

    if (what === "read") {
      sv.has = { version: version(s), files: [...list(s).files], number: list(s).number };
      s.arrow = { id: who, state: "path", back: true };
      snap(`Server ${sv.name} reads the list. It is version ${sv.has.version}, with ${sv.has.files.length} names.`);
      if (s.rules >= 3 && sv.has.number > sv.number) {
        sv.stopped = true;
        s.arrow = null;
        snap(`It says "writer ${sv.has.number}", and server ${sv.name} is only writer ${sv.number}. So there is a newer one, and ${sv.name} stops. Its file ${sv.file} stays in the bucket, on no list. Somebody will clear it away later.`);
      } else if (s.rules >= 2 && sv.has.files.includes(sv.file)) {
        const file = sv.file;
        next(s, who);
        sv.heard = `done: ${file}`;
        snap(`Its file ${file} is there already! So the change from before has worked, and only the answer was lost. Server ${sv.name} is done with it, and goes on with ${sv.file}.`);
      }
      return rec.frames;
    }

    if (!sv.has) throw inputError(`Server ${sv.name} has to read the list first.`);
    const stale = sv.has.version !== version(s);
    if (s.rules >= 1 && stale) {
      s.arrow = { id: who, state: "warn" };
      sv.heard = "refused";
      const had = sv.has.version;
      sv.has = null;
      snap(`Server ${sv.name} says: "Replace the list, but only if it is still version ${had}." It isn't. It is version ${version(s)} by now. So the bucket says no, and nothing has changed. Server ${sv.name} has to read the list again.`);
      return rec.frames;
    }

    const before = gone(s).length;
    const { file } = sv;
    const overtaken = list(s).number > sv.number;
    s.lists.push({ files: [...sv.has.files, file], number: sv.has.number });
    if (overtaken) s.old++;
    s.arrow = { id: who, state: "active", wrote: true };
    const lost = s.lose;
    s.lose = false;
    sv.has = null;
    let words = `Server ${sv.name} replaces the list. Version ${version(s)} has the names that ${sv.name} has read, and ${file}.`;
    if (lost) {
      sv.heard = "no answer";
      words += ` But the answer gets lost. Server ${sv.name} doesn't know whether it has worked, so it still wants to add ${file}.`;
    } else {
      s.confirmed.push(file);
      next(s, who);
      sv.heard = `done: ${file}`;
    }
    if (gone(s).length > before) words += ` ${gone(s).at(-1)} isn't on it any more, because ${sv.name} had read the list before that name was there. Nobody gets an error.`;
    else if (times(s, file) > 1) words += ` Now ${file} is on the list twice, and all its orders count twice.`;
    if (overtaken) words += ` And ${sv.name} isn't the writer any more. The old one is working against the new one.`;
    snap(words);
    return rec.frames;
  },
};

/** The server is done with its file, and has the next one ready. */
function next(s, who) {
  const sv = s.servers[who];
  sv.count++;
  sv.file = `${who}${sv.count}`;
  if (!s.files.includes(sv.file)) s.files.push(sv.file);
}
