// All inputs are new TCP connections. Rules use first-match semantics.
import { Recorder } from "./engine.js";

const paths = {
  web: ["Web to files", "web", "files", 445],
  preview: ["Preview to files", "preview", "files", 445],
  desk: ["Desk to files", "desk", "files", 445],
  shopping: ["Guests to web", "guest", "web", 443],
  guest: ["Guests to file sharing", "guest", "files", 445],
  reverse: ["Files to desk", "files", "desk", 445],
};

const broad = ["allow", "edge", "files", 445];
const deny = ["deny", "web", "files", 445];
const required = [
  ["allow", "guest", "web", 443],
  ["allow", "desk", "files", 445],
  ["deny", "any", "any", "any"],
];
const policies = {
  broad: ["Broad rule first", broad, deny, ...required],
  deny: ["Denial first", deny, broad, ...required],
  narrow: ["Only required paths", ...required],
};

function picker(name, label, choices) {
  const options = Object.entries(choices).map(([value, [label]]) => ({ value, label }));
  return { name, label, type: "select", options, value: options[0].value };
}

export default {
  title: "Which rule makes the decision?",
  size: [540, 322],
  legend: [["done", "first match"], ["muted", "skipped rule"]],
  fields: [picker("flow", "Connection", paths), picker("policy", "Policy", policies)],
  runLabel: "Trace",
  setup({ flow, policy }) {
    const [, src, dst, port] = paths[flow];
    const [, ...rules] = policies[policy];
    const zone = ["preview", "web"].includes(src) ? "edge" : src;
    const labels = [];
    const text = (id, x, y, text, state) => ({
      k: "text", id, x, y, text, anchor: "start", size: 16, variant: "mono", state,
    });
    const r = new Recorder(() => [
      text("flow", 16, 23, src + " → " + dst + " TCP " + port + "    source group: " + zone, "path"),
      ...["Action", "From", "To", "Port", "Match"].map((s, i) => text("h" + i, 22 + i * 102, 62, s)),
      ...rules.flatMap((row, i) => {
        const y = 95 + 47 * i;
        const state = labels[i] === "yes" ? "done" : labels[i] ? "muted" : undefined;
        return [
          { k: "box", id: "row" + i, x: 10, y: y - 18, w: 520, h: 37, state, variant: "outline" },
          ...[...row, labels[i] || "—"].map((s, j) => text(i + "-" + j, 22 + j * 102, y, s, state)),
        ];
      }),
    ]);
    r.snap("Read downwards. The edge group contains web and preview. Any matches every value.");
    for (const [action, from, to, service] of rules) {
      const why = !["any", src, zone].includes(from) ? "The source is outside this group."
        : !["any", dst].includes(to) ? "The destination differs."
        : !["any", port].includes(service) ? "The port differs." : "";
      labels.push(why ? "no" : "yes");
      if (why) r.snap(why + " Continue to the next rule.");
      else {
        r.snap("All three fields match. Stop here and " + action + " this connection. Later rules have no effect.",
          { panels: [{ label: "Decision", value: action }, { label: "First match", value: labels.length }] });
        break;
      }
    }
    return { state: {}, frames: r.frames };
  },
};
