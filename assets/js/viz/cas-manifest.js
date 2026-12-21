// Writers that share nothing but an object store. Data files are uploaded
// freely; a commit replaces one small manifest object. With conditional
// writes, the commit says "only if the manifest is still version v", and
// that one check is enough to stop lost updates and zombie writers.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const H = 400;
const WX = 100;

function newState(params) {
  const zombie = params.scenario === "zombie";
  return {
    conditional: params.conditional === "on",
    zombie,
    manifest: { version: 7, files: ["f1", "f2"], epoch: 1 },
    files: ["f1", "f2"],
    writers: {
      A: { epoch: 1, read: null, upload: null, state: "idle", note: "" },
      [zombie ? "C" : "B"]: { epoch: zombie ? 2 : 1, read: null, upload: null, state: "idle", note: "" },
    },
    reader: null,
    flash: {},
    arrow: null,
    paused: false,
  };
}

const named = (s) => new Set(s.manifest.files);

function draw(s) {
  const scene = [];
  const names = Object.keys(s.writers);
  names.forEach((n, i) => {
    const w = s.writers[n];
    const y = 100 + i * 120;
    const sub = w.state === "stopped" ? "stopped: fenced" : w.state === "paused" ? "paused" : w.read ? `read v${w.read.version}${w.upload ? `, uploaded ${w.upload}` : ""}` : "idle";
    scene.push({ k: "node", id: `w${n}`, shape: "rect", x: WX, y, w: 150, h: 50, label: `writer ${n}${s.zombie ? ` (epoch ${w.epoch})` : ""}`, sub, state: w.state === "stopped" ? "warn" : w.state === "paused" ? "ghost" : w.state === "done" ? "done" : w.state === "active" ? "active" : undefined });
  });
  // The bucket.
  scene.push({ k: "box", id: "bucket", x: 300, y: 40, w: 400, h: 290, label: "" });
  scene.push({ k: "text", id: "bucket-l", x: 310, y: 30, text: "object store bucket", anchor: "start", size: 12, variant: "muted" });
  const m = s.manifest;
  scene.push({ k: "node", id: "manifest", shape: "rect", x: 500, y: 90, w: 300, h: 56, label: `manifest v${m.version}${s.zombie ? `, epoch ${m.epoch}` : ""}`, sub: `names: ${m.files.join(", ")}`, state: s.flash.manifest ?? "active" });
  const nm = named(s);
  s.files.forEach((f, i) => {
    const x = 350 + (i % 5) * 75;
    const y = 200 + Math.floor(i / 5) * 60;
    const orphan = !nm.has(f) && s.orphans?.includes(f);
    scene.push({ k: "node", id: `file-${f}`, shape: "rect", x, y, w: 62, h: 40, label: f, sub: nm.has(f) ? "named" : orphan ? "lost" : "unnamed", state: s.flash[f] ?? (nm.has(f) ? "done" : orphan ? "warn" : "ghost") });
  });
  scene.push({ k: "text", id: "files-l", x: 310, y: 165, text: "data files (immutable)", anchor: "start", size: 11, variant: "muted" });
  if (s.reader) {
    scene.push({ k: "node", id: "reader", shape: "rect", x: WX, y: 350, w: 170, h: 46, label: "reader", sub: `sees v${s.reader.version}: ${s.reader.files.join(", ")}`, state: "path" });
  }
  if (s.arrow) {
    const from = s.arrow.from === "reader" ? { x: WX + 85, y: 350 } : { x: WX + 75, y: 100 + names.indexOf(s.arrow.from) * 120 };
    const to = s.arrow.to === "manifest" ? { x: 350, y: 90 } : { x: 318, y: 200 };
    scene.push({ k: "edge", id: "arrow", x1: from.x, y1: from.y, x2: to.x, y2: to.y, arrow: true, label: s.arrow.label, state: s.arrow.state ?? "compare" });
  }
  return scene;
}

function panels(s) {
  return [
    { label: "Manifest version", value: s.manifest.version },
    { label: "Files in the bucket", value: s.files.length },
    { label: "Files named by the manifest", value: s.manifest.files.length, state: s.files.length > s.manifest.files.length && s.orphans?.length ? "warn" : undefined },
  ];
}

function readManifest(s, n, rec, why = "") {
  const w = s.writers[n];
  w.read = { version: s.manifest.version, files: [...s.manifest.files], epoch: s.manifest.epoch };
  w.state = "active";
  s.arrow = { from: n, to: "manifest", label: `GET manifest`, state: "path" };
  rec.snap(`${why}Writer ${n} reads the manifest: version ${w.read.version}, naming ${w.read.files.join(", ")}.${s.zombie && w.read.epoch > w.epoch ? "" : ""}`, { panels: panels(s) });
}

function upload(s, n, rec) {
  const w = s.writers[n];
  if (!w.read) throw inputError(`Writer ${n} should read the manifest first.`);
  if (w.upload) throw inputError(`Writer ${n} has already uploaded its file. Commit it.`);
  w.upload = `f${n}`;
  s.files.push(w.upload);
  s.flash = { [w.upload]: "new" };
  s.arrow = { from: n, to: "files", label: `PUT ${w.upload}`, state: "active" };
  rec.snap(`Writer ${n} uploads data file ${w.upload}. Nothing names it yet, so no reader can see it. Uploading never conflicts: every file has a new, unique name.`, { panels: panels(s) });
}

function commit(s, n, rec) {
  const w = s.writers[n];
  if (w.state === "stopped") throw inputError(`Writer ${n} has stopped. Press Reset.`);
  if (w.state === "paused") throw inputError(`Writer ${n} is paused.`);
  if (!w.upload) throw inputError(`Writer ${n} has nothing to commit. Read the manifest and upload a file first.`);
  if (w.state === "done") throw inputError(`Writer ${n} already committed.`);
  const next = { version: w.read.version + 1, files: [...w.read.files, w.upload], epoch: Math.max(w.epoch, w.read.epoch) };
  if (!s.conditional) {
    const lost = s.manifest.files.filter((f) => !next.files.includes(f) && !w.read.files.includes(f));
    s.manifest = next;
    s.flash = { manifest: lost.length ? "warn" : "new" };
    s.orphans = [...(s.orphans || []), ...lost];
    s.arrow = { from: n, to: "manifest", label: `PUT manifest v${next.version}`, state: lost.length ? "warn" : "done" };
    w.state = "done";
    rec.snap(
      lost.length
        ? `Writer ${n} writes manifest version ${next.version}, built from the version ${w.read.version} it read. It silently replaces the other writer's version ${next.version}: ${lost.join(", ")} is still in the bucket, but no manifest names it. A write was lost, and nobody got an error.${s.zombie ? " Worse, a zombie has undone the work of the writer that replaced it: nothing checked the epoch." : ""}`
        : `Writer ${n} writes manifest version ${next.version}, naming ${next.files.join(", ")}. The PUT replaces the whole object at once.`,
      { panels: panels(s) },
    );
    return;
  }
  s.arrow = { from: n, to: "manifest", label: `PUT v${next.version} if v${w.read.version}`, state: "compare" };
  if (s.manifest.version !== w.read.version) {
    s.flash = { manifest: "warn" };
    s.arrow.state = "warn";
    rec.snap(`Writer ${n} commits with the condition "only if the manifest is still version ${w.read.version}". It is now version ${s.manifest.version}, so the store answers "precondition failed". Nothing was overwritten.`, { panels: panels(s) });
    s.flash = {};
    readManifest(s, n, rec, "");
    if (s.zombie && s.manifest.epoch > w.epoch) {
      w.state = "stopped";
      s.flash = { manifest: "active" };
      s.arrow = null;
      // Its uploaded file is garbage nobody names; a cleanup job removes it later.
      rec.snap(`Writer ${n} sees epoch ${s.manifest.epoch} in the manifest, higher than its own ${w.epoch}. A newer writer has taken over, so ${n} stops. This is a fencing token, enforced by the store itself. Its uploaded file is never named and a cleanup job deletes it later.`, { panels: panels(s) });
      return;
    }
    const retry = { version: s.manifest.version + 1, files: [...s.manifest.files, w.upload], epoch: s.manifest.epoch };
    s.manifest = retry;
    s.flash = { manifest: "new" };
    s.arrow = { from: n, to: "manifest", label: `PUT v${retry.version} if v${retry.version - 1}`, state: "done" };
    w.state = "done";
    rec.snap(`Writer ${n} adds its file to what it just read and tries again: version ${retry.version}, "only if still version ${retry.version - 1}". This time it succeeds, and the manifest names ${retry.files.join(", ")}. Both writes survive.`, { panels: panels(s) });
    return;
  }
  s.manifest = next;
  s.flash = { manifest: "new" };
  s.arrow.state = "done";
  w.state = "done";
  rec.snap(`Writer ${n} commits: "write version ${next.version}, only if the manifest is still version ${w.read.version}". It is, so the store accepts it. The manifest now names ${next.files.join(", ")}.`, { panels: panels(s) });
}

function readTable(s, rec, during = false) {
  s.reader = { version: s.manifest.version, files: [...s.manifest.files] };
  s.arrow = { from: "reader", to: "manifest", label: "GET manifest", state: "path" };
  const hidden = s.files.filter((f) => !s.manifest.files.includes(f));
  rec.snap(`${during ? "A reader arrives while commits are in flight. " : ""}The reader fetches the manifest, version ${s.manifest.version}, and reads exactly the files it names: ${s.manifest.files.join(", ")}.${hidden.length ? ` ${hidden.join(", ")} ${hidden.length > 1 ? "are" : "is"} in the bucket but unnamed, so invisible.` : ""} A manifest is replaced whole, so a reader gets the old list or the new one, never a mixture.`, { panels: panels(s) });
}

export default {
  title: "Coordinating writers with one conditional write",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "current manifest"],
    ["done", "file named by the manifest"],
    ["ghost", "uploaded, not yet named"],
    ["warn", "lost write or refused commit"],
  ],
  fields: [
    { name: "conditional", label: "Conditional writes", type: "select", value: "off", options: [{ value: "off", label: "Conditional writes off" }, { value: "on", label: "Conditional writes on" }] },
    { name: "scenario", label: "Scenario", type: "select", value: "two", options: [{ value: "two", label: "Two writers" }, { value: "zombie", label: "Zombie writer" }] },
  ],
  actions: [
    { id: "race", label: "Play race", primary: true },
    { id: "A-read", label: "A: read manifest" },
    { id: "A-upload", label: "A: upload file" },
    { id: "A-commit", label: "A: commit" },
    { id: "B-read", label: "B: read manifest", when: { scenario: "two" } },
    { id: "B-upload", label: "B: upload file", when: { scenario: "two" } },
    { id: "B-commit", label: "B: commit", when: { scenario: "two" } },
    { id: "C-takeover", label: "Pause A, start C", when: { scenario: "zombie" } },
    { id: "reader", label: "Reader: read table" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(
      s.zombie
        ? `Writer A holds epoch 1. It will pause in the middle of a commit, and a new writer C with epoch 2 will take over. Conditional writes are ${s.conditional ? "on" : "off"}. Press Play race, or click through the steps.`
        : `Two writers share nothing but this bucket. The manifest, version 7, says which data files make up the table. Conditional writes are ${s.conditional ? "on" : "off"}. Press Play race, or click through the steps.`,
      { panels: panels(s) },
    );
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    s.flash = {};
    if (id === "race") {
      if (s.writers.A.read) throw inputError("Press Reset first: Play race starts from the beginning.");
      if (s.zombie) {
        readManifest(s, "A", rec);
        upload(s, "A", rec);
        takeover(s, rec);
        resumeA(s, rec);
        commit(s, "A", rec);
        readTable(s, rec);
      } else {
        readManifest(s, "A", rec);
        readManifest(s, "B", rec);
        upload(s, "A", rec);
        upload(s, "B", rec);
        commit(s, "A", rec);
        readTable(s, rec, true);
        commit(s, "B", rec);
        readTable(s, rec);
      }
      return rec.frames;
    }
    if (id === "reader") {
      readTable(s, rec);
      return rec.frames;
    }
    if (id === "C-takeover") {
      if (!s.writers.A.read) throw inputError("Let A read the manifest first, so it has something stale to commit later.");
      if (s.writers.C.state !== "idle") throw inputError("C has already taken over.");
      takeover(s, rec);
      resumeA(s, rec);
      return rec.frames;
    }
    const [n, what] = id.split("-");
    if (!s.writers[n]) throw inputError("Unknown writer.");
    if (s.writers[n].state === "paused") throw inputError(`Writer ${n} is paused.`);
    if (what === "read") {
      if (s.writers[n].upload) throw inputError(`Writer ${n} has uploaded already. Commit next.`);
      readManifest(s, n, rec);
    } else if (what === "upload") upload(s, n, rec);
    else if (what === "commit") commit(s, n, rec);
    return rec.frames;
  },
};

function takeover(s, rec) {
  const a = s.writers.A;
  const c = s.writers.C;
  a.state = "paused";
  s.arrow = null;
  rec.snap("Writer A stalls: a long garbage-collection pause. The system decides A is dead and starts writer C with epoch 2.", { panels: panels(s) });
  readManifest(s, "C", rec);
  c.upload = "fC";
  s.files.push("fC");
  const next = { version: s.manifest.version + 1, files: [...s.manifest.files, "fC"], epoch: 2 };
  s.manifest = next;
  s.flash = { manifest: "new", fC: "new" };
  c.state = "done";
  s.arrow = { from: "C", to: "manifest", label: `PUT v${next.version}, epoch 2`, state: "done" };
  rec.snap(`C uploads fC and commits version ${next.version}, writing its epoch, 2, into the manifest. From now on the manifest itself says who is in charge.`, { panels: panels(s) });
}

function resumeA(s, rec) {
  s.writers.A.state = "active";
  s.arrow = null;
  s.flash = {};
  rec.snap("Writer A wakes up. It does not know it was replaced, and carries on with the commit it was in the middle of.", { panels: panels(s) });
}
