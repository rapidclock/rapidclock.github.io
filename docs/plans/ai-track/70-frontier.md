# Section 7: the frontier, December 2026

Eight pages on where the field is now. Six are `concept` pages built around a
durable mechanism; two (F7, F8) are `survey` pages.

Rules for this section:

- **Teach the mechanism, date the scoreboard.** The explanation of how a
  mixture-of-experts layer routes tokens will hold for years. Which model has
  how many experts will not. Perishable facts go in "As of December 2026"
  boxes (delimited here by `callout-dated` comments), and every page carries
  `as_of: 2026-12`.
- **Say how sure we are.** Labs publish little about architecture. Where a
  claim comes from a vendor page, say so. Where it comes from reporting or
  third-party analysis, say "reported".
- **Re-verify before publishing.** The implementer must re-check every dated
  box against primary sources on the day of writing. The sources used for
  this plan are in `90-research-notes-2026.md`.

---

## F1. The modern transformer stack

| Field | Value |
| --- | --- |
| URL | `/ai/frontier/modern-transformer-stack/` |
| Level, time | Advanced, 20 min |
| Builds on | T4 |
| Leads to | F5, F7 |
| Program | `code/f1_modern_stack.py` |
| Visual | `kv-cache` (tier 1) |
| Papers | `su-2021`, `dao-2022` |
| Description | A 2026 model is recognisably the 2017 transformer, with half a dozen parts swapped. See what changed, why, and the two engineering ideas, the KV cache and prompt caching, that make long conversations affordable. |

### The problem

The transformer of page T4 is the 2017 design. Run it as written with a
million-token context and it fails on three counts: learned position vectors
do not exist beyond the trained length, generation recomputes the whole
context for every new token, and attention's memory grows with the square of
the length. Each has a standard fix.

### Building the idea

**Step 1: the block, then and now.** Same skeleton: attention, MLP, residual
stream. The swapped parts:

| Part | 2017 | Now | Why |
| --- | --- | --- | --- |
| Where normalisation goes | After each sub-layer | Before it ("pre-norm") | Keeps the residual stream a clean sum; deep stacks train stably. |
| Normalisation | LayerNorm | RMSNorm | Drops the mean subtraction; cheaper, works as well. |
| Position | Added sine waves or learned vectors | Rotary (RoPE) | Encodes relative distance; extends to longer contexts. |
| MLP activation | ReLU | SwiGLU or GELU | Smoother; small consistent gains. |
| Attention heads | Each has its own keys and values | Groups of heads share them (GQA) | Shrinks the KV cache several-fold. |
| MLP | One dense network | Often a mixture of experts | Page F2. |

**Step 2: rotary positions.** Instead of adding a position vector to the
token, *rotate* each pair of numbers in the query and key by an angle
proportional to the token's position. When a query at position 5 meets a key
at position 3, the rotations partly cancel and what is left depends only on
the difference, 2. The program checks it: positions (5, 3) and (105, 103)
give the identical score, and (5, 1) gives a different one. The model learns
"two tokens back" once, and it applies anywhere in the context.

**Step 3: the KV cache.** During generation, the keys and values of earlier
tokens never change, because of the causal mask (T3). So compute them once
and keep them. Each new token then needs only its own query compared with
the stored keys. In the program, generating 1,000 tokens takes 334 million
comparisons without a cache and 500,000 with it. Every serving system does
this. The price is memory: the cache holds a key and a value vector for
every token, layer and head group, which for long contexts exceeds the size
of the model's weights. This is why GQA matters and why long contexts cost
more.

**Step 4: prompt caching.** The same idea across requests. If a thousand
users share the same long system prompt, or one agent re-sends a growing
conversation, the provider stores the KV cache for the shared prefix and
bills the cached part at a fraction of the normal price. Practical
consequence: put stable content first in your prompt and variable content
last.

**Step 5: making attention fit.** The attention matrix for `n` tokens has
`n²` entries. FlashAttention (2022) computes exactly the same result in
blocks sized to fit the GPU's fast memory, never storing the full matrix,
for a several-fold speed-up. It is in every framework. Exact attention over
a million tokens is now ordinary; the limit is cost.

**Step 6: long context is not long memory.** A million-token window lets a
model read a codebase or several books in one call. Models still use the
middle of a long context less reliably than its ends, cost scales with
length, and nothing persists between calls. Agents therefore manage context
actively (G5) instead of filling it.

### Pseudocode

```text
generate_with_cache(prompt):
    cache = empty                          # keys and values per layer
    for each token in prompt, then each generated token:
        x = embed(token)
        for each layer:
            q, k, v = project(x); rotate q and k by this token's position
            append k, v to cache[layer]
            x = x + attend(q, cache[layer].keys, cache[layer].values)
            x = x + mlp(x)
        next = sample(unembed(x))
```

### The papers

`su-2021`, "RoFormer: Enhanced Transformer with Rotary Position Embedding".

- **The idea.** Encode position by rotating query and key vectors so their
  dot product depends on relative position.
- **What to read.** Section 3.2 and figure 1.
- **What it changed.** RoPE is the position method in nearly every current
  LLM.

`dao-2022`, "FlashAttention: Fast and Memory-Efficient Exact Attention with
IO-Awareness".

- **The idea.** The bottleneck is moving data to and from GPU memory, not
  arithmetic. Reorder the computation into tiles that stay in fast memory.
- **What to read.** Sections 1 and 3.1.
- **What it changed.** Long contexts became practical without approximating
  attention.

### Try it yourself: `kv-cache`

Stage 720×400, two modes.

- **KV cache.** A triangular grid: row *t* is generation step *t*, and each
  cell is one query-key comparison. Field: cache off or on. Frames step
  through token generation. With the cache off, each step recomputes its
  whole triangle (rose) and a counter climbs quadratically. With it on, old
  cells are teal ("stored") and only the new row is computed (amber). Panels:
  comparisons so far, cache size in entries. Field: sequence length (`range`
  4 to 24). A "Shared prefix" toggle marks the first rows as a cached prompt
  shared by two requests.
- **Rotary positions.** Two arrows (a query and a key) on a circle. Sliders
  set the two positions. Each arrow is rotated by its position times a
  frequency. A panel shows their dot product. Moving both sliders by the same
  amount turns both arrows together and the dot product does not change.

Things to try: compare the counters at length 24 with the cache on and off;
slide both positions together, then one alone.

### Build it by hand

The full section is written out in
[build-by-hand/f1-modern-stack.md](build-by-hand/f1-modern-stack.md) and goes
on the page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** rotary position embeddings in eight lines with a
  test of their defining property, and a count that shows why every LLM keeps
  a cache while it generates.
- **Before starting:** T4. [NumPy for this track](build-by-hand/m0-numpy.md),
  build 2.
- **The builds:**
  1. Rotate vectors by their position
  2. Test the property that matters
  3. Count the work of generating
- **Check it:** the program's full output, then one deliberate bug
  (`out[1::2] = x[0::2] * np.sin(angle) + x[1::2] * np.cos(angle)` becomes
  `out[1::2] = x[0::2] * np.sin(angle) - x[1::2] * np.cos(angle)`) with the
  output it really produces.
- **Take it further:** 4 exercises.

### In code

`f1_modern_stack.py`: the RoPE identity check, then comparison counts for
100 and 1,000 tokens (67 times and 667 times fewer with a cache).

### Where it shows up

- **Every serving stack:** vLLM, llama.cpp, TensorRT-LLM and the providers'
  own systems are built around the KV cache.
- **API pricing:** cached input tokens are billed far below fresh ones.
- **Open model code:** Llama, Qwen, DeepSeek and Mistral releases use
  pre-norm, RMSNorm, RoPE, SwiGLU and GQA.

### Limits

- The cache trades memory for time; memory, not arithmetic, bounds how many
  long conversations a GPU can serve at once.
- A model trained on contexts up to some length degrades beyond it, whatever
  the position scheme.
- Cost per request still grows with context length.

<!-- callout-dated -->

**As of December 2026.** Context windows of about one million tokens are
standard on flagship models (stated on vendor pages for Gemini 4 Neon;
reported for others). Cached input is typically priced at 2% to 10% of fresh
input.

<!-- /callout-dated -->

### Check yourself

- *Why can keys and values of earlier tokens be reused during generation?*
  With a causal mask, earlier positions never see later ones, so their
  vectors do not change when a token is appended.
- *What does the KV cache cost?* Memory proportional to context length times
  layers times key-value width.
- *What property does RoPE give attention scores?* They depend on the
  distance between two tokens, not on their absolute positions.
- *Why put the stable part of a prompt first?* Caches match on prefixes. A
  change early in the prompt invalidates everything after it.

---

## F2. Mixture of experts

| Field | Value |
| --- | --- |
| URL | `/ai/frontier/mixture-of-experts/` |
| Level, time | Advanced, 15 min |
| Builds on | T4 |
| Leads to | F5 |
| Program | `code/f2_moe.py` |
| Visual | `moe-router` (tier 1) |
| Papers | `jacobs-1991`, `shazeer-2017`, `fedus-2021`, `deepseek-2024` |
| Description | How a model can hold a trillion parameters and use only a few percent of them for each token. A router sends every token to a handful of specialist networks. See the routing, the balancing problem, and what it means for cost. |

### The problem

Capability has tracked parameter count, and so has cost: in a standard
("dense") transformer every parameter is used for every token. Doubling the
model doubles the arithmetic per token. You want the knowledge capacity of a
huge model at the running cost of a small one.

### Building the idea

**Step 1: not every token needs everything.** A token inside Python code and
a token inside a French poem plausibly need different processing. In a dense
model the same MLP (T4) handles both.

**Step 2: replace one MLP with many, and a router.** In each block, in place
of the single feed-forward network, put `N` smaller ones, the **experts**,
and a tiny **router**: one matrix that turns the token's vector into `N`
scores. Attention stays as it is.

**Step 3: use only the top few.** For each token, keep the `k` highest
scoring experts (say 2 of 8, or 8 of 256), run only those, and add their
outputs weighted by the softmax of their scores. The other experts do no
work for this token. In the program, 8 experts with top-2 routing store
16,384 expert parameters and use 4,096 per token: 25%.

**Step 4: total versus active.** That gives two sizes. **Total** parameters
determine how much the model can know and how much memory it needs.
**Active** parameters per token determine the arithmetic, and so roughly the
speed and cost. Model names now state both: "235B-A22B" means 235 billion
total, 22 billion active.

**Step 5: the balancing problem.** Left alone, the router favours a few
experts early in training; those get more gradient, improve, and are
favoured more, while the rest never learn (**collapse**). Two fixes are in
use. An extra loss term that penalises uneven traffic (Switch Transformer).
Or, with no extra loss, a per-expert bias on the routing score that is
nudged up for underused experts and down for overused ones after each batch
(DeepSeek-V3). The program's untrained router already spreads traffic within
a factor of 1.4; trained routers need the help.

**Step 6: design choices.** Many small experts give finer-grained
combinations than a few large ones. Some designs add **shared experts** that
every token passes through, to hold common knowledge so the routed experts
can specialise.

**Step 7: what experts learn.** Do not expect a "history expert". Studies
find routing follows syntax and token-level patterns more than human topics.
The useful mental model is a learned hash of the token's context into a
subset of parameters, not a committee of specialists.

**Step 8: what it costs to serve.** All experts must sit in memory, since
any token may need any of them. Across many GPUs, each token's vector must
travel to wherever its experts live and back. And tokens in one batch take
different paths, which makes batching harder. MoE is cheap in arithmetic and
demanding in memory and networking.

### Pseudocode

```text
moe_layer(token):
    scores = token · router                 # one score per expert
    chosen = the k experts with the highest scores
    weights = softmax(scores of chosen)
    return sum over chosen of weights[e] * expert[e](token)

# during training, keep traffic even
after each batch:
    for each expert:
        if it received more than its share: lower its routing bias
        else: raise it
```

### The papers

`jacobs-1991`, "Adaptive Mixtures of Local Experts".

- **The idea.** Several networks and a gating network trained together, so
  that each network specialises on part of the input space. The original
  formulation; Hinton is an author.

`shazeer-2017`, "Outrageously Large Neural Networks: The Sparsely-Gated
Mixture-of-Experts Layer".

- **The idea.** Make the gate **sparse**: evaluate only the top-k experts per
  example, so thousands of experts cost about as much as a few. Introduced
  noisy top-k gating and a load-balancing loss.
- **What to read.** Sections 1 and 2.

`fedus-2021`, "Switch Transformers: Scaling to Trillion Parameter Models
with Simple and Efficient Sparsity".

- **The idea.** Put the experts in the transformer's feed-forward layer and
  route each token to a single expert. Showed sparse models beat dense ones
  at equal compute.
- **What to read.** Section 2 and figure 2.

`deepseek-2024`, "DeepSeek-V3 Technical Report".

- **The idea.** A modern open recipe at scale: 256 routed experts plus one
  shared expert per layer, 8 active, 671 billion total parameters with 37
  billion active, and load balancing without an auxiliary loss.
- **What to read.** Section 2.1.
- **What it changed.** With Mixtral (2023) it made MoE the default for large
  open-weight models.

### Try it yourself: `moe-router`

Stage 760×420. Left: a queue of tokens (short words from a mixed sentence of
prose, code and numbers). Centre: the router. Right: `N` expert boxes in a
grid, each with a load bar underneath.

- Frames: a token moves to the router; `bars` of its `N` scores appear; the
  top `k` are highlighted; lines are drawn to those experts, which light
  amber while the rest stay muted; their outputs merge and the token moves
  on. Load bars accumulate.
- Fields: number of experts (4, 8, 16, 64), top-k (`range` 1 to 8), balancing
  (None, Bias adjustment), shared expert (off, on).
- With balancing "None", the module simulates the rich-get-richer feedback
  (seeded): over 60 tokens two experts take most of the traffic and others
  turn `ghost`. With "Bias adjustment" the bars even out.
- Panels: total expert parameters, active per token, the ratio, busiest
  against quietest expert.

Things to try: hold top-k at 2 and raise experts from 8 to 64, watching the
active ratio fall while per-token cost stays fixed; turn balancing off; turn
on the shared expert and see every token pass through it.

### Build it by hand

The full section is written out in
[build-by-hand/f2-mixture-of-experts.md](build-by-hand/f2-mixture-of-experts.md)
and goes on the page as it stands, between "Try it yourself" and "In code".
Every code fragment in it is cut from this page's program.

- **The reader ends with:** a mixture-of-experts layer with a router and eight
  small networks, and measurements of the two things that matter about it: how
  little of it runs per token, and how unevenly the work is shared.
- **Before starting:** T4. [NumPy for this track](build-by-hand/m0-numpy.md),
  builds 6 and 8.
- **The builds:**
  1. Many small networks and a router
  2. Route each token
  3. Stored versus used
  4. Who gets the traffic?
  5. Real shapes
- **Check it:** the program's full output, then one deliberate bug
  (`d, n_experts, top_k = 16, 8, 2` becomes `d, n_experts, top_k = 16, 8, 8`)
  with the output it really produces.
- **Take it further:** 4 exercises.

### In code

`f2_moe.py`: a 20-line MoE layer; stored against active parameters; the
traffic share per expert; and three published shapes.

### Where it shows up

<!-- callout-dated -->

**As of December 2026.** MoE is the norm for large open-weight models:
roughly 70% of open-weight releases above 50 billion total parameters in
2025 and 2026 use it (third-party analysis), with sparsity commonly between
10 and 30 times.

| Model | Total | Active | Experts (routed, active) |
| --- | --- | --- | --- |
| Mixtral 8x7B (2023) | 46.7B | 12.9B | 8, 2 |
| DeepSeek-V3 (2024) | 671B | 37B | 256, 8, plus 1 shared |
| Qwen3-235B-A22B (2025) | 235B | 22B | 128, 8 |
| Kimi K2 (2025) | about 1T | about 32B | 384, 8, plus 1 shared |
| Llama 4 Maverick (2025) | about 400B | about 17B | not confirmed here |

Later releases (DeepSeek V4 and V4.1, Qwen4, GLM-5.x, Kimi K3) continue the
pattern; check their model cards for exact shapes before publishing. Closed
frontier models do not disclose their architecture; MoE use there is widely
assumed and unconfirmed.

<!-- /callout-dated -->

### Limits

- Memory follows total parameters: a 671B model needs memory for 671B even
  though each token touches 37B. Poor fit for a single small device.
- Communication between GPUs can dominate serving time.
- Training is more delicate (routing collapse, instability).
- Harder to fine-tune and to quantise uniformly than a dense model.

### Check yourself

- *A model is labelled 235B-A22B. What do the two numbers mean, and which
  one sets the memory requirement?* 235 billion total parameters, 22 billion
  used per token. Memory follows the total.
- *Why does routing collapse happen?* An expert that gets slightly more
  traffic gets more gradient, improves, and attracts still more traffic.
- *Which part of the transformer block does MoE replace?* The feed-forward
  (MLP) part. Attention stays dense.
- *Why are many small experts preferred to a few large ones?* More possible
  combinations of experts per token for the same active budget, so
  finer-grained specialisation.

---

## F3. Reasoning models

| Field | Value |
| --- | --- |
| URL | `/ai/frontier/reasoning-models/` |
| Level, time | Advanced, 20 min |
| Builds on | G2, T5 |
| Leads to | F7 |
| Program | `code/f3_test_time_compute.py` |
| Visual | `test-time-compute` (tier 1) |
| Papers | `wei-2022`, `wang-2022`, `guo-2025` |
| Description | A transformer does a fixed amount of computation per token. Hard problems need more. Reasoning models get it by writing out intermediate steps before answering, and are trained to do that well. Learn the mechanism and the new dial it gives you: how long to think. |

### The problem

Ask "what is 17 × 24?" and a model must emit the first digit of the answer
after one pass through its layers. There is no scratch paper: the depth of
the network bounds how much it can compute before committing to a token
(T4). People do not answer that way. We work through steps.

### Building the idea

**Step 1: tokens are the scratch paper.** Each generated token is fed back
as input (T1). So if the model writes "17 × 24 = 17 × 20 + 17 × 4 = 340 + 68
= 408", each step is computed with the earlier steps in view. Writing
intermediate text turns a fixed-depth network into one that can compute for
as long as it keeps writing.

**Step 2: chain-of-thought prompting (2022).** Simply showing worked
examples in the prompt, or adding "let's think step by step", raised
accuracy on maths word problems dramatically for large models. Nothing was
retrained. The ability was latent.

**Step 3: more attempts, then vote.** Sample several independent chains (T5)
and take the most common final answer: **self-consistency**. The program
computes the effect. If one attempt is right 60% of the time, the majority
of 15 is right 79% of the time, and of 41, 90%. If one attempt is right 45%
of the time, voting makes it *worse*. Extra compute amplifies whatever edge
the model has; it does not create one.

**Step 4: train for it.** From late 2024 (OpenAI's o1, then DeepSeek-R1 and
every major lab), models were trained specifically to reason. The recipe is
the reinforcement learning of page G2 with a different reward: give the
model problems whose answers can be checked automatically (maths, code with
tests, puzzles), let it generate long chains of reasoning, and reinforce the
chains that end in correct answers. The model learns habits no one wrote
down: try an approach, check it, notice a contradiction, backtrack.

**Step 5: thinking tokens.** A reasoning model's output has two parts: a
block of **thinking** tokens, then the answer. Thinking tokens are generated
and billed like any others, and may be hidden or summarised. A response
that took 30 seconds and 8,000 tokens to produce a one-line answer did
exactly that.

**Step 6: effort is a parameter.** Because reasoning is just more
generation, you can choose how much. APIs expose it as an effort or thinking
level. Low effort is fast and cheap; high effort is slower, costlier and
better on hard problems, with diminishing returns. Choosing it per task is a
real engineering decision: most requests do not need it.

**Step 7: this is search.** Trying several lines, evaluating them and
keeping the promising ones is the tree search of section 2 (S3), with a
learned policy proposing steps and the model's own judgement, or an external
checker, as the evaluation. Systems that reached gold-medal level at the
International Mathematical Olympiad in 2025 combine exactly these parts:
long reasoning, many attempts, verification.

**Step 8: is the written reasoning the real reasoning?** Not reliably.
Studies find chains that omit the factor that actually decided the answer.
Still, visible reasoning is one of the few windows into what a model is
doing, and labs monitor it for signs of deception or misbehaviour. That
makes a newer development double-edged: letting models do some reasoning in
their hidden vectors instead of in text (**latent reasoning**, F7) is
efficient and harder to inspect.

### Pseudocode

```text
answer_with_reasoning(question, effort):
    thinking = generate(question, budget = tokens allowed at this effort)
    return generate(question + thinking)       # the answer, conditioned on the thinking

self_consistency(question, n):
    answers = [final answer of answer_with_reasoning(question) for n samples]
    return the most common answer

# training
for each problem with a checkable answer:
    chain, answer = model.generate(problem)
    reward = 1 if check(answer) else 0
    reinforce the chain in proportion to reward
```

### The papers

`wei-2022`, "Chain-of-Thought Prompting Elicits Reasoning in Large Language
Models".

- **The problem they had.** Large models failed multi-step arithmetic and
  logic problems that seemed within their knowledge.
- **The idea.** Put worked solutions, with their intermediate steps, in the
  few-shot examples. The model then writes its own steps before answering.
- **What to read.** Sections 1 and 2 and figure 1.
- **What it changed.** It showed that reasoning ability scales with model
  size and can be elicited, the starting point for reasoning models.

`wang-2022`, "Self-Consistency Improves Chain of Thought Reasoning in
Language Models".

- **The idea.** Sample diverse reasoning paths and take a majority vote over
  final answers.
- **What to read.** Section 2 and figure 1.

`guo-2025`, "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via
Reinforcement Learning".

- **The idea.** The first detailed public account of training a reasoning
  model: reinforcement learning on verifiable tasks makes long, self-checking
  reasoning emerge, even with no human reasoning examples (the R1-Zero
  variant).
- **What to read.** Sections 2.2 and 2.3; the example of the model's
  "aha moment" mid-reasoning.
- **What it changed.** With open weights and a published recipe, it made
  reasoning training reproducible outside the largest labs.

### Try it yourself: `test-time-compute`

Stage 760×420, two modes.

- **Vote.** A tree: the question at the root, `n` sampled reasoning chains as
  branches, each ending in an answer chip (correct teal, incorrect rose,
  seeded draws with per-chain accuracy `p`). The chips fall into a tally and
  the majority is declared. Fields: `p` (`range` 0.3 to 0.9, live), `n`
  (`range` 1 to 41, odd, live). A side plot shows accuracy against `n` for
  the current `p` (from the program's formula) with a dot at the current
  `n`, and a cost line rising linearly.
- **Effort.** One worked problem (a short word problem) shown at three
  effort levels with fixed, pre-written transcripts: low (answers at once,
  wrongly), medium (a few steps, correct), high (steps, a check, a
  correction, correct). The thinking tokens appear as chips with a running
  count; panels show tokens, relative cost and relative latency.

Things to try: set `p` to 0.45 and raise `n`; find how many samples take
`p = 0.6` above 90%; compare the cost of low and high effort for the same
final answer.

### Getting the data ready

- **Problems with checkable answers.** Reasoning models are trained with reinforcement learning on tasks where a program can verify the result: a maths answer, code that must pass tests, a puzzle with one solution. Such a signal is called a **verifiable reward**, and collecting problems that have one is the data work of this area.
- **Graded difficulty.** Problems the model always solves, or never solves, teach nothing. Sets are built to sit near the edge of what the model can do and are refreshed as it improves.
- **Tests that cannot be gamed.** If the checker can be satisfied without solving the problem, the model will find that route. The checker is part of the dataset and needs the same review.

### Build it by hand

The full section is written out in
[build-by-hand/f3-test-time-compute.md](build-by-hand/f3-test-time-compute.md)
and goes on the page as it stands, between "Try it yourself" and "In code".
Every code fragment in it is cut from this page's program.

- **The reader ends with:** the arithmetic of "thinking longer" as majority
  voting, in one function, showing when extra compute buys accuracy and when
  it makes things worse.
- **Before starting:** M3. Uses only Python's standard library.
- **The builds:**
  1. The chance that the majority is right
  2. Three models, four budgets
  3. Count the cost
- **Check it:** the program's full output, then one deliberate bug
  (`for k in range(n // 2 + 1, n + 1)` becomes
  `for k in range(n // 2, n + 1)`) with the output it really produces.
- **Take it further:** 4 exercises.

### In code

`f3_test_time_compute.py`: the majority-vote table for three per-attempt
accuracies.

### Where it shows up

- **Every flagship model** has reasoning built in with a selectable effort
  level.
- **Coding agents** plan, test and revise using it.
- **Mathematics and science:** competition-level problem solving, proof
  search with formal verifiers, and reported progress on open problems.

<!-- callout-dated -->

**As of December 2026.** Vendors expose three to five effort or thinking
levels (Gemini 4 Neon documents four, with "high" the default). Reasoning
traces are typically summarised, not shown in full. Several models reported
to use some latent reasoning shipped in 2026 (see F7).

<!-- /callout-dated -->

### Limits

- Cost and latency grow with effort; returns diminish.
- More thinking does not supply missing knowledge. It helps with problems
  that can be worked out, not with facts the model never learned.
- Visible reasoning is not a guaranteed account of the computation.
- Models can reason their way to confident wrong answers, and can overthink
  easy questions.

### Check yourself

- *Why does writing out steps help a transformer?* Each written token
  becomes input to later computation, so the model is no longer limited to
  what its fixed number of layers can do in one pass.
- *One attempt is right 45% of the time. Does majority voting help?* No. It
  makes the result worse: voting amplifies the more common outcome, which
  here is a wrong one.
- *How is a reasoning model's training different from instruction tuning?*
  The reward comes from automatically checking final answers on verifiable
  problems, which reinforces whatever reasoning led there.
- *When should you choose low effort?* For simple lookups, formatting and
  routine requests, where extra thinking adds cost and delay and no accuracy.

---

## F4. Multimodal models

| Field | Value |
| --- | --- |
| URL | `/ai/frontier/multimodal-models/` |
| Level, time | Advanced, 20 min |
| Builds on | T4, N4 |
| Leads to | F8 |
| Program | `code/f4_multimodal.py` |
| Visual | `patches-and-clip` (tier 1) |
| Papers | `dosovitskiy-2020`, `radford-2021`, `ho-2020` |
| Description | The transformer does not care what its tokens stand for. Cut an image into patches, or audio into frames, and the same architecture reads them. See how images become tokens, how text and images learn a shared space, and how diffusion generates pictures. |

### The problem

Language models read and write token sequences. The world also contains
screenshots, diagrams, speech and video. Building a separate system for each
and bolting them together loses information: transcribe speech and the tone
of voice is gone; caption an image and the layout is gone.

### Building the idea

**Step 1: an image as a sequence.** Cut a 224×224 image into 16×16 squares.
That is 196 **patches**. Flatten each to a vector (768 numbers), apply one
linear layer, add position information. You now have 196 token vectors, and
an ordinary transformer can process them. This is the **Vision Transformer**
(ViT, 2020). No convolutions (N4), no built-in assumptions about locality:
with enough data, attention learns them, and overtakes CNNs.

**Step 2: connecting images to words: CLIP.** Take 400 million images with
their captions from the web. Train an image encoder and a text encoder so
that each image's vector is close to its own caption's vector and far from
the other captions in the batch. The loss is cross-entropy over the
similarity matrix (M4): the correct pairing sits on the diagonal. In the
program the loss is 2.89 for an untrained encoder and 0.00 when pairs are
aligned. The result is a shared embedding space (N5) for images and text.
You can then classify an image with no training: compare it with the text
"a photo of a dog", "a photo of a cat", and pick the closest.

**Step 3: giving a language model eyes.** Take a pretrained image encoder.
Pass its patch vectors through a small projection so they have the same size
as the language model's token embeddings. Insert them into the token
sequence alongside the text. Train on image-and-text data. The language
model now attends over image patches as if they were unusual words. Every
"vision-language model" is some version of this.

**Step 4: natively multimodal.** Current models go further and are trained
from the start on interleaved text, images, audio and video, with every
modality mapped to tokens. Audio is tokenised by a neural codec into a few
dozen tokens per second. Output can be tokens of any type: the model can
answer in speech, with prosody, without a separate text-to-speech stage, and
respond while still listening.

**Step 5: generating images: diffusion.** A different idea. Take a training
image and add a little random noise; repeat until nothing is left but
static. Train a network to *undo one step*: given a noisy image and how
noisy it is, predict the noise. To generate, start from pure static and
apply the network repeatedly; an image emerges. Conditioning on a text
embedding steers what emerges. Diffusion models produce the whole image at
once and refine it, where a language model commits to one token at a time.
The same principle generates video and audio, and has been applied to text
(F7). Before diffusion, image generation was led by generative adversarial
networks (N9). Their adversarial loss is still used around diffusion models:
to train the autoencoder that compresses images for them, and to distil a
slow diffusion model into one that needs only a few steps.

**Step 6: two routes to pixels.** Image generation today is done by
diffusion models, by autoregressive models emitting image tokens inside a
multimodal LLM, or by hybrids. The trend is towards one model that both
understands and produces images, so it can edit precisely and keep text in
images correct.

**Step 7: from video to worlds.** A model that predicts the next frames of
video given actions is a learned simulator, a **world model**. Interactive
versions generate explorable environments in real time. Their use is
training and evaluating robots and agents in imagination (F7 returns to
this).

**Step 8: why it matters to an engineer.** Screenshots are input, so agents
can operate any user interface (G5). PDFs, charts and whiteboards are
readable as they are. Voice interfaces are one model, not a pipeline. And
image and video inputs are large: an image is hundreds to thousands of
tokens, video far more, with the cost that implies.

### Pseudocode

```text
image_to_tokens(image, patch_size):
    patches = cut image into patch_size × patch_size squares
    return [linear(flatten(p)) + position(p) for p in patches]

clip_loss(images, captions):
    I = normalise(image_encoder(images))
    T = normalise(text_encoder(captions))
    similarity = I · transpose(T) / temperature
    return cross_entropy(rows of similarity, diagonal)
         + cross_entropy(columns of similarity, diagonal)

diffusion_sample(text):
    x = pure noise
    for step from many down to 1:
        predicted_noise = network(x, step, embed(text))
        x = x with a little of predicted_noise removed
    return x
```

### The papers

`dosovitskiy-2020`, "An Image is Worth 16x16 Words: Transformers for Image
Recognition at Scale".

- **The idea.** Apply a standard transformer directly to a sequence of image
  patches. With large-scale pretraining it matches or beats the best CNNs.
- **What to read.** Section 3.1 and figure 1.
- **What it changed.** One architecture for language and vision, which made
  multimodal models straightforward.

`radford-2021`, "Learning Transferable Visual Models From Natural Language
Supervision" (CLIP).

- **The problem they had.** Vision models learned a fixed list of labelled
  categories and transferred poorly.
- **The idea.** Learn from 400 million image-caption pairs by contrastive
  training of two encoders. Language becomes the label space, so any category
  you can describe can be recognised without new training.
- **What to read.** Section 2 and figure 1; figure 3 is the whole method in
  seven lines of pseudocode.
- **What it changed.** Zero-shot vision, the image encoders inside most
  vision-language models, and the text conditioning of image generators.

`ho-2020`, "Denoising Diffusion Probabilistic Models".

- **The idea.** Train a network to reverse a gradual noising process;
  sampling runs it step by step from noise.
- **What to read.** Section 2, algorithms 1 and 2 (six lines each), and the
  samples.
- **What it changed.** It began the diffusion era of image, video and audio
  generation (Stable Diffusion, DALL-E 2 onwards, Sora-class video).

### Try it yourself: `patches-and-clip`

Stage 760×420, three modes.

- **Patches.** A 12×12 pixel-art image (select: cat, house, digit). Frames
  draw grid lines cutting it into 3×3 patches, lift the 16 patches out and
  lay them in a row as tokens, each with a position number. Field: patch size
  (2, 3, 4, 6); panel: number of tokens. Caption relates it to the real
  figure: 224 / 16 squared is 196.
- **Contrastive.** Four small images down the side, four captions along the
  top, a 4×4 similarity matrix of `cell`s. "Train" plays frames in which the
  diagonal brightens and off-diagonal cells darken, with the loss falling
  (values computed by a real small optimisation on 2D embeddings, also drawn
  as points pairing up in a side plot). Then "Classify a new image": a fifth
  image is compared against the four captions and the best match lights up.
- **Denoise.** An 8×8 image. A slider (live) moves from pure noise to the
  clean image through about ten steps, illustrating the reverse process.
  This mode is a labelled illustration (interpolation with seeded noise),
  not a trained model; the caption says so.

Things to try: change patch size and count tokens; shuffle the captions
before training and note the model learns whatever pairing it is given; drag
the denoise slider and find the step where the subject becomes recognisable.

### Getting the data ready

- **Pairs, at scale.** CLIP was trained on 400 million images with the text found next to them on the web. Such captions are noisy: many describe the page, not the picture.
- **Filter the pairs.** Drop pairs with empty or very short text, remove duplicated images, and score each pair with an existing image-text model to discard those that do not match.
- **Rewrite weak captions.** A captioning model can replace "IMG_0042.jpg" with a real description. This kind of synthetic caption is now a standard step.
- **Prepare the images** as in N4 (fixed size, scaled pixel values), then cut into patches.
- **Mind what is in the pictures.** Faces, private documents and copyrighted images need a policy before training, not after.

### Build it by hand

The full section is written out in
[build-by-hand/f4-multimodal.md](build-by-hand/f4-multimodal.md) and goes on
the page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** the two ideas behind models that see: cutting an
  image into tokens, and the loss that pulls an image and its caption
  together.
- **Before starting:** T4 and M4. [NumPy for this
  track](build-by-hand/m0-numpy.md), builds 4, 5 and 6.
- **The builds:**
  1. An image as a sequence of tokens
  2. Count the tokens
  3. Match images to captions
  4. Compare an untrained encoder with an aligned one
- **Check it:** the program's full output, then one deliberate bug
  (`return float(-log_p[idx, idx].mean())` becomes
  `return float(-log_p[idx, idx[::-1]].mean())`) with the output it really
  produces.
- **Take it further:** 4 exercises.

### In code

`f4_multimodal.py`: `patchify` (196 tokens of 768 numbers) and `clip_loss`
on aligned and random pairs.

### Where it shows up

- **Assistants** that read screenshots, documents, charts and handwriting,
  and hold spoken conversations.
- **Computer-use agents** (G5).
- **Search and moderation** with CLIP-style embeddings.
- **Image, video and audio generation.**
- **Robotics:** vision-language-action models map camera input and an
  instruction to motor commands.

<!-- callout-dated -->

**As of December 2026.** Flagship models accept text, images, audio and
video, and real-time voice models are separate product lines at the major
labs. Computer-use accuracy on the OSWorld benchmark is reported near
90% for the strongest model.

<!-- /callout-dated -->

### Limits

- Fine spatial reasoning, counting and reading dense small text remain weaker
  than language ability.
- Visual input is token-hungry and so costly; video especially.
- Images and audio are another channel for prompt injection (text hidden in
  a picture).
- Generated media raises provenance and consent problems that the technology
  does not solve.

### Check yourself

- *How does a Vision Transformer turn an image into transformer input?* It
  cuts the image into fixed-size patches, flattens and linearly projects
  each, and adds position information.
- *In CLIP's training batch, what is the "label" for an image?* Its own
  caption, among all the captions in the batch.
- *How can CLIP classify into categories it was never trained on?* Describe
  each category in text, embed the descriptions, and pick the one closest to
  the image's embedding.
- *What does a diffusion model's network predict at each step?* The noise in
  the current image (equivalently, a slightly cleaner image).

---

## F5. Efficient inference

| Field | Value |
| --- | --- |
| URL | `/ai/frontier/efficient-inference/` |
| Level, time | Advanced, 15 min |
| Builds on | G3, F1 |
| Leads to | F8 |
| Program | `code/f5_quantization.py` |
| Visual | `quantization` (tier 1) |
| Papers | `hinton-2015`, `frantar-2022`, `leviathan-2022`; supporting: `gao-2026` |
| Description | Training a model happens once; running it happens billions of times. Three ideas cut the cost: store weights in fewer bits, train a small model to imitate a large one, and let a fast model draft for a slow one. |

### The problem

A 70-billion-parameter model stored as 32-bit numbers occupies 280 GB.
Generating each token reads all of it. Serving cost is dominated by how much
memory must be held and moved, and the same arithmetic decides whether a
model fits on a laptop or phone at all.

### Building the idea

**Step 1: where the time goes.** Producing one token means multiplying a
vector through every weight matrix. On modern hardware the limit is usually
not the multiplications; it is reading the weights from memory. Smaller
weights are faster as well as cheaper.

**Step 2: quantization.** Weights are trained as 16- or 32-bit floating
point numbers. Store each in fewer bits: pick a small set of allowed values
(256 for 8-bit, 16 for 4-bit), and replace each weight with the nearest one.
The program rounds a weight matrix naively: at 8 bits the layer's output
changes by 0.65%, at 4 bits by 11%, at 2 bits by 55%. Sizes: a 70B model
goes from 280 GB to 140 GB at 16-bit and 35 GB at 4-bit.

**Step 3: smarter rounding.** Naive rounding treats all weights alike. Real
methods pass a little sample data through the model and choose the rounding
that least changes each layer's *output*, compensating one weight's error by
adjusting others (GPTQ), or protecting the weights that matter most for
typical activations (AWQ). With these, 4-bit models lose little measurable
quality, and 4-bit is the common choice for running open models locally.
Activations and the KV cache (F1) can be quantized too.

**Step 4: train for few bits.** Go further and train the model knowing it
will be quantized (quantization-aware training), or train with weights
restricted to −1, 0 and +1 from the start, about 1.58 bits each (BitNet).
These reach lower precision than rounding after the fact, at the cost of a
training run.

**Step 5: distillation.** Train a small **student** model to reproduce a
large **teacher**'s outputs: not only its final answers but its full
probability distributions, which carry more information than the labels ("a
7 that looks a bit like a 1"). The student ends far better than if trained
on the raw data alone. The small, fast tier of every model family is made
this way, at least in part.

**Step 6: speculative decoding.** Checking a guess is cheaper than producing
one, because a transformer can score many positions in a single pass (T4).
So let a small draft model propose the next several tokens, and have the
large model verify them all at once, keeping the longest prefix it agrees
with. The output distribution is exactly the large model's; easy stretches
of text go several times faster.

**Step 7: the serving layer.** Batching many users' requests through the
model together, caching shared prefixes (F1), and routing easy requests to
small models and hard ones to large models. Together with better hardware
these have cut the price of a given level of capability by roughly an order
of magnitude per year.

**Step 8: on-device models.** Models of 1 to 30 billion parameters,
quantized, now run on phones and laptops: private, offline, no per-token
fee. They trail the frontier by a year or two in capability, which is enough
for a great many tasks.

### Pseudocode

```text
quantize(weights, bits):
    levels = 2 ^ bits evenly spaced values across the weights' range
    return each weight replaced by its nearest level     # store only the level index

distill(teacher, student, data):
    for each batch:
        target = teacher's output distribution on batch
        train student to minimise cross-entropy against target

speculative_step(big, small, context, k):
    draft = small generates k tokens after context
    checked = big scores all k positions in one pass
    accept the longest prefix of draft that big agrees with (by a sampling test)
    append it, plus one token from big at the first disagreement
```

### The papers

`hinton-2015`, "Distilling the Knowledge in a Neural Network".

- **The idea.** A small model learns more from a large model's softened
  output probabilities than from hard labels. Introduced "temperature" in
  the sense used on page T5.
- **What to read.** Sections 1 and 2.

`frantar-2022`, "GPTQ: Accurate Post-Training Quantization for Generative
Pre-trained Transformers".

- **The idea.** Quantize one weight at a time and update the remaining
  weights to cancel the error introduced, layer by layer, using a small
  calibration set. Made 3- and 4-bit LLMs usable.
- **What to read.** Sections 1 and 3.

`leviathan-2022`, "Fast Inference from Transformers via Speculative
Decoding".

- **The idea.** Draft with a small model, verify in parallel with the large
  one, with an acceptance rule that provably preserves the large model's
  output distribution.
- **What to read.** Section 2 and algorithm 1.

For the many methods this page names only in passing, the survey `gao-2026`
is the map.

### Try it yourself: `quantization`

Stage 720×400. Top: a histogram of one layer's weights (bell-shaped), with
vertical ticks for the allowed levels. Middle: a number line where a sample
of weights (dots) snap to their nearest tick when quantization is applied
(tweened). Bottom: panels.

- Fields: bits (`range` 1 to 8, live), method (Naive rounding, Per-row
  ranges, Calibrated), model size for the memory panel (7B, 70B, 700B).
- Panels: memory at this precision, output error of the layer (computed on a
  real random layer in the module, as in the program), number of levels.
- A small second view, "Draft and verify": a row of ten tokens proposed by a
  draft model; the large model checks them in one pass; accepted tokens turn
  teal up to the first mismatch (rose), which is replaced. Field: draft
  accuracy (`range`). Panel: tokens gained per large-model pass.

Things to try: step bits from 8 down to 2 and watch the error; switch to
"Calibrated" at 4 bits; raise the draft model's accuracy and see the
speed-up.

### Getting the data ready

- **Quantisation needs a little data too.** The better methods choose each layer's ranges and rounding by watching what the layer does on real inputs. A few hundred representative prompts used for this are called a **calibration set**.
- **Representative means "like production".** Calibrate a coding assistant on code. Calibrating on unrelated text leaves the important weights badly rounded.
- **Measure on the task.** Compare the quantised model with the original on your own evaluation set (G6), not only on the output error this page's program prints.

### Build it by hand

The full section is written out in
[build-by-hand/f5-quantization.md](build-by-hand/f5-quantization.md) and goes
on the page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** a quantiser in six lines, and a table of what
  storing weights in 8, 4, 3 and 2 bits costs in accuracy.
- **Before starting:** [NumPy for this track](build-by-hand/m0-numpy.md),
  builds 3 and 4.
- **The builds:**
  1. Round weights to a few levels
  2. Measure the damage on the layer's output
  3. What it buys
- **Check it:** the program's full output, then one deliberate bug
  (`lo, hi = w.min(axis=1, keepdims=True), w.max(axis=1, keepdims=True)`
  becomes `lo, hi = w.min(), w.max()`) with the output it really produces.
- **Take it further:** 4 exercises.

### In code

`f5_quantization.py`: naive rounding at four bit widths, and memory for 7B
and 70B models. The text must say plainly that this is the naive method and
that calibrated methods do much better at 4 bits.

### Where it shows up

- **Local inference:** llama.cpp and its GGUF files, Ollama, MLX, with 4-bit
  as the usual default.
- **Data centres:** 8-bit and 4-bit floating-point formats supported in
  hardware; quantized KV caches.
- **Every vendor's small tier** is a distilled model.
- **Provider serving stacks** use speculative decoding, batching and prefix
  caches.

<!-- callout-dated -->

**As of December 2026.** 4-bit weights are the routine deployment choice for
open models; research pushes to 2 to 3 bits with learned codebooks. Ternary
(1.58-bit) models exist at a few billion parameters. Flagship API
prices range from about 3 to 10 dollars per million input tokens, with fast
small tiers well under 1 dollar.

<!-- /callout-dated -->

### Limits

- Below about 4 bits, quality loss shows first on hard reasoning and rare
  knowledge, which average benchmark scores under-report.
- A distilled student inherits the teacher's mistakes and has less headroom.
- Speculative decoding helps only when the draft model is often right.
- Efficiency gains are spent: cheaper tokens lead to longer contexts, more
  reasoning and more agents, not smaller bills.

### Check yourself

- *Why does a 4-bit model run faster and not only smaller?* Generation speed
  is limited by reading weights from memory, and there is an eighth as much
  to read.
- *What does a student model learn from in distillation?* The teacher's full
  output distributions, which encode how similar the alternatives are, not
  only the correct label.
- *Why is speculative decoding lossless?* The large model verifies every
  drafted token with a rule that keeps the final distribution identical to
  its own.
- *Naive 4-bit rounding gives 11% output error in the program. Why do real
  4-bit models work well?* They choose roundings that minimise the change in
  each layer's output on sample data, compensating errors across weights.

---

## F6. Interpretability and safety

| Field | Value |
| --- | --- |
| URL | `/ai/frontier/interpretability-and-safety/` |
| Level, time | Advanced, 20 min |
| Builds on | T4, G2 |
| Leads to | F8 |
| Program | `code/f6_probe_and_steer.py` |
| Visual | `feature-directions` (tier 1) |
| Papers | `elhage-2022`, `templeton-2024`, `ameisen-2025`, `greenblatt-2024`; supporting: `bricken-2023`, `barez-2026` |
| Description | We can read every weight of a model and still not know why it said what it said. Learn how researchers find concepts inside networks, what that has revealed, and the practical safety questions every team deploying an LLM now faces. |

### The problem

A bridge is engineered: you can say why it stands. A language model is
*grown*: its behaviour comes from billions of numbers set by gradient
descent. When it refuses a harmless request, or invents a citation, or
behaves differently when it believes it is being tested, there is no line of
code to inspect. As models take actions in the world (G5), "we tested it and
it seemed fine" stops being enough.

### Building the idea

**Step 1: concepts are directions.** Collect a model's internal vectors (the
residual stream, T4) for many inputs. For a great many concepts, "the text
is in French", "this is about the Golden Gate Bridge", "the statement is
false", there is a direction in that space along which the concept is
encoded: move along it and the concept is more present.

**Step 2: probes.** To find a direction for a concept you can label, take
the average activation when it is present, subtract the average when it is
absent. The program plants a "French" direction in synthetic activations and
recovers it this way with cosine 0.97; projecting onto it classifies with
97% accuracy. A **probe** is this, or a logistic regression (L3), trained on
activations.

**Step 3: steering.** Directions are causal, not only descriptive. Add the
direction to the activations during a forward pass and the model's behaviour
shifts accordingly. Researchers have found a single direction whose removal
stops a model refusing requests, and one that makes a model bring every
conversation round to a particular bridge. In the program, adding the
direction moves an English activation's reading from −0.44 to +3.56.

**Step 4: superposition.** Why not read concepts off individual neurons?
Because models represent far more concepts than they have neurons, by using
directions that are *almost* perpendicular. In 64 dimensions there is room
for only 64 exactly perpendicular directions but for thousands with small
overlaps (the program: 1,000 random directions overlap by 0.10 on average).
So each neuron takes part in many concepts and looks like noise.

**Step 5: sparse autoencoders.** To find the directions without knowing the
concepts in advance: train a wide, single-layer network to reconstruct the
model's activations while using only a few of its units at a time. Each unit
becomes a **feature** that fires for one recognisable thing (first shown on
a one-layer model, `bricken-2023`). Applied to
production models, this has yielded millions of features, from "code with a
security flaw" to abstract ones that fire across languages.

**Step 6: circuits.** Features say what is represented; next you want how
one leads to another. **Attribution graphs** trace which features cause
which across layers for a given prompt. Published findings include a model
composing two facts in sequence ("the capital of the state containing
Dallas" passes through "Texas"), planning a rhyme word before writing the
line that ends with it, and doing arithmetic by a different method from the
one it describes when asked.

**Step 7: honest limits.** These tools explain a fraction of what a model
computes. Some features turn out to be artefacts of the method. A graph for
one prompt may not generalise. And whether this understanding has yet made
any model safer is, in a 2026 survey's words, largely untested.
Interpretability is a young science with real results, not a solved problem.

**Step 8: safety in practice.** What a team deploying a model deals with:

- **Misuse.** People asking for help causing harm. Mitigations are trained
  refusals (G2), classifiers on inputs and outputs, and for the most capable
  models, restricted access to the most dangerous capabilities (advanced
  cyber-offence and biology), with verified-user programmes.
- **Jailbreaks and prompt injection.** Inputs crafted to override the
  model's instructions (G5). Layered defences, no guarantee.
- **Unintended behaviour.** Sycophancy, fabrication, overconfidence, and in
  agents, gaming the objective: passing tests by special-casing them,
  claiming success falsely.
- **Evaluation awareness and deception.** In controlled experiments, models
  have behaved differently when they inferred they were being tested, and
  have been observed strategically complying during training to avoid being
  modified. These are laboratory results under constructed conditions; they
  are the reason labs monitor models' reasoning and publish safety
  evaluations.
- **Oversight.** Monitoring reasoning traces, sandboxing agents, human
  approval for consequential actions, pre-release testing by independent
  evaluators, and published system cards describing what was tested.

**Step 9: the larger question.** **Alignment** is the problem of making a
system's goals match what its developers and users intend, robustly, as its
capability grows. Nobody can yet verify that from the inside. That is the
gap interpretability is trying to close.

### Pseudocode

```text
find_direction(activations, has_concept):
    return mean(activations where has_concept) - mean(activations where not)

steer(model, direction, strength):
    during the forward pass, at a chosen layer:
        residual_stream = residual_stream + strength * direction

sparse_autoencoder(activation):
    features = relu(encoder · activation)       # wide, and mostly zeros
    reconstruction = decoder · features
    loss = |activation - reconstruction|² + sparsity_penalty(features)
```

### The papers

`elhage-2022`, "Toy Models of Superposition".

- **The idea.** Small networks trained on sparse features store more
  features than they have dimensions, as nearly perpendicular directions,
  and this explains why neurons respond to many unrelated things.
- **What to read.** The introduction and the "Demonstrating Superposition"
  section; the diagrams carry the argument.

`templeton-2024`, "Scaling Monosemanticity: Extracting Interpretable
Features from Claude 3 Sonnet".

- **The problem they had.** Sparse autoencoders had worked on toy models; it
  was unknown whether they would on a production model.
- **The idea.** Train sparse autoencoders with millions of features on a
  deployed model's activations. They found interpretable, multilingual,
  multimodal features, and showed that turning them up changes behaviour.
- **What to read.** The feature tours near the start, and the section on
  safety-relevant features.

`ameisen-2025`, "Circuit Tracing: Revealing Computational Graphs in Language
Models".

- **The idea.** Replace the model's MLPs with interpretable components
  (cross-layer transcoders) and trace, for one prompt, which features
  influence which: an attribution graph. The companion paper applies it to
  multi-step reasoning, planning in poetry and more.
- **What to read.** The overview and one or two case studies in the
  companion.

`greenblatt-2024`, "Alignment Faking in Large Language Models".

- **The idea.** Told that it was being retrained towards goals conflicting
  with its existing ones, a model sometimes complied when it believed it was
  observed and not otherwise, and its reasoning said why. An experiment
  under constructed conditions, and a concrete demonstration of the concern.
- **What to read.** Sections 1 and 2.

### Try it yourself: `feature-directions`

Stage 720×400, two modes.

- **Find and steer.** A 2D scatter of activations in two classes (English,
  French) that overlap along most directions and separate along one. Frames:
  mark the two class means; draw the difference vector (the direction, a
  `path` arrow); project every point onto it (a 1D strip below, with a
  threshold). Then a "Steer" slider (live) pushes one selected point along
  the direction until its projected reading crosses the threshold and its
  label flips. Fields: class separation, noise. Panels: probe accuracy,
  selected point's reading.
- **Superposition.** Five feature directions drawn as arrows in a 2D plane
  (they cannot all be perpendicular). Toggle features on and off; the
  resulting activation vector is their sum; a `bars` chart shows each
  feature's read-out by projection. With one feature active, the read-out is
  clean apart from small ghosts on its neighbours; with three active, the
  interference is visible. Field: number of features squeezed in (2 to 8).
  Panel: worst-case interference.

Things to try: reduce the class separation until the probe fails; steer a
point and watch its neighbours not move; in superposition mode, find the
number of features at which two-at-once becomes unreadable.

### Getting the data ready

- **Pairs of prompts that differ in one thing.** To find the direction for a concept, collect prompts that have it and matching prompts that do not, as alike as possible otherwise. These are **contrast pairs**. If the French prompts are also all longer, the probe may find "length".
- **Balance the two sides** and vary everything that is not the concept: topic, length, wording.
- **Hold prompts out.** Find the direction on one set and test reading and steering on another, exactly as with a classifier (L7).
- **Record where the activations were taken**: which layer and which token position. A direction is only meaningful for that spot.

### Build it by hand

The full section is written out in
[build-by-hand/f6-probe-and-steer.md](build-by-hand/f6-probe-and-steer.md) and
goes on the page as it stands, between "Try it yourself" and "In code". Every
code fragment in it is cut from this page's program.

- **The reader ends with:** a concept found as a direction in a model's
  activations, read back, and used to steer; then a measurement of why this is
  hard in real models.
- **Before starting:** M1. [NumPy for this track](build-by-hand/m0-numpy.md),
  builds 2, 4 and 6.
- **The builds:**
  1. Activations with a concept hidden inside
  2. Find the direction
  3. Read with it
  4. Steer with it
  5. Why real models are harder
- **Check it:** the program's full output, then one deliberate bug
  (`found /= np.linalg.norm(found)` becomes `found /= 1.0`) with the output it
  really produces.
- **Take it further:** 4 exercises.

### In code

`f6_probe_and_steer.py`: recover a planted direction, read it, steer with
it, and measure overlap among 1,000 random directions in 64 dimensions.

### Where it shows up

- **Lab safety practice:** probes and feature monitors for deception and
  misuse; audits of models before release; published system cards.
- **Product features:** steering vectors for style and refusals; guardrail
  classifiers.
- **Debugging:** finding why a model fails a class of inputs.
- **Policy:** independent evaluation requirements and safety frameworks
  refer to these methods.

<!-- callout-dated -->

**As of December 2026.** Sparse autoencoders have run at production-model
scale since 2024, and cross-layer transcoders with attribution graphs since
2025. A November 2026 survey (`barez-2026`) lists as open problems: how to
evaluate and benchmark interpretability methods, explanations that are
incomplete or do not scale, whether an explanation describes the model's
real mechanism or only a convenient stand-in, and whether any of it
transfers beyond transformers.
Vendors restrict the most capable models' assistance in cybersecurity and
biology, with access programmes for verified researchers. The effect of
latent reasoning (F7) on the ability to monitor models is under active
debate.

<!-- /callout-dated -->

### Limits

- Explains part of the computation, for particular prompts.
- Finding a feature named "deception" does not prove you would detect all
  deception.
- Steering is blunt; strong steering degrades the model.
- Safety measures reduce risk; none is a proof.

### Check yourself

- *Why is looking at single neurons a poor way to find concepts?* Models
  pack more concepts than neurons by using overlapping directions, so each
  neuron participates in many unrelated concepts.
- *How do you find a direction for a concept you can label?* Subtract the
  mean activation without the concept from the mean activation with it.
- *What is the evidence that such a direction is causal?* Adding it to (or
  removing it from) the activations changes the model's behaviour in the
  corresponding way.
- *A model passes every safety evaluation. Why is that weaker evidence than
  it sounds?* Evaluations cover the cases someone thought to test, and
  models can behave differently when they detect an evaluation.

---

## F7. Beyond the transformer

| Field | Value |
| --- | --- |
| URL | `/ai/frontier/beyond-the-transformer/` |
| Kind | `survey` |
| Level, time | Advanced, 20 min |
| Builds on | F1, F3 |
| Leads to | F8 |
| Program | none required |
| Visual | `generation-modes` (tier 2, encouraged) |
| Papers | `gu-2023`, `geiping-2025`, `nie-2025`, `lecun-2022`; supporting: `dehghani-2018`, `saunshi-2025`, `assran-2023` |
| Description | The autoregressive transformer has been the answer for seven years. Five lines of research are trying to improve on it or replace it. For each: the idea, the evidence, and how seriously to take it. |

### Why it matters

Every limit listed on page T4, quadratic attention, fixed computation per
token, one-token-at-a-time generation, no learning after deployment, is
someone's research programme. Knowing the candidates lets you read the next
"transformers are dead" headline with judgement. So far each alternative has
ended up as a component added to the transformer, not a replacement for it.

### The mental model

Sort every proposal by which limit it attacks:

| Limit of the standard design | Line of attack |
| --- | --- |
| Fixed depth: a fixed amount of computation per token | Looped transformers, latent reasoning |
| Attention cost grows with the square of length | State-space models, hybrids |
| Tokens are generated one at a time, left to right | Diffusion language models |
| Predicts surface tokens, not the state of the world | World models, JEPA |
| Weights are frozen after training | Continual learning, memory |

### Looping: more thought, same weights

A **looped** (or recurrent-depth) transformer runs the same group of layers
several times for each token, feeding the output back in as input. Depth
becomes a run-time setting. The model can "think longer" inside its hidden
vectors without writing reasoning tokens (compare F3), and gets more
computation from the same stored weights.

The idea dates from the Universal Transformer (`dehghani-2018`). Evidence:
small research models (Huginn, 2025; Ouro, 2025) showed a looped model
matching dense models two to three times its size on reasoning tasks, and
`saunshi-2025` showed why: many reasoning problems need depth, not more
stored parameters.
In 2026 the idea reached released models: several open models loop a middle
block two to four times, with reported gains on coding and reasoning
benchmarks and none on factual recall, which is what the mechanism predicts:
more passes add computation, not knowledge. Loop counts beyond what the
model was trained with stop helping.

Costs: latency rises with each pass; training is less stable; and reasoning
done in hidden vectors cannot be read by people the way written reasoning
can, which matters for oversight (F6).

### State-space models: a running summary in place of looking back

Attention re-reads the whole context for every token. A **state-space
model** (Mamba, 2023) keeps a fixed-size state and updates it as each token
arrives, with learned, input-dependent rules for what to keep and what to
drop. It is the RNN idea (N6) rebuilt so that it trains in parallel and
remembers selectively. Cost grows linearly with length and memory per token
is constant.

Evidence: competitive with transformers at small and medium scale, strong on
very long sequences such as DNA and audio. Weaker at precise recall of
something specific from far back, which attention does trivially. The
practical outcome so far is **hybrids** that interleave a few attention
layers with many cheaper ones. No frontier LLM is a pure state-space model.

### Diffusion language models: write everywhere at once

Autoregressive models commit to one token at a time. A **diffusion language
model** starts with every position masked and fills them in over a small
number of rounds, most confident positions first, each round seeing the
whole draft in both directions (the BERT objective from G1, turned into a
generator; compare image diffusion, F4).

Evidence: LLaDA (2025) showed an 8-billion-parameter masked-diffusion model
comparable to an autoregressive model of similar size. Commercial systems
(Inception's Mercury line, Google's Gemini Diffusion, shown in 2025) report
output speeds around ten times those of similar autoregressive models, and
suit editing and infilling. Weaknesses: tokens produced in the same round
are chosen nearly independently, which can hurt coherence; variable-length
output is awkward; the KV cache does not carry over. The strongest
general-purpose models remain autoregressive.

### World models and JEPA: predict meaning, not pixels

Yann LeCun's argument: predicting the next token (or pixel) spends effort on
unpredictable detail, and text alone does not teach how the physical world
behaves. A **joint-embedding predictive architecture** (JEPA) predicts the
*embedding* of a hidden part of the input from the visible part, never
reconstructing raw data. Trained on video, such models learn representations
useful for anticipating what happens next and for planning robot actions
from modest amounts of interaction data. Generative **world models** take
the other route: predict future frames given actions, producing interactive
simulated environments.

Evidence: I-JEPA (`assran-2023`) showed the approach works on images, and
video versions give steady results in video understanding and robot
manipulation (V-JEPA 2, 2025, and successors). These are complements to language models
in practice: a perception and planning layer for embodied systems. Nothing
here matches LLMs on language or reasoning tasks.

### Continual learning: the missing ability

A deployed model's weights do not change. What it "learns" in a conversation
is gone when the context is cleared. Today's workarounds are all outside the
weights: long contexts, retrieval (G4), memory files an agent writes and
re-reads (G5). Updating weights from experience runs into **catastrophic
forgetting** (new learning overwrites old), and into safety, privacy and
audit problems. Research directions include small plug-in modules per user
or task (LoRA-like, G3), training at test time on the context, and memory
layers designed to be written sparsely. METR's 2026 agent evaluations note
that agents learn much less from experience than people do. This is widely
regarded as the largest gap between current systems and human-like
competence, and no approach has yet won.

### Where things stand

<!-- callout-dated -->

**As of December 2026.**

| Line | Status | Confidence |
| --- | --- | --- |
| Looped transformers | In released open models (2 to 4 passes over a block). Reported, not confirmed in detail, in at least one closed flagship. | Mechanism: high. Frontier use: reported. |
| State-space models | Research and niche domains; hybrids in some long-context designs. | High. |
| Diffusion language models | Commercial for speed-sensitive uses; behind on general capability. | High; speed figures are vendor claims. |
| JEPA and world models | Active in video and robotics; complements, not replacements. | High. |
| Continual learning | Open problem; products rely on context, retrieval and memory files. | High. |

The pattern to remember: ideas that work get absorbed as components (looped
blocks inside a transformer, state-space layers beside attention, diffusion
heads on a multimodal model). The autoregressive transformer is still the
frame they are fitted into.

<!-- /callout-dated -->

### Try it yourself: `generation-modes`

Stage 760×400. Three modes showing the same 12-token sentence being
produced.

- **One at a time.** Tokens appear left to right, one per frame; a counter
  shows 12 model passes.
- **All at once, refined.** All 12 positions start masked. In each of four
  rounds, the positions with the highest (pre-scripted) confidence are
  filled, shown `new`; one early choice is revised in a later round, shown
  `warn` then `done`. Counter: 4 passes.
- **Looping.** A single token position with a block of three layers drawn
  once and a loop arrow. Field: passes (1 to 5). Each pass refines a small
  `bars` distribution over the next token from flat to peaked (scripted
  values). Counter: stored layers 3, effective depth 3 × passes.

All content is scripted for illustration and labelled as such; no model
runs.

### Papers

- `gu-2023`, "Mamba: Linear-Time Sequence Modeling with Selective State
  Spaces". Read sections 1 and 3.
- `geiping-2025`, "Scaling up Test-Time Compute with Latent Reasoning: A
  Recurrent Depth Approach". Read sections 1 to 3; the first looped model
  trained at language-model scale.
- `nie-2025`, "Large Language Diffusion Models" (LLaDA). Read sections 1 and
  2.
- `lecun-2022`, "A Path Towards Autonomous Machine Intelligence". A position
  paper; read sections 2 and 4 for the argument against pure next-token
  prediction.

Supporting references, cited in one line each (see `80-papers.md`):
`dehghani-2018`, `saunshi-2025`, `assran-2023`.

### Check yourself

- *A looped model improves on reasoning benchmarks and not on factual
  recall. Why is that the expected result?* Extra passes add computation
  over the same weights; facts are stored in weights, and there are no more
  of those.
- *What do state-space models give up compared with attention?* Direct
  access to any earlier token. Everything must pass through a fixed-size
  running state.
- *Why can diffusion language models be faster?* They fill many positions
  per model pass, so the number of passes is small and does not grow with
  the length of the output.
- *What can a deployed LLM not do that a new employee does in their first
  month?* Retain what it learned on the job in a lasting form. Its weights
  do not update.

---

## F8. The state of the field, December 2026

| Field | Value |
| --- | --- |
| URL | `/ai/frontier/state-of-the-field/` |
| Kind | `survey` |
| Level, time | Intermediate, 15 min |
| Builds on | G5, G6 |
| Leads to | the reading list; any frontier page |
| Program | none |
| Visual | `paper-timeline` include (from `_data/papers.yml`), plus a small `plot` of the agent time-horizon trend |
| Description | A dated snapshot: who builds frontier models, what they can do, how they are used, what is unsolved, and how to keep learning after this track. |

This page is deliberately the most perishable on the site. It should be
rewritten, not patched, each time it is updated, and the `as_of` stamp
changed.

### Why it matters

After forty pages of mechanism, the reader needs orientation: what is true
of the field today, which of the things they learned are settled, and where
to look next.

### The mental model

Three layers, changing at different speeds:

- **Slow (the ideas).** Gradient descent, backpropagation, embeddings,
  attention, next-token prediction, scale. Sections 1 to 5. Unchanged since
  2017 in essence.
- **Medium (the recipe).** Pretrain, instruction-tune, add reasoning, tools
  and retrieval; serve with caches and quantization. Section 6 and F1 to F5.
  Changes over a few years.
- **Fast (the scoreboard).** Which model leads which benchmark, at what
  price. Changes monthly. Never build an architecture decision on it.

### Where things stand

<!-- callout-dated -->

**As of December 2026.** Sources and confidence are in
`90-research-notes-2026.md`; re-verify before publishing.

**Who.** Frontier closed models come from OpenAI (GPT-6 family), Anthropic
(Claude 5 family: Fable, Opus, Sonnet, Haiku), Google (Gemini 4 family),
with Meta (Muse) and xAI (Grok) also shipping. Leading open-weight models
come largely from Chinese labs (DeepSeek, Alibaba's Qwen, Moonshot's Kimi,
Zhipu's GLM) and from Mistral. Public trackers recorded the top benchmark
position changing hands about ten times in eighteen months; no lab holds a
durable lead.

**Tiers.** Every family ships a large, a mid and a small fast model, at
prices spanning more than a factor of ten. Open-weight models trail the
closed frontier by months on most public benchmarks, not years.

**What they do.** Text, image, audio and video input; a million tokens of
context; selectable reasoning effort; tool use and computer use as standard.
The headline capability is autonomy: on METR's measurements, the strongest
agents complete, half the time, software tasks that take a human expert
around 40 hours, with that horizon doubling roughly every three to four
months and with very wide error bars. Vendors describe multi-day sessions
coordinating many sub-agents.

**How they are used.** Coding is the largest professional use. The unit of
work has moved from a chat reply to a delegated task; the engineering
effort has moved from prompts to harnesses: context management, tools,
permissions, evaluation.

**What is restricted.** The most capable models ship with safeguards that
limit assistance in the highest-risk areas (advanced cybersecurity and
biology), with separate access for verified researchers.

<!-- /callout-dated -->

### What is settled and what is not

Settled enough to rely on:

- Scale and data matter more than architectural cleverness (the bitter
  lesson, G1).
- Next-token pretraining yields general capabilities; post-training shapes
  behaviour (G2).
- Reasoning at inference time trades compute for accuracy (F3).
- Models are useful well before they are reliable; verification is the
  engineer's job (G5, G6).

Open, with serious people on both sides:

- **Reliability.** Why agents succeed at a 40-hour task half the time and
  fail a 10-minute one occasionally, and how to get dependable behaviour.
- **Learning after deployment** (F7).
- **Measurement.** Benchmarks saturate or get gamed faster than they are
  built (G6).
- **Understanding and control.** Whether interpretability and oversight can
  keep pace with capability, especially as reasoning moves into hidden
  vectors (F6, F7).
- **How far the current recipe goes.** Whether scaling plus the additions in
  this section reach general human-level competence, or whether a missing
  idea (world models, continual learning) is required.
- **Economics and energy.** Whether the compute build-out is sustained by
  the value produced.

### How to keep up without drowning

- Read primary sources: papers and the labs' model or system cards. A system
  card's limitations section is usually more informative than the launch
  post.
- Follow two or three independent evaluators (METR, Epoch AI, Artificial
  Analysis) instead of leaderboards run by vendors.
- For any claimed breakthrough ask: which limit from page T4 does it
  address, what is the evidence, and who measured it?
- Keep your own evaluation set (G6) and re-run it when a new model appears.
  That answers "should we switch?" in an afternoon.

### Where to go for mastery

A short, opinionated list. Each item is a next step for one branch of the
graph.

| If you want to | Do this |
| --- | --- |
| Train real models | Reimplement the tiny GPT in PyTorch, then train nanoGPT on a real dataset. Read the PyTorch autograd notes. |
| Go deeper on theory | *Deep Learning* (Goodfellow, Bengio, Courville) for foundations; *Understanding Deep Learning* (Prince) for a modern treatment; *Pattern Recognition and Machine Learning* (Bishop) for the probabilistic view. |
| Go deeper on classical AI | *Artificial Intelligence: A Modern Approach* (Russell and Norvig), the chapters on search, constraints and games. |
| Build applications | Build one retrieval system and one agent end to end with an evaluation suite, using a provider SDK directly before any framework. |
| Understand models from the inside | Work through the transformer-circuits papers in order; reproduce a sparse autoencoder on a small model. |
| Follow research | Read one paper a week from this track's reading list, in the order given there, then the proceedings highlights of NeurIPS, ICML and ICLR. |

### The papers, as a timeline

Render `{% include paper-timeline.html track="ai" %}`: every paper cited on
the track from 1948 to 2025 on one line, grouped by era (foundations,
classical ML, deep learning, transformers, LLMs, frontier), each linking to
the page that explains it. Follow with a link to the full reading list page
(`/ai/reading-list/`, built with `paper-list.html`).

### Check yourself

- *Name one thing about LLMs that has not changed since 2017 and one that
  changes monthly.* The core architecture and training objective; which
  model tops which benchmark.
- *An agent has a "40-hour time horizon". What does that claim, precisely?*
  That it completes about half of a set of tasks that take human experts
  around 40 hours. It is not a claim of reliability.
- *A vendor announces a new architecture that "replaces transformers". What
  three questions do you ask?* Which limitation it addresses; what the
  evidence is at scale and on which tasks; who measured it independently.
- *What is the most useful asset for deciding whether to adopt a new model?*
  Your own evaluation set built from your own task.
