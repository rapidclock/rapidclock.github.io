// Exercise the same decision models as the browser, without mounting a player.
import assert from "node:assert/strict";

globalThis.window = { matchMedia: () => ({ matches: false }) };
globalThis.document = { querySelectorAll: () => [] };
const { default: policy } = await import("../assets/js/viz/security-policy.js");
const { default: queue } = await import("../assets/js/viz/security-threshold.js");

function results(module, params) {
  return module.setup(params).frames.at(-1).panels.map(p => p.value);
}

// In the first-match example, moving a single denial still exposes preview.
for (const [name, allowed] of [
  ["broad", ["web", "preview", "desk", "shopping"]],
  ["deny", ["preview", "desk", "shopping"]],
  ["narrow", ["desk", "shopping"]],
]) {
  for (const { value: flow } of policy.fields[0].options) {
    const [decision] = results(policy, { policy: name, flow });
    assert.equal(decision, allowed.includes(flow) ? "allow" : "deny", name + " " + flow);
  }
}

// Alerts, misses, precision, recall and cost. Zero alerts has no precision.
for (const [cut, approval, expected] of [
  [20, "all", [5, 1, "40%", "67%", 15]],
  [20, "missing", [3, 1, "67%", "67%", 13]],
  [15, "missing", [4, 0, "75%", "100%", 4]],
  [18, "missing", [4, 0, "75%", "100%", 4]],
  [150, "all", [0, 3, "—", "0%", 30]],
]) {
  assert.deepEqual(results(queue, { cut, approval }), expected);
}
assert.throws(() => results(queue, { cut: -1, approval: "all" }), /whole number/);
console.log("Firewall and export review decisions match the workbook.");

const { default: evidence } = await import("../assets/js/viz/security-evidence.js");
const receipts = evidence.configure({ mode: "receipts" });
const first = { actor: "lea", device: "new", result: "ok" };
assert.deepEqual(results(receipts, first), [1, "e12"]);
assert.deepEqual(results(receipts, { ...first, result: "*" }), [2, "e12, e14"]);
assert.deepEqual(results(receipts, { ...first, actor: "mia" }), [0, "None"]);
assert.deepEqual(results(receipts, { ...first, actor: "mia", device: "kiosk" }), [1, "e19"]);

const timeline = evidence.configure({ mode: "timeline" });
const linked = { scope: "linked", order: "at", source: "all" };
const ids = (params, clock) => timeline.setup(params).frames
  .find(frame => frame.panels[0].value === clock)
  .scene.filter(p => p.k === "box").map(p => p.id);
assert.deepEqual(ids(linked, "09:05"), ["e10", "e11"]);
assert.deepEqual(ids(linked, "09:07"), ["e09", "e10", "e11", "e12", "e13"]);
assert.deepEqual(ids({ ...linked, order: "arrived" }, "09:07"), ["e10", "e11", "e12", "e09", "e13"]);
assert.deepEqual(results(timeline, linked), ["09:09", 7, "800 bytes"]);
assert.deepEqual(results(timeline, { ...linked, scope: "session" }), ["09:09", 6, "None seen"]);
assert.deepEqual(results(timeline, { ...linked, source: "gap" }), ["09:09", 5, "None seen"]);
console.log("Receipt filtering and late arrivals match Harbor's incident timeline.");
