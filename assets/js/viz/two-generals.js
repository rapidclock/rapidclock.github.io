// The two generals: messengers cross a valley where any of them may be
// captured. Each delivered messenger adds one fact to its receiver's list,
// and whoever sent the most recent one can never tell whether it arrived.
import { Recorder, inputError } from "./engine.js";

const W = 640;
const H = 320;
const A = { x: 110, y: 82 };
const B = { x: 530, y: 82 };
const MAX = 6;

// The fact a general learns from delivered message k (1-based), in its own words.
const FACTS = [
  "I have the plan: attack at dawn",
  "B has the plan",
  "A knows I have the plan",
  "B knows I know B has the plan",
  "A knows I know A knows I have the plan",
  "B knows I know B knows I know B has the plan",
];

function fact(k) {
  return FACTS[k - 1];
}

function newState() {
  return { delivered: 0, beliefs: { A: [], B: [] }, last: null, captured: 0, sent: 0, token: null, arrived: true };
}

// Has general g sent a messenger that no later one has answered?
function inDoubt(s, g) {
  return s.last === g || (s.last !== null && !s.arrived && s.delivered > 0);
}

function draw(s) {
  const scene = [];
  scene.push({ k: "path", id: "valley", points: [[200, 60], [250, 150], [320, 175], [390, 150], [440, 60]], smooth: true, state: "muted", width: 3 });
  scene.push({ k: "text", id: "valley-label", x: 320, y: 196, text: "the valley: messengers may be captured", variant: "muted", size: 12 });
  for (const [id, p] of [["A", A], ["B", B]]) {
    scene.push({ k: "node", id: `camp-${id}`, shape: "rect", x: p.x, y: p.y, w: 120, h: 50, label: `general ${id}`, state: s.last === id && s.delivered < MAX ? "active" : undefined });
    const list = s.beliefs[id].slice(-3);
    const side = id === "A" ? { x: 14, anchor: "start" } : { x: W - 14, anchor: "end" };
    list.forEach((b, i) => scene.push({ k: "text", id: `b-${id}-${s.beliefs[id].length - list.length + i}`, ...side, y: 220 + i * 20, text: `• ${b}`, size: 12, state: "done" }));
    if (inDoubt(s, id)) scene.push({ k: "text", id: `doubt-${id}`, ...side, y: 220 + list.length * 20, text: "I cannot tell whether my last messenger arrived", size: 12, state: "warn" });
  }
  if (s.token) scene.push({ k: "node", id: `msg${s.sent}`, shape: "rect", x: s.token.x, y: s.token.y, w: 120, h: 26, label: s.token.label, state: s.token.lost ? "warn" : "compare" });
  return scene;
}

function panels(s) {
  const reason = (g) => {
    if (inDoubt(s, g)) return "not safe: my last messenger may have been captured";
    if (s.delivered === 0) return g === "A" ? "not safe: B has not heard the plan" : "not safe: has heard nothing";
    return `not safe: ${s.last} cannot know that its messenger arrived, so ${s.last} may hold back`;
  };
  return [
    { label: "Would A attack?", value: reason("A"), state: "warn" },
    { label: "Would B attack?", value: reason("B"), state: "warn" },
    { label: "Messengers captured", value: s.captured },
  ];
}

function send(s, capture) {
  if (s.delivered >= MAX) throw inputError("Six rounds is enough to see the pattern. The last messenger is always in doubt.");
  const k = s.delivered + 1;
  const from = k % 2 === 1 ? "A" : "B";
  const to = from === "A" ? "B" : "A";
  const fp = from === "A" ? A : B;
  const tp = to === "A" ? A : B;
  const label = k === 1 ? "attack at dawn" : `ack #${k - 1}`;
  const rec = new Recorder(() => draw(s));
  s.sent++;
  s.last = from;
  s.arrived = false;
  s.token = { x: fp.x, y: fp.y + 40, label };
  rec.snap(`General ${from} sends a messenger: "${label}".`, { panels: panels(s) });
  s.token = { x: 320, y: 140, label, lost: capture };
  if (capture) {
    s.captured++;
    rec.snap(`The messenger is captured in the valley. ${to} learns nothing.`, { panels: panels(s) });
    s.token = null;
    const what = k === 1 ? `${from} cannot tell whether the plan arrived.` : `${to} hears nothing, and it would hear exactly the same if its own messenger had been captured. It cannot tell the two apart.`;
    rec.snap(what, { panels: panels(s) });
    return rec.frames;
  }
  rec.snap("The messenger crosses the valley.", { panels: panels(s) });
  s.token = { x: tp.x, y: tp.y + 40, label };
  s.delivered = k;
  s.arrived = true;
  s.beliefs[to].push(fact(k));
  rec.snap(`It arrives. ${to} now knows: "${fact(k)}". But ${from} does not know that, and this was the last messenger.`, { panels: panels(s) });
  s.token = null;
  rec.snap(k >= MAX ? "Six rounds, and each side knows a little more. Yet whoever sent the last messenger is still in doubt, and always will be. No number of acknowledgements makes both sides certain." : `${to} is now the one who must reply, and whoever sends the last messenger will be in doubt.`, { panels: panels(s) });
  return rec.frames;
}

export default {
  title: "The two generals",
  size: [W, H],
  layout: "wide",
  legend: [
    ["compare", "messenger"],
    ["done", "what a general knows"],
    ["warn", "captured, or in doubt"],
  ],
  actions: [
    { id: "send", label: "Send messenger", primary: true },
    { id: "capture", label: "Send and capture" },
    { id: "reset", label: "Reset" },
  ],

  setup() {
    const s = newState();
    const rec = new Recorder(() => draw(s));
    rec.snap("Generals A and B must attack together or not at all. The only way to talk is by messenger across a valley held by the enemy. A goes first.", { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    return send(s, id === "capture");
  },
};
