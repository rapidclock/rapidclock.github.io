---
title: "Mixture of Experts"
description: "How a model can store hundreds of billions of parameters and use a few percent of them on each token. Build a layer that routes every token to two of eight small networks, train it, watch two experts starve, and fix it."
level: Advanced
time: 28 min
prereqs:
  - /ai/transformers/transformer-architecture/
next:
  - /ai/frontier/efficient-inference/
papers:
  - deepseek-2024
  - fedus-2021
  - jacobs-1991
  - shazeer-2017
---

## The problem

A language model gets more capable as it gets bigger, and more expensive at exactly the same rate. In an ordinary transformer every token is multiplied through every weight. Such a model is called **dense**, because nothing is skipped. Each use of a weight costs about one multiplication and one addition, so a 70 billion parameter model does roughly 140 billion arithmetic operations to produce one token. A model ten times the size does ten times as many, for every token of every request.

Look at where the weights are. In one [transformer block](/ai/transformers/transformer-architecture/) with vectors of width 4,096, the attention matrices hold about 67 million weights and the MLP (the feed-forward part that widens the vector to four times its size and narrows it back) holds about 134 million. **Two thirds of the model is MLP**, and each MLP runs in full for every token. The same 134 million weights process a closing bracket in a Python file and a rhyme in a French poem.

If you have run a large database, you have met this shape: one table, and every query scans all of it. The fix there was sharding. Split the table into pieces, and have each query touch only the pieces it needs. The table can then grow without each query getting slower.

This page is about doing that to the MLP. The question it answers: **can a model own far more weights than it uses on any one token?**

## Building the idea

### Step 1: Split the MLP and put a dispatcher in front

Take the one MLP in a block and replace it with several smaller ones. Each is called an **expert**. In front of them put a **router**: a single matrix with one column per expert. Multiply the token's vector by the router and you get one number per expert, a score that says how well suited that expert looks for this token.

Nothing else in the block changes. Attention still runs for every token, and the result is still added back to the residual stream.

Keep one token in mind for the next few steps. It arrives at a layer with four experts, and the router gives it these scores:

| Expert | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| Score | 2.0 | 0.5 | 1.4 | -1.0 |

### Step 2: The obvious version saves nothing

The natural thing to do with scores is to blend. Pass them through a softmax to get weights that sum to 1, run every expert, and add up the outputs in those proportions:

| Expert | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| Weight | 0.55 | 0.12 | 0.30 | 0.03 |

`output = 0.55·E0(x) + 0.12·E1(x) + 0.30·E2(x) + 0.03·E3(x)`

This is the original mixture of experts, from 1991, and it does make experts specialise. Now count the work. All four experts ran. Expert 3 did a full forward pass to contribute 3% of the answer. You have four times the parameters and four times the arithmetic, which is the dense model again with extra steps.

### Step 3: Keep the best few and do not run the rest

The fix is blunt. Keep the `k` highest scores, here the top 2, and throw the others away before the softmax:

| Expert | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| Kept? | yes | no | yes | no |
| Weight | 0.65 | 0 | 0.35 | 0 |

`output = 0.65·E0(x) + 0.35·E2(x)`

Experts 1 and 3 are not multiplied by a small weight. They are **never run**. Their matrices are not touched for this token. That is the whole saving, and it is what the name **mixture of experts** (MoE) means in a modern model: many experts stored, a few run. It is also called a sparse model, where **sparse** means that most of the possible work is skipped.

### Step 4: A model now has two sizes

The program on this page builds a layer of eight experts with 64 weights each and sends each token to two of them.

- **Total parameters**: 8 × 64 = 512. This is what must sit in memory, and it bounds how much the layer can know.
- **Active parameters**: 2 × 64 = 128, a quarter of the total. This is what one token is multiplied through, so it sets the arithmetic per token, and with it most of the speed and running cost.

Model names now state both. "Qwen3-235B-A22B" stores 235 billion parameters and uses 22 billion per token.

How good is the trade? The program trains three layers on the same task and measures the error (lower is better):

| Layer | Stored | Used per token | Error |
| --- | --- | --- | --- |
| Dense, small | 128 | 128 | 0.414 |
| Eight experts, top 2 | 512 | 128 | 0.308 |
| Dense, large | 512 | 512 | 0.187 |

Read the middle row against its neighbours. For the same work per token as the small dense layer, the mixture is clearly better. It is not as good as a dense layer of its full size, which does four times the work. **A mixture of experts is priced like its active size and performs somewhere between its active size and its total size.** That in-between is the entire deal, and the published results at scale have the same shape.

### Step 5: How does a hard choice learn?

Training works by following slopes: nudge a weight, see whether the error falls ([Gradient Descent](/ai/math/gradient-descent/)). "Take the top 2" has no slope. Nudge a score by a hair and the same two experts are chosen, so the nudge changes nothing, until it changes everything at once.

Training survives because two things in the layer are still smooth.

1. **The chosen experts' own weights.** Experts 0 and 2 produced the output, so they get gradients like any MLP would, scaled by their weights of 0.65 and 0.35.
2. **The mixing weights.** If expert 2's output was closer to the target than expert 0's, the gradient raises expert 2's score and lowers expert 0's. The router learns to rank the experts it tried.

Now the uncomfortable part. Experts 1 and 3 get no gradient from this token. Not a small one: none. The router does not learn whether expert 3 would have been perfect, because expert 3 was never run. **The layer only learns about the choices it made.**

This is also why `k` is usually more than 1. With a single chosen expert there is nothing to compare, and the softmax of one score is always 1. (The Switch Transformer does run with one expert per token, by taking the weight from a softmax over all the scores. Its paper is below.)

### Step 6: The rich get richer

That blind spot feeds a loop. An expert that happens to receive a few more tokens early in training gets more updates. More updates make it more useful. The router notices and raises its scores. Higher scores bring it more tokens. Meanwhile an expert that falls behind gets fewer tokens, and one that drops out of every token's top `k` gets no updates at all. Its own scores then stand still. It gets another chance only when the scores of its rivals happen to fall, and a stray token now and then is hardly ever enough to catch up.

This is called **routing collapse**. The program shows a mild case with nobody arranging it: trained with no countermeasure, two of the eight experts end with 0% of the traffic.

```text
traffic per expert:   0% 24% 23%  0% 14% 13% 16% 11%
```

(They are 0.20% and 0.03%, rounded.) Those two experts take a quarter of the layer's memory and do next to nothing. At scale it is worse. In the 2017 paper that introduced sparse experts, turning the countermeasures off left the busiest expert with 17.8 times the average load, and the model's test score was measurably worse.

There is a second cost, in hardware. The experts of a large model live on different GPUs. If half of a batch's tokens want the same expert, one GPU is swamped while the others wait for it.

### Step 7: Two ways to keep the load even

Keeping tokens spread across the experts is called **load balancing**, and there are two families of fix.

**Charge a fine.** Add a term to the loss that grows when traffic is uneven. The Switch Transformer's version multiplies two numbers for each expert: the fraction of tokens it actually received, and the average probability the router gave it. Summed over the experts and multiplied by their number, the term is 1 when traffic is perfectly even and equals the number of experts when everything goes to one. The first number is a count and has no slope. The second is smooth, so gradient descent lowers the router's enthusiasm for whichever experts are busiest. The trouble is that the model now serves two goals. Make the fine large and the router sends tokens to the wrong expert to keep the peace. Make it small and collapse returns.

**Put a thumb on the scale.** Give each expert a **bias**, a single number added to its score only at the moment of choosing the top `k`. After every training step, count the tokens. An expert that got more than its share has its bias lowered a notch. One that got less has it raised. The mixing weights are still computed from the untouched scores, so no gradient is distorted and the loss stays about the task alone. DeepSeek-V3 trains this way, and it is two lines in the program. With it on, the same layer's traffic becomes:

```text
traffic per expert:  14% 12% 13% 12% 12% 13% 12% 12%
```

### Step 8: What an expert actually is

It is tempting to picture a history expert and a Python expert. Trained models do not look like that. When the authors of the 2017 paper inspected their translation model, one expert responded to the word "a" in phrases like "plays a leading role", and another to words about speed such as "rapidly" and "swiftly". The patterns are grammatical and local, not subjects a person would name.

The program shows the same thing in miniature. Its data has eight kinds of token and its layer has eight experts, and still training does not assign one expert per kind:

```text
            expert:  0   1   2   3   4   5   6   7
  kind 5:           82  18   0   0   0 100   0   0
  kind 6:            0   0 100   0   0   0   0 100
```

Kind 6 always goes to experts 2 and 7. Kind 5 always uses expert 5 and usually expert 0. Elsewhere in the table expert 5 also serves kind 2, and expert 0 also serves kinds 0 and 4. Experts are shared parts, and **a token's "expert" is really the combination it gets**.

So the better mental model is the sharding one: the router is a learned hash function from a token's context to a small subset of the weights. That explains a design choice. With 8 experts and 2 chosen there are 28 possible combinations. With 256 experts and 8 chosen there are about 400 trillion. Many small experts give far more combinations than a few large ones for the same active size, and current models use hundreds.

One refinement follows. Some of what an MLP does is needed by every token. Rather than have every routed expert relearn it, several designs add a **shared expert** that every token always passes through, next to the routed ones.

### Step 9: What it costs to serve

The sharding picture also tells you the bill.

- **Memory follows the total.** Any token may need any expert, so all of them stay loaded. A 671 billion parameter model needs memory for 671 billion parameters, though each token touches 37 billion.
- **Tokens travel.** With experts spread over many GPUs, each token's vector goes to wherever its experts live and comes back, at every layer. The network between GPUs can become the bottleneck.
- **Batches are uneven.** Each expert has room for a fixed number of tokens per batch. When too many tokens pick the same one, something has to give. In the Switch Transformer the overflow tokens skip the layer and are carried forward by the residual stream alone.

A mixture of experts is cheap in arithmetic and demanding in memory and networking. That is why the largest ones live in data centres. A small one that fits into one machine has no network to cross, and there the trade can be a good one: gpt-oss-20b stores 21 billion parameters, runs in 16 GB, and reads only 3.6 billion of them per token, so it writes much faster than a dense model of its size would.

## What people get wrong

- **"The experts are specialists in subjects."** They respond to low-level patterns, and each token uses a combination. Think learned hash, not committee.
- **"A 671B mixture is as capable as a 671B dense model."** It is better than a dense model of its active size and worse than a dense one of its total size. The table in Step 4 shows the same ordering in miniature.
- **"It runs like a 37B model, so I can host it like one."** The arithmetic is like a 37B model. The memory is that of a 671B model.
- **"Unchosen experts contribute a little."** They contribute exactly nothing to that token and learn exactly nothing from it. Everything difficult about training follows from this.
- **"The router is a clever network that understands the input."** It is one matrix multiplication. With 256 experts it is a few hundred numbers per input dimension, tiny next to the experts.
- **"This is the same as sending each question to a different model."** Routing here happens for every token at every layer. The tokens of one sentence scatter across different experts, and scatter differently in the next layer. Choosing a whole model per request is a separate idea, usually called model routing.

## Try it yourself

{% include viz.html type="moe-router" %}

Sixty tokens from a mixed sentence of prose, code and numbers pass through one mixture-of-experts layer. The first two are shown step by step: router scores, the top `k` kept, the chosen experts run and mixed. Then the run speeds up and the bars under the experts count their traffic. With balancing off, the module plays out the loop from Step 6: an expert that wins a token gets better at it, so the router favours it more.

1. Step through the first token slowly. Note which experts are kept, and that nothing at all is computed for the others.
2. Hold top k at 2 and raise the number of experts from 8 to 64. The share of parameters used per token falls from 25% to 3%, while the work per token stays the same. That is Step 4.
3. Turn balancing off and watch two or three experts take most of the traffic while others starve. That is Step 6. Turn bias adjustment back on and the bars even out.
4. Turn on the shared expert: every token passes through it, on top of its routed experts.

## Build it by hand

You will build a mixture-of-experts layer that trains: a router, eight experts, a forward pass that runs only the chosen experts, and a backward pass written out by hand. Then you will run the four experiments behind the numbers on this page. The program is about 100 lines of NumPy and runs in a few seconds.

You need [The Transformer](/ai/transformers/transformer-architecture/) for what an MLP block is, [Backpropagation](/ai/neural-networks/backpropagation/) for the backward pass, and [NumPy for this track](/ai/math/numpy/), builds 4, 6 and 8.

### Build 1: Route one token

Start with the decision itself, as a function you can test on the four scores from Step 1.

```python
"""A mixture-of-experts layer you can train: routing, sparsity, starved experts and the fix."""
import numpy as np

KINDS, D = 8, 8


def route(scores: np.ndarray, k: int, bias: np.ndarray | float = 0.0) -> np.ndarray:
    """One row per token, one column per expert: the mixing weight, or 0 for an expert that does not run."""
    ranked = scores + bias                                           # the bias only affects who is picked
    kth_best = np.sort(ranked, axis=1)[:, [-k]]
    chosen = ranked >= kth_best
    gate = np.where(chosen, np.exp(scores - scores.max(axis=1, keepdims=True)), 0.0)
    return gate / gate.sum(axis=1, keepdims=True)                    # softmax over the chosen scores only
```

`scores` has one row per token and one column per expert. `np.sort(ranked, axis=1)[:, [-k]]` sorts each row and takes the `k`-th value from the top, so `kth_best` is the lowest score that still makes the cut. Writing `[-k]` with brackets keeps the result as a column, so that it lines up against every row of `ranked` (this is broadcasting). `chosen` is then True for exactly `k` experts per token. (Two equal scores at the cut would both get in. With trained weights that does not happen.)

`np.where(chosen, ..., 0.0)` computes the softmax numerator for the chosen experts and puts 0 everywhere else. Dividing by the row sum finishes the softmax over the chosen scores only. Subtracting the row's largest score before `np.exp` changes nothing in the result and stops large scores from overflowing.

Notice where `bias` appears and where it does not. It shifts `ranked`, which decides who is picked. The weights are computed from the plain `scores`. That is the "thumb on the scale" of Step 7, and it stays at zero until Build 5 uses it.

### Build 2: The layer's weights

```python
class MoELayer:
    def __init__(self, n_experts: int, top_k: int, hidden: int, rng: np.random.Generator) -> None:
        self.n, self.k = n_experts, top_k
        self.router = rng.normal(0, 0.1, (D, n_experts))             # one column of weights per expert
        self.up = rng.normal(0, 0.5, (n_experts, D, hidden))         # each expert is a small MLP
        self.down = rng.normal(0, 0.5, (n_experts, hidden, D))
        self.bias = np.zeros(n_experts)
```

The router is one matrix: a token's vector of width `D` times `router` gives `n_experts` scores. Each expert is an MLP stored as one slice of `up` (which takes the vector to `hidden` numbers) and one slice of `down` (which takes it back to `D`).

Real experts widen the vector to about four times its size. These are deliberately too small, 8 numbers squeezed down to 4, so that no single expert can do the whole task and routing has to matter.

### Build 3: The forward pass, running only the chosen experts

```python
    def forward(self, x: np.ndarray) -> tuple[np.ndarray, tuple]:
        gate = route(x @ self.router, self.k, self.bias)
        y = np.zeros_like(x)
        work = []
        for e in range(self.n):
            rows = np.nonzero(gate[:, e])[0]                         # an expert sees only its own tokens
            hidden = np.maximum(0, x[rows] @ self.up[e])
            out = hidden @ self.down[e]
            y[rows] += gate[rows, e][:, None] * out
            work.append((rows, hidden, out))
        return y, (x, gate, work)
```

The loop goes over experts, not tokens, because that is how real implementations work: gather the tokens that picked expert `e`, and push them through it in one matrix product. `np.nonzero(gate[:, e])[0]` is the list of those tokens' row numbers. An expert with no tokens gets an empty list and does no arithmetic.

For its tokens, the expert computes `hidden` (multiply by `up`, then ReLU, which replaces negative numbers with 0) and `out` (multiply by `down`). Each token's output `y` collects `out` scaled by that token's mixing weight for this expert. A token that chose experts 0 and 2 is visited twice, once in each expert's turn.

`work` keeps what each expert saw and produced. The backward pass needs it.

### Build 4: The backward pass

`d_y` is the gradient of the loss with respect to the layer's output: for each token, which way the output would have to move to make the loss *grow*. Every update therefore goes the other way, with `-=`. The backward pass turns it into updates for three sets of weights.

```python
    def backward(self, d_y: np.ndarray, saved: tuple, lr: float) -> None:
        x, gate, work = saved
        d_gate = np.zeros_like(gate)
        for e, (rows, hidden, out) in enumerate(work):
            d_gate[rows, e] = (out * d_y[rows]).sum(axis=1)          # would more of this expert have hurt?
            d_out = gate[rows, e][:, None] * d_y[rows]               # blame, in proportion to its weight
            d_hidden = (d_out @ self.down[e].T) * (hidden > 0)
            self.down[e] -= lr * hidden.T @ d_out                    # no tokens, no update
            self.up[e] -= lr * x[rows].T @ d_hidden
        d_score = gate * (d_gate - (gate * d_gate).sum(axis=1, keepdims=True))
        self.router -= lr * x.T @ d_score                            # zero for experts a token did not use
```

Take the lines in the order of Step 5.

**The experts.** A token's output was `weight × out`, so the expert's share of the blame is `d_out = weight × d_y`. From there it is ordinary backpropagation through a two-layer MLP: `hidden.T @ d_out` is the gradient for `down`, the `(hidden > 0)` mask sends gradient back only through the ReLU units that were on, and `x[rows].T @ d_hidden` is the gradient for `up`. All of it uses `rows`, the tokens this expert handled. **An expert with no tokens has empty arrays here, and its weights do not move.** This is the line that makes starvation so hard to leave.

**The router.** `d_gate` asks, for each expert a token used: if this expert's weight had been larger, would the loss have grown? It is the dot product of that expert's output with `d_y`: positive for an expert that did harm, negative for one that helped. The next line carries that back through the softmax. The formula `gate × (d_gate − weighted average of d_gate)` together with the minus sign of the update says: raise the score of an expert that helped more than the token's average, lower one that helped less. For an expert the token did not use, `gate` is 0, so `d_score` is 0, and the last line moves nothing in that expert's column of the router for that token.

### Build 5: A task, and the training loop

```python
def make_data(rng: np.random.Generator, n: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Eight kinds of token. Each kind lives in its own region and needs its own transformation."""
    centres = rng.normal(0, 1, (KINDS, D))
    maps = rng.normal(0, 1, (KINDS, D, D)) / np.sqrt(D)
    kind = rng.integers(0, KINDS, n)
    x = centres[kind] + rng.normal(0, 0.3, (n, D))
    target = np.zeros_like(x)
    for k in range(KINDS):
        target[kind == k] = x[kind == k] @ maps[k]
    return x, target, kind


def train(n_experts: int, top_k: int, hidden: int, balance: bool, seed: int = 0) -> tuple[float, np.ndarray]:
    rng = np.random.default_rng(seed)
    x, target, kind = make_data(rng, 2000)
    layer = MoELayer(n_experts, top_k, hidden, rng)
    for _ in range(3000):
        batch = rng.integers(0, len(x), 64)
        y, saved = layer.forward(x[batch])
        layer.backward((y - target[batch]) / len(batch), saved, lr=0.05)
        if balance:                                                  # busy experts down, idle ones up
            load = (saved[1] > 0).sum(axis=0)
            layer.bias -= 0.01 * np.sign(load - load.mean())
    y, (_, gate, _) = layer.forward(x)
    loss = float(((y - target) ** 2).sum(axis=1).mean() / 2)
    by_kind = np.array([(gate[kind == k] > 0).mean(axis=0) for k in range(KINDS)])
    return loss, by_kind                                             # share of each kind's tokens, per expert
```

The data stands in for "different tokens need different processing". There are eight kinds of token. Each kind sits around its own centre, and its target is the token put through that kind's own matrix. One small MLP cannot fit eight different transformations at once. Eight experts could, if the router learns to tell the kinds apart. Nothing tells it which kind a token is. In the training loop, `np.sign` returns −1, 0 or +1 for each entry, so every expert's bias moves by the same small amount, down if it is busier than average and up if it is idler.

The training loop takes 64 random tokens, runs forward, and passes back `y - target`, which is the gradient of the squared error. The two lines under `if balance` are the whole of bias adjustment: count the tokens each expert received in this batch, and move each bias 0.01 down if the expert was above the average and 0.01 up if below.

After training, `by_kind` records, for every kind of token, the fraction of its tokens that were sent to each expert.

### Build 6: Four experiments

```python
gate = route(np.array([[2.0, 0.5, 1.4, -1.0]]), k=2)             # one token, four experts
print("one token, mixing weights:", np.round(gate[0], 2).tolist())

per_expert = 2 * D * 4                                           # up and down matrices, hidden size 4
print(f"8 experts store {8 * per_expert} parameters; a token uses {2 * per_expert} ({2 / 8:.0%})")

runs = (("dense, 128 parameters", 1, 1, 8, False), ("8 experts, top 2, unbalanced", 8, 2, 4, False),
        ("8 experts, top 2, balanced", 8, 2, 4, True), ("dense, 512 parameters", 1, 1, 32, False))
for name, n_experts, top_k, hidden, balance in runs:
    loss, by_kind = train(n_experts, top_k, hidden, balance)
    traffic = by_kind.mean(axis=0) / top_k
    shares = "" if n_experts == 1 else "  traffic " + " ".join(f"{s:3.0%}" for s in traffic)
    print(f"{name:29s} error {loss:.3f}{shares}")
    if balance:
        balanced = by_kind

print("balanced run, percent of each kind's tokens sent to each expert:")
for k, row in enumerate(balanced):
    print(f"  kind {k}:", " ".join(f"{v:3.0f}" for v in 100 * row))
```

First the single token from Step 1. Then the parameter count from Step 4. Then four training runs on identical data: a dense layer with the mixture's active size (one "expert" of hidden size 8, which every token uses), the mixture without and with balancing, and a dense layer with the mixture's total size.

### Check it

Run the complete program (it is under "In code"). It prints:

```text
one token, mixing weights: [0.65, 0.0, 0.35, 0.0]
8 experts store 512 parameters; a token uses 128 (25%)
dense, 128 parameters         error 0.414
8 experts, top 2, unbalanced  error 0.311  traffic  0% 24% 23%  0% 14% 13% 16% 11%
8 experts, top 2, balanced    error 0.308  traffic 14% 12% 13% 12% 12% 13% 12% 12%
dense, 512 parameters         error 0.187
balanced run, percent of each kind's tokens sent to each expert:
  kind 0:  60  36   0   0   4   1  98   1
  kind 1:   0  22   7  67 100   0   5   0
  kind 2:  11   2   1   0  27  83   0  76
  kind 3:   0  22  97  30  33   0   1  16
  kind 4:  63  97   0   0   6  22  12   1
  kind 5:  82  18   0   0   0 100   0   0
  kind 6:   0   0 100   0   0   0   0 100
  kind 7:   2   1   0 100  16   0  80   0
```

- Line 1 is the table from Step 3: weights 0.65 and 0.35 for experts 0 and 2, and exactly 0 for the others.
- The four error lines are the table from Step 4. Same work per token as the first line, a quarter of the work of the last.
- The unbalanced run has two experts at 0%. The balanced run has none, and a slightly lower error.
- In the last table, look for rows with two entries near 100 (a kind with a fixed pair of experts) and for columns with several large entries (an expert shared by several kinds).

Change `seed` in `train` and run it again. Across seeds 0 to 5 the number of starved experts in the unbalanced run varies from 0 to 3. The order of the four errors does not change. (Go on and the two mixtures sometimes swap places, at seeds 7 and 10 for example. Both stay between the two dense layers. Balancing is there to keep all experts in use. In so small a layer it gains little accuracy.)

**Break it on purpose.** Delete the last line of `backward`, the one that updates `self.router`, so that the router keeps its random starting weights. The two middle lines become:

```text
8 experts, top 2, unbalanced  error 0.370  traffic  1%  9% 18% 19% 19% 16% 11%  8%
8 experts, top 2, balanced    error 0.386  traffic 12% 13% 12% 14% 11% 13% 12% 12%
```

Two lessons. A router that never learns still beats the small dense layer (0.370 against 0.414), because even a fixed random split gives each expert an easier job than the whole task. And a router that learns is worth a good deal more (0.308). Routing is doing real work.

**Break it a second way.** Put the line back, and in `main` change the balanced run's `8, 2, 4, True` to `8, 1, 4, True`: one expert per token. The error rises to 0.449. Part of that is fair, since each token now uses half the parameters. The rest is Step 5: with one chosen expert the mixing weight is always 1, `d_score` is always 0, and this router cannot learn at all.

### Take it further

1. Replace bias adjustment with the Switch Transformer's fine. Compute each expert's fraction of tokens `f` and its average softmax probability over all experts `P`, add `0.01 × n_experts × sum(f × P)` to the loss, and work out the extra gradient on the router. Compare the traffic and the error with bias adjustment. (With `p` for the softmax over all experts, the extra gradient on the scores is `0.01 * n_experts * p * (f - (p * f).sum(axis=1, keepdims=True)) / 64`. At 0.01 it changes almost nothing: some experts still starve. At 1 the traffic is even, and the error, averaged over seeds 0 to 5, is 0.262 against 0.244 with bias adjustment.)
2. Add a shared expert that every token always uses, and give the routed experts a smaller hidden size so that the active parameter count stays at 128. Does the error improve? (No. A shared expert of hidden size 4 and routed ones of size 2 give 0.315 on average over seeds 0 to 5, against 0.244. Each kind of token has its own random matrix here, so there is nothing common to share. Text has a lot of it.)
3. Make top 1 trainable the way the Switch Transformer does: take the chosen expert's weight from a softmax over all eight scores, so that it is no longer always 1. Compare it with the second experiment above on several seeds, as one seed misleads here. (Seeds 0 to 5 average 0.46 against 0.68. At seed 0 it is the worse one, 0.595 against 0.449.)
4. Keep the active size at 128 and vary the shape: 4 experts of hidden size 4 with top 2, then 16 experts of hidden size 2 with top 4. Step 8 says more, smaller experts give more combinations. See whether that helps at this tiny scale, and think about why it might not. (It does not. Over seeds 0 to 5 the errors average 0.292 and 0.280, against 0.244 for the page's shape. Four experts store only half as much. Sixteen experts of size 2 are too narrow: each can pass on only two numbers.)
5. Print the traffic every 300 steps of the unbalanced run. When do the two experts drop out, and do they ever come back? (They are down to 0.3% and 0.8% by step 300 already. Stray tokens still reach them, 252 and 36 of the 128,000 places in the last 1,000 steps, and that is not enough to come back.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
moe_layer(token):
    scores = token · router                    # one score per expert
    chosen = the k experts with the highest (scores + bias)
    weights = softmax(scores of chosen)        # the bias is not used here
    return sum over chosen of weights[e] * expert[e](token)

learn from one batch:
    each chosen expert:  gradient as for any MLP, scaled by its weight
    router:              raise scores of chosen experts that helped more
                         than the token's average, lower the others
    unchosen experts:    nothing

# keep traffic even (bias adjustment)
after each batch:
    for each expert:
        if it received more than its share: lower its bias a notch
        else: raise it a notch
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""A mixture-of-experts layer you can train: routing, sparsity, starved experts and the fix."""
import numpy as np

KINDS, D = 8, 8


def route(scores: np.ndarray, k: int, bias: np.ndarray | float = 0.0) -> np.ndarray:
    """One row per token, one column per expert: the mixing weight, or 0 for an expert that does not run."""
    ranked = scores + bias                                           # the bias only affects who is picked
    kth_best = np.sort(ranked, axis=1)[:, [-k]]
    chosen = ranked >= kth_best
    gate = np.where(chosen, np.exp(scores - scores.max(axis=1, keepdims=True)), 0.0)
    return gate / gate.sum(axis=1, keepdims=True)                    # softmax over the chosen scores only


class MoELayer:
    def __init__(self, n_experts: int, top_k: int, hidden: int, rng: np.random.Generator) -> None:
        self.n, self.k = n_experts, top_k
        self.router = rng.normal(0, 0.1, (D, n_experts))             # one column of weights per expert
        self.up = rng.normal(0, 0.5, (n_experts, D, hidden))         # each expert is a small MLP
        self.down = rng.normal(0, 0.5, (n_experts, hidden, D))
        self.bias = np.zeros(n_experts)

    def forward(self, x: np.ndarray) -> tuple[np.ndarray, tuple]:
        gate = route(x @ self.router, self.k, self.bias)
        y = np.zeros_like(x)
        work = []
        for e in range(self.n):
            rows = np.nonzero(gate[:, e])[0]                         # an expert sees only its own tokens
            hidden = np.maximum(0, x[rows] @ self.up[e])
            out = hidden @ self.down[e]
            y[rows] += gate[rows, e][:, None] * out
            work.append((rows, hidden, out))
        return y, (x, gate, work)

    def backward(self, d_y: np.ndarray, saved: tuple, lr: float) -> None:
        x, gate, work = saved
        d_gate = np.zeros_like(gate)
        for e, (rows, hidden, out) in enumerate(work):
            d_gate[rows, e] = (out * d_y[rows]).sum(axis=1)          # would more of this expert have hurt?
            d_out = gate[rows, e][:, None] * d_y[rows]               # blame, in proportion to its weight
            d_hidden = (d_out @ self.down[e].T) * (hidden > 0)
            self.down[e] -= lr * hidden.T @ d_out                    # no tokens, no update
            self.up[e] -= lr * x[rows].T @ d_hidden
        d_score = gate * (d_gate - (gate * d_gate).sum(axis=1, keepdims=True))
        self.router -= lr * x.T @ d_score                            # zero for experts a token did not use


def make_data(rng: np.random.Generator, n: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Eight kinds of token. Each kind lives in its own region and needs its own transformation."""
    centres = rng.normal(0, 1, (KINDS, D))
    maps = rng.normal(0, 1, (KINDS, D, D)) / np.sqrt(D)
    kind = rng.integers(0, KINDS, n)
    x = centres[kind] + rng.normal(0, 0.3, (n, D))
    target = np.zeros_like(x)
    for k in range(KINDS):
        target[kind == k] = x[kind == k] @ maps[k]
    return x, target, kind


def train(n_experts: int, top_k: int, hidden: int, balance: bool, seed: int = 0) -> tuple[float, np.ndarray]:
    rng = np.random.default_rng(seed)
    x, target, kind = make_data(rng, 2000)
    layer = MoELayer(n_experts, top_k, hidden, rng)
    for _ in range(3000):
        batch = rng.integers(0, len(x), 64)
        y, saved = layer.forward(x[batch])
        layer.backward((y - target[batch]) / len(batch), saved, lr=0.05)
        if balance:                                                  # busy experts down, idle ones up
            load = (saved[1] > 0).sum(axis=0)
            layer.bias -= 0.01 * np.sign(load - load.mean())
    y, (_, gate, _) = layer.forward(x)
    loss = float(((y - target) ** 2).sum(axis=1).mean() / 2)
    by_kind = np.array([(gate[kind == k] > 0).mean(axis=0) for k in range(KINDS)])
    return loss, by_kind                                             # share of each kind's tokens, per expert


def main() -> None:
    gate = route(np.array([[2.0, 0.5, 1.4, -1.0]]), k=2)             # one token, four experts
    print("one token, mixing weights:", np.round(gate[0], 2).tolist())

    per_expert = 2 * D * 4                                           # up and down matrices, hidden size 4
    print(f"8 experts store {8 * per_expert} parameters; a token uses {2 * per_expert} ({2 / 8:.0%})")

    runs = (("dense, 128 parameters", 1, 1, 8, False), ("8 experts, top 2, unbalanced", 8, 2, 4, False),
            ("8 experts, top 2, balanced", 8, 2, 4, True), ("dense, 512 parameters", 1, 1, 32, False))
    for name, n_experts, top_k, hidden, balance in runs:
        loss, by_kind = train(n_experts, top_k, hidden, balance)
        traffic = by_kind.mean(axis=0) / top_k
        shares = "" if n_experts == 1 else "  traffic " + " ".join(f"{s:3.0%}" for s in traffic)
        print(f"{name:29s} error {loss:.3f}{shares}")
        if balance:
            balanced = by_kind

    print("balanced run, percent of each kind's tokens sent to each expert:")
    for k, row in enumerate(balanced):
        print(f"  kind {k}:", " ".join(f"{v:3.0f}" for v in 100 * row))


if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
one token, mixing weights: [0.65, 0.0, 0.35, 0.0]
8 experts store 512 parameters; a token uses 128 (25%)
dense, 128 parameters         error 0.414
8 experts, top 2, unbalanced  error 0.311  traffic  0% 24% 23%  0% 14% 13% 16% 11%
8 experts, top 2, balanced    error 0.308  traffic 14% 12% 13% 12% 12% 13% 12% 12%
dense, 512 parameters         error 0.187
balanced run, percent of each kind's tokens sent to each expert:
  kind 0:  60  36   0   0   4   1  98   1
  kind 1:   0  22   7  67 100   0   5   0
  kind 2:  11   2   1   0  27  83   0  76
  kind 3:   0  22  97  30  33   0   1  16
  kind 4:  63  97   0   0   6  22  12   1
  kind 5:  82  18   0   0   0 100   0   0
  kind 6:   0   0 100   0   0   0   0 100
  kind 7:   2   1   0 100  16   0  80   0
```

## Where it shows up

<div class="callout callout-dated" markdown="1">
**As of December 2026:** mixture of experts is the usual design for large open-weight models. Closed frontier models do not publish their architecture, so its use there is widely assumed and unconfirmed.
</div>

| Model | Total | Active | Routed experts, chosen per token |
| --- | --- | --- | --- |
| Mixtral 8x7B (2023) | 46.7B | 12.9B | 8, 2 |
| DeepSeek-V3 (2024) | 671B | 37B | 256, 8, plus 1 shared |
| Qwen3-235B-A22B (2025) | 235B | 22B | 128, 8 |
| Kimi K2 (2025) | about 1T | about 32B | 384, 8, plus 1 shared |
| DeepSeek-V4-Pro (2026) | 1.6T | 49B | 384, 6, plus 1 shared |
| Kimi K3 (2026) | 2.8T | 104B | 896, 16, plus 2 shared |

Two things to read off the table. The active share fell from 28% to about 3% in two years and has stayed near there since, while the number of experts goes on growing. That is the direction Step 8 predicts: more, smaller experts. And "8x7B" does not mean eight 7 billion parameter models. Only the MLPs are multiplied by eight, while attention and the embeddings are stored once, which is why the total is 46.7 billion and not 56.

## The papers

Four papers carry the idea from a 1991 learning trick to the largest models in use. Read in this order, each one fixes the main complaint about the one before.

{% include paper.html id="jacobs-1991" %}

{% include paper.html id="shazeer-2017" %}

{% include paper.html id="fedus-2021" %}

{% include paper.html id="deepseek-2024" %}

## Limits

- **Memory follows the total.** A 671B model needs memory for 671B parameters. That rules out most single machines.
- **Networking can dominate.** When experts are spread over many GPUs, moving tokens to them and back can cost more time than the arithmetic saved.
- **Training is more delicate.** Collapse, starved experts and sudden instability are all extra ways to fail, and each has a knob to tune.
- **Harder to shrink.** Compressing a model to fewer bits per weight ([Efficient Inference](/ai/frontier/efficient-inference/)) works best when all parts see similar data. Rarely used experts see little, so they compress less predictably. Fine-tuning has the same problem: a small dataset may never reach most experts.
- **At small sizes, do not bother.** Below a few billion parameters a dense model fits on one device and is simpler in every way.

## Check yourself

<details class="check">
<summary>A model is labelled 235B-A22B. You have a server with enough memory for a 30B dense model. Can you run it, and if you could, about how fast would it be?</summary>
<p>You cannot run it: memory follows the total, 235 billion, because any token may need any expert. If you had the memory, each token would cost about as much arithmetic as a 22 billion parameter dense model, plus the cost of moving tokens between experts.</p>
</details>

<details class="check">
<summary>An expert has received no tokens for the last thousand training steps. Why is ordinary training unlikely to bring it back, and what does bias adjustment do about it?</summary>
<p>An expert's weights and its column of the router are only updated by tokens that used it. No tokens means no updates, so its scores stay low. It gets a token again only if the scores of other experts happen to fall, and one stray token changes little. Bias adjustment raises its bias a notch after every step in which it was under its share, until its biased score makes some token's top k. Then it runs, gets gradients, and can start to improve.</p>
</details>

<details class="check">
<summary>In DeepSeek-V3's balancing, the bias is added when choosing experts and left out when computing the mixing weights. What would go wrong if it were used for both?</summary>
<p>The mixing weights feed the output, so gradients flow through them. A bias in the weights would make a busy expert count for less in the answer than the router's learned scores say it should, which distorts the model's output and the router's own training signal. Used only for selection, the bias changes who runs and nothing else.</p>
</details>

<details class="check">
<summary>Two designs store the same total and use the same active size: 8 experts with 2 chosen, or 64 experts an eighth of the size with 16 chosen. Give one reason to prefer the second and one cost of it.</summary>
<p>The second has vastly more possible combinations of experts (8 choose 2 is 28; 64 choose 16 is about 5 × 10<sup>14</sup>), so tokens can be treated in finer-grained ways. The costs: each expert sees a smaller share of the data, so balancing matters more, and each token must be sent to 16 places and its 16 results gathered.</p>
</details>

<details class="check">
<summary>The program's dense layer with 512 parameters beats the mixture with 512 stored. So why would anyone build the mixture?</summary>
<p>Because the dense layer does four times the arithmetic on every token. At a fixed budget of work per token, the comparison is with the 128 parameter dense layer, and the mixture wins that clearly. You pay in memory to get quality that the compute budget alone would not buy.</p>
</details>
