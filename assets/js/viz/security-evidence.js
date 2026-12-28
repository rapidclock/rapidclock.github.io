// The same Harbor investigation, first as a filter and later as a replay.
import { Recorder } from "./engine.js";
import { events } from "./harbor-data.js";

function choice(name, label, options) {
  return { name, label, type: "select", value: options[0][0],
    options: options.map(([value, label]) => ({ value, label })) };
}

function text(id, x, y, value, state) {
  return { k: "text", id, x, y, text: String(value), anchor: "start", size: 16, variant: "mono", state };
}

// Key by event so late arrivals can move earlier observations down the table.
function table(header, cells, rows, status) {
  const draw = (id, y, values, state) => values.map((value, i) =>
    text(id + "-" + i, header[i][0], y, value, state));
  return [
    ...draw("heading", 23, header.map(([, name]) => name)),
    ...rows.flatMap((row, i) => {
      const y = 59 + i * 37;
      const state = status(row);
      return [
        { k: "box", id: row.id, x: 8, y: y - 16, w: 534, h: 32, variant: "outline", state },
        ...draw(row.id, y, cells(row), state),
      ];
    }),
  ];
}

const receipts = {
  size: [550, 234],
  fields: [
    choice("actor", "Account", [["lea", "Lea"], ["mia", "Mia"], ["*", "Any account"]]),
    choice("device", "Device", [["new", "New"], ["laptop", "Laptop"], ["kiosk", "Kiosk"], ["*", "Any device"]]),
    choice("result", "Result", [["ok", "OK"], ["denied", "Denied"], ["*", "Any result"]]),
  ],
  runLabel: "Filter",
  legend: [["muted", "excluded"], ["done", "still matches"]],
  setup(params) {
    const rows = events.filter(row => row.action === "receipt");
    let kept = rows;
    const r = new Recorder(() => table(
      [[20, "ID"], [78, "Time"], [160, "Account"], [258, "Device"], [356, "Result"], [452, "Session"]],
      e => [e.id, e.at, e.actor, e.device, e.result, e.sid], rows,
      e => kept.includes(e) ? "done" : "muted"));
    const snap = caption => r.snap(caption, { panels: [
      { label: "Matches", value: kept.length },
      { label: "Event IDs", value: kept.map(e => e.id).join(", ") || "None" },
    ] });
    snap("Start with every receipt request. Which ones will survive all three tests?");
    for (const { name, label } of receipts.fields) {
      const value = params[name];
      const before = kept.length;
      kept = kept.filter(e => value === "*" || e[name] === value);
      const explanation = value === "*" ? "Keep every remaining row regardless of " + label.toLowerCase() + "."
        : "Keep rows where " + name + " equals " + value + ". This removes " + (before - kept.length) + ".";
      snap(explanation + (kept.length ? "" : " No match in this sample. Check whether the filters are too narrow."));
    }
    return { state: {}, frames: r.frames };
  },
};

const timeline = {
  size: [550, 310],
  fields: [
    choice("scope", "Follow", [["session", "Session a2"], ["linked", "Session and its rules"]]),
    choice("order", "Sort by", [["at", "Event time"], ["arrived", "Arrival time"]]),
    choice("source", "Mail records", [["all", "Complete"], ["gap", "Missing creation (e10)"]]),
  ],
  runLabel: "Replay",
  legend: [["active", "just received"], ["path", "automatic action"]],
  setup({ scope, order, source }) {
    let rows = [], now;
    const r = new Recorder(() => table(
      [[20, "ID"], [74, "Event"], [151, "Arrived"], [245, "Actor"], [324, "Action"], [440, "Result"]],
      e => [e.id, e.at, e.arrived, e.actor, e.action, e.result], rows,
      e => e.sid === "-" ? "path" : e.arrived === now ? "active" : undefined));
    for (let m = 4; m <= 9; m++) {
      now = "09:0" + m;
      const available = events.filter(e => e.arrived <= now && !(source === "gap" && e.id === "e10"));
      const session = available.filter(e => e.sid === "a2");
      const rules = new Set(session.filter(e => e.action === "forward" && e.bytes_sent === 0).map(e => e.object));
      rows = available.filter(e => e.sid === "a2" || (scope === "linked" && rules.has(e.actor)));
      rows.sort((a, b) => a[order].localeCompare(b[order]) || a.id.localeCompare(b.id));
      const sent = rows.find(e => e.sid === "-" && e.action === "forward" && e.bytes_sent > 0);
      const received = rows.filter(e => e.arrived === now).map(e => e.id).join(" and ");
      let caption = received ? "Received " + received + ". " : "No new matching record. ";
      if (m <= 5) caption += "A missing sign-in could still be in transit.";
      if (m === 6) caption += "The receipt succeeded even though we still cannot see the login.";
      if (m === 7) caption += "The 09:03 login arrived four minutes late, alongside the revocation.";
      if (m === 8) caption += "The app refused the next receipt request. What else could still run?";
      if (m === 9) caption += sent ? "The rule sent " + sent.object + " independently of the browser session."
        : scope === "session" ? "The session filter excludes automatic mail. Try following its rules too."
        : "Without the creation record we cannot link a rule to a2. Check outgoing mail separately.";
      r.snap(caption, { panels: [
        { label: "Analyst clock", value: now }, { label: "Visible rows", value: rows.length },
        { label: "Linked mail sent", value: sent ? sent.bytes_sent + " bytes" : "None seen" },
      ] });
    }
    return { state: {}, frames: r.frames };
  },
};

export default {
  title: "Read the Harbor evidence",
  configure: ({ mode }) => mode === "receipts" ? receipts : timeline,
};
