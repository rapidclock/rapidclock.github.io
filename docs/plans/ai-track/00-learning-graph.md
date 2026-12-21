# The learning graph

The track is a directed graph, not a list. A page lists the pages it builds on
(`prereqs`) and the reader can take any route that respects those arrows. This
file defines the nodes, the arrows, and four curated routes.

## Nodes

Ids are used throughout the plan (M = maths, S = search, L = classical ML,
N = neural networks, T = transformers, G = LLMs, F = frontier, D = the two
data pages, which sit in sections 3 and 6). URLs are under
`/ai/`. "Kind" is one of the page kinds in `01-site-features.md`.

| Id | Page | URL slug | Kind | Level | Time | Builds on |
| --- | --- | --- | --- | --- | --- | --- |
| M0 | NumPy for this track | `math/numpy` | concept | Beginner | 25 | none |
| M1 | Vectors and matrices | `math/vectors-and-matrices` | concept | Beginner | 15 | M0 |
| M2 | Derivatives and gradients | `math/derivatives-and-gradients` | concept | Beginner | 15 | M0 |
| M3 | Probability | `math/probability` | concept | Beginner | 15 | M0 |
| M4 | Entropy and cross-entropy | `math/entropy-and-cross-entropy` | concept | Beginner | 12 | M3 |
| M5 | Gradient descent | `math/gradient-descent` | concept | Beginner | 15 | M2 |
| S1 | A\* search | `search/a-star` | concept | Intermediate | 20 | existing Dijkstra page |
| S2 | Constraint satisfaction | `search/constraint-satisfaction` | concept | Intermediate | 20 | existing BFS and DFS page |
| S3 | Game trees: minimax and alpha-beta | `search/game-trees` | concept | Intermediate | 20 | existing tree traversals page |
| L1 | Learning from data | `ml/learning-from-data` | concept | Beginner | 15 | M1 |
| L2 | Linear regression | `ml/linear-regression` | concept | Beginner | 20 | L1, M5 |
| D1 | Preparing data | `ml/preparing-data` | concept | Beginner | 20 | L2 |
| L3 | Logistic regression | `ml/logistic-regression` | concept | Beginner | 20 | L2, M4 |
| L4 | Support vector machines | `ml/support-vector-machines` | concept | Intermediate | 20 | L3 |
| L5 | Decision trees and random forests | `ml/trees-and-forests` | concept | Intermediate | 20 | L1 |
| L6 | Clustering and PCA | `ml/clustering-and-pca` | concept | Intermediate | 20 | L1 |
| L7 | Evaluating models | `ml/evaluating-models` | concept | Beginner | 15 | L3 |
| N1 | From perceptron to neural network | `neural-networks/perceptron-to-mlp` | concept | Beginner | 20 | L3 |
| N2 | Backpropagation | `neural-networks/backpropagation` | concept | Intermediate | 25 | N1, M2, M5 |
| N3 | Training in practice | `neural-networks/training-in-practice` | concept | Intermediate | 20 | N2, L1 |
| N4 | Convolutional networks | `neural-networks/convolutional-networks` | concept | Intermediate | 20 | N3 |
| N5 | Embeddings | `neural-networks/embeddings` | concept | Intermediate | 15 | N1, M1 |
| N6 | Recurrent networks | `neural-networks/recurrent-networks` | concept | Intermediate | 20 | N2, N5 |
| N7 | LSTM and GRU | `neural-networks/lstm-and-gru` | concept | Intermediate | 25 | N6 |
| N8 | Sequence to sequence | `neural-networks/sequence-to-sequence` | concept | Intermediate | 20 | N7 |
| N9 | Generative adversarial networks | `neural-networks/gans` | concept | Intermediate | 25 | N3 |
| T1 | Language models | `transformers/language-models` | concept | Beginner | 15 | M3, M4 |
| T2 | Tokenization | `transformers/tokenization` | concept | Beginner | 15 | T1 |
| T3 | Attention | `transformers/attention` | concept | Intermediate | 25 | N5, M1 |
| T4 | The transformer | `transformers/transformer-architecture` | concept | Intermediate | 25 | T3, N2 |
| T5 | Sampling: choosing the next token | `transformers/sampling` | concept | Beginner | 12 | T1 |
| T6 | Build a GPT from scratch | `transformers/build-a-gpt` | concept | Advanced | 30 | T4, T2, T5, N2 |
| G1 | GPT-1, GPT-2, GPT-3 | `llms/gpt-1-2-3` | concept | Intermediate | 20 | T4 |
| G2 | From base model to assistant | `llms/base-model-to-assistant` | concept | Intermediate | 20 | G1 |
| D2 | Data for language models | `llms/training-data` | concept | Intermediate | 20 | D1, T2, G2 |
| G3 | Fine-tuning and LoRA | `llms/fine-tuning-and-lora` | concept | Intermediate | 15 | G1 |
| G4 | Retrieval-augmented generation | `llms/retrieval-augmented-generation` | concept | Intermediate | 20 | G1, N5 |
| G5 | Tools and agents | `llms/tools-and-agents` | concept | Intermediate | 20 | G2 |
| G6 | Evaluating LLMs | `llms/evaluating-llms` | concept | Intermediate | 15 | G2, L7 |
| F1 | The modern transformer stack | `frontier/modern-transformer-stack` | concept | Advanced | 20 | T4 |
| F2 | Mixture of experts | `frontier/mixture-of-experts` | concept | Advanced | 15 | T4 |
| F3 | Reasoning models | `frontier/reasoning-models` | concept | Advanced | 20 | G2, T5 |
| F4 | Multimodal models | `frontier/multimodal-models` | concept | Advanced | 20 | T4, N4 |
| F5 | Efficient inference | `frontier/efficient-inference` | concept | Advanced | 15 | G3, F1 |
| F6 | Interpretability and safety | `frontier/interpretability-and-safety` | concept | Advanced | 20 | T4, G2 |
| F7 | Beyond the transformer | `frontier/beyond-the-transformer` | survey | Advanced | 20 | F1, F3 |
| F8 | The state of the field, December 2026 | `frontier/state-of-the-field` | survey | Intermediate | 15 | G5, G6 |

Totals: 47 pages, 894 minutes (about 15 hours). Section index pages
(`/ai/`, `/ai/math/`, and so on) are extra and use the existing `section`
layout.

Times are for reading a page and using its visual. Every page except the two
surveys also has a "Build it by hand" section that the reader is meant to
type and run. As a rough estimate, not a measurement, doing the builds
doubles the time: about 30 hours for the whole track.

M0 is listed as a prerequisite of the three root maths pages because their
programs are written in NumPy. A reader who only wants the ideas can skip it;
the practitioner route does.

"Builds on" lists hard prerequisites only: ideas the page uses without
re-explaining. Softer links ("N8 makes T3's motivation land better") go in the
text as ordinary links, not in `prereqs`, so the graph stays honest about what
is required.

## The graph

```mermaid
flowchart LR
  subgraph Maths
    M0[NumPy for this track]
    M1[Vectors and matrices]
    M2[Derivatives and gradients]
    M3[Probability]
    M4[Entropy and cross-entropy]
    M5[Gradient descent]
  end
  subgraph Search
    S1[A* search]
    S2[Constraint satisfaction]
    S3[Game trees]
  end
  subgraph ClassicalML[Classical ML]
    L1[Learning from data]
    L2[Linear regression]
    D1[Preparing data]
    L3[Logistic regression]
    L4[SVMs]
    L5[Trees and forests]
    L6[Clustering and PCA]
    L7[Evaluating models]
  end
  subgraph NeuralNets[Neural networks]
    N1[Perceptron to MLP]
    N2[Backpropagation]
    N3[Training in practice]
    N4[Convolutional networks]
    N5[Embeddings]
    N6[Recurrent networks]
    N7[LSTM and GRU]
    N8[Sequence to sequence]
    N9[GANs]
  end
  subgraph Transformers
    T1[Language models]
    T2[Tokenization]
    T3[Attention]
    T4[The transformer]
    T5[Sampling]
    T6[Build a GPT]
  end
  subgraph LLMs
    G1[GPT-1, 2, 3]
    G2[Base model to assistant]
    D2[Data for language models]
    G3[Fine-tuning and LoRA]
    G4[RAG]
    G5[Tools and agents]
    G6[Evaluating LLMs]
  end
  subgraph Frontier[Frontier 2026]
    F1[Modern transformer stack]
    F2[Mixture of experts]
    F3[Reasoning models]
    F4[Multimodal models]
    F5[Efficient inference]
    F6[Interpretability and safety]
    F7[Beyond the transformer]
    F8[State of the field]
  end
  M0 --> M1
  M0 --> M2
  M0 --> M3
  M3 --> M4
  M2 --> M5
  M1 --> L1
  L1 --> L2
  M5 --> L2
  L2 --> D1
  L2 --> L3
  M4 --> L3
  L3 --> L4
  L1 --> L5
  L1 --> L6
  L3 --> L7
  L3 --> N1
  N1 --> N2
  M2 --> N2
  M5 --> N2
  N2 --> N3
  L1 --> N3
  N3 --> N4
  N3 --> N9
  N1 --> N5
  M1 --> N5
  N2 --> N6
  N5 --> N6
  N6 --> N7
  N7 --> N8
  M3 --> T1
  M4 --> T1
  T1 --> T2
  N5 --> T3
  M1 --> T3
  T3 --> T4
  N2 --> T4
  T1 --> T5
  T4 --> T6
  T2 --> T6
  T5 --> T6
  N2 --> T6
  T4 --> G1
  G1 --> G2
  D1 --> D2
  T2 --> D2
  G2 --> D2
  G1 --> G3
  G1 --> G4
  N5 --> G4
  G2 --> G5
  G2 --> G6
  L7 --> G6
  T4 --> F1
  T4 --> F2
  G2 --> F3
  T5 --> F3
  T4 --> F4
  N4 --> F4
  G3 --> F5
  F1 --> F5
  T4 --> F6
  G2 --> F6
  F1 --> F7
  F3 --> F7
  G5 --> F8
  G6 --> F8
```

The implementer should check this graph is acyclic with a ten-line script
before building the map (it is: every arrow points from an earlier row of the
table to a later one, except the cross-links into the existing site).

## Four routes

Routes are stored as data (see the track file in `01-site-features.md`) and
drawn on the map as a highlighted trail with "next" and "previous" buttons on
each page while a route is active.

### Route 1: depth-first to a working GPT (18 pages, about 5.5 hours of reading)

For the reader who wants the shortest honest path to "I built a transformer
and understand every line". It is exactly the set of ancestors of T6.

```text
M0 → M1 → M2 → M3 → M4 → M5 → L1 → L2 → L3 → N1 → N2 → N5 → T1 → T2 → T3 → T4 → T5 → T6
```

Doing every "Build it by hand" section on this route means the reader has
written, by the end, a NumPy toolkit, gradient descent, logistic regression,
a neural network with backpropagation, word vectors, a tokenizer, attention,
a transformer block and a GPT.

Then continue with G1 and G2 to see how that toy becomes ChatGPT-class
software (two more pages).

### Route 2: breadth-first (all 47 pages, about 15 hours)

Section by section in sidebar order. Each section finishes one layer of the
field before the next begins, which is how a university course would run. The
search section (S1 to S3) can be read first, last, or skipped.

```text
M0..M5 → S1..S3 → L1, L2, D1, L3..L7 → N1..N9 → T1..T6 → G1, G2, D2, G3..G6 → F1..F8
```

### Route 3: practitioner (13 pages, about 3.5 hours)

For the engineer who uses LLM APIs today and wants a correct mental model
without the calculus or the code. It skips M0 for that reason. Each page on this route is readable with M1, M3 and M4 only;
where a page leans on something skipped, a one-line "all you need from X" box
covers it (the implementer writes these boxes from the skipped page's summary).

```text
M1 → M3 → M4 → T1 → T2 → T5 → G1 → G2 → G4 → G5 → G6 → F3 → F8
```

### Route 4: side quests (pick any)

Self-contained branches for curiosity or interview preparation.

| Quest | Pages | Why take it |
| --- | --- | --- |
| Classical AI | S1 → S2 → S3 | Search and constraint solving still run route planners, schedulers, compilers and game engines, and tree search is back inside reasoning models. |
| The tabular toolbox | L4, L5, L6, L7 | Most business data is tables. Forests and boosted trees still beat neural networks there. |
| Vision | N3 → N4 → F4 | From convolutions to image tokens to models that see. |
| Generating images | N3 → N9 → F4 | Two networks in competition, why that was hard to train, and how diffusion took over. |
| Under the hood | F1 → F2 → F5 | Why a 2026 model is fast and affordable to serve. |
| Sequence models before attention | N6 → N7 → N8 → T3 | Recurrent networks, LSTM and GRU, encoder-decoder, and the bottleneck that attention removed. |
| Working with data | D1 → L7 → D2 | Cleaning, splitting and preparing data for tables and for text, and how to test honestly. |

## How the map should behave

- The track index (`/ai/`) shows the whole graph. Columns are the seven
  sections left to right (search sits below maths, since nothing depends on
  it). Each node is a card with title, level and time.
- Clicking a node opens the page. Hovering (or focusing) a node highlights
  everything it needs, back to the roots, and dims the rest.
- A route picker switches between the four routes. The active route is drawn
  in the `path` colour and numbered.
- Visited pages turn `done` (teal). "Visited" means the reader reached the
  "Check yourself" section, stored in `localStorage` only.
- A node is marked "ready" when all its prerequisites are visited. The map
  suggests the three ready nodes with the most descendants as "good next
  steps", which gives breadth-first readers a natural frontier.
- Every page shows a one-line strip above the title: what it builds on, where
  it sits, and what it unlocks. On a phone the map collapses to this strip
  plus a section-by-section list.

## Section index pages

Each section's `index.md` gets one or two paragraphs. Drafts:

**`/ai/`** — This track takes you from the maths behind machine learning to
how a large language model works and where the field stands in December 2026.
It is a map, not a corridor: follow the shortest route to building your own
GPT, read section by section, or jump to what you need and let each page tell
you what it builds on. Every page has pseudocode, something to play with, a
step-by-step build of the idea in code that you type yourself, and the
complete Python program.

**`/ai/math/`** — Start with the NumPy page if you plan to write the code:
it covers every NumPy feature the track uses. Then four ideas carry almost
all of machine learning: a vector
holds a thing as numbers, a gradient says which way to change those numbers, a
probability says how sure a prediction is, and cross-entropy scores how wrong
it was. The last page puts them to work. If you remember school maths, skim;
each page is fifteen minutes.

**`/ai/search/`** — Before machines learned from data, AI meant searching
through possibilities without drowning in them. These three pages are
independent of the rest of the track. Read them for the ideas (heuristics,
pruning, adversaries) and because the same tree search now runs inside
reasoning models.

**`/ai/ml/`** — The shift that defines the field: stop writing rules, fit a
function to examples. Start with "Learning from data", which sets up the
vocabulary every later page uses. Linear then logistic regression are on the
main line to neural networks. "Preparing data" shows how a messy table
becomes something a model can use, and the other four pages are tools you
will use on real tables of data.

**`/ai/neural-networks/`** — A neural network is logistic regression stacked
on itself, plus one algorithm, backpropagation, that makes the stack
trainable. Read the first three pages in order. Embeddings give words their
vectors, and the three recurrent pages (a network with a memory, LSTM and
GRU, sequence to sequence) set up the problem that attention solves. The
last page, on generative adversarial networks, stands alone: read it for the
first method that generated convincing images and for the idea of a learned
loss.

**`/ai/transformers/`** — The architecture behind every large language model.
The first two pages say what is being predicted and in what units; attention
and the transformer say how; sampling says how a prediction becomes text. The
last page puts it all in one program you can run.

**`/ai/llms/`** — The same network, made a thousand times larger and trained
on the internet, turned out to do things nobody trained it to do. These pages
follow that story through GPT-3, then cover what turns a raw model into
something useful: instruction tuning, the data behind it, adaptation,
retrieval, tools and honest evaluation.

**`/ai/frontier/`** — Where things stand in December 2026. These pages date
quickly, so each one separates the idea, which will last, from the scoreboard,
which will not, and says when it was last checked.
