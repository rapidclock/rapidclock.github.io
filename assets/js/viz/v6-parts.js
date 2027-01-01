// An IPv6 address, opened up: the full 32 digits, and what each part is for.
import { Recorder, inputError } from "./engine.js";

const W = 760;
const H = 300;

function groupsOf(text) {
  const t = String(text).trim().toLowerCase();
  const bad = () => inputError(`"${text}" is not an IPv6 address. Try 2001:db8:10::20.`);
  if (!/^[0-9a-f:]+$/.test(t) || t.split("::").length > 2) throw bad();
  const part = (s) => (s ? s.split(":") : []);
  let out;
  if (t.includes("::")) {
    const [a, b] = t.split("::").map(part);
    if (a.length + b.length > 7) throw bad();
    out = [...a, ...Array(8 - a.length - b.length).fill(null), ...b];
  } else out = part(t);
  if (out.length !== 8 || out.some((g) => g !== null && !/^[0-9a-f]{1,4}$/.test(g))) throw bad();
  return out;
}

function kindOf(g) {
  const f = parseInt(g[0] ?? "0", 16);
  const n = g.map((x) => parseInt(x ?? "0", 16));
  if (n.slice(0, 7).every((x) => x === 0) && n[7] === 1) return ["this machine itself", "loop"];
  if ((f & 0xffc0) === 0xfe80) return ["link-local: valid on this cable only", "link"];
  if ((f & 0xfe00) === 0xfc00) return ["unique local: private, like 192.168", "net"];
  if ((f & 0xff00) === 0xff00) return ["multicast: a group of machines", "group"];
  if ((f & 0xe000) === 0x2000) return ["global: valid everywhere", "net"];
  return ["a special range", "loop"];
}

function draw(v) {
  const out = [{ k: "text", id: "t", x: 16, y: 26, text: v.text, anchor: "start", size: 17, variant: "mono", state: "active" }];
  if (v.show < 1) return out;
  const part = (i) => (v.kind === "group" ? (i === 0 ? "path" : i === 7 || i === 6 ? "done" : "muted") : v.kind === "loop" ? "muted" : i < 4 ? "path" : "done");
  v.g.forEach((g, i) => {
    const full = (g ?? "0").padStart(4, "0");
    const x = 16 + i * 92;
    out.push({ k: "box", id: `b${i}`, x, y: 62, w: 82, h: 38, state: v.show >= 2 ? part(i) : g === null ? "muted" : undefined, variant: v.show >= 2 || g === null ? undefined : "outline" });
    out.push({ k: "text", id: `g${i}`, x: x + 41, y: 82, text: full, size: 17, variant: "mono", opacity: g === null && v.show < 2 ? 0.6 : 1 });
    if (i < 7) out.push({ k: "text", id: `c${i}`, x: x + 87, y: 81, text: ":", size: 17 });
  });
  if (v.show >= 2 && (v.kind === "net" || v.kind === "link")) {
    out.push({ k: "text", id: "l1", x: 16 + 180, y: 124, text: "network: 64 bits", size: 13, state: "path" }, { k: "text", id: "l2", x: 16 + 548, y: 124, text: "machine: 64 bits", size: 13, state: "done" });
    if (v.kind === "net") out.push({ k: "text", id: "l3", x: 16 + 133, y: 144, text: /^f[cd]/.test(v.g[0]) ? "made up by you" : "from the provider", size: 12, variant: "muted" }, { k: "text", id: "l4", x: 16 + 317, y: 144, text: "your networks", size: 12, variant: "muted" });
  }
  if (v.show >= 2) out.push({ k: "text", id: "kd", x: 16, y: 184, text: `Kind: ${v.name}`, anchor: "start", size: 15, variant: "title" });
  if (v.show >= 3) {
    out.push({ k: "text", id: "m1", x: 16, y: 214, text: v.mac ? `The machine part holds ff:fe in the middle, so it was made from the card's address ${v.mac}.` : "The machine part was chosen by hand or at random. It says nothing about the card.", anchor: "start", size: 13.5 });
    out.push({ k: "text", id: "m2", x: 16, y: 240, text: `Neighbours ask for it in the group ff02::1:ff${v.low}`, anchor: "start", size: 13.5, variant: "mono" });
  }
  return out;
}

export default {
  title: "The parts of an IPv6 address",
  size: [W, H - 40],
  layout: "wide",
  legend: [["path", "network"], ["done", "machine"]],
  fields: [{ name: "addr", label: "Address", value: "2001:db8:10::ff:fe00:1040", size: 34 }],
  runLabel: "Open it up",
  setup(p) {
    const g = groupsOf(p.addr);
    const [name, kind] = kindOf(g);
    const full = g.map((x) => (x ?? "0").padStart(4, "0"));
    const iid = full.slice(4).join("");
    let mac = null;
    if (iid.slice(6, 10) === "fffe") {
      const b = (iid.slice(0, 6) + iid.slice(10)).match(/../g).map((x) => parseInt(x, 16));
      b[0] ^= 2;
      mac = b.map((x) => x.toString(16).padStart(2, "0")).join(":");
    }
    const low = `${full[6].slice(2)}:${full[7]}`.replace(/:0{1,3}/, ":");
    const v = { text: p.addr.trim(), g, name, kind, mac, low, show: 0 };
    const rec = new Recorder(() => draw(v));
    rec.snap("As people write it.");
    v.show = 1;
    const zeros = g.filter((x) => x === null).length;
    rec.snap(zeros ? `In full, it has eight groups of four digits. The :: stood for ${zeros} group${zeros > 1 ? "s" : ""} of zeros, and zeros in front of a group may be left out.` : "In full, it has eight groups of four digits. Zeros in front of a group may be left out.");
    v.show = 2;
    rec.snap(kind === "net" ? "The first half names the network, the second half the machine. On nearly every network the cut is exactly in the middle." : kind === "link" ? "fe80 marks an address that is good only on this cable. Every machine has one on every card, even with no router in sight." : kind === "group" ? "ff at the front marks a group. The last groups say which one." : "A special address with a fixed meaning.");
    if (kind === "net" || kind === "link") {
      v.show = 3;
      rec.snap(mac ? "The machine built its half from its own hardware address. Many systems now prefer a random one, so that nobody can recognise the device in another network." : "This half does not come from the hardware address.");
    }
    return { state: {}, frames: rec.frames };
  },
};
