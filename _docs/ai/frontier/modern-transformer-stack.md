---
title: "The Modern Transformer Stack"
description: "A 2026 model is recognisably the 2017 transformer with half a dozen parts swapped. See what changed and why, build rotary positions and a working KV cache, and learn why a long conversation can need more memory than the model itself."
level: Advanced
time: 26 min
prereqs:
  - /ai/transformers/transformer-architecture/
next:
  - /ai/frontier/efficient-inference/
  - /ai/frontier/beyond-the-transformer/
papers:
  - dao-2022
  - su-2021
---

## The problem

[The Transformer](/ai/transformers/transformer-architecture/) described the 2017 design. Run that design as written on a conversation of 100,000 tokens and three things go wrong.

1. **It does not know where it is.** Each position gets a vector of its own, from sine waves in the paper, from a learned table in GPT-1 to GPT-3. The table ends at the longest text seen in training, so position 50,000 has no vector. Sine waves do give it one, but one that the model has never met.
2. **It repeats itself.** To produce token 50,001 it recomputes everything about the previous 50,000, although none of it has changed since the token before.
3. **It runs out of memory.** Attention compares every token with every other. For 100,000 tokens that is 10 billion scores, about 20 GB, for one attention head in one layer.

None of these needed a new architecture. Each has a standard fix, and the fixes are what separate a model you can download today from the one in the 2017 paper.

## Building the idea

### Step 1: The block, then and now

The skeleton is unchanged: attention, MLP, residual stream. These are the parts that were swapped.

| Part | 2017 | Now | Why |
| --- | --- | --- | --- |
| Where normalisation goes | After each sub-layer | Before it ("pre-norm") | The residual stream stays a plain running sum that no layer rescales, so very deep stacks train stably. |
| Normalisation | LayerNorm | RMSNorm | Skips subtracting the mean. Cheaper, and works as well. |
| Position | Added sine waves or learned vectors | Rotary (RoPE) | Steps 2 to 4. |
| MLP activation | ReLU | SwiGLU, sometimes GELU | SwiGLU has a gate: one half of the layer is multiplied by the other and so can be switched on and off. Small, consistent gains. |
| Attention heads | Each has its own keys and values | Groups of heads share them (GQA), or they are stored compressed | Step 6. |
| MLP | One dense network | Often a mixture of experts | [Mixture of Experts](/ai/frontier/mixture-of-experts/). |

Most rows are one-line upgrades. Three need real explanation, and they answer the three problems above: positions, the cache, and attention's memory.

### Step 2: What is wrong with adding a position vector

The 2017 way: give each position its own vector and add it to the token's embedding. Two things go wrong.

The first is the hard edge. A model with a learned table, trained on texts up to 4,096 tokens, has no vector for position 4,097. With sine waves it has one, and no practice in using it.

The second is subtler and matters more. Think about what attention wants to know. "The adjective right before this noun." "The opening bracket that this one closes." These are about **how far apart** two tokens are, not about where they sit in the document. With added vectors, the model sees absolute positions and has to work distance out for itself. The program shows the consequence. Take one query and one key and place them two apart, first at positions 5 and 3, then at 105 and 103:

```text
added position vectors, (5, 3): 1.8319   (105, 103): 2.9215
```

Same two tokens, same gap, different score. Whatever the model learns about "two tokens back" near the start of a text, it must learn again for every other place.

### Step 3: Rotate instead of add

**Rotary position embedding**, RoPE, changes the operation. Start with the smallest case: a query and a key that are each just two numbers. Two numbers are an arrow on a plane.

Do not add anything. **Turn** each arrow by an angle proportional to its position: the query at position 5 is turned by 5 units of angle, the key at position 3 by 3 units.

The attention score is the dot product of the two arrows, and a dot product depends on the angle *between* them. Both were turned, by different amounts, so the angle between them changed by exactly 5 − 3 = 2 units. Now move both tokens 100 places along. Each arrow turns by 100 more units, the angle between them does not change, and neither does the score.

The program checks it with two identical arrows:

```text
two arrows turned to positions 5 and 3: score -0.4161, cos(5 - 3) = -0.4161
```

Only the difference survived. The model learns "two tokens back" once and it holds everywhere, including at positions beyond anything in training, because no position needs a vector of its own.

### Step 4: Many pairs, many speeds

One arrow is not enough. Turn far enough and it comes back round, so a gap of 2 and a gap of 2 plus a full turn would look the same.

A real vector has hundreds of pairs, and RoPE turns each pair at its own speed: the first pairs fast, the last ones very slowly. It is the idea of a clock. The second hand tells nearby moments apart and repeats every minute. The hour hand barely moves in a minute and tells apart times that are hours apart. Read together they pin down any gap.

On a full vector of 8 numbers, the program gets:

```text
positions (5, 3): -1.7631   (105, 103): -1.7631   same gap, same score: True
positions (5, 1): -1.3021   different gap, different score
```

### Step 5: The KV cache: stop recomputing the past

Now the second problem. Recall how attention works for the newest token ([Attention](/ai/transformers/attention/)): its **query** is compared with the **key** of every earlier token, and the result decides how to mix their **values**.

When the model appends token 51 and runs again, what has changed about tokens 1 to 50? Nothing. A token in a language model may only look backwards (the causal mask), so no earlier token can see the new one. Their vectors come out the same at the first layer, therefore the same at the second, and so on up. Their keys and values at every layer are exactly what they were a moment ago.

So keep them. Compute each token's key and value once, store them, and for each new token compute only its own and compare its query with the store. That store is the **KV cache**.

The program runs a real attention layer over 50 tokens both ways:

```text
50 tokens: 1,275 key/value computations without a cache, 50 with. Same outputs: True
```

The outputs are identical, not close. The cache is not an approximation. Counting comparisons, generating 1,000 tokens costs 334 million without a cache and 500,000 with it. Every serving system does this.

### Step 6: What the cache costs, and why heads share

The cache trades time for memory, and the memory is large. It holds a key and a value for every token, at every layer, for every attention head.

Take a model shaped like Llama 3 70B: 80 layers, 64 heads, 128 numbers per head, 2 bytes per number. One conversation of 100,000 tokens needs

`2 × 80 layers × 100,000 tokens × 64 heads × 128 numbers × 2 bytes = 262 GB`

The model's own weights are 140 GB at that precision. **One long conversation's cache would be bigger than the model.**

This is what **grouped-query attention** (GQA) is for. Each head keeps its own query, but heads share keys and values in groups. With 8 sets of keys and values serving the 64 heads, the cache is 33 GB, an eighth of the size, for a small loss in quality. It is also why providers charge more for long contexts, and why memory, not arithmetic, limits how many conversations one GPU can serve at once.

### Step 7: Prompt caching: the same idea, across requests

A thousand users share the same long system prompt. An agent re-sends a growing conversation on every step. In both cases the start of the input is identical from one request to the next, so its keys and values are too. Providers keep the cache for that shared start and bill the cached tokens at a fraction of the normal price.

The cache only matches a **prefix**, and Step 5 says why. Change one token near the start and every token after it now sees something different, so all their keys and values change. Change the end and nothing before it is affected.

The practical rule follows: **put what never changes first and what changes last**. Instructions and reference documents at the top, the user's question at the bottom. A timestamp in the first line of a prompt throws the whole cache away on every request.

### Step 8: Making attention fit in memory

The third problem was the table of scores: for `n` tokens, `n × n` of them. For years the response was to approximate, comparing each token with only some of the others.

FlashAttention (2022) found that no approximation was needed. Nothing requires the whole table to exist at once. The method computes it in tiles small enough to fit in the GPU's fastest memory, uses each tile and discards it. The result is exactly the same numbers, with memory that grows with `n` and not with `n × n`, and it runs several times faster because the slow part was never the arithmetic. It was moving the table in and out of memory. Every framework now does this.

The comparisons themselves are all still made, so the arithmetic still grows with `n × n`. At a million tokens that hurts again. Some models built for such lengths therefore do skip comparisons, and are trained to work that way. DeepSeek-V4 (2026) is one.

### Step 9: A long context is not a long memory

A million-token window lets a model read a codebase or several books in one call. Three cautions remain. Models use the middle of a long context less reliably than its ends. Cost grows with every token in the window. And nothing persists between calls: the next request starts empty unless you send it all again. Agents therefore manage their context actively instead of filling it ([Tools and Agents](/ai/llms/tools-and-agents/)).

## What people get wrong

- **"Modern models use a new architecture."** They use the 2017 skeleton with the parts in the table swapped. Someone who understands the original block understands these.
- **"The KV cache is an approximation that trades quality for speed."** It reuses numbers that would come out the same if recomputed. In a real framework the last digits can differ, because one long matrix product rounds differently from many short ones. That is rounding, not approximation, so compare with `np.allclose` and not with `==`.
- **"Prompt caching stores the model's answers."** It stores the internal keys and values for the start of your prompt. The model still reads your question and generates a fresh reply. Two requests that differ in their first line share nothing.
- **"RoPE tells each token its position number."** Each vector is turned by its absolute position, but the only thing a score can see is the difference between two turns.
- **"FlashAttention approximates attention."** It computes exact attention in a different order.
- **"A million-token window means the model keeps a million tokens in mind."** It can attend to all of them. How well it uses them, especially in the middle, is a separate and weaker property.

## Try it yourself

{% include viz.html type="kv-cache" %}

In KV cache mode each row is one generation step and each cell one comparison of a query with a key. The counts match the program's. In Rotary positions mode a query and a key are drawn as arrows, each turned by its position, and the score is their dot product.

1. Generate 24 tokens with the cache off, then on, and compare the counters. Then turn on the shared prompt prefix: the first rows are loaded, not computed. That is what prompt caching sells.
2. In Rotary positions, press "Shift both by 1" a few times. Both arrows turn together and the score does not move. That is Step 3. Then move one slider alone and watch the score change.

## Build it by hand

You will build rotary positions in eight lines and test the property that defines them, show that added position vectors lack it, write a KV cache that produces the same outputs as recomputing everything, and work out how much memory the cache needs. About 80 lines of NumPy.

You need [Attention](/ai/transformers/attention/) for queries, keys and values, and [NumPy for this track](/ai/math/numpy/), builds 2 and 6.

### Build 1: Rotate vectors by their position

```python
import numpy as np


def rope(x: np.ndarray, position: int) -> np.ndarray:
    """Rotate each pair of numbers in x by an angle proportional to the position."""
    d = len(x)
    freq = 1 / 10000 ** (np.arange(0, d, 2) / d)
    angle = position * freq
    out = np.empty_like(x)
    out[0::2] = x[0::2] * np.cos(angle) - x[1::2] * np.sin(angle)
    out[1::2] = x[0::2] * np.sin(angle) + x[1::2] * np.cos(angle)
    return out
```

Treat the vector as a list of pairs, each pair an arrow on a plane. `x[0::2]` is the first number of every pair and `x[1::2]` the second. The two `out[...]` lines are the formula for turning an arrow by an angle, applied to every pair at once.

`freq` gives each pair its speed: 1 for the first pair, falling steadily to a tiny value for the last, as in Step 4. `angle` is the position times those speeds.

### Build 2: One query against the stored keys

```python
def attend(query: np.ndarray, keys: np.ndarray, values: np.ndarray) -> np.ndarray:
    """One query against all stored keys: softmax the scores, mix the values."""
    scores = keys @ query / np.sqrt(len(query))
    weights = np.exp(scores - scores.max())
    return (weights / weights.sum()) @ values
```

Attention for a single new token. `keys @ query` scores the query against every stored key at once, softmax turns the scores into weights, and the weights mix the stored values.

### Build 3: Generate with and without a cache

```python
def generate(tokens: np.ndarray, wq: np.ndarray, wk: np.ndarray, wv: np.ndarray, cache: bool) -> tuple[np.ndarray, int]:
    """Feed tokens in one at a time, as generation does. Returns every step's output and the work done."""
    outputs, keys, values, work = [], [], [], 0
    for t in range(len(tokens)):
        if not cache:
            keys, values = [], []                            # forget everything: redo the whole prefix
        for s in range(len(keys), t + 1):                    # with a cache, this runs once per step
            keys.append(rope(tokens[s] @ wk, s))
            values.append(tokens[s] @ wv)
            work += 1
        outputs.append(attend(rope(tokens[t] @ wq, t), np.array(keys), np.array(values)))
    return np.array(outputs), work
```

`tokens` holds one vector per token, and `wq`, `wk`, `wv` are the matrices that turn a token into its query, key and value. The loop feeds tokens in one at a time, as generation does.

Look at the inner loop's range. It starts at `len(keys)`. Without a cache the lists were just emptied, so it recomputes a key and a value for every token from 0 to `t`. With a cache the lists already hold tokens 0 to `t - 1`, so it runs once, for the new token only. `work` counts those computations. The keys are rotated by their positions with `rope`, and so is the query.

### Build 4: Count comparisons, and bytes

```python
def attention_dot_products(n_tokens: int, cache: bool) -> int:
    """Query-key comparisons needed to generate n tokens one at a time."""
    total = 0
    for t in range(1, n_tokens + 1):
        # Without a cache the whole prefix is recomputed: t queries x t keys.
        # With one, old keys and values are stored: only the new query runs.
        total += t if cache else t * t
    return total


def cache_gb(layers: int, tokens: int, kv_heads: int, head_width: int, bytes_each: int = 2) -> float:
    """Memory for one conversation's KV cache: a key and a value per token, layer and head."""
    return 2 * layers * tokens * kv_heads * head_width * bytes_each / 1e9
```

`attention_dot_products` counts query-key comparisons for a whole generation: step `t` costs `t × t` when the prefix is redone and `t` when only the new query runs. `cache_gb` is the multiplication from Step 6.

### Build 5: Run the experiments

```python
arrow = np.array([1.0, 0.0])                             # one pair of numbers: an arrow on a plane
print(f"two arrows turned to positions 5 and 3: score {rope(arrow, 5) @ rope(arrow, 3):.4f}, cos(5 - 3) = {np.cos(2):.4f}")

rng = np.random.default_rng(0)
q, k = rng.normal(0, 1, 8), rng.normal(0, 1, 8)

# RoPE: the score depends only on how far apart two tokens are.
near = rope(q, 5) @ rope(k, 3)
far = rope(q, 105) @ rope(k, 103)
other = rope(q, 5) @ rope(k, 1)
print(f"positions (5, 3): {near:.4f}   (105, 103): {far:.4f}   same gap, same score: {bool(np.isclose(near, far))}")
print(f"positions (5, 1): {other:.4f}   different gap, different score")

added = rng.normal(0, 1, (200, 8))                       # the 2017 way: one vector per position, added on
near, far = (q + added[5]) @ (k + added[3]), (q + added[105]) @ (k + added[103])
print(f"added position vectors, (5, 3): {near:.4f}   (105, 103): {far:.4f}   same gap, different score")

tokens = rng.normal(0, 1, (50, 8))
wq, wk, wv = rng.normal(0, 1, (3, 8, 8))
slow, slow_work = generate(tokens, wq, wk, wv, cache=False)
fast, fast_work = generate(tokens, wq, wk, wv, cache=True)
print(f"50 tokens: {slow_work:,} key/value computations without a cache, {fast_work} with. Same outputs: {bool(np.allclose(slow, fast))}")

for n in (100, 1000):
    slow, fast = attention_dot_products(n, False), attention_dot_products(n, True)
    print(f"generate {n:4d} tokens: {slow:,} comparisons without a cache, {fast:,} with ({slow / fast:.0f}x fewer)")

print(f"cache for 100,000 tokens, 80 layers: {cache_gb(80, 100_000, 64, 128):.0f} GB with 64 key/value heads, {cache_gb(80, 100_000, 8, 128):.0f} GB with 8")
```

In order: one pair of numbers turned to positions 5 and 3, against the cosine of the gap. Then a full vector at the same gap in two places, and at a different gap. Then the same test with added position vectors. Then 50 tokens generated both ways. Then the comparison counts and the memory.

### Check it

Run the complete program (it is under "In code"). It prints:

```text
two arrows turned to positions 5 and 3: score -0.4161, cos(5 - 3) = -0.4161
positions (5, 3): -1.7631   (105, 103): -1.7631   same gap, same score: True
positions (5, 1): -1.3021   different gap, different score
added position vectors, (5, 3): 1.8319   (105, 103): 2.9215   same gap, different score
50 tokens: 1,275 key/value computations without a cache, 50 with. Same outputs: True
generate  100 tokens: 338,350 comparisons without a cache, 5,050 with (67x fewer)
generate 1000 tokens: 333,833,500 comparisons without a cache, 500,500 with (667x fewer)
cache for 100,000 tokens, 80 layers: 262 GB with 64 key/value heads, 33 GB with 8
```

- Line 1: the score of two turned arrows is the cosine of the difference of their positions.
- Lines 2 and 3: `same gap, same score: True`.
- Line 4: added vectors give two different scores for the same gap.
- Line 5: the cache does a twenty-fifth of the work, and `Same outputs: True`.
- The last line is the 262 GB and 33 GB of Step 6.

**Break it on purpose.** In `rope`, change `out[1::2] = x[0::2] * np.sin(angle) + x[1::2] * np.cos(angle)` to use a minus sign: `x[0::2] * np.sin(angle) - x[1::2] * np.cos(angle)`. Lines 2 and 3 become:

```text
positions (5, 3): -1.4035   (105, 103): -0.4228   same gap, same score: False
positions (5, 1): -1.5082   different gap, different score
```

With that sign changed the operation is no longer a rotation. It also squeezes and stretches each arrow, by an amount that depends on its position. Two such turns do not cancel, and the relative-position property is gone. One character, and the model is back to learning every position separately.

### Take it further

1. Check that `rope` does not change a vector's length. Why does that matter for the scale of attention scores? (`q` has length 1.8627 at position 0 and at position 1,000,000. A dot product is never larger than the two lengths multiplied, so the scores stay in the same range however long the text gets.)
2. Stack two attention layers and cache both. Draw their weights with `rng.normal(0, 0.3, (3, 8, 8))`. Then change the first token and count how many cached keys in layer 2 are now wrong. (All 50. Change the last token instead and it is 1.) That is why prompt caches match prefixes only. With the program's larger weights `np.isclose` finds fewer than 50, because many tokens then give the first one almost no attention.
3. Add grouped-query attention: 8 heads with their own query matrices that share 2 sets of keys and values. By how much does `cache_gb` shrink? (To a quarter: 2 sets in place of 8. With 2 sets the 100,000 tokens of Step 6 need 8 GB.)
4. Replace layer norm with **RMSNorm**, which divides by the root mean square and skips subtracting the mean, and ReLU with **SwiGLU**, in the block from [The Transformer](/ai/transformers/transformer-architecture/). SwiGLU has a third matrix, the gate: `g = x @ W_gate`, then `hidden = g / (1 + np.exp(-g)) * (x @ W_up)`. Make the middle 8/3 of the width. (42 numbers in place of 64, and 3,040 weights in place of 3,072. The tests for the mask and for word order print the same as before, and without the residual tokens 3 and 4 still end up alike, +1.00.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
rope(vector, position):
    for each pair (a, b) in vector, with its own speed:
        angle = position * speed
        (a, b) = (a cos(angle) - b sin(angle),  a sin(angle) + b cos(angle))

generate with a KV cache:
    cache = empty
    for each new token:
        key, value = project(token); rotate key by its position
        append (key, value) to cache          # computed once, kept
        query = project(token); rotate by its position
        output = attend(query, all cached keys, all cached values)

prompt caching:
    if the start of this request matches a stored prefix:
        load that prefix's cache; compute only what follows
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Two upgrades every modern LLM has: rotary positions (RoPE) and the KV cache."""
import numpy as np


def rope(x: np.ndarray, position: int) -> np.ndarray:
    """Rotate each pair of numbers in x by an angle proportional to the position."""
    d = len(x)
    freq = 1 / 10000 ** (np.arange(0, d, 2) / d)
    angle = position * freq
    out = np.empty_like(x)
    out[0::2] = x[0::2] * np.cos(angle) - x[1::2] * np.sin(angle)
    out[1::2] = x[0::2] * np.sin(angle) + x[1::2] * np.cos(angle)
    return out


def attend(query: np.ndarray, keys: np.ndarray, values: np.ndarray) -> np.ndarray:
    """One query against all stored keys: softmax the scores, mix the values."""
    scores = keys @ query / np.sqrt(len(query))
    weights = np.exp(scores - scores.max())
    return (weights / weights.sum()) @ values


def generate(tokens: np.ndarray, wq: np.ndarray, wk: np.ndarray, wv: np.ndarray, cache: bool) -> tuple[np.ndarray, int]:
    """Feed tokens in one at a time, as generation does. Returns every step's output and the work done."""
    outputs, keys, values, work = [], [], [], 0
    for t in range(len(tokens)):
        if not cache:
            keys, values = [], []                            # forget everything: redo the whole prefix
        for s in range(len(keys), t + 1):                    # with a cache, this runs once per step
            keys.append(rope(tokens[s] @ wk, s))
            values.append(tokens[s] @ wv)
            work += 1
        outputs.append(attend(rope(tokens[t] @ wq, t), np.array(keys), np.array(values)))
    return np.array(outputs), work


def attention_dot_products(n_tokens: int, cache: bool) -> int:
    """Query-key comparisons needed to generate n tokens one at a time."""
    total = 0
    for t in range(1, n_tokens + 1):
        # Without a cache the whole prefix is recomputed: t queries x t keys.
        # With one, old keys and values are stored: only the new query runs.
        total += t if cache else t * t
    return total


def cache_gb(layers: int, tokens: int, kv_heads: int, head_width: int, bytes_each: int = 2) -> float:
    """Memory for one conversation's KV cache: a key and a value per token, layer and head."""
    return 2 * layers * tokens * kv_heads * head_width * bytes_each / 1e9


def main() -> None:
    arrow = np.array([1.0, 0.0])                             # one pair of numbers: an arrow on a plane
    print(f"two arrows turned to positions 5 and 3: score {rope(arrow, 5) @ rope(arrow, 3):.4f}, cos(5 - 3) = {np.cos(2):.4f}")

    rng = np.random.default_rng(0)
    q, k = rng.normal(0, 1, 8), rng.normal(0, 1, 8)

    # RoPE: the score depends only on how far apart two tokens are.
    near = rope(q, 5) @ rope(k, 3)
    far = rope(q, 105) @ rope(k, 103)
    other = rope(q, 5) @ rope(k, 1)
    print(f"positions (5, 3): {near:.4f}   (105, 103): {far:.4f}   same gap, same score: {bool(np.isclose(near, far))}")
    print(f"positions (5, 1): {other:.4f}   different gap, different score")

    added = rng.normal(0, 1, (200, 8))                       # the 2017 way: one vector per position, added on
    near, far = (q + added[5]) @ (k + added[3]), (q + added[105]) @ (k + added[103])
    print(f"added position vectors, (5, 3): {near:.4f}   (105, 103): {far:.4f}   same gap, different score")

    tokens = rng.normal(0, 1, (50, 8))
    wq, wk, wv = rng.normal(0, 1, (3, 8, 8))
    slow, slow_work = generate(tokens, wq, wk, wv, cache=False)
    fast, fast_work = generate(tokens, wq, wk, wv, cache=True)
    print(f"50 tokens: {slow_work:,} key/value computations without a cache, {fast_work} with. Same outputs: {bool(np.allclose(slow, fast))}")

    for n in (100, 1000):
        slow, fast = attention_dot_products(n, False), attention_dot_products(n, True)
        print(f"generate {n:4d} tokens: {slow:,} comparisons without a cache, {fast:,} with ({slow / fast:.0f}x fewer)")

    print(f"cache for 100,000 tokens, 80 layers: {cache_gb(80, 100_000, 64, 128):.0f} GB with 64 key/value heads, {cache_gb(80, 100_000, 8, 128):.0f} GB with 8")


if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
two arrows turned to positions 5 and 3: score -0.4161, cos(5 - 3) = -0.4161
positions (5, 3): -1.7631   (105, 103): -1.7631   same gap, same score: True
positions (5, 1): -1.3021   different gap, different score
added position vectors, (5, 3): 1.8319   (105, 103): 2.9215   same gap, different score
50 tokens: 1,275 key/value computations without a cache, 50 with. Same outputs: True
generate  100 tokens: 338,350 comparisons without a cache, 5,050 with (67x fewer)
generate 1000 tokens: 333,833,500 comparisons without a cache, 500,500 with (667x fewer)
cache for 100,000 tokens, 80 layers: 262 GB with 64 key/value heads, 33 GB with 8
```

## Where it shows up

- **Every serving stack:** vLLM, llama.cpp, TensorRT-LLM and the providers' own systems are built around the KV cache.
- **API pricing:** cached input tokens are billed far below fresh ones.
- **Open model code:** Llama 3, Qwen3, DeepSeek-V3 and Mistral Large 3 all use RMSNorm, RoPE and SwiGLU. To keep the cache small, Llama 3 and Qwen3 use GQA. The other two store one short compressed vector per token and compute keys and values from it (**multi-head latent attention**, MLA).

## The papers

{% include paper.html id="su-2021" %}

{% include paper.html id="dao-2022" %}

## Limits

- **The cache trades memory for time.** Memory, not arithmetic, bounds how many long conversations a GPU can serve at once.
- **Extending is not the same as working.** Rotary positions are defined at any length, but a model trained on contexts up to some length still degrades beyond it.
- **Cost grows with context.** Every token in the window is paid for on every request, cached or not, only at different rates.

<div class="callout callout-dated" markdown="1">
**As of December 2026:** context windows of about one million tokens are common on flagship models, and cached input is typically billed at a small fraction of the price of fresh input. Check your provider's pricing page for the exact rates and for how long a cache is kept.
</div>

## Check yourself

<details class="check">
<summary>During generation, why can the keys and values of earlier tokens be reused at every layer, and not only the first?</summary>
<p>A token may only attend to tokens before it. Appending a new token therefore changes nothing that any earlier token can see, so each earlier token's vector comes out of layer 1 unchanged, which means its input to layer 2 is unchanged, and so on. Its keys and values are the same at every layer.</p>
</details>

<details class="check">
<summary>Your prompt is: today's date, then 20,000 tokens of fixed instructions, then the user's question. Your cache hit rate is zero. Why, and what is the fix?</summary>
<p>Caches match on prefixes. The date is the first thing in the prompt and changes, so every token after it sees a different past and none of the stored keys and values apply. Move the date to the end, next to the question, and the 20,000 fixed tokens become a stable prefix.</p>
</details>

<details class="check">
<summary>A query at position 40 and a key at position 37 produce some attention score under RoPE. Name another pair of positions guaranteed to give the same score, and say why.</summary>
<p>Any pair three apart in the same order, such as 1,040 and 1,037. Moving both tokens by the same amount turns both vectors by the same extra angle in every pair, which leaves the angles between them, and so the dot product, unchanged.</p>
</details>

<details class="check">
<summary>A model has 64 attention heads. Grouped-query attention gives it 8 sets of keys and values. What shrinks, by how much, and what does not shrink?</summary>
<p>The KV cache shrinks eightfold, because it stores keys and values and there are now 8 sets per layer in place of 64. The two matrices that make the keys and values shrink eightfold too. The number of queries, the number of comparisons and the size of the rest of the model are unchanged.</p>
</details>

<details class="check">
<summary>Someone says FlashAttention made long contexts possible by skipping most comparisons. What is wrong with that?</summary>
<p>It skips none. It computes every score, in tiles that fit in fast memory, and never stores the whole table. The output is the same as that of ordinary attention. Methods that do skip comparisons are a separate idea: they save arithmetic, which FlashAttention does not.</p>
</details>
