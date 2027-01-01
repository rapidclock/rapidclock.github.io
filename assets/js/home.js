// The home page: one picture next to the list of tracks. Point at a track, or
// reach it with the keyboard, and the shapes of the picture move into that
// track's drawing. Every drawing plays once and then rests. On a phone the
// picture stays at the top and follows the track that scrolls past.
//
// The scenes are in home-drawings.js, the words in _data/home.yml. Readers who
// asked for less motion get the finished drawings.
import { DRAWINGS, SHAPES } from "./home-drawings.js";

const MOVE = 0.95; // seconds for the shapes to move from one drawing to the next
const FONT = '"IBM Plex Sans", system-ui, sans-serif';
const calm = window.matchMedia("(prefers-reduced-motion: reduce)");

const clamp = (v) => Math.max(0, Math.min(1, v));
const mix = (a, b, t) => a + (b - a) * t;
const mixColor = (a, b, t) => a.map((v, i) => mix(v, b[i], t));
const ease = (v) => (v < 0.5 ? 4 * v * v * v : 1 - Math.pow(-2 * v + 2, 3) / 2);

/* Colours: the design tokens of site.css, which must be #rrggbb --------- */

const TOKENS = {
  node: "--v-node", stroke: "--v-node-stroke", edge: "--stage-edge", bar: "--stage-bar", ran: "--stage-ran", sunken: "--sunken", rule: "--line",
  ink: "--ink", "ink-2": "--ink-2", "ink-3": "--ink-3", "compare-ink": "--stage-compare-ink", "done-ink": "--stage-done-ink",
  active: "--v-active", compare: "--v-compare", done: "--v-done", path: "--v-path", new: "--v-new",
  "active-soft": "--v-active-soft", "compare-soft": "--v-compare-soft", "done-soft": "--v-done-soft", "path-soft": "--v-path-soft", "new-soft": "--v-new-soft",
};

function readColors(el) {
  const style = getComputedStyle(el);
  const parse = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));
  return Object.fromEntries(Object.entries(TOKENS).map(([name, token]) => [name, parse(style.getPropertyValue(token).trim())]));
}

const rgba = (c, alpha) => `rgba(${c.map(Math.round).join(",")},${alpha})`;

// Fill, outline and text colour of a shape, from its state.
function paint(C, { state, solid, mix: share = 1, glow = 0 }) {
  const plain = { fill: C.node, line: C.stroke, ink: C.ink };
  const quiet = {
    idle: plain,
    bar: { fill: C.bar, line: C.bar, ink: C.ink },
    ran: { fill: C.ran, line: C.ran, ink: C.ink },
    off: { fill: C.sunken, line: C.bar, ink: C["ink-3"] },
    empty: { fill: C.node, line: C.bar, ink: C["ink-3"] },
  }[state];
  if (quiet) return quiet;
  const full = C[state];
  const fill = mixColor(C.node, solid ? full : C[`${state}-soft`], share);
  return { fill: mixColor(fill, full, glow * 0.45), line: mixColor(C.stroke, full, share), ink: C.ink };
}

/* The picture ------------------------------------------------------------ */

function makeStage(canvas) {
  const ctx = canvas.getContext("2d");
  let colors = readColors(canvas);
  let W = 0;
  let H = 0;
  let u = 1; // the scale of dots and labels
  let drawing = null; // what is on show
  let before = null; // where its shapes come from: { shapes, scene }
  let started = 0;
  let drawn = null; // the shapes as they were painted last
  let scene = null;
  let request = 0;
  let lastFrame = 0;

  const pen = {
    line(a, b, color, width, alpha) {
      pen.curve([a, b], color, width, alpha);
    },
    curve(points, color, width, alpha) {
      ctx.beginPath();
      points.forEach((p) => ctx.lineTo(p.x, p.y));
      ctx.lineWidth = width;
      ctx.lineCap = "round";
      ctx.strokeStyle = rgba(colors[color], alpha);
      ctx.stroke();
    },
    label(text, x, y, size, alpha, color, align = "center") {
      if (alpha <= 0) return;
      ctx.font = `500 ${Math.max(11, size * u)}px ${FONT}`;
      ctx.textAlign = align;
      ctx.textBaseline = "middle";
      ctx.fillStyle = rgba(colors[`${color}-ink`] || colors[color] || colors["ink-2"], alpha);
      ctx.fillText(text, x, y);
    },
  };

  function fit() {
    W = canvas.clientWidth;
    H = canvas.clientHeight;
    if (!W || !H) return false;
    const density = Math.max(2, window.devicePixelRatio || 1);
    const width = Math.round(W * density);
    const height = Math.round(H * density);
    if (canvas.width !== width || canvas.height !== height) Object.assign(canvas, { width, height });
    u = Math.max(0.68, Math.min(1.15, W / 660, H / 370));
    ctx.setTransform(density, 0, 0, density, 0, 0);
    return true;
  }

  function drawEdges({ edges }, alpha) {
    for (const { a, b, lw = 1.6, alpha: own = 0.9, dash, over, p = 0, w, oa = 1 } of edges) {
      if (dash) ctx.setLineDash([4, 5]);
      pen.line(a, b, "edge", lw, alpha * own);
      ctx.setLineDash([]);
      if (over && p > 0) pen.line(a, { x: mix(a.x, b.x, p), y: mix(a.y, b.y, p) }, over, w, alpha * oa);
    }
  }

  function drawShape({ x, y, w, h, r, alpha, fill, line, ink, solid, text, textAlpha }) {
    if (alpha <= 0.01) return;
    const width = Math.max(1, w);
    const height = Math.max(1, h);
    ctx.beginPath();
    ctx.roundRect(x - width / 2, y - height / 2, width, height, Math.max(0, Math.min(r, width / 2, height / 2)));
    ctx.fillStyle = rgba(fill, alpha);
    ctx.fill();
    ctx.lineWidth = solid ? 1 : 2;
    ctx.strokeStyle = rgba(line, alpha);
    ctx.stroke();
    if (text == null) return;
    ctx.font = `600 ${Math.max(10.5, Math.min(14, 13 * u))}px ${FONT}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillStyle = rgba(ink, alpha * textAlpha);
    ctx.fillText(text, x, y + 0.5);
  }

  // The first drawing grows out of a row of dots.
  const rowOfDots = () => Array.from({ length: SHAPES }, (_, i) => ({ x: (W * (i + 1)) / (SHAPES + 1), y: H / 2, w: 7 * u, h: 7 * u, r: 3.5 * u, alpha: 1 }));

  function frame(now) {
    request = 0;
    if (!fit()) return; // not visible: the observer below calls again
    const sinceLast = Math.min(0.05, (now - lastFrame) / 1000);
    lastFrame = now;
    const age = calm.matches ? Infinity : Math.max(0, now - started) / 1000;
    const moved = before && age < MOVE ? age / MOVE : 1;
    const time = age - (before ? MOVE : 0);
    scene = drawing.scene(Math.max(0, Math.min(drawing.seconds, time)), W, H, u);
    if (before && !before.shapes) before.shapes = rowOfDots();

    ctx.clearRect(0, 0, W, H);
    // The lines and words of the old drawing fade first, those of the new one come last.
    const leaving = 1 - moved / 0.3;
    if (moved < 1 && before.scene && leaving > 0) {
      before.scene.under?.(pen, leaving);
      drawEdges(before.scene, leaving);
      before.scene.extra?.(pen, leaving);
    }
    const arriving = moved < 1 ? clamp((moved - 0.62) / 0.38) : 1;
    scene.under?.(pen, arriving);
    drawEdges(scene, arriving);

    const turn = calm.matches || !drawn ? 1 : 1 - Math.exp(-14 * sinceLast); // colours change softly
    drawn = scene.nodes.map((node, i) => {
      const shape = { x: node.x, y: node.y, w: node.w, h: node.h, r: node.r, alpha: node.alpha ?? 1 };
      if (moved < 1) {
        const part = ease(clamp((moved - 0.3 * clamp(node.x / W)) / 0.7)); // the left side sets off first
        for (const key in shape) shape[key] = mix(before.shapes[i][key], shape[key], part);
        shape.y += Math.sin(Math.PI * part) * (i % 2 ? 16 : -16);
      }
      const color = paint(colors, node);
      if (turn < 1) for (const key in color) color[key] = mixColor(drawn[i][key], color[key], turn);
      return { ...shape, ...color, solid: node.solid, text: node.text, textAlpha: arriving, z: node.z || 0 };
    });
    for (const { x, y, state } of scene.dots || []) {
      ctx.beginPath();
      ctx.arc(x, y, 5.5 * u, 0, 2 * Math.PI);
      ctx.fillStyle = rgba(colors[state], arriving);
      ctx.fill();
    }
    drawn.slice().sort((a, b) => a.z - b.z).forEach(drawShape);
    scene.extra?.(pen, arriving);
    if (time < drawing.seconds + 0.6) draw(); // a little longer, for the last colours
  }

  function draw() {
    if (!request && drawing) request = requestAnimationFrame(frame);
  }

  new ResizeObserver(draw).observe(canvas);
  document.fonts?.ready.then(draw);
  return {
    show(name) {
      if (drawing === DRAWINGS[name]) return;
      drawing = DRAWINGS[name];
      before = { shapes: drawn, scene };
      started = performance.now();
      draw();
    },
    replay() {
      before = null;
      started = performance.now();
      draw();
    },
    recolor() {
      colors = readColors(canvas);
      drawn = null;
      draw();
    },
  };
}

/* The list of tracks ----------------------------------------------------- */

function setup(hero) {
  const rows = [...hero.querySelectorAll(".home-track[data-drawing]")].filter((row) => row.dataset.drawing in DRAWINGS);
  const picture = hero.querySelector(".home-stage");
  const stage = makeStage(picture.querySelector("canvas"));
  const marked = [...hero.querySelectorAll("[data-drawing]")];
  const show = (row) => {
    marked.forEach((el) => el.classList.toggle("is-shown", el.dataset.drawing === row.dataset.drawing));
    stage.show(row.dataset.drawing);
  };

  // A short wait, so that the mouse can cross other rows on its way.
  let waiting = 0;
  rows.forEach((row) => {
    row.addEventListener("pointerenter", (e) => {
      if (e.pointerType !== "mouse") return;
      clearTimeout(waiting);
      waiting = setTimeout(() => show(row), 80);
    });
    row.addEventListener("pointerleave", () => clearTimeout(waiting));
    row.addEventListener("focus", () => show(row));
  });
  hero.querySelector(".home-replay").addEventListener("click", stage.replay);
  document.addEventListener("themechange", stage.recolor);

  // Where the picture sticks to the top (see .home-stage in site.css), it shows
  // the track in the middle of the space below it.
  const sticky = window.matchMedia("(max-width: 980px) and (min-height: 600px)");
  const middle = (el) => {
    const box = el.getBoundingClientRect();
    return (box.top + box.bottom) / 2;
  };
  let queued = false;
  const follow = () => {
    queued = false;
    const line = (picture.getBoundingClientRect().bottom + window.innerHeight) / 2;
    if (middle(rows[0]) > line) return; // the list has not come up yet
    const distance = (row) => Math.abs(middle(row) - line);
    show(rows.reduce((best, row) => (distance(row) < distance(best) ? row : best)));
  };
  window.addEventListener(
    "scroll",
    () => {
      if (queued || !sticky.matches) return;
      queued = true;
      requestAnimationFrame(follow);
    },
    { passive: true }
  );

  show(hero.querySelector(".home-track.is-shown") || rows[0]);
}

const hero = document.querySelector(".home-hero");
if (hero) setup(hero);
