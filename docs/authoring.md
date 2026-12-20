# Authoring guide

This is the guide for adding or changing content on the CS Cookbook. It covers
where things live, the four kinds of page and what each must contain, how to
write so a reader actually learns, how code examples are checked, and how to
build an interactive visual. Read it once end to end; after that, the
[checklist](#checklist-for-a-new-page) at the bottom is usually enough.

## How the site is put together

| Path | What it holds |
| --- | --- |
| `_docs/` | Every content page, as Markdown. The folder path is the URL: `_docs/algorithms/graph/dijkstra.md` is served at `/algorithms/graph/dijkstra/`. |
| `_data/navigation.yml` | The sidebar, section pages and learning order. Every page must appear here exactly once. |
| `_data/language_references.yml` | Official documentation links, keyed by page URL, rendered at the end of Languages pages. |
| `_layouts/` | `doc` (normal pages), `section` (index pages that list their children), `home`, `default`. |
| `_includes/` | `viz.html` (embeds a visual), sidebar, breadcrumbs, topic links. |
| `assets/css/site.css` | All styles, including the visual colour language. |
| `assets/js/viz/` | `engine.js` (player and renderer) plus one module per visual type. |
| `templates/` | Starting points for each page type and for a visual module. |
| `scripts/` | `validate_content.py`, `check_examples.py`, `smoke_visuals.js`. |

The site is plain Jekyll with no build step for JavaScript. A visual is an ES
module loaded on demand when it scrolls into view.

## Page types

Every content page is one of four types. The type decides which sections
`scripts/validate_content.py` requires, in order. Extra sections are welcome
between them.

### Topic pages (Data Structures and Algorithms)

Template: [`templates/topic.md`](../templates/topic.md). Required sections:

1. **The problem**: a concrete situation where the naive approach hurts.
2. **Building the idea**: the mental model in small steps (`### Step 1: ...`).
3. **Try it yourself**: an interactive visual (required on topic pages).
4. **Operations and their cost** (or **Cost**): a table, with the reason for each cost.
5. **Implementation**: Python, Rust and Go tabs with complete programs.
6. **Where it is used** (any heading starting "Where"): real systems and how they use it.
7. **When to use it** (or a heading starting "When" or "Choosing"): the situations it fits, and how to apply it.
8. **Drawbacks**: what it costs you and when it bites.
9. **What to use instead**: a table of similar situations where something else wins, and why.
10. **Check yourself**: three or four questions with answers.

### Language guides (`_docs/languages/`, outside `frameworks/`)

Template: [`templates/guide.md`](../templates/guide.md). Required: **Why it
matters**, **The mental model**, **Mistakes that bite**, **Check yourself**.
Between the mental model and the mistakes go task sections ("Create, read and
update", "Errors", ...). Cross-language guides put each task in Python, Rust
and Go tabs and usually end with **How the three compare**. Single-language
pages (language features, patterns) use one program per section.

### Library pages (`_docs/languages/frameworks/`)

Template: [`templates/library.md`](../templates/library.md). Required, in
order: **What it's for**, **The mental model**, **A complete example**,
**Mistakes that bite**, **When to use it**, **Alternatives**, **Check
yourself**. The complete example is one realistic program, not a list of
snippets, and it runs without external services (start a local server, use
SQLite in memory, use a mock transport).

### Section pages (`index.md`)

Template: [`templates/section.md`](../templates/section.md). Front matter with
`layout: section` and an explicit `permalink:`, then one or two paragraphs
saying what order to read the children in and why. The layout lists the
children from `navigation.yml` with their descriptions, so don't repeat them.

## Front matter

```yaml
---
title: "Heap"                       # quote it if it contains a colon
description: One or two sentences: what the reader will be able to do. Shown on section pages and in search.
level: Beginner | Intermediate | Advanced   # marks the page as written to its template
time: 20 min                        # honest reading time, including the visual
prereqs:                            # URLs of pages this one builds on
  - /data-structures/trees/binary-tree/
next:                               # where to go after this page
  - /algorithms/graph/dijkstra/
requires:                           # third-party packages used by the examples
  python: [pandas]                  # import names
  rust: [serde+derive, tokio+full]  # crate, plus features
  go: [github.com/gin-gonic/gin]    # module paths
permalink: /languages/frameworks/go/gin/   # only for index.md, or to keep an old URL
---
```

Two YAML traps catch everyone: an unquoted value that contains a colon followed by a space is a YAML
error (the validator reports it, because Jekyll then silently renders the page
without a layout), and `level:` is what tells the validator to hold the page to
its template. `validate_content.py --strict`, which CI runs, fails on any page
without it.

## Writing so people learn

The reader is a capable person who hasn't met this idea before. The goal is
that they could explain it to someone else afterwards, and know when to use it.

- **Start from a situation, not a definition.** "You run the emergency room
  triage desk..." beats "A heap is a tree-based data structure that...". The
  definition lands better once the reader wants it.
- **Build the mental model in steps.** Each `### Step n` adds one idea to the
  previous one. If a step needs two new ideas, split it.
- **Show, then name.** Walk through an example, then give the term for what
  just happened.
- **Be concrete.** Real numbers, real systems, real error messages. "Postgres
  uses B-trees for its indexes" teaches more than "databases often use trees".
- **Say why, not only what.** Every cost in a table gets a reason. Every
  mistake in "Mistakes that bite" says what goes wrong and what to do instead.
- **Plain words, short sentences, active voice.** Define a term the first time
  it appears. Avoid filler ("It's important to note that", "In today's world",
  "robust", "seamless", "leverage"). Avoid chains of arrows or em-dashes; write
  the sentence.
- **Be honest about trade-offs.** The drawbacks and alternatives sections
  matter as much as the explanation. Say plainly when something is the wrong
  tool.
- **Check every claim you can.** Outputs, costs and behaviour should come from
  running the code or from the official documentation, not memory. If a fact
  depends on a version, name the version.
- **Use bold for the one phrase per paragraph the reader must not miss**, and
  little else. No exclamation marks.

## Code examples

### Complete programs

Every Python, Rust and Go block that defines an entry point is compiled and run
by `scripts/check_examples.py` (locally and in CI):

- Python: `if __name__ == "__main__":`
- Rust: `fn main()` or `async fn main()` (with `#[tokio::main]`)
- Go: `package main` with `func main()`

Blocks without an entry point (fragments, `_test.go` files, directory trees)
are not run, so keep them short and obviously partial. Show expected output as
comments, either on the line (`print(x)  # 42`) or as a block after the code.
The script checks that programs run, not that the comments are right, so
compare them yourself:

```bash
python3 scripts/check_examples.py --show _docs/path/to/page.md
```

Use fixed inputs and avoid timing or randomness in printed output. If a value
depends on timing, print a comparison (`fast: True`) instead of the number.

### Formatting

- Python: PEP 8, type hints on functions, 4 spaces.
- Rust: `rustfmt` style, edition 2021.
- Go: `gofmt` (tabs). Run `gofmt` on the block before committing.

### Code tabs

````html
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
...
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">
...
</div>
<div class="tab-panel" data-lang="go" markdown="1">
...
</div>
</div>
````

The blank lines around each fenced block matter: without them kramdown doesn't
parse the Markdown inside the `div`.

### Liquid gotchas

Jekyll runs Liquid over the whole page, code blocks included.

- `{{` or `{%` anywhere in a code block breaks the build. In Go and Rust this
  comes from literals like `[]Point{{1, 2}}` or `format!("{{}}")`. Put the inner
  values on their own lines, or restructure. The validator catches it.
- Inside a table, `\|` in a code span renders with the backslash. Write
  `<code>a &#124; b</code>` instead. The validator catches this too.

## Other components

```markdown
<div class="callout callout-tip" markdown="1">
**Rule of thumb:** ...
</div>
```

Callout variants: `callout` (neutral), `callout-tip`, `callout-warn`.

```html
<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit
- ...
</div>
<div class="verdict-no" markdown="1">
### Poor fit
- ...
</div>
</div>
```

```html
<details class="check">
<summary>A question the reader should be able to answer now?</summary>
<p>The answer, with the reason.</p>
</details>
```

Write check-yourself questions that need the mental model, not recall: "what
happens if...", "why does the example...", "which would you choose when...".

Links between pages: `[Dijkstra](/algorithms/graph/dijkstra/)`. The site is
served from the domain root, so root-relative links work. Official
documentation links for Languages pages go in
`_data/language_references.yml`, not in the page.

## Writing a visualization

A visual is a module in `assets/js/viz/<type>.js`. A page embeds it with:

```liquid
{% include viz.html type="heap" %}
{% include viz.html type="memory-model" scenario="rust-move" title="Moves and borrows" %}
```

Any extra parameter becomes a starting value for the field with that name.
Start from [`templates/viz-module.js`](../templates/viz-module.js).

### The idea

The module runs the **real** algorithm and records frames as it goes. A frame
is a description of the picture (a list of primitives) plus one sentence of
narration. The engine draws frames, tweens between them (primitives with the
same `id` glide to their new position), and provides play, step, scrub and
speed controls. Modules never touch the DOM.

### The module contract

```js
import { Recorder, inputError } from "./engine.js";

export default {
  title: "Binary heap",                 // shown above the stage
  size: [720, 360],                     // SVG viewBox width and height
  legend: [["active", "being moved"], ["done", "in place"]],  // or false
  code: ["line one", "line two"],       // pseudocode, or { key: [lines] }
  fields: [                             // inputs above the stage
    { name: "values", label: "Values", value: "5, 3, 8", size: 20 },
    { name: "k", label: "k", type: "number", value: 3 },
    { name: "mode", label: "Mode", type: "select", value: "min",
      options: [{ value: "min", label: "Min-heap", sets: { values: "1, 2" } }],
      keep: false },                    // keep: true = don't restart on change
  ],
  actions: [{ id: "insert", label: "Insert", primary: true }],
  runLabel: "Build",                    // label of the button that calls setup

  setup(params, options) {              // build the initial frames
    return { state, frames, code };     // code: optional key into `code`
  },
  act(id, state, params, options) {     // respond to an action button
    return frames;                      // mutate state in place
  },
};
```

- `setup` runs on load, on the run button, and when a select without `keep`
  changes. Throw `inputError("Plain message")` for bad input; it's shown as
  the caption instead of a stack trace.
- `act` is optional; without `actions`, there's just the run button.
- `code` must exist at module level for the pseudocode panel to appear. Keep
  lines under about 27 characters and avoid blank lines.

### Recording frames

```js
const rec = new Recorder(() => draw(state, view));   // draw returns the scene
rec.snap("The new value is smaller than its parent, so they swap.", {
  line: 3,              // highlighted pseudocode line (1-based)
  code: "insert",       // which block of `code` to show, if it's an object
  panels: [{ label: "Comparisons", value: 4, state: "warn" }],
});
return { state, frames: rec.frames };
```

`draw` is called at snap time, so mutate the state, then snap.

### Primitives

| Primitive | Fields |
| --- | --- |
| `node` | `id, x, y, shape: "circle" \| "rect", r` or `w, h`, `label, sub, subPos: "right", state` |
| `edge` | `id, x1, y1, x2, y2, arrow, bend, dashed, label, state` |
| `box` | `id, x, y, w, h, label` (drawn above the top-left corner), `variant: "outline"`, `state` |
| `text` | `id, x, y, text, size, anchor: "start" \| "middle" \| "end", variant: "muted" \| "pointer" \| "title" \| "mono", state` |

Helpers exported by `engine.js`: `cellRow` (a row of array cells with
indexes), `pointer` (a labelled arrow above or below a cell),
`layoutBinaryTree`, `heapPosition`, `trimLine` (shorten an edge so it stops at
node borders), `parseNumbers`.

### States and colours

The same colours mean the same thing on every visual:

| State | Meaning |
| --- | --- |
| `active` (amber) | being worked on right now |
| `compare` (rose) | being compared or checked |
| `done` (teal) | finished, in its final place |
| `path` (cobalt) | part of the answer or the route |
| `new` (violet) | just created or inserted |
| `warn` | an error, a conflict, something lost |
| `muted`, `ghost` | not relevant now, or gone |
| `red`, `black` | red-black tree colours |

### Layout tips

- The stage is about 520 px wide on a laptop, so a `720` wide viewBox is shown
  at roughly 0.7 scale. Use text sizes of 14 to 20 and labels of a few
  characters, or make the viewBox narrower (`memory-model.js` uses 560).
- Keep ids stable across frames so things move instead of blinking.
- Captions are full sentences that say **why** something happened, not just
  what ("8 is larger than its parent 5, so the heap order holds and we stop").
- Look at it. Take screenshots in light and dark themes at several steps.

### Testing a visual

```bash
bundle exec jekyll serve                       # terminal 1
node scripts/smoke_visuals.js /data-structures/trees/heaps/   # terminal 2
```

The smoke test presses every action, plays every trace to the end, and fails on
console errors or error captions. It needs Playwright (`npm i -g playwright`).

## Checks to run before pushing

```bash
python3 scripts/validate_content.py --strict      # structure, nav, links between pages
python3 scripts/check_examples.py _docs/...       # compile and run the page's programs
npx markdownlint-cli2 "_docs/**/*.md"             # Markdown style
bundle exec jekyll build                          # the site builds
node scripts/smoke_visuals.js /path/              # if the page has a visual
```

CI runs all of these (except the visual smoke test), plus a link check over the
built site.

## Checklist for a new page

1. Pick the page type and copy its template from `templates/` into `_docs/`,
   at the path that should become its URL.
2. Fill in the front matter: `title`, `description`, `level`, `time`,
   `prereqs`, `next`, and `requires` if examples use packages.
3. Add the page to `_data/navigation.yml` under its section, in learning order.
4. Write the sections in order. For DS&A pages, don't skip where it's used,
   when to use it, drawbacks, and what to use instead.
5. Write complete programs for every example and check their output with
   `check_examples.py --show`.
6. For topic pages, add or reuse a visual (see above) and include it under
   "Try it yourself".
7. Add official documentation links to `_data/language_references.yml` for
   Languages pages.
8. Point related pages at the new one: add it to their `next:` lists or link
   to it from the text.
9. Run the checks above, look at the page in both themes, and open a PR.
