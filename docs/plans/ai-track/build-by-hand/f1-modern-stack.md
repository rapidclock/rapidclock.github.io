# Build it by hand: F1. The modern transformer stack

Program: `code/f1_modern_stack.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** Rotary position embeddings in eight lines with a test of their defining property, and a count that shows why every LLM keeps a cache while it generates.

**Before you start.** T4. [NumPy for this track](m0-numpy.md), build 2.

## Build 1: Rotate vectors by their position

T4 added a position vector to each token. Current models encode position inside attention itself, by rotating queries and keys.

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

## Build 2: Test the property that matters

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

## Build 3: Count the work of generating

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

## Check it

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

## Take it further

- Check that `rope` does not change a vector's length.
- Implement the cache for T3's attention function: keep lists of keys and values, append one per new token, and confirm the output matches recomputing from scratch.
- Work out the memory the cache needs for a model with 80 layers, 100,000 tokens of context and 8,192 numbers per token at 2 bytes each. That figure is why long contexts are expensive.
- Replace layer norm with **RMSNorm**, which divides by the root mean square and skips subtracting the mean, and ReLU with **SwiGLU**. Both are standard in current models.
