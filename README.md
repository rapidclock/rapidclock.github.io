# CS Cookbook

A free, practical guide to data structures, algorithms, and programming in
Python, Rust and Go, published at <https://rapidclock.github.io>.

Every topic starts from a concrete problem, builds the idea step by step, and
lets you try it in an interactive visual that runs the real algorithm on input
you choose. Data structure and algorithm pages also cover where each one is
used in real systems, when to reach for it, its drawbacks, and what to use
instead. Every code example is a complete program in Python, Rust and Go, and
CI compiles and runs all of them.

## What's inside

- **Data Structures**: what code costs, dynamic arrays, linked lists, stacks and
  ring buffers, skip lists, hash tables, LRU caches, Bloom filters, bitsets,
  trees (binary, BST, AVL, red-black, heaps, tries, segment and Fenwick trees,
  k-d trees), B-trees and LSM trees, graphs, union-find, how to choose, and 20
  problems without a label.
- **Algorithms**: searching, sorting and sorting by a key, list techniques (two
  pointers, sliding window, prefix sums, monotonic stack, intervals), divide
  and conquer, backtracking, reservoir sampling, a section on dynamic
  programming and one on greedy algorithms (how to find the state, how to turn
  a recursion into a table and back, how to break a rule or say why it always
  works, workshops that train the whole path from a problem to its solution,
  and 20 problems without a label), trees, graphs (BFS and DFS, topological
  sort, Dijkstra, Bellman-Ford, puzzles as graphs, spanning trees, strongly
  connected components), strings (letters and bytes, KMP, Rabin-Karp,
  Aho-Corasick, edit distance), how to get from a task to a method, and 20 more
  problems without a label.
- **Cybersecurity** is in the repository but not on the site: `_config.yml`
  names it under `hidden_tracks` and its folder under `exclude`. Take it out of
  both lists to bring it back.
- **Languages**: Python, Rust and Go side by side: collections, files and
  networks, concurrency and async IO, each language's own features and
  patterns, and the libraries you meet in real projects.

## Running it locally

```bash
bundle config set --local path vendor/bundle
bundle install
bundle exec jekyll serve
```

Then open <http://127.0.0.1:4000>. If Bundler tries to write under
`/Library/Ruby/Gems` on macOS, you're using the system Ruby: the
`bundle config` line above keeps gems inside the project. Avoid
`sudo bundle install`.

## Checks

```bash
python3 scripts/validate_content.py --strict   # page structure, navigation, internal links
python3 scripts/check_examples.py              # compile and run every code example, several at once
python3 scripts/check_rest.py                  # recorded data, tool pages, files made for visuals
node scripts/check_security_visuals.mjs         # firewall decisions and alert scoring
npx markdownlint-cli2 "**/*.md" "#vendor"      # Markdown style
node scripts/smoke_visuals.js                  # click through every visual (needs Playwright and a running site)
```

GitHub Actions runs these on every commit of a pull request and on `master`
(`.github/workflows/ci.yml`), plus a link check over the built site. A branch
is checked once it has a pull request; a draft is enough. A newer commit stops
the run of the older one. The Python packages stand in
[scripts/requirements.txt](scripts/requirements.txt).

`master` is also deployed to GitHub Pages (`.github/workflows/deploy-pages.yml`;
in the repository settings, Pages source must be "GitHub Actions").

## Adding content

Start with [docs/authoring.md](docs/authoring.md). It explains the page types,
the writing style, how examples are checked, and how to build a visual. The
[templates](templates/) folder has a starting point for each page type and for
a visual module.
