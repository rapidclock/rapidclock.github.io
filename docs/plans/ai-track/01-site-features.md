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
| **In code** | A "Pseudocode / Python" tab pair, then a short walk through the output. Python must be a complete program. |
| **Where it shows up** (any heading starting "Where") | Real systems, with names. |
| **Limits** (or a heading starting "Limits", "Drawbacks" or "What goes wrong") | What it cannot do, and what replaced or complements it. |
| **Check yourself** | Three or four `details.check` questions. |

Optional sections, anywhere after "Building the idea": **The paper** (or "The
papers"), **Mistakes that bite**, **What to use instead**.

Differences from the existing `topic` kind: no cost table, no Rust or Go, no
"when to use it" verdict block (use it where it helps, it is not required).

Validator: add `CONCEPT_SECTIONS` beside `TOPIC_SECTIONS`; require a visual
include; require a `data-lang="pseudocode"` and a `data-lang="python"` tab
panel.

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

Precomputed data: three visuals need numbers that are too slow or too large
to compute in the browser (word vectors, trained tiny-GPT weights). Those are
exported by a script into `assets/data/*.json`, committed, and loaded on
demand. Each such visual's spec names its export script.

## 10. CI changes

- `validate_content.py`: the new kinds, paper ids, track files, `as_of` ages.
- `check_examples.py`: no change. All AI-track examples need only NumPy,
  which CI already installs. `t6_tiny_gpt.py` takes about five seconds.
- JavaScript syntax check: include `assets/js/learning-map.js`.
- Add a job step that runs `scripts/export_*.py --check`, which regenerates
  each `assets/data/*.json` in memory and fails if it differs from the
  committed file, so exported data cannot drift from the code on the page.

## 11. Authoring guide updates

Add to `docs/authoring.md`: the two new kinds and their section tables, the
Pseudocode/Python tab snippet, paper callouts, `as_of`, `math: true`, the new
primitives and helpers, and a short "writing about a paper" style note (the
four labelled paragraphs above). Add `templates/concept.md` and
`templates/survey.md`.
