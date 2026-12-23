// A small quiz: is this greedy, dynamic programming, or neither?
import { Recorder } from "./engine.js";

const W = 760;
const H = 330;

const CASES = [
  { q: "A thief may take any amount of gold dust, silver dust and spice, but the bag holds only 10 kg. Each has a price per kilogram.", hint: "What happens if you swap one gram of the cheaper powder for one gram of the more expensive one?", a: "greedy", why: "Everything can be divided. So one gram of a more expensive powder can always replace one gram of a cheaper one, and the bag gets better. Take the dearest first." },
  { q: "The same thief, but in a shop with closed boxes. Each box has a weight and a price, and must be taken as a whole.", hint: "Can the box with the best price per kilogram ever be in the way?", a: "dp", why: "The best box per kilogram can leave a gap that nothing fills, so no swap works. What the future must know is small: which box is next, and how much room is left." },
  { q: "A machine works on one job at a time. Every job has a length. The customers wait. In which order is the sum of all waiting times smallest?", hint: "Take two neighbours in the queue and let them change places.", a: "greedy", why: "Swap two neighbours: only these two notice, and the sum gets smaller when the shorter one goes first. So: shortest first." },
  { q: "In how many ways can you climb 20 steps if you take 1, 2 or 3 steps at a time?", hint: "Is there a best way at all?", a: "dp", why: "Nothing is best here, so there is nothing to be greedy about. It is a sum over the last step, and the same smaller numbers come up again and again." },
  { q: "You know the travel time of each road, never negative. What is the shortest time from your house to every other place?", hint: "Which place can you be certain about first?", a: "greedy", why: "The nearest place that is not final yet cannot be reached any faster by a detour, since a detour only gets longer. That is Dijkstra's algorithm. With negative roads this breaks." },
  { q: "Each of 200 people knows which of 200 tasks they can do. How many tasks can be done at the same time, one per person?", hint: "What would the state be, after 100 people have chosen?", a: "neither", why: "Greedy blocks itself: an early choice may have to move over. For DP the state is the set of taken tasks, with 2^200 possibilities. Matching (paths of “move over, please”) solves it quickly." },
  { q: "Lectures have a start and an end, and each has a number of points that you get for it. You can only sit in one at a time. Get the most points.", hint: "Would the lecture that ends first still be a safe choice if it had 1 point, and the next one 100?", a: "dp", why: "With equal points, “ends first” is right. With different points a short cheap lecture can block a rich one. Sort by end, then for each: with it or without it." },
  { q: "Connect 50 villages with cables. The price of each possible cable is known. Everybody must be connected, as cheaply as possible.", hint: "Split the villages into two groups in any way. Which cable between the groups is surely fine?", a: "greedy", why: "The cheapest cable between two groups can always be swapped in for another one. So take the cheapest cable that connects something new (Kruskal)." },
  { q: "A list of a million numbers is sorted. Do two of them add up to exactly 1000?", hint: "Do you have to choose anything at all?", a: "neither", why: "There is no chain of decisions here. The order does the work: one pointer at each end, and each comparison removes one number for good." },
  { q: "Turn one word into another with as few changes as possible. A change is: insert, delete or replace one letter.", hint: "After dealing with the first letters of both, what is left?", a: "dp", why: "What is left is again two words: the rests of both. There are only (length · length) pairs of rests, and which first change is best cannot be seen in advance." },
  { q: "Print 1000 pages of posters in 5 hours on machines that all run at the same speed setting. What is the slowest speed that is enough?", hint: "If a speed is enough, what about all higher speeds?", a: "neither", why: "Guess a speed and check it. If it is enough, every higher one is too. So use binary search on the answer. The check itself is often a greedy one." },
  { q: "Two players take turns and remove 1, 3 or 4 stones. Whoever takes the last one wins. Do you want to begin, with 1000 stones?", hint: "Can you always leave the other player in a lost position?", a: "dp", why: "“Take as many as you can” loses. A position is won if one of its moves leads to a lost one, and there are only 1000 positions. Afterwards you may find a pattern in the table." },
];
const LABEL = { greedy: "Greedy", dp: "Dynamic programming", neither: "Neither" };

function wrap(text, max) {
  const lines = [""];
  for (const w of text.split(" ")) {
    if ((lines.at(-1) + " " + w).trim().length > max) lines.push("");
    lines[lines.length - 1] = `${lines.at(-1)} ${w}`.trim();
  }
  return lines;
}

function draw(s) {
  const c = CASES[s.i];
  const scene = [{ k: "text", id: "no", x: 30, y: 36, text: `Problem ${s.i + 1} of ${CASES.length}`, anchor: "start", variant: "muted", size: 14 }];
  wrap(c.q, 72).forEach((l, i) => scene.push({ k: "text", id: `q${i}`, x: 30, y: 74 + i * 28, text: l, anchor: "start", size: 19 }));
  Object.entries(LABEL).forEach(([k, label], i) => {
    const state = s.answered && k === c.a ? "done" : s.last === k && k !== c.a ? "warn" : undefined;
    scene.push({ k: "node", id: `b${k}`, shape: "rect", x: 140 + i * 240, y: 210, w: 220, h: 44, label, state });
  });
  scene.push({ k: "text", id: "score", x: 30, y: 296, text: `Right at the first try: ${s.right} of ${s.seen}`, anchor: "start", variant: "muted", size: 15 });
  return scene;
}

const frame = (s, text) => new Recorder(() => draw(s)).snap(text).frames;

export default {
  title: "Greedy, dynamic programming, or neither?",
  size: [W, H],
  layout: "wide",
  legend: false,
  clickable: true,
  fields: [],
  actions: [
    { id: "greedy", label: "Greedy" },
    { id: "dp", label: "Dynamic programming" },
    { id: "neither", label: "Neither" },
    { id: "hint", label: "Give me a hint" },
    { id: "next", label: "Next problem", primary: true },
  ],

  setup() {
    const state = { i: 0, answered: false, last: null, tries: 0, right: 0, seen: 0 };
    return { state, frames: frame(state, "Read the problem and decide before you press anything. Say to yourself WHY, not only what.") };
  },

  act(id, s, params, options) {
    if (id === "click") id = String(options?.target || "").replace(/^b/, "");
    const c = CASES[s.i];
    if (id === "hint") return frame(s, s.answered ? c.why : `A question that helps: ${c.hint}`);
    if (id === "next") {
      Object.assign(s, { i: (s.i + 1) % CASES.length, answered: false, last: null, tries: 0 });
      return frame(s, s.i === 0 ? "That was the last one. Here is the first again." : "A new problem. Decide first, then press.");
    }
    if (!LABEL[id]) return frame(s, "Press one of the three answers, or ask for a hint.");
    if (s.answered) return frame(s, c.why);
    s.tries++;
    s.last = id;
    if (s.tries === 1) s.seen++;
    if (id !== c.a) return frame(s, `${LABEL[id]}? No. A question that helps: ${c.hint}`);
    s.answered = true;
    if (s.tries === 1) s.right++;
    return frame(s, `${LABEL[c.a]}. ${c.why}`);
  },
};
