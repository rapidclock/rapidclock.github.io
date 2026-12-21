# Site features this track needs

The two new tracks were planned side by side, and the planning threads agreed
on one set of shared features so each is built once. The shared features are
specified in the AI track's plan, in `docs/plans/ai-track/01-site-features.md`
on branch `claude/project-thread-7xqvvd`. That file is the source of truth for
them.

This file does four things:

1. Lists which shared features this track uses and how.
2. Records the few places where this track asks for something extra.
3. Specifies two additions that came out of the review of the first draft and
   that both tracks should share: the "Build it by hand" section and the
   glossary.
4. Specifies the one feature that only this track needs, the message-passing
   helper module `dist.js`.

Nothing here changes existing pages or their checks.

## What this track uses from the shared list

| Shared feature | How this track uses it |
| --- | --- |
| Track in `_data/navigation.yml` | Root `/distributed-systems/`, nine section children. The block is in [sections.md](sections.md). |
| Page kind `concept` | 40 of the 41 pages. Every one has the required sections in order, including "Build it by hand" (below), a visual, and a Pseudocode and Python tab pair. |
| Page kind `survey` | One page, [The field in 2026](pages/frontier/state-of-the-field.md). It has no visual and no code, which the kind allows. |
| `as_of` badge | On the survey page and on 16 concept pages that mention current products or recent events. |
| Pseudocode and Python tabs | Every concept page. Pseudocode is in a `text` fence. |
| `paper.html` and `_data/papers.yml` | 75 papers. Entries are in [papers.md](papers.md), ready to paste, with `tracks: [distributed-systems]`. |
| `paper-list.html` | One reading-list page at `/distributed-systems/papers/`. |
| `learning-map.html` and the track file | On the track index page. The track file is at the end of [learning-graph.md](learning-graph.md). |
| `you-are-here.html` | On every page, through the `doc` layout. |
| `range` field with `live: true` | Called a "slider" in [visuals.md](visuals.md). Used by 12 modules. |
| Stage clicks | Used by `spacetime`, `majority`, `quorum`, `raft`, `byzantine-generals`, `hash-ring`, `gossip` and `linearizability`. |
| `rng(seed)` | Used by every module with randomness. |
| `plot` helper and `path` primitive | Used by `clock-drift`, `gossip`, `stream-window` and `retry-storm` for their charts. |
| `bars` helper | Used by `hash-ring` and `partitioning`. |

Not used by this track: `math: true` (no page needs a formula that code
cannot express), the `cell` heat-map primitive, `paper-timeline.html`, and
precomputed data files.

## Extra requests on shared features

These are small. Each is written generically so the AI track benefits too.

### A `papers:` list in front matter

Every page in this plan lists the papers it explains:

```yaml
papers:
  - lamport-1998
  - lamport-2001
```

The body still uses `{% include paper.html id="lamport-1998" %}` at the point
where the paper is explained. The front matter list gives Liquid a cheap way
to answer "which pages cite this paper" for `paper-list.html`, without
scanning page bodies.

Validator: when a page has `papers:`, the list must equal the set of ids used
by `paper.html` includes in its body, and every id must exist in
`_data/papers.yml`.

### Paper sections are prose, with the labels optional

The shared spec suggests up to four labelled paragraphs after a paper card.
The pages in this plan cover the same four things (the problem they had, the
idea, what to read, what it changed) in one or two plain paragraphs per paper
without the labels, because several pages explain two or three papers and
twelve labelled paragraphs read like a form. Please keep the labels optional
in the validator.

### `as_of` on concept pages

The shared spec already allows `as_of` on any kind. This plan relies on that.
Perishable facts on concept pages are kept in the "Where it shows up" section
or in a final step of "Building the idea", so they are easy to find when the
page is next checked.

### Routes that skip prerequisites

The shared validator rule says a route never places a page before something
it builds on. This track's depth-first routes follow one thread each and
leave out prerequisites that belong to another thread. For example, the "data
at scale" route includes Quorums, which also builds on Consistency Models
from a different thread. Please read the rule as "pages on a route are in an
order that respects the prerequisites between them", which all nine routes
here satisfy. On the map, a prerequisite that is off the active route is
shown faded with a "read first" marker.

### A page kind for lists

The reading-list page has no sections and no level, so it needs an exemption
from the strict checks. This plan uses `kind: list` in its front matter. Any
equivalent is fine, as long as both tracks use the same one.

### Drag on the stage

One module, `linearizability`, lets the reader drag the ends of a bar. If the
engine's stage-click addition does not cover dragging, build this module with
two nudge buttons per selected bar ("Start earlier", "End later") and keep
the drag as a later improvement. The page's "Try it yourself" text says
"drag a bar"; change it to "move a bar" in that case.

### Select options that change the offered actions

Several modules offer different action buttons per scenario (`raft`, `crdt`,
`gossip`, `truetime`, `saga`). The existing engine takes one static `actions`
list. Add an optional `when` to an action:

```js
actions: [
  { id: "sync", label: "Sync" },
  { id: "add-a", label: "Add milk on A", when: { mode: "set" } },
]
```

An action is shown only when every field named in `when` has the given value.
The smoke test presses the actions visible for each option.

## Two additions for both tracks

These came from the review of the first draft. They are written generically.
The AI track's thread has been told about both, and the shared spec should
carry whichever wording the two threads settle on.

### A "Build it by hand" section on every concept page

The reviewer asked that every topic show, in substantial detail, how to build
the thing by hand, so that a reader can go from an intuitive picture to
implementing it alone.

Every `concept` page in this plan therefore has a new required section,
`## Build it by hand`, placed after "Try it yourself" and before "In code".
"In code" stays as it was: the complete program and its output. The new
section builds that same program in steps.

Its shape:

- One sentence saying what the reader will have built by the end.
- Three to seven steps, each an H3 of the form `### Build n: what this step
  adds`. A step says why the piece is needed, shows the code for that piece,
  and points at the line that matters.
- `### Check it`. What to run or assert to know the build is right, and one
  "Break it on purpose" experiment: a specific small change that brings back
  the bug the page is about.
- `### Take it further`. Two to six exercises that lead from the teaching
  version toward a real implementation.

The rule that keeps this honest: **every Python fragment in the section is
taken from the page's complete program.** A reader who types the fragments in
order ends up with the program in "In code", which CI runs. Nothing in the
walkthrough can drift away from code that works.

Validator additions for `kind: concept`:

- `## Build it by hand` is present, after "Try it yourself" and before "In
  code". It contains at least three `### Build` headings, a `### Check it`
  and a `### Take it further`.
- For every `python` fence inside the section, its non-blank lines appear in
  the page's complete program, in the same order. Fragments taken from inside
  the `if __name__ == "__main__":` block are compared with their indentation
  removed.
- No fragment contains the `__main__` guard line, so `check_examples.py`
  never mistakes a fragment for a runnable program.

The "On this page" table of contents should list the Build steps one level
down, so that a reader coming back can jump to "Build 4".

### A glossary, and a definition wherever a term is used

The reviewer asked that every piece of jargon be explained to the reader
where it is used. The pages in this plan do that in the text: a term is in
bold where it is defined, and where a page uses a term from a page the reader
may not have read, it carries a short explanation or a link.

Text alone does not hold up in a track that can be read in any order, or when
new pages are added. So this plan also asks for a small feature.

**Data.** `_data/glossary/<track>.yml`, one entry per term:

```yaml
- term: fencing token
  also: [fencing tokens, fencing]
  home: /distributed-systems/consensus/locks-and-leases/
  definition: >-
    A number that increases every time a lock is granted. The protected
    resource rejects any request carrying an older number.
```

The content for this track, 206 terms, is in [glossary.md](glossary.md).

**A glossary page** per track, at `/distributed-systems/glossary/`, built from
that file with a new include, `glossary-list.html`: every term in
alphabetical order, its definition, and a link to its home page. It uses
`kind: list`, like the reading list.

**Definitions in place.** On every page of the track, the first time a
glossary term appears in the body text, and the page is not the term's home,
the term gets a dotted underline. Hovering, focusing or tapping it shows the
definition and a link to the home page. This is done by a small script
(`assets/js/glossary.js`) that reads the glossary as JSON and wraps the first
match of each term. It skips headings, links, code, the visual and text that
is already bold. Without JavaScript the page reads as it does now, and the
glossary page is one click away in the sidebar.

Because the script matches by words, authors do not mark terms up by hand,
and a page added later gets its definitions for free.

**Validator.**

- Every glossary entry's `home` is a page in the track, and that page has the
  term, or one of its `also` forms, in bold.
- As a warning, not a failure: list every bold phrase of four words or fewer
  in a concept page's "Building the idea" section that is not a glossary term
  or an `also` form. Most of these are names of minor things defined in the
  same sentence, and that is fine. The list is there so that an author adding
  a page sees the new terms and decides which belong in the glossary.

## The message-passing helper: `assets/js/viz/dist.js`

Most of the modules outside the concurrency stage draw the same few things: machines,
messages moving between them, partitions, logs, and time running left to
right. This module provides those as functions that return primitives, in the
same style as `cellRow` and `layoutBinaryTree` in `engine.js`. It has no DOM
access and no state of its own.

### Layout helpers

```js
// Positions for n machines on a circle. Index 0 is at the top.
ring(n, { cx, cy, r })                      // -> [{ x, y, angle }]

// Horizontal lanes for a space-time or message-timeline diagram.
lanes(names, { x, y, w, gap, t0, t1 })      // -> { prims, y(name), x(t) }
```

`lanes` draws one labelled horizontal line per name and returns two scale
functions: `y(name)` for a lane and `x(t)` for a moment in simulated time.

### Things on the stage

```js
// A machine. role: "follower" | "candidate" | "leader" | "client" | "store".
// down: true draws it as a ghost with a cross. cut: true draws it muted.
machine(id, { x, y, label, sub, role, state, down, cut, timer })

// A message token on its way from one point to another.
// progress runs from 0 (at the sender) to 1 (at the receiver).
// lost: true stops it at progress 0.5 and colours it warn.
message(id, from, to, progress, { label, state, lost })

// A dashed line that separates groups of machines.
partition(id, groups, positions)

// A replicated log: a row of cells with a term or key in each,
// a commit marker, and per-cell states.
logRow(id, entries, { x, y, cell, commit, applied, states, label })

// A small key-value table, for state machines and databases.
kvTable(id, rows, { x, y, w, title, states })

// A bar on a lane from t0 to t1: an operation, a lease, a pause.
span(id, lane, t0, t1, { label, state, hatched })
```

`timer` on a machine is a number from 0 to 1 and draws the election-timeout
arc. Tokens, machines and cells keep stable ids so the engine tweens them.

### The simulation kernel

Modules that run a protocol (`raft`, `paxos`, `replicated-log`, `gossip` in
SWIM mode, `two-phase-commit`, `replication`, `sim-explorer`) share a small
discrete-event kernel so that message delivery, timers, crashes and
partitions behave the same everywhere.

```js
const sim = new Sim({ seed: 7, delay: [1, 3] });

sim.addNode("s1", {
  init(node) { /* set node.state */ },
  onMessage(node, msg, from) { /* handle, maybe node.send(...) */ },
  onTimer(node, name) { /* handle */ },
});

sim.send("s1", "s2", { type: "RequestVote", term: 2 });
sim.setTimer("s1", "election", 150);
sim.crash("s2");
sim.restart("s2");          // keeps what the node marked as durable
sim.partition([["s1"], ["s2", "s3"]]);
sim.heal();
sim.dropNext();             // lose the next message that would be delivered

const ev = sim.step();      // deliver the next event, return what happened
sim.inFlight();             // messages not yet delivered, for drawing
sim.now;                    // simulated time
```

Rules:

- **One event per step.** `step` delivers exactly one message or fires one
  timer and returns a record of it (`{ kind, at, from, to, msg, dropped }`).
  A module calls `step`, then `snap` with a caption built from the record.
- **Deterministic.** Delays, drops and tie-breaks come from the seeded
  generator. Two events at the same time are ordered by a sequence number.
- **Durable and volatile state.** A node's `state.durable` survives `crash`
  and `restart`. Everything else is rebuilt by `init`. This is what makes
  "Paxos acceptors must write before replying" and "Raft's term and vote are
  persistent" visible and testable.
- **Small.** The kernel should stay under about 150 lines. It is a teaching
  device, not a framework.

The kernel mirrors the simulated network in the page code on
[Testing distributed systems](pages/operations/testing.md), on purpose: a
reader who has seen that page will recognise it.

### Unit checks

`dist.js` and the protocol logic inside `raft.js` and `paxos.js` are plain
functions, so they can be tested without a browser. Add a small Node script,
`scripts/check_protocols.mjs`, run in CI, that:

- runs the Raft simulation for 200 seeds with random crashes and partitions
  and asserts that no two leaders share a term and no committed entry is ever
  lost or changed;
- runs the Paxos simulation for 200 seeds with random message loss and
  asserts that at most one value is ever chosen;
- asserts that the same seed gives the same event trace twice.

These are the same invariants the pages teach, and a visual that broke one of
them would teach something false.

## Validator and CI changes specific to this track

- `page_kind()`: pages under `distributed-systems/` default to `concept`, and
  `kind:` in front matter wins. This is already in the shared spec.
- `check_examples.py`: no new packages. Every program in this track uses only
  the Python standard library. The slowest takes under two seconds. The
  fragments inside "Build it by hand" never contain the `__main__` guard, so
  the script does not try to run them.
- `smoke_visuals.js`: run each page once per option of its `scenario`,
  `mode`, `example` and `preset` selects.
- `check_protocols.mjs`: the new script above.
- Link checker: several paper links point at `dl.acm.org` and `usenix.org`,
  which sometimes refuse automated clients. Add those hosts to
  `.lycheeignore` if they fail in CI. Do not remove the links.

## Authoring guide additions

Add to `docs/authoring.md`, next to what the shared spec adds:

- the `dist.js` helpers and the kernel, with one short example;
- the colour language table from [visuals.md](visuals.md);
- the `when` key on actions;
- the shape of "Build it by hand" and the rule that its fragments come from
  the complete program;
- how to add a glossary term, and the rule that a page defines its terms in
  bold;
- a note for protocol visuals: implement the protocol first as plain
  functions with a seed-based test, then draw it.

## Home page

The home page introduces the site as data structures, algorithms and
languages. Once both tracks exist, change that sentence to cover them. A
suggested line is in [sections.md](sections.md).
