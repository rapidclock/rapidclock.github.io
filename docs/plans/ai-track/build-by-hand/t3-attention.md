# Build it by hand: T3. Attention

Program: `code/t3_attention.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** Self-attention in fifteen lines, run on a five-word sentence where you can watch the word "bank" work out that it is next to a river.

**Before you start.** M1. [NumPy for this track](m0-numpy.md), builds 4 and 6.

## Build 1: Softmax

Attention ends by turning scores into weights that sum to 1.

```python
def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)
```

Exponentiate, then divide by the total. Subtracting the largest score first changes nothing mathematically and stops the exponential from overflowing. `axis=-1` means "along the last axis", so each row is normalised separately.

## Build 2: The attention function

Each word needs to gather information from the other words that matter to it. Attention does this with three vectors per word. A **query**: what am I looking for? A **key**: what do I offer? A **value**: what I will hand over if chosen.

```python
def attention(Q: np.ndarray, K: np.ndarray, V: np.ndarray, causal: bool = False) -> tuple[np.ndarray, np.ndarray]:
    scores = Q @ K.T / np.sqrt(K.shape[-1])        # how well does each query match each key?
    if causal:                                     # hide the future: word i may only see 0..i
        scores = np.where(np.tri(len(Q), dtype=bool), scores, -np.inf)
    weights = softmax(scores)                      # each row sums to 1
    return weights @ V, weights                    # blend the values by those weights
```

`Q @ K.T` takes the dot product of every query with every key: a table with one row per asking word and one column per answering word. Dividing by the square root of the vector size keeps the scores in a range where softmax is not too peaky. Softmax turns each row into weights, and `weights @ V` gives each word a blend of all the values, mixed in those proportions. When queries, keys and values all come from the same sentence this is **self-attention**.

## Build 3: Words as vectors

```python
words = ["the", "bank", "of", "the", "river"]
# Hand-made 4-number vectors: [is-place, money-ness, water-ness, is-filler]
X = np.array([
    [0.0, 0.0, 0.0, 1.0],   # the
    [1.0, 0.5, 0.5, 0.0],   # bank: ambiguous between money and water
    [0.0, 0.0, 0.0, 1.0],   # of
    [0.0, 0.0, 0.0, 1.0],   # the
    [1.0, 0.0, 1.0, 0.0],   # river
])
# Learned in a real model. Here: queries and keys look only at "place" and "water".
W_q = W_k = np.diag([2.0, 0.0, 2.0, 0.0])
W_v = np.eye(4)
```

To see what happens, the vectors are written by hand with four readable features. "bank" is half money, half water: ambiguous. In a real model the embeddings and the three matrices `W_q`, `W_k`, `W_v` are learned. Here the query and key matrices pick out "place" and "water", which amounts to the question "which words are places near water?".

## Build 4: Run it

```python
out, weights = attention(X @ W_q, X @ W_k, X @ W_v)
print("who 'bank' attends to:")
for word, w in zip(words, weights[1]):
    print(f"  {word:6s} {w:.2f}")
print("bank before:", X[1].tolist())
print("bank after: ", np.round(out[1], 2).tolist(), "<- more water than money now")
```

`weights[1]` is the row for "bank": how its attention is divided among the five words.

## Build 5: Hide the future

A model that generates text must not look at words that have not been written yet.

```python
_, causal_weights = attention(X @ W_q, X @ W_k, X @ W_v, causal=True)
print("with the future hidden, 'bank' sees:", np.round(causal_weights[1], 2).tolist())
```

With `causal=True`, scores for later positions are set to minus infinity before the softmax, which makes their weights exactly zero. `np.tri` builds the lower-triangle pattern of allowed positions. This is the **causal mask**.

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
who 'bank' attends to:
  the    0.03
  bank   0.35
  of     0.03
  the    0.03
  river  0.57
bank before: [1.0, 0.5, 0.5, 0.0]
bank after:  [0.91, 0.17, 0.74, 0.09] <- more water than money now
with the future hidden, 'bank' sees: [0.08, 0.92, 0.0, 0.0, 0.0]
```

"bank" should give most of its attention to "river", and its water feature should end up higher than its money feature. With the mask, its weights on positions after itself are exactly 0.

**Break it on purpose.** Change `scores = np.where(np.tri(len(Q), dtype=bool), scores, -np.inf)` to `scores = np.where(np.tri(len(Q), dtype=bool).T, scores, -np.inf)` and run it again. These lines change:

```text
with the future hidden, 'bank' sees: [0.0, 0.36, 0.03, 0.03, 0.59]
```

The mask is transposed, so each word sees only itself and the future. A model trained this way learns to copy the answer from the next position and is useless for generation. A mask the wrong way round is silent: nothing crashes.

## Take it further

- Change the sentence to "the bank of the loan" (give "loan" a money feature) and choose `W_q` and `W_k` so that "bank" resolves the other way.
- Add a second **head**: a second set of `W_q`, `W_k`, `W_v` asking a different question, with the two outputs joined together. T4 does this properly.
- Shuffle the order of the words and compare the output for "bank". Attention by itself has no idea of word order. T4 fixes that.
- Write the backward pass: given the gradient of a loss with respect to the output, compute it for `Q`, `K` and `V`. The softmax rule is in T6.
