# AI and LLMs track: plan and course content

Status: **plan for review, nothing implemented**. This folder is the full
blueprint for a new track on the CS Cookbook that takes a software engineer
from the maths they need, through classical AI and machine learning, to
transformers, GPT-1/2/3 and the state of large language models in December 2026.

A later implementation pass builds the pages, visuals and site features from
these files. Everything an implementer needs is here: the learning graph, every
page's content, tested Python for every page, a step-by-step build of every
program, the papers and how to explain them, a glossary, and a precise
description of each interactive visual.

## What changed in the second draft

The first draft was reviewed and four things were asked for, then a fifth.
All five are in this draft, and nothing has been implemented on the site.

1. **Every page now shows how to build its topic by hand.** Each of the 45
   pages that has a program gets a "Build it by hand" section: the program
   built in three to nine steps, each step's code explained, a "Check it"
   with the real output and one deliberate bug to try, and exercises. The 45
   sections are written out in [build-by-hand/](build-by-hand/). Every code
   fragment in them is cut from the tested program, and a checker enforces
   that.
2. **A NumPy primer opens the track** (M0, "NumPy for this track"). It
   teaches every NumPy feature the track uses in nine builds, and ends with a
   table of all of them linked to the official NumPy documentation.
3. **Recurrent networks are now three pages** instead of one: recurrent
   networks (built and trained by hand), LSTM and GRU (both cells with
   hand-written backward passes and a gradient check), and sequence to
   sequence (stacked, bidirectional and encoder-decoder).
4. **Data collection and preparation are covered twice over.** Two new hub
   pages, "Preparing data" (D1, for tables) and "Data for language models"
   (D2: the funnel from raw web pages to training text, plus instruction and
   preference data). And 26 pages have a short "Getting the data ready"
   section for what is particular to their model.
5. **A page on generative adversarial networks** (N9), asked for after the
   rest of this draft was written. A generator and a discriminator are built
   and trained by hand, the program provokes mode collapse and measures it,
   and the page covers why GANs were hard to train, the papers that fixed
   what could be fixed, where diffusion took over, and where GANs and
   adversarial losses are still used.

One more rule was added: **every term is explained where it is used.** Terms
are in bold where they are defined, and a 266-term glossary
([81-glossary.md](81-glossary.md)) lets the site show a definition wherever a
term from another page appears.

The track grew from 41 to 47 pages, from 39 to 45 programs and from 67 to 92
papers. Writing the deliberate bugs found one real flaw in the first draft:
a test in the transformer-block program could not fail, because the change it
made to the input was erased by layer normalisation. That test is fixed.

## What to read, in order

| File | What it holds |
| --- | --- |
| [00-learning-graph.md](00-learning-graph.md) | All 47 pages, their prerequisites, the map, and four suggested routes (breadth-first, depth-first to LLMs, practitioner, side quests). |
| [01-site-features.md](01-site-features.md) | New site features, described generically so the Distributed Systems track can share them: two page kinds, paper callouts, the learning-path map, maths rendering, visual-engine additions, CI changes, and (new) the "Build it by hand" section, the glossary and the data section. |
| [10-math.md](10-math.md) | Section 1: the NumPy primer and the maths toolkit (6 pages). |
| [20-search.md](20-search.md) | Section 2: classical AI, search and constraints (3 pages). |
| [30-ml.md](30-ml.md) | Section 3: classical machine learning, including "Preparing data" (8 pages). |
| [40-neural-networks.md](40-neural-networks.md) | Section 4: neural networks, including the three recurrent pages and the GAN page (9 pages). |
| [50-transformers.md](50-transformers.md) | Section 5: language models, attention and the transformer, ending in a GPT built from scratch (6 pages). |
| [60-llms.md](60-llms.md) | Section 6: GPT-1/2/3 and how a model becomes a product, including "Data for language models" (7 pages). |
| [70-frontier.md](70-frontier.md) | Section 7: the frontier as of December 2026 (8 pages). |
| [80-papers.md](80-papers.md) | The 92 papers the track cites (64 explained in full on a page, 28 cited in a sentence), as data for `_data/papers.yml`, with a "why it matters" line each. |
| [81-glossary.md](81-glossary.md) | The 266 terms the track defines, each with a one-sentence definition and the page that introduces it, as data for `_data/glossary/ai.yml`. |
| [90-research-notes-2026.md](90-research-notes-2026.md) | What the December 2026 research turned up, with sources and how confident each claim is. Feeds section 7. |
| [build-by-hand/](build-by-hand/) | The "Build it by hand" section of every page, written out in full: 45 files, one per program. |
| [code/](code/) | 45 complete Python programs, one for every page except the two survey pages, each run and checked. `code/expected/` holds their exact output. `code/check_walkthroughs.py` checks the build-by-hand files against the programs. |

## The shape of the track

Seven sections, 47 pages, about 15 hours of reading end to end, and roughly
twice that for a reader who types every build. Nobody has to read it end to
end: the pages form a graph, and the shortest route from zero to "I
understand how a GPT works and built one" is 18 pages, about five and a half
hours of reading.

```text
1 Maths toolkit ──► 3 Classical ML ──► 4 Neural networks ──► 5 Transformers ──► 6 LLMs ──► 7 Frontier 2026
                         ▲
2 Classical AI (search, constraints, games): a self-contained side branch
```

| Section | Pages | The one idea |
| --- | --- | --- |
| 1. Maths toolkit | 6 | NumPy holds the numbers. Vectors hold meaning, gradients say which way to improve, probabilities say how sure, cross-entropy scores a guess, gradient descent does the improving. |
| 2. Classical AI | 3 | Before learning, intelligence meant search: explore possibilities cleverly (A\*), prune impossible ones early (constraints), assume your opponent is smart (minimax). |
| 3. Classical ML | 8 | Stop writing rules; fit a function to examples, prepare those examples with care, and test on data the model has not seen. |
| 4. Neural networks | 9 | Stack simple units, let backpropagation assign blame, and the network learns its own features. Give it a memory and it reads sequences. Set two against each other and one learns to generate. |
| 5. Transformers | 6 | Predict the next token; let every token look at every other token to do it. |
| 6. LLMs | 7 | Scale that up on carefully prepared text, then teach it to follow instructions, look things up and use tools. |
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
4. **Built by hand on every page.** After the visual, the page builds its
   program step by step, explaining each piece of code as it is added, so the
   reader can implement the idea alone. NumPy is the only library, and M0
   teaches all of it that is used.
5. **Every term explained where it is used.** A term is in bold in the
   sentence that defines it. Anywhere else, the site shows its definition on
   hover or tap.
6. **Data is part of every model.** Pages say how the data for their model is
   collected and prepared, and two pages are about nothing else.
7. **Papers explained to a human.** Where a page rests on a landmark paper, a
   callout says what problem the authors had, the idea in two sentences, what
   to read in it, and what it changed.
8. **Short.** Target reading times are 12 to 25 minutes, not counting the
   build. "No pedantic
   optimisation": Adam gets a paragraph, not a page; second-order methods,
   learning-rate schedules and convergence proofs are out.
9. **Honest and dated.** Section 7 pages carry an "as of December 2026" stamp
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
   Bayesian methods beyond Bayes' rule, classical NLP pipelines,
   optimiser theory. Diffusion for images gets half a page inside multimodal.
   GANs were on this list in the first draft and now have their own page
   (N9).
6. **Section 7 is written to age gracefully.** Pages teach the durable idea
   (how a mixture of experts routes tokens) and keep the perishable facts
   (which model has how many experts) in a small dated table that is easy to
   update.
7. **URL root is `/ai/`**, shown in the sidebar as "AI and LLMs".
8. **The NumPy primer is the first page and a prerequisite of the three root
   maths pages.** The alternative is an appendix that pages link to. First is
   better for a reader who will type the builds; the practitioner route skips
   it.
9. **The two data pages are numbered D1 and D2 and live inside sections 3 and
   6**, next to the models they serve, not in a section of their own.
10. **"Build it by hand" sections are kept in separate files** in this plan
    so that a checker can compare every fragment with the tested program. On
    the site each one is a section of its page.
11. **The recurrent pages train on tiny tasks**: a 24-character sentence, an
    eight-symbol memory test, copying up to twelve symbols. They run in
    seconds on a laptop and show each effect clearly; they are not realistic
    workloads, and the pages say so.

## Suggested build order for the implementation pass

1. Site features from `01-site-features.md` (shared with Distributed
   Systems): page kinds in the validator, Pseudocode/Python tabs, the "Build
   it by hand" section and its validator rule, the glossary, paper callouts,
   maths rendering, engine additions, then the learning-path map.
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
repository's container. Outputs are in `code/expected/`. The slowest takes
about twelve seconds (`n7_lstm_gru.py`), then eight (`n8_seq2seq.py`) and five
(`t6_tiny_gpt.py`); the rest finish in under two. To re-run them all:

```bash
cd docs/plans/ai-track/code
for f in *.py; do python3 "$f" | diff - "expected/${f%.py}.txt" && echo "ok $f"; done
```

When a program moves into a page, paste its expected output as comments or as
a `text` block after it, as the authoring guide asks.

The build-by-hand files are checked separately:

```bash
cd docs/plans/ai-track/code
python3 check_walkthroughs.py
```

It confirms that every code fragment in `build-by-hand/` is an unbroken run
of lines from its program, that no fragment could be mistaken for a whole
program, that the output shown under "Check it" is the program's real output,
and that each file has at least three builds, a deliberate bug and exercises.
Each "Break it on purpose" output was produced by making the change and
running the program. In five cases the first bug I wrote did not do what my
explanation claimed, and those were replaced with bugs that do. A sixth
exposed the test in the transformer-block program that could not fail.
