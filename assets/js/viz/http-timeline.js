// Where the time goes in an HTTP request: connecting, waiting for the server,
// reading the response. Shows connection reuse, timeouts and retries with backoff.
import { Recorder, inputError } from "./engine.js";

const W = 640;
const H = 330;
const X0 = 96;
const X1 = W - 24;
const TOP = 56;
const ROW = 56;
const AXIS_Y = H - 30;

// Milliseconds for each phase. Connect covers DNS (30) + TCP (40) + TLS (80).
const CONNECT = 150;
const WAIT = 120;
const BODY = 40;
const SLOW_WAIT = 3000;
const FAIL_WAIT = 60;
const FAIL_BODY = 20;

const ms = (n) => (n >= 1000 ? `${parseFloat((n / 1000).toFixed(2))} s` : `${Math.round(n)} ms`);

function niceStep(total) {
  for (const step of [50, 100, 200, 250, 500, 1000, 2000, 5000]) if (total / step <= 8) return step;
  return 10000;
}

function draw(s, v) {
  const scale = (X1 - X0) / s.total;
  const X = (t) => X0 + t * scale;
  const scene = [];
  // Axis with ticks.
  scene.push({ k: "edge", id: "axis", x1: X0, y1: AXIS_Y, x2: X1, y2: AXIS_Y, state: "muted" });
  const step = niceStep(s.total);
  for (let t = 0; t <= s.total + 1; t += step) {
    scene.push({ k: "text", id: `tick${t}`, x: X(t), y: AXIS_Y + 16, text: t === 0 ? "0" : ms(t), variant: "muted", size: 14 });
    scene.push({ k: "edge", id: `tickl${t}`, x1: X(t), y1: AXIS_Y - 4, x2: X(t), y2: AXIS_Y + 4, state: "muted" });
  }
  // Rows.
  s.rows.slice(0, v.rows).forEach((row, r) => {
    const y = TOP + r * ROW;
    scene.push({ k: "text", id: `rl${r}`, x: X0 - 12, y, text: row.label, variant: "muted", anchor: "end", size: 16 });
    row.segs.slice(0, r === v.rows - 1 ? v.segs : row.segs.length).forEach((seg, i) => {
      const w = Math.max(3, seg.d * scale);
      const fits = seg.text.length * 8 + 6 < w;
      scene.push({
        k: "node",
        id: `s${r}-${i}`,
        shape: "rect",
        x: X(seg.t) + w / 2,
        y,
        w,
        h: 34,
        label: fits ? seg.text : "",
        state: seg.state,
      });
    });
    if (row.gap && (r < v.rows - 1 || v.segs > row.segs.length)) {
      const g = row.gap;
      scene.push({ k: "edge", id: `gap${r}`, x1: X(g.t) + 4, y1: y, x2: X(g.t + g.d), y2: y, dashed: true, state: "muted" });
      scene.push({ k: "text", id: `gapl${r}`, x: X(g.t + g.d / 2), y: y + 30, text: g.text, variant: "muted", size: 13 });
    }
  });
  if (s.timeout) {
    for (const [r, row] of s.rows.slice(0, v.rows).entries()) {
      const tx = X(row.start + s.timeout);
      if (tx > X1 + 1) continue;
      const y = TOP + r * ROW;
      scene.push({ k: "edge", id: `to${r}`, x1: tx, y1: y - 24, x2: tx, y2: y + 24, dashed: true, state: "warn" });
      if (r === 0) scene.push({ k: "text", id: "tolabel", x: tx, y: y - 34, text: `timeout ${ms(s.timeout)}`, variant: "muted", size: 14 });
    }
  }
  return scene;
}

const CODE = {
  fresh: ["for url in urls:", "  client = Client()", "  r = client.get(url)", "  client.close()"],
  reuse: ["client = Client()", "for url in urls:", "  r = client.get(url)", "client.close()"],
  slow: ["client = Client(", "    timeout=T)", "try:", "  r = client.get(url)", "except Timeout:", "  report and move on"],
  flaky: ["for n in range(1 + retries):", "  r = client.get(url)", "  if r.status < 500:", "    return r", "  sleep(backoff(n))", "raise GaveUp(r)"],
};

export default {
  title: "Where the time goes in an HTTP request",
  size: [W, H],
  legend: [
    ["path", "connect (DNS, TCP, TLS)"],
    ["active", "waiting for the server"],
    ["done", "response"],
    ["warn", "error or timeout"],
  ],
  code: CODE,
  fields: [
    {
      name: "scenario",
      label: "Scenario",
      type: "select",
      value: "fresh",
      options: [
        { value: "fresh", label: "3 requests, new client each time" },
        { value: "reuse", label: "3 requests, one shared client" },
        { value: "slow", label: "Slow server, with a timeout" },
        { value: "flaky", label: "Failing server, with retries" },
      ],
    },
    { name: "timeout", label: "Timeout (ms, 0 = none)", type: "number", value: 1000 },
    { name: "retries", label: "Max retries", type: "number", value: 3 },
    { name: "fails", label: "Server fails first", type: "number", value: 2 },
  ],
  runLabel: "Run",

  setup(params) {
    const scenario = Object.keys(CODE).includes(params.scenario) ? params.scenario : "fresh";
    const timeout = Number(params.timeout);
    const retries = Number(params.retries);
    const fails = Number(params.fails);
    if (!Number.isInteger(timeout) || timeout < 0 || timeout > 5000) throw inputError("Timeout must be a whole number of milliseconds from 0 to 5000.");
    if (!Number.isInteger(retries) || retries < 0 || retries > 4) throw inputError("Max retries must be from 0 to 4.");
    if (!Number.isInteger(fails) || fails < 0 || fails > 5) throw inputError("The server can fail from 0 to 5 times.");

    const code = scenario;
    const s = { rows: [], total: 0, timeout: 0 };
    const v = { rows: 0, segs: 0 };
    const rec = new Recorder(() => draw(s, v));
    let t = 0;
    let connections = 0;
    let elapsed = 0;
    const panels = (extra = []) => [{ label: "Elapsed", value: ms(elapsed) }, { label: "Connections opened", value: connections }, ...extra];
    const show = (r, segs) => {
      v.rows = r + 1;
      v.segs = segs;
    };

    if (scenario === "fresh" || scenario === "reuse") {
      for (let i = 0; i < 3; i++) {
        const segs = [];
        const start = t;
        if (scenario === "fresh" || i === 0) {
          segs.push({ t, d: CONNECT, text: "connect", state: "path" });
          t += CONNECT;
        }
        segs.push({ t, d: WAIT, text: "waiting", state: "active" });
        t += WAIT;
        segs.push({ t, d: BODY, text: "200", state: "done" });
        t += BODY;
        s.rows.push({ label: `request ${i + 1}`, segs, start });
      }
      s.total = t;
      rec.snap(
        scenario === "fresh"
          ? "Fetch three URLs from the same server, making a new client (and so a new connection) for each one."
          : "Fetch three URLs from the same server through one client, which keeps its connection open between requests.",
        { code, line: scenario === "fresh" ? 1 : 1, panels: panels() },
      );
      s.rows.forEach((row, r) => {
        const fresh = row.segs.length === 3;
        if (fresh) {
          connections++;
          elapsed = row.segs[0].t + CONNECT;
          show(r, 1);
          rec.snap(
            r === 0
              ? `Before a single byte of the request is sent: look up the name (DNS, ~30 ms), open a TCP connection (one round trip, ~40 ms), and agree on encryption (TLS, ~80 ms). ${ms(CONNECT)} of setup.`
              : `A new client means a new connection: DNS, TCP and TLS all over again. Another ${ms(CONNECT)} spent before the request goes out.`,
            { code, line: scenario === "fresh" ? 2 : 1, panels: panels() },
          );
        }
        const off = fresh ? 1 : 0;
        elapsed = row.segs[off].t + WAIT;
        show(r, off + 1);
        rec.snap(
          fresh
            ? `Send the request and wait for the server to work out its answer (${ms(WAIT)}).`
            : `The connection from request ${r} is still open, so request ${r + 1} goes straight out. No DNS, no TCP handshake, no TLS.`,
          { code, line: 3, panels: panels() },
        );
        elapsed = row.segs[off].t + WAIT + BODY;
        show(r, off + 2);
        rec.snap(`The response arrives and the body is read (${ms(BODY)}). Request ${r + 1} took ${ms(elapsed - row.start)}.`, { code, line: 3, panels: panels() });
      });
      const saved = 2 * CONNECT;
      rec.snap(
        scenario === "fresh"
          ? `Done in ${ms(t)}, and ${ms(3 * CONNECT)} of it was connection setup. Switch to "one shared client" to see the difference.`
          : `Done in ${ms(t)}: ${ms(saved)} faster than opening a new connection each time, and the server did less work too. Against a server on another continent, each saved setup is worth several hundred milliseconds.`,
        { code, line: 4, panels: panels() },
      );
      return { state: s, frames: rec.frames };
    }

    if (scenario === "slow") {
      s.timeout = timeout;
      const cut = timeout && timeout < CONNECT + SLOW_WAIT + BODY;
      const segs = [{ t: 0, d: CONNECT, text: "connect", state: "path" }];
      if (cut && timeout <= CONNECT) {
        segs[0].d = timeout;
        segs.push({ t: timeout, d: 0, text: "", state: "warn" });
      } else if (cut) {
        segs.push({ t: CONNECT, d: timeout - CONNECT, text: "waiting", state: "active" });
        segs.push({ t: timeout, d: 0, text: "", state: "warn" });
      }
      if (cut) {
        segs.push({ t: timeout, d: Math.max(0, CONNECT + SLOW_WAIT - timeout), text: "server still working", state: "ghost" });
      } else {
        segs.push({ t: CONNECT, d: SLOW_WAIT, text: "waiting", state: "active" });
        segs.push({ t: CONNECT + SLOW_WAIT, d: BODY, text: "200", state: "done" });
      }
      s.rows.push({ label: "request", segs, start: 0 });
      s.total = Math.max(CONNECT + SLOW_WAIT + BODY, timeout || 0) + 100;
      rec.snap(
        `This server takes ${ms(SLOW_WAIT)} to answer. ${timeout ? `The client's timeout is ${ms(timeout)}, measured from the start of the request.` : "The client has no timeout."}`,
        { code, line: 1, panels: panels() },
      );
      connections = 1;
      if (cut && timeout <= CONNECT) {
        elapsed = timeout;
        show(0, 1);
        rec.snap(`Still connecting at ${ms(timeout)}. The time limit is up before the request has even been sent.`, { code, line: 4, panels: panels() });
      } else {
        elapsed = CONNECT;
        show(0, 1);
        rec.snap("Connect as usual.", { code, line: 4, panels: panels() });
      }
      if (cut) {
        if (timeout > CONNECT) {
          elapsed = timeout;
          show(0, segs.length - 2);
          rec.snap(`Still waiting at ${ms(timeout)}. The time limit is up.`, { code, line: 4, panels: panels() });
        }
        show(0, segs.length);
        rec.snap(`The client gives up, closes the connection and raises a timeout error. The server would have answered at ${ms(CONNECT + SLOW_WAIT)}; your program has already moved on, and can report the error, try another server, or retry later.`, {
          code,
          line: 6,
          panels: panels([{ label: "Result", value: "timeout", state: "warn" }]),
        });
      } else {
        elapsed = CONNECT + SLOW_WAIT;
        show(0, 2);
        rec.snap(
          timeout
            ? `The timeout (${ms(timeout)}) is longer than the server needs, so the client waits it out.`
            : `Without a timeout, the client waits as long as the server takes. ${ms(SLOW_WAIT)} here; if the server hung or the network dropped the connection silently, forever.`,
          { code, line: 4, panels: panels() },
        );
        elapsed += BODY;
        show(0, 3);
        rec.snap(`The response finally arrives after ${ms(elapsed)}. Try a timeout of 1000 to see the client give up instead.`, { code, line: 4, panels: panels([{ label: "Result", value: "200" }]) });
      }
      return { state: s, frames: rec.frames };
    }

    // Flaky: the server answers 503 for the first `fails` attempts.
    let backoff = 100;
    for (let n = 0; n <= retries; n++) {
      const start = t;
      const segs = [];
      if (n === 0) {
        segs.push({ t, d: CONNECT, text: "connect", state: "path" });
        t += CONNECT;
      }
      const ok = n >= fails;
      segs.push({ t, d: ok ? WAIT : FAIL_WAIT, text: "waiting", state: "active" });
      t += ok ? WAIT : FAIL_WAIT;
      segs.push({ t, d: ok ? BODY : FAIL_BODY, text: ok ? "200" : "503", state: ok ? "done" : "warn" });
      t += ok ? BODY : FAIL_BODY;
      const row = { label: `attempt ${n + 1}`, segs, start, ok };
      if (!ok && n < retries) {
        row.gap = { t, d: backoff, text: `wait ${ms(backoff)}` };
        t += backoff;
        backoff *= 2;
      }
      s.rows.push(row);
      if (ok) break;
    }
    s.total = t + 40;
    rec.snap(
      `The server is overloaded and answers "503 Service Unavailable" to the first ${fails} attempt${fails === 1 ? "" : "s"}. The client may retry up to ${retries} time${retries === 1 ? "" : "s"}.`,
      { code, line: 1, panels: panels() },
    );
    s.rows.forEach((row, r) => {
      if (r === 0) {
        connections = 1;
        elapsed = CONNECT;
        show(0, 1);
        rec.snap("Connect, then send the request.", { code, line: 2, panels: panels() });
      }
      const off = r === 0 ? 1 : 0;
      elapsed = row.segs[off].t + row.segs[off].d + row.segs[off + 1].d;
      show(r, off + 2);
      if (row.ok) {
        rec.snap(`Attempt ${r + 1} succeeds. Total ${ms(elapsed)}, including ${ms(s.rows.reduce((a, x) => a + (x.gap?.d ?? 0), 0))} spent waiting between attempts.`, {
          code,
          line: 4,
          panels: panels([{ label: "Result", value: "200" }]),
        });
      } else if (row.gap) {
        rec.snap(`Attempt ${r + 1} gets a 503. A 503 means "try again later", and GET is safe to repeat, so retry.`, { code, line: 3, panels: panels() });
        show(r, off + 3);
        rec.snap(
          r === 0
            ? `Wait ${ms(row.gap.d)} first. Retrying instantly would hit the server again while it's still overloaded, along with every other client doing the same.`
            : `Double the wait to ${ms(row.gap.d)}. Exponential backoff gives the server room to recover. Real clients also add random jitter so thousands of clients don't retry in lockstep.`,
          { code, line: 5, panels: panels() },
        );
      } else {
        rec.snap(`Attempt ${r + 1} fails too, and there are no retries left. Give up and report the last error rather than retrying forever.`, {
          code,
          line: 6,
          panels: panels([{ label: "Result", value: "503", state: "warn" }]),
        });
      }
    });
    return { state: s, frames: rec.frames };
  },
};
