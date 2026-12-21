# New site features

Everything here is described generically. The Distributed Systems track uses
the same names (agreed with that planning thread), so build each feature once.
Where a feature is only needed by one track, it says so.

Nothing below changes existing pages or their checks.

The Distributed Systems plan (`docs/plans/distributed-systems/site-features.md`,
on its own branch until both plans merge) adopts this file and adds six small
extras. None conflicts with anything here, and this track uses two of them:

- `kind: list` for a reading-list page, so strict validation skips it. Used
  by `/ai/reading-list/`.
- Routes are checked as "pages on a route appear in an order that respects
  the prerequisites between them", not "every prerequisite is on the route".
  The practitioner route in `00-learning-graph.md` relies on this reading.
- Also defined there: an optional `papers:` list in front matter, the four
  labelled paragraphs after a paper card being optional, and a `when` key on
  visual actions.

Two features were added to both plans after the review of the first drafts,
and are specified here in sections 12 and 13: a required "Build it by hand"
section on every concept page, and a glossary that shows a term's definition
wherever the term is used.

## 1. Tracks and navigation

- Add two top-level entries to `_data/navigation.yml`: "AI and LLMs" at
  `/ai/` and the Distributed Systems track at its own root. Each has a
  `summary` (shown on the home page track grid) and section children.
- The home page track grid already loops over the navigation, so new tracks
  appear without template changes. Check the grid still reads well with five
  tracks; if not, cap the visible children at five and add "see all".
- `scripts/validate_content.py` currently derives the page kind from the top
  folder. Extend `page_kind()` so a `kind:` value in front matter wins, and so
  pages under `ai/` and the Distributed Systems root default to `concept`.

## 2. Page kind: `concept`

For pages that teach one idea. Template: `templates/concept.md`. Front matter
`kind: concept` (or implied by folder).

Required H2 sections, in order:

| Section | What goes in it |
| --- | --- |
| **The problem** | A concrete situation where the obvious approach fails. Ends with the narrower question the idea answers. |
| **Building the idea** | `### Step n` sub-headings, one new idea each. Show, then name. |
| **Try it yourself** | An interactive visual (required) and three or four things to try. |
| **Build it by hand** | The page's program built in steps the reader types, each step explained. Shape and rules in section 12. |
| **In code** | A "Pseudocode / Python" tab pair, then a short walk through the output. Python must be a complete program: the one "Build it by hand" arrives at. |
| **Where it shows up** (any heading starting "Where") | Real systems, with names. |
| **Limits** (or a heading starting "Limits", "Drawbacks" or "What goes wrong") | What it cannot do, and what replaced or complements it. |
| **Check yourself** | Three or four `details.check` questions. |

Optional sections, anywhere after "Building the idea": **The paper** (or "The
papers"), **Getting the data ready** (AI track; section 14), **Mistakes that
bite**, **What to use instead**.

Differences from the existing `topic` kind: no cost table, no Rust or Go, no
"when to use it" verdict block (use it where it helps, it is not required).

Validator: add `CONCEPT_SECTIONS` beside `TOPIC_SECTIONS`; require a visual
include; require a `data-lang="pseudocode"` and a `data-lang="python"` tab
panel; apply the "Build it by hand" rules of section 12.

A rule for every page of both tracks, from the review of the first draft:
**a term is explained where it is used.** On the page that introduces it, the
term is in bold in the sentence that defines it. On any other page, its first
use carries the definition (section 13 makes this automatic).

## 3. Page kind: `survey`

For "where things stand" pages whose facts move. Template:
`templates/survey.md`. Front matter `kind: survey` and `as_of`.

Required H2 sections, in order: **Why it matters**, **The mental model**, any
number of free sections, **Where things stand** (the dated part: a table or
list of current facts with sources), **Check yourself**. A visual is
encouraged, not required. Code is optional.

## 4. Dated pages: `as_of`

Front matter `as_of: 2026-12` on any page kind renders a badge in the page
header: "Checked December 2026". The validator warns (does not fail) when an
`as_of` is more than twelve months old, so stale pages surface in CI output.

Inside a page, perishable facts live in a clearly marked block so they are
easy to find and update:

```html
<div class="callout callout-dated" markdown="1">
**As of December 2026.** ...facts that will change...
</div>
```

## 5. Pseudocode and Python tabs

Reuse the existing `code-tabs` component with two panels:

````html
<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
for each step:
    ...
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
...
```

</div>
</div>
````

- `assets/js/site.js` needs a label for `pseudocode` ("Pseudocode") and must
  not assume three panels. The reader's last tab choice is already remembered;
  keep the pseudocode/Python choice separate from the Python/Rust/Go one.
- Pseudocode style: plain words, Python-like indentation, at most 15 lines,
  no language-specific syntax. Use the same variable names as the Python so
  the two can be read side by side.
- `scripts/check_examples.py` already runs any `python` block with an entry
  point. No change needed beyond adding packages in CI (none for this track:
  NumPy is already installed there).

## 6. Paper callouts and the reading list

A page explains a paper in its own words; the callout supplies the citation
and a consistent frame.

Data, in `_data/papers.yml`, keyed by `author-year` (first author's surname,
hyphen, year; add a letter on collision):

```yaml
vaswani-2017:
  title: "Attention Is All You Need"
  authors: "Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin"
  year: 2017
  venue: "NeurIPS"
  url: "https://arxiv.org/abs/1706.03762"
  why: "Replaced recurrence with attention. Every large language model since is a variant of this architecture."
  tracks: [ai]
```

Include:

```liquid
{% include paper.html id="vaswani-2017" %}
```

It renders a card: title (linked), authors, year, venue, and the `why` line.
With `compact=true` it renders a one-line citation with no card, for a paper
a page mentions in passing.
The page then follows the card with up to four short labelled paragraphs,
written per page:

- **The problem they had.** What was not working before.
- **The idea.** Two or three sentences, no notation.
- **What to read.** Which sections or figures repay the time, and what to
  skip ("read sections 3.1 to 3.3 and look at figure 1; skip the training
  details").
- **What it changed.** What exists today because of it.

Also build:

- `{% include paper-list.html track="ai" %}`: every paper for a track, grouped
  by decade, each linking back to the pages that cite it. Used on a "Reading
  list" page per track.
- `{% include paper-timeline.html track="ai" %}`: the same data as a
  horizontal timeline. Used on the AI track's state-of-the-field page.
- Validator: every `paper.html` id must exist in `papers.yml`; every paper in
  `papers.yml` must be cited by at least one page.
- Link checking: arXiv and publisher links are stable, but add any host that
  blocks CI to `.lycheeignore` rather than dropping the link.

## 7. The learning-path map

Purpose: let a reader see the whole track, choose a route, and always know
what a page needs and unlocks. Behaviour is specified in
`00-learning-graph.md`; this is the mechanism.

Data: edges come from each page's existing `prereqs` front matter, so there is
one source of truth. Layout and routes come from `_data/tracks/<track>.yml`:

```yaml
id: ai
title: AI and LLMs
root: /ai/
columns:                      # left to right; a node's column is its section
  - { id: math, title: Maths toolkit }
  - { id: ml, title: Classical ML }
  # ...
nodes:                        # optional overrides; default order is nav order
  /ai/search/a-star/: { column: math, row: 6 }
routes:
  - id: depth
    title: Shortest route to a working GPT
    blurb: 17 pages, about 5 hours.
    pages: [/ai/math/vectors-and-matrices/, /ai/math/derivatives-and-gradients/]
  - id: breadth
    title: Section by section
    pages: all                # nav order
```

Rendering:

- `{% include learning-map.html track="ai" %}` emits the graph as JSON in a
  `script type="application/json"` tag (built with Liquid from `site.docs` and
  the track file) plus a container. A small ES module, `assets/js/learning-map.js`,
  draws it as SVG: nodes as cards in section columns, edges as curved lines.
- Without JavaScript, the include falls back to a nested list of sections and
  pages with their prerequisites, so the page still works.
- Interaction: hover or focus highlights ancestors; a route picker draws a
  numbered trail; visited and "ready" states come from `localStorage` key
  `cs_visited` (a set of URLs, written when the reader scrolls to "Check
  yourself").
- `{% include you-are-here.html %}` in the `doc` layout header, shown when the
  page belongs to a track: "Builds on: A, B. Unlocks: C, D." plus, when a
  route is active, "Route: step 7 of 17" with previous and next links.
- Accessibility: nodes are links in DOM order (section, then row), edges are
  decorative (`aria-hidden`), state is conveyed with text as well as colour.
- Validator: every URL in a track file exists; routes respect prerequisites
  (a page never appears before something it builds on); the graph is acyclic.

## 8. Maths rendering (AI track; available to any page)

The track keeps formulas rare, but a few are unavoidable and code-style
notation gets ugly.

- Front matter `math: true` loads KaTeX (CSS, JS and the auto-render
  extension), vendored under `assets/vendor/katex/` so there is no CDN
  dependency and the link checker has nothing external to fetch.
- Authors write kramdown maths: `$$ ... $$` inline or as a block. Configure
  kramdown with `math_engine: mathjax` (it only emits the delimiters) and let
  KaTeX auto-render pick them up. Check that a `|` inside maths in a table
  cell does not break the table; prefer maths outside tables.
- Rule for authors: every formula is preceded by the same statement in words,
  and every symbol is named on first use. If a formula can be replaced by a
  three-line code fragment, use the code.

## 9. Visual engine additions

The existing engine (frames of primitives, tweened by id) stays as it is.
These additions are needed for plots, heat maps and "drag a slider and watch"
explorables. All are generic.

| Addition | What it is | Notes |
| --- | --- | --- |
| `range` field | A slider: `{ name, label, type: "range", min, max, step, value, live: true }` | With `live: true`, moving it calls `setup` and shows the **last** frame immediately, without resetting playback controls. Needed for explorables. |
| `path` primitive | `{ k: "path", id, points: [[x, y], ...], closed, smooth, state, width, dashed }` | Polylines and curves (loss curves, decision boundaries). Tween point-wise when the point count matches. |
| `cell` primitive | `{ k: "cell", id, x, y, w, h, value, scale: "seq" or "div", label }` | A rectangle whose fill comes from a continuous value in `[0, 1]` (sequential) or `[-1, 1]` (diverging). For attention maps, weight matrices and probability shading. Add the two colour ramps to `site.css` for both themes, and check contrast. |
| `dot` primitive | `{ k: "dot", id, x, y, r, state, shape: "circle" or "cross" or "square" }` | Small unlabeled marks for scatter plots; lighter than `node`. |
| `plot` helper | `plot({ x, y, w, h, xDomain, yDomain, xLabel, yLabel, ticks })` returns `{ prims, sx, sy }` | Draws axes and gives scale functions from data to stage coordinates. |
| Stage clicks | `act("click", state, params, { x, y })` when a module sets `clickable: true` | Coordinates in viewBox units. For "click to add a point" and "click a token". Keyboard alternative required: every click action also has a button or field. |
| `rng(seed)` helper | A small seeded generator (mulberry32) with `uniform`, `normal`, `choice`, `shuffle` | Visuals must be reproducible: the same inputs always give the same frames. |
| `bars` helper | `bars({ x, y, w, h, values, labels, states })` | A bar chart as primitives, for probability distributions. |
| Shared maths | `assets/js/viz/ml-common.js`: `softmax`, `dot`, `matmul`, `argmax`, `linspace`, `mse` | So modules run the real computation without re-implementing it. |

The Distributed Systems plan adds its own helper module for message-passing
diagrams (`dist.js`); that is separate from the list above.

Rules that still apply: modules run the **real** algorithm in JavaScript and
record frames; captions are full sentences saying why; ids are stable; the
smoke test (`scripts/smoke_visuals.js`) must pass. Add to the smoke test:
move every `range` field to its minimum and maximum and fail on errors.

Precomputed data: a few visuals need numbers that are too slow or too large
to compute in the browser (word vectors, trained tiny-GPT weights, the
listings for "Preparing data", the copy-task accuracies for "Sequence to
sequence"). Those are
exported by a script into `assets/data/*.json`, committed, and loaded on
demand. Each such visual's spec names its export script.

## 10. CI changes

- `validate_content.py`: the new kinds, paper ids, track files, `as_of` ages,
  the "Build it by hand" rules (section 12) and the glossary rules (section
  13).
- `check_examples.py`: no change. All AI-track examples need only NumPy,
  which CI already installs. The slowest, `n7_lstm_gru.py`, takes about
  twelve seconds; the limit is 120.
- `scripts/numpy_features.py` (AI track): fails if a program under `ai/` uses
  a NumPy name that the NumPy primer's table does not list.
- JavaScript syntax check: include `assets/js/learning-map.js`.
- Add a job step that runs `scripts/export_*.py --check`, which regenerates
  each `assets/data/*.json` in memory and fails if it differs from the
  committed file, so exported data cannot drift from the code on the page.

## 11. Authoring guide updates

Add to `docs/authoring.md`: the two new kinds and their section tables, the
Pseudocode/Python tab snippet, paper callouts, `as_of`, `math: true`, the new
primitives and helpers, and a short "writing about a paper" style note (the
four labelled paragraphs above). Add `templates/concept.md` and
`templates/survey.md`. Also add the "Build it by hand" shape with one worked
example, the glossary file format, and the rule that a term is explained
where it is used.

## 12. "Build it by hand" on every concept page

Added after the review of the first draft, which asked that every topic show
in substantial detail how to build the thing by hand, so that a reader can go
from an intuitive picture to implementing it alone. Both tracks use the same
shape; this wording matches the Distributed Systems plan's.

Every `concept` page has a required section, `## Build it by hand`, after
"Try it yourself" and before "In code". "In code" stays as it was: the
complete program and its output. The new section builds that same program in
steps.

Its shape:

- One sentence saying what the reader will have built by the end, and a
  "Before you start" line naming what the build relies on.
- Three or more steps, each an H3 of the form `### Build n: what this step
  adds`. A step says why the piece is needed, shows the code for that piece,
  and explains the line that matters. Most pages have four to seven builds;
  the longest in the AI track have nine.
- `### Check it`. The program's output, and one "Break it on purpose"
  experiment: a specific one-line change, the output it produces, and what
  that teaches.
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
  the page's complete program, in the same order. Fragments from inside the
  `if __name__ == "__main__":` block are compared with indentation removed.
- No fragment contains the `__main__` guard line, so `check_examples.py`
  never mistakes a fragment for a runnable program.

The "On this page" table of contents lists the Build steps one level down, so
a reader coming back can jump to "Build 4".

For the AI track the 44 sections are already written, in
`build-by-hand/`, one file per page. They use an H1 for the title and H2 for
the builds; move every heading one level down when placing a file on its
page. `code/check_walkthroughs.py` in this plan applies a stricter version of
the fragment rule (each fragment is one unbroken run of program lines) and
also checks that the output shown under "Check it" is the program's real
output. Every "Break it on purpose" output in those files was produced by
making the change and running the program; when a program changes, rerun the
experiment and paste the new output.

## 13. Glossary, and a definition wherever a term is used

Added after the same review, which asked that every piece of jargon be
explained to the reader where it is used. Shared with the Distributed Systems
plan, which defines the same feature in the same words.

**Data.** `_data/glossary/<track>.yml`, one entry per term:

```yaml
- term: broadcasting
  also: []
  home: /ai/math/numpy/
  definition: >-
    NumPy's rule for combining arrays of different shapes: sizes are lined up
    from the right and a size of 1 is stretched to fit.
- term: key
  home: /ai/transformers/attention/
  auto: false
  definition: >-
    In attention, the vector a token uses to say "this is what I contain".
```

The AI track's 251 terms, with definitions, are in `81-glossary.md`.

**A glossary page** per track (`/ai/glossary/`), built from that file with an
include, `glossary-list.html`: every term in alphabetical order, its
definition, and a link to its home page. It uses `kind: list`.

**Definitions in place.** On every page of the track, the first time a
glossary term (or one of its `also` forms) appears in the body text, and the
page is not the term's home, the term gets a dotted underline. Hovering,
focusing or tapping it shows the definition and a link to the home page. A
small script, `assets/js/glossary.js`, reads the glossary as JSON and wraps
the first match of each term. It skips headings, links, code, the visual and
text that is already bold. Without JavaScript the page reads as it does now,
and the glossary page is one click away in the sidebar. Because the script
matches by words, authors do not mark terms up by hand, and a page added
later gets its definitions for free.

**One addition from this track: `auto: false`.** Some terms are everyday
words with a special meaning on one page: "key" and "value" in attention,
"shape" in NumPy, "agent", "rank". Matching them by word would underline
ordinary uses and sometimes show the wrong meaning. An entry with `auto:
false` appears on the glossary page and is never matched automatically. Where
an author does mean the term, they wrap it by hand:
`{% include term.html t="key" %}`. The AI glossary marks 66 entries this way.
The Distributed Systems thread has been told, since its glossary will have
the same kind of word.

**Validator.**

- Every glossary entry's `home` is a page in the track, and that page has the
  term, or one of its `also` forms, in bold.
- As a warning, not a failure: list every bold phrase of four words or fewer
  in a concept page's "Building the idea" or "Build it by hand" section that
  is not a glossary term or an `also` form, so an author adding a page sees
  the new terms and decides which belong in the glossary.

## 14. "Getting the data ready" (AI track)

An optional H2 on `concept` pages, placed after "Try it yourself" and before
"Build it by hand". It holds what is particular to preparing data for that
page's model: feature scaling for regression and SVMs, augmentation for
images, padding for sequences, chunking for retrieval, preference pairs for
instruction tuning. Twenty-five pages have one. The steps every model shares
live on two hub pages, "Preparing data" (D1, tables) and "Data for language
models" (D2, text), and each section links to its hub.

No validator rule beyond the ordering: if the section is present it comes
before "Build it by hand".
