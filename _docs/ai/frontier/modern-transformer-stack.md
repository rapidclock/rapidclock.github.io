---
title: "The Modern Transformer Stack"
description: "A 2026 model is recognisably the 2017 transformer, with half a dozen parts swapped. See what changed, why, and the two engineering ideas, the KV cache and prompt caching, that make long conversations affordable."
level: Advanced
time: 20 min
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

The transformer of [The Transformer](/ai/transformers/transformer-architecture/) is the 2017 design. Run it as written with a million-token context and it fails on three counts: learned position vectors do not exist beyond the trained length, generation recomputes the whole context for every new token, and attention's memory grows with the square of the length. Each has a standard fix.

## Building the idea

### Step 1: The block, then and now

Same skeleton: attention, MLP, residual stream. The swapped parts:

| Part | 2017 | Now | Why |
| --- | --- | --- | --- |
| Where normalisation goes | After each sub-layer | Before it ("pre-norm") | Keeps the residual stream a clean sum; deep stacks train stably. |
| Normalisation | LayerNorm | RMSNorm | Drops the mean subtraction; cheaper, works as well. |
| Position | Added sine waves or learned vectors | Rotary (RoPE) | Encodes relative distance; extends to longer contexts. |
| MLP activation | ReLU | SwiGLU or GELU | Smoother; small consistent gains. |
| Attention heads | Each has its own keys and values | Groups of heads share them (GQA) | Shrinks the KV cache several-fold. |
| MLP | One dense network | Often a mixture of experts | [Mixture of Experts](/ai/frontier/mixture-of-experts/). |

### Step 2: Rotary positions

Instead of adding a position vector to the token, *rotate* each pair of numbers in the query and key by an angle proportional to the token's position. When a query at position 5 meets a key at position 3, the rotations partly cancel and what is left depends only on the difference, 2. The program checks it: positions (5, 3) and (105, 103) give the identical score, and (5, 1) gives a different one. The model learns "two tokens back" once, and it applies anywhere in the context.

### Step 3: The KV cache

During generation, the keys and values of earlier tokens never change, because of the causal mask ([Attention](/ai/transformers/attention/)). So compute them once and keep them. Each new token then needs only its own query compared with the stored keys. In the program, generating 1,000 tokens takes 334 million comparisons without a cache and 500,000 with it. Every serving system does this. The price is memory: the cache holds a key and a value vector for every token, layer and head group, which for long contexts exceeds the size of the model's weights. This is why GQA matters and why long contexts cost more.

### Step 4: Prompt caching

The same idea across requests. If a thousand users share the same long system prompt, or one agent re-sends a growing conversation, the provider stores the KV cache for the shared prefix and bills the cached part at a fraction of the normal price. Practical consequence: put stable content first in your prompt and variable content last.

### Step 5: Making attention fit

The attention matrix for `n` tokens has `n²` entries. FlashAttention (2022) computes exactly the same result in blocks sized to fit the GPU's fast memory, never storing the full matrix, for a several-fold speed-up. It is in every framework. Exact attention over a million tokens is now ordinary; the limit is cost.

### Step 6: Long context is not long memory

A million-token window lets a model read a codebase or several books in one call. Models still use the middle of a long context less reliably than its ends, cost scales with length, and nothing persists between calls. Agents therefore manage context actively ([Tools and Agents](/ai/llms/tools-and-agents/)) instead of filling it.

## The papers

{% include paper.html id="su-2021" %}

**The idea.** Encode position by rotating query and key vectors so their dot product depends on relative position.

**What to read.** Section 3.2 and figure 1.

**What it changed.** RoPE is the position method in nearly every current LLM.

{% include paper.html id="dao-2022" %}

**The idea.** The bottleneck is moving data to and from GPU memory, not arithmetic. Reorder the computation into tiles that stay in fast memory.

**What to read.** Sections 1 and 3.1.

**What it changed.** Long contexts became practical without approximating attention.

## Try it yourself

{% include viz.html type="kv-cache" %}

In KV cache mode each row is one generation step and each cell one comparison of a query with a key; the counts match the program's. In Rotary positions mode a query and a key are drawn as arrows, each turned by its position; the score is their dot product.

1. Generate 24 tokens with the cache off, then on, and compare the counters. Then turn on the shared prompt prefix: the first rows are loaded, not computed, which is what prompt caching sells.
2. In Rotary positions, press "Shift both by 1" a few times. Both arrows turn together and the score does not move. Then move one slider alone.

## Build it by hand

**What you will have at the end.** Rotary position embeddings in eight lines with a test of their defining property, and a count that shows why every LLM keeps a cache while it generates.

**Before you start.** [The Transformer](/ai/transformers/transformer-architecture/). [NumPy for this track](/ai/math/numpy/), build 2.

### Build 1: Rotate vectors by their position

[The Transformer](/ai/transformers/transformer-architecture/) added a position vector to each token. Current models encode position inside attention itself, by rotating queries and keys.

```python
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

Treat the vector as a list of pairs of numbers, each pair a point on a plane. Rotate each pair by an angle proportional to the token's position, with a different speed for each pair (fast for the first pairs, slow for the last). `0::2` and `1::2` select the first and second member of every pair. This is **RoPE**, rotary position embedding.

### Build 2: Test the property that matters

```python
rng = np.random.default_rng(0)
q, k = rng.normal(0, 1, 8), rng.normal(0, 1, 8)

# RoPE: the score depends only on how far apart two tokens are.
near = rope(q, 5) @ rope(k, 3)
far = rope(q, 105) @ rope(k, 103)
other = rope(q, 5) @ rope(k, 1)
print(f"positions (5, 3): {near:.4f}   (105, 103): {far:.4f}   same gap, same score: {bool(np.isclose(near, far))}")
print(f"positions (5, 1): {other:.4f}   different gap, different score")
```

A dot product between two rotated vectors depends only on the difference between their angles. So the attention score between a query at position 5 and a key at position 3 equals the score at positions 105 and 103: the model sees how far apart two tokens are, not where they sit. That is what you want for language, and it is why a model trained on short texts still behaves sensibly at positions it has rarely seen.

### Build 3: Count the work of generating

```python
def attention_dot_products(n_tokens: int, cache: bool) -> int:
    """Query-key comparisons needed to generate n tokens one at a time."""
    total = 0
    for t in range(1, n_tokens + 1):
        # Without a cache the whole prefix is recomputed: t queries x t keys.
        # With one, old keys and values are stored: only the new query runs.
        total += t if cache else t * t
    return total
```

Generating token `t` without any memory means rerunning attention over the whole prefix: `t` queries against `t` keys. But the keys and values of earlier tokens never change, because of the causal mask. Store them, and each new token needs only its own query against the stored keys. That store is the **KV cache**.

```python
for n in (100, 1000):
    slow, fast = attention_dot_products(n, False), attention_dot_products(n, True)
    print(f"generate {n:4d} tokens: {slow:,} comparisons without a cache, {fast:,} with ({slow / fast:.0f}x fewer)")
```

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
positions (5, 3): -1.7631   (105, 103): -1.7631   same gap, same score: True
positions (5, 1): -1.3021   different gap, different score
generate  100 tokens: 338,350 comparisons without a cache, 5,050 with (67x fewer)
generate 1000 tokens: 333,833,500 comparisons without a cache, 500,500 with (667x fewer)
```

`same gap, same score: True`, and a saving that grows with the length generated.

**Break it on purpose.** Change `out[1::2] = x[0::2] * np.sin(angle) + x[1::2] * np.cos(angle)` to `out[1::2] = x[0::2] * np.sin(angle) - x[1::2] * np.cos(angle)` and run it again. These lines change:

```text
positions (5, 3): -1.4035   (105, 103): -0.4228   same gap, same score: False
positions (5, 1): -1.5082   different gap, different score
```

With that sign changed the operation is a reflection, not a rotation, and the relative-position property is lost: the same gap no longer gives the same score. The test on the next line exists to catch this.

### Take it further

- Check that `rope` does not change a vector's length.
- Implement the cache for [Attention](/ai/transformers/attention/)'s attention function: keep lists of keys and values, append one per new token, and confirm the output matches recomputing from scratch.
- Work out the memory the cache needs for a model with 80 layers, 100,000 tokens of context and 8,192 numbers per token at 2 bytes each. That figure is why long contexts are expensive.
- Replace layer norm with **RMSNorm**, which divides by the root mean square and skips subtracting the mean, and ReLU with **SwiGLU**. Both are standard in current models.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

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

def attention_dot_products(n_tokens: int, cache: bool) -> int:
    """Query-key comparisons needed to generate n tokens one at a time."""
    total = 0
    for t in range(1, n_tokens + 1):
        # Without a cache the whole prefix is recomputed: t queries x t keys.
        # With one, old keys and values are stored: only the new query runs.
        total += t if cache else t * t
    return total

def main() -> None:
    rng = np.random.default_rng(0)
    q, k = rng.normal(0, 1, 8), rng.normal(0, 1, 8)

    # RoPE: the score depends only on how far apart two tokens are.
    near = rope(q, 5) @ rope(k, 3)
    far = rope(q, 105) @ rope(k, 103)
    other = rope(q, 5) @ rope(k, 1)
    print(f"positions (5, 3): {near:.4f}   (105, 103): {far:.4f}   same gap, same score: {bool(np.isclose(near, far))}")
    print(f"positions (5, 1): {other:.4f}   different gap, different score")

    for n in (100, 1000):
        slow, fast = attention_dot_products(n, False), attention_dot_products(n, True)
        print(f"generate {n:4d} tokens: {slow:,} comparisons without a cache, {fast:,} with ({slow / fast:.0f}x fewer)")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
positions (5, 3): -1.7631   (105, 103): -1.7631   same gap, same score: True
positions (5, 1): -1.3021   different gap, different score
generate  100 tokens: 338,350 comparisons without a cache, 5,050 with (67x fewer)
generate 1000 tokens: 333,833,500 comparisons without a cache, 500,500 with (667x fewer)
```

`rope` is the whole of rotary positions. `freq` gives each pair of numbers its own speed, fast for the first pair and slow for the last, like the hands of a clock, so both short and long distances leave a mark. The two `out[...]` lines are the formula for turning a 2D point by an angle, applied to every pair at once: `x[0::2]` is every even-numbered entry, `x[1::2]` every odd one.

The check in `main` is the defining property: the query at 5 with the key at 3 scores exactly what the query at 105 with the key at 103 scores, because only the gap of two survives the dot product. `attention_dot_products` counts the work of generating one token at a time. Without a cache step `t` reruns `t` queries against `t` keys; with one it runs a single new query against `t` stored keys. Summed over 1,000 steps that is 333,833,500 comparisons against 500,500.

## Where it shows up

- **Every serving stack:** vLLM, llama.cpp, TensorRT-LLM and the providers' own systems are built around the KV cache.
- **API pricing:** cached input tokens are billed far below fresh ones.
- **Open model code:** Llama, Qwen, DeepSeek and Mistral releases use pre-norm, RMSNorm, RoPE, SwiGLU and GQA.

## Limits

- The cache trades memory for time; memory, not arithmetic, bounds how many long conversations a GPU can serve at once.
- A model trained on contexts up to some length degrades beyond it, whatever the position scheme.
- Cost per request still grows with context length.

<div class="callout callout-dated" markdown="1">
**As of December 2026.** Context windows of about one million tokens are standard on flagship models (stated on vendor pages for Gemini 4 Neon; reported for others). Cached input is typically priced at 2% to 10% of fresh input.
</div>

## Check yourself

<details class="check">
<summary>Why can keys and values of earlier tokens be reused during generation?</summary>
<p>With a causal mask, earlier positions never see later ones, so their vectors do not change when a token is appended.</p>
</details>

<details class="check">
<summary>What does the KV cache cost?</summary>
<p>Memory proportional to context length times layers times key-value width.</p>
</details>

<details class="check">
<summary>What property does RoPE give attention scores?</summary>
<p>They depend on the distance between two tokens, not on their absolute positions.</p>
</details>

<details class="check">
<summary>Why put the stable part of a prompt first?</summary>
<p>Caches match on prefixes. A change early in the prompt invalidates everything after it.</p>
</details>
