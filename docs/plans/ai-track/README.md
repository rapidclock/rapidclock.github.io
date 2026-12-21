# AI and LLMs track: plan and course content

Status: **plan for review, nothing implemented**. This folder is the full
blueprint for a new track on the CS Cookbook that takes a software engineer
from the maths they need, through classical AI and machine learning, to
transformers, GPT-1/2/3 and the state of large language models in December 2026.

A later implementation pass builds the pages, visuals and site features from
these files. Everything an implementer needs is here: the learning graph, every
page's content, tested Python for every page, the papers and how to explain
them, and a precise description of each interactive visual.

## What to read, in order

| File | What it holds |
| --- | --- |
| [00-learning-graph.md](00-learning-graph.md) | All 41 pages, their prerequisites, the map, and four suggested routes (breadth-first, depth-first to LLMs, practitioner, side quests). |
| [01-site-features.md](01-site-features.md) | New site features, described generically so the Distributed Systems track can share them: two page kinds, paper callouts, the learning-path map, maths rendering, visual-engine additions, CI changes. |
| [10-math.md](10-math.md) | Section 1: the maths toolkit (5 pages). |
| [20-search.md](20-search.md) | Section 2: classical AI, search and constraints (3 pages). |
| [30-ml.md](30-ml.md) | Section 3: classical machine learning (7 pages). |
| [40-neural-networks.md](40-neural-networks.md) | Section 4: neural networks (6 pages). |
| [50-transformers.md](50-transformers.md) | Section 5: language models, attention and the transformer, ending in a GPT built from scratch (6 pages). |
| [60-llms.md](60-llms.md) | Section 6: GPT-1/2/3 and how a model becomes a product (6 pages). |
| [70-frontier.md](70-frontier.md) | Section 7: the frontier as of December 2026 (8 pages). |
| [80-papers.md](80-papers.md) | The 67 papers the track cites (56 explained in full on a page, 11 cited in a sentence), as data for `_data/papers.yml`, with a "why it matters" line each. |
| [90-research-notes-2026.md](90-research-notes-2026.md) | What the December 2026 research turned up, with sources and how confident each claim is. Feeds section 7. |
| [code/](code/) | 39 complete Python programs, one for every page except the two survey pages, each run and checked. `code/expected/` holds their exact output. |

## The shape of the track

Seven sections, 41 pages, about 13 hours of reading end to end. Nobody has to
read it end to end: the pages form a graph, and the shortest route from zero to
"I understand how a GPT works and built one" is 17 pages, about five hours.

```text
1 Maths toolkit ──► 3 Classical ML ──► 4 Neural networks ──► 5 Transformers ──► 6 LLMs ──► 7 Frontier 2026
                         ▲
2 Classical AI (search, constraints, games): a self-contained side branch
```

| Section | Pages | The one idea |
| --- | --- | --- |
| 1. Maths toolkit | 5 | Vectors hold meaning, gradients say which way to improve, probabilities say how sure, cross-entropy scores a guess, gradient descent does the improving. |
| 2. Classical AI | 3 | Before learning, intelligence meant search: explore possibilities cleverly (A\*), prune impossible ones early (constraints), assume your opponent is smart (minimax). |
| 3. Classical ML | 7 | Stop writing rules; fit a function to examples and test it on data it has not seen. |
| 4. Neural networks | 6 | Stack simple units, let backpropagation assign blame, and the network learns its own features. |
| 5. Transformers | 6 | Predict the next token; let every token look at every other token to do it. |
| 6. LLMs | 6 | Scale that up, then teach it to follow instructions, look things up and use tools. |
| 7. Frontier 2026 | 8 | Where the field is now, what is settled, what is not, and where to go for mastery. |

## How every page is written

These rules come from the request and from `docs/authoring.md`, and they
override any temptation to be thorough at the cost of clarity.

1. **Intuition first.** Each page opens with a concrete situation, builds one
   idea per step, and names a thing only after showing it. A formula appears
   after the reader could have guessed it, never before.
2. **Pseudocode, then Python.** Every concept page shows the algorithm as
   pseudocode and as a complete, runnable Python program. All programs use
   only NumPy or the standard library, so the reader sees every moving part.
   Nothing hides inside a framework call.
3. **A visual on every page.** Something to drag, step or play, in the site's
   existing colour language.
4. **Papers explained to a human.** Where a page rests on a landmark paper, a
   callout says what problem the authors had, the idea in two sentences, what
   to read in it, and what it changed.
5. **Short.** Target reading times are 12 to 25 minutes. "No pedantic
   optimisation": Adam gets a paragraph, not a page; second-order methods,
   learning-rate schedules and convergence proofs are out.
6. **Honest and dated.** Section 7 pages carry an "as of December 2026" stamp
   and separate what is established from what is reported or rumoured.

## Decisions I made that you may want to change

These are the judgement calls. Each is cheap to change now and expensive later.

1. **Python only, no Rust or Go, on this track.** The existing topic pages
   show three languages. Here the request was pseudocode plus Python, and ML
   is a Python world. Pages use a "Pseudocode | Python" tab pair.
2. **NumPy only, no PyTorch in runnable code.** It keeps CI light and forces
   every example to show the mechanism. Pages from "Training in practice"
   onward include a short, non-running "the same thing in PyTorch" fragment so
   the reader can map what they learned onto the tool they will use at work.
3. **The capstone is a GPT written from scratch in about 220 lines of NumPy**,
   including its own autograd, trained in five seconds on a task a bigram
   model cannot solve. It is the payoff page of the track.
4. **Three topics you did not list are included** because a professional is
   expected to know them: evaluating models (precision, recall, leakage),
   clustering and PCA (one page), and game trees (minimax, alpha-beta, a
   pointer to AlphaGo). Each is a leaf; dropping one breaks nothing.
5. **Topics deliberately left out:** reinforcement learning as its own
   section (it appears where needed: game trees, RLHF, reasoning models),
   Bayesian methods beyond Bayes' rule, GANs, classical NLP pipelines,
   optimiser theory. Diffusion for images gets half a page inside multimodal.
6. **Section 7 is written to age gracefully.** Pages teach the durable idea
   (how a mixture of experts routes tokens) and keep the perishable facts
   (which model has how many experts) in a small dated table that is easy to
   update.
7. **URL root is `/ai/`**, shown in the sidebar as "AI and LLMs".

## Suggested build order for the implementation pass

1. Site features from `01-site-features.md` (shared with Distributed
   Systems): page kinds in the validator, Pseudocode/Python tabs, paper
   callouts, maths rendering, engine additions, then the learning-path map.
2. Sections 1 and 3, then 4 and 5 (the depth-first spine). Ship when the
   "Build a GPT" page works end to end.
3. Section 6, then section 2 (independent, can be done by a parallel worker).
4. Section 7 last, after re-checking `90-research-notes-2026.md` against
   primary sources on the day of writing.

Each page spec lists its visual as **tier 1** (the visual is the explanation
and must be fully interactive) or **tier 2** (a stepped diagram is enough). If
time is short, build tier 2 visuals as simple frame sequences first.

## How the examples were checked

Every program in `code/` was run with Python 3.13 and NumPy 2.5 in this
repository's container. Outputs are in `code/expected/`. The slowest takes five
seconds (`t6_tiny_gpt.py`); the rest finish in under two. To re-run them all:

```bash
cd docs/plans/ai-track/code
for f in *.py; do python3 "$f" | diff - "expected/${f%.py}.txt" && echo "ok $f"; done
```

When a program moves into a page, paste its expected output as comments or as
a `text` block after it, as the authoring guide asks.
