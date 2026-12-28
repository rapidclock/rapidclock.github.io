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
