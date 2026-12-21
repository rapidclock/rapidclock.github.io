---
title: "Attention"
description: "The mechanism at the heart of every modern AI model. Each word asks a question, every other word offers an answer, and the word updates itself with a weighted blend of what it found. Twelve lines of code."
level: Intermediate
time: 25 min
prereqs:
  - /ai/neural-networks/embeddings/
  - /ai/math/vectors-and-matrices/
next:
  - /ai/transformers/transformer-architecture/
papers:
  - bahdanau-2014
---

## The problem

In "the bank of the river", what does "bank" mean? Its embedding ([Embeddings](/ai/neural-networks/embeddings/)) is the same vector whether the sentence is about rivers or money. To get it right, the representation of "bank" must be adjusted using "river", three words away. An RNN ([Recurrent Networks](/ai/neural-networks/recurrent-networks/)) passes information along a chain and loses it; we want "bank" to reach "river" directly, and to learn *which* words to reach for.

## Building the idea

### Step 1: A soft lookup

A dictionary lookup takes a key and returns one value. Attention is a lookup that returns a *blend* of all values, weighted by how well each key matches your query. Nothing is selected outright, so the operation has a slope everywhere and can be trained by backpropagation.

### Step 2: Every word plays three roles

From each word's vector, compute three new vectors with three learned matrices:

- a **query**: what am I looking for?
- a **key**: what do I contain?
- a **value**: what do I pass on if someone attends to me?

For "bank" the query might mean "I am an ambiguous place word, looking for context about what kind". For "river" the key says "I am about water".

### Step 3: Score by dot product

How relevant is word *j* to word *i*? Take the dot product ([Vectors and Matrices](/ai/math/vectors-and-matrices/)) of *i*'s query with *j*'s key. Do it for every pair: for five words, a 5×5 table of scores. As matrices: `scores = Q @ Kᵀ`.

### Step 4: Turn each row of scores into weights

Apply softmax ([Logistic Regression](/ai/ml/logistic-regression/)) across each row, so each word's weights are positive and sum to 1. In the program, "bank" puts 0.57 on "river", 0.35 on itself and 0.03 on each filler word.

### Step 5: Blend the values

Each word's output is the weighted average of all the value vectors, using its row of weights. "bank" started as `[place 1.0, money 0.5, water 0.5]` and comes out as `[place 0.91, money 0.17, water 0.74]`. It has absorbed context: it is now a river bank.

### Step 6: One line

`output = softmax(Q @ Kᵀ / √d) @ V`. The division by the square root of the vector size keeps the scores from growing with dimension, which would make softmax pick a single winner and starve the gradient. This is **scaled dot-product attention**. When queries, keys and values all come from the same sequence, it is **self-attention**.

### Step 7: The model learns what to look for

The three matrices are weights. Nobody tells the model that "bank" should look at "river"; training on next-token prediction makes it discover that doing so reduces the loss. Trained models contain attention patterns that track subject and verb, pronoun and referent, opening and closing brackets.

### Step 8: Hide the future

A language model predicting token 6 must not see token 6 or anything after it. So before the softmax, set the scores for all later positions to minus infinity: their weights become exactly zero. This is the **causal mask**. With it, "bank" in the example can only see "the" and itself.

### Step 9: What attention ignores

Shuffle the input words and each word gets exactly the same output as before. Attention treats its input as a set; word order must be added separately (next page).

## The paper

{% include paper.html id="bahdanau-2014" %}

**The problem they had.** Encoder-decoder translation squeezed the source sentence into one vector ([Sequence to Sequence](/ai/neural-networks/sequence-to-sequence/)), and quality collapsed on long sentences.

**The idea.** Keep all the encoder's states. At each output word, let the decoder compute a relevance score for every source position, turn the scores into weights, and read a weighted average. The model learns to align source and target words by itself.

**What to read.** Section 3.1 and figure 3, the alignment heat maps: French words lighting up the English words they translate, including the reordering of adjectives and nouns. That figure convinced the field.

**What it changed.** It removed the bottleneck, and three years later "Attention Is All You Need" kept the attention and dropped the RNN.

## Try it yourself

TODO-TRY attention

<!--SPEC
Stage 720×420. Tokens in a row along the top and again down the left side,
with a matrix of `cell`s between them (row *i*, column *j* is how much token
*i* attends to token *j*). Below: for the selected token, three small bar
strips showing its vector before, the blend being built, and after.

- Presets with hand-built 4-number vectors as in the program: "the bank of the river" and "the bank raised interest rates" (same "bank" vector, a different result). A third preset, "the animal did not cross the street because it was tired", demonstrates pronoun resolution with hand-set matrices.
- Click a token to select it as the query. Frames: (1) show its query vector; (2) dot it with each key, bars of raw scores appear; (3) softmax turns scores into weights, the matrix row fills and arcs are drawn from the token to the others with thickness proportional to weight; (4) value vectors are scaled by weight and summed, the "after" strip fills.
- Fields: causal mask (off, on: the upper triangle of the matrix greys out and weights renormalise), temperature of the softmax (`range`, to show sharp versus diffuse attention), "Shuffle word order" action (outputs travel with their words, demonstrating order-blindness).
- Panel: the selected token's top two attended tokens and weights.

Things to try: select "bank" in both sentences and compare the "after" strips; turn on the mask and select the last token, then the first; shuffle the words and confirm each token's output is unchanged. SPEC-->

## Build it by hand

**What you will have at the end.** Self-attention in fifteen lines, run on a five-word sentence where you can watch the word "bank" work out that it is next to a river.

**Before you start.** [Vectors and Matrices](/ai/math/vectors-and-matrices/). [NumPy for this track](/ai/math/numpy/), builds 4 and 6.

### Build 1: Softmax

Attention ends by turning scores into weights that sum to 1.

```python
def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)
```

Exponentiate, then divide by the total. Subtracting the largest score first changes nothing mathematically and stops the exponential from overflowing. `axis=-1` means "along the last axis", so each row is normalised separately.

### Build 2: The attention function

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

### Build 3: Words as vectors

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

### Build 4: Run it

```python
out, weights = attention(X @ W_q, X @ W_k, X @ W_v)
print("who 'bank' attends to:")
for word, w in zip(words, weights[1]):
    print(f"  {word:6s} {w:.2f}")
print("bank before:", X[1].tolist())
print("bank after: ", np.round(out[1], 2).tolist(), "<- more water than money now")
```

`weights[1]` is the row for "bank": how its attention is divided among the five words.

### Build 5: Hide the future

A model that generates text must not look at words that have not been written yet.

```python
_, causal_weights = attention(X @ W_q, X @ W_k, X @ W_v, causal=True)
print("with the future hidden, 'bank' sees:", np.round(causal_weights[1], 2).tolist())
```

With `causal=True`, scores for later positions are set to minus infinity before the softmax, which makes their weights exactly zero. `np.tri` builds the lower-triangle pattern of allowed positions. This is the **causal mask**.

### Check it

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

### Take it further

- Change the sentence to "the bank of the loan" (give "loan" a money feature) and choose `W_q` and `W_k` so that "bank" resolves the other way.
- Add a second **head**: a second set of `W_q`, `W_k`, `W_v` asking a different question, with the two outputs joined together. [The Transformer](/ai/transformers/transformer-architecture/) does this properly.
- Shuffle the order of the words and compare the output for "bank". Attention by itself has no idea of word order. [The Transformer](/ai/transformers/transformer-architecture/) fixes that.
- Write the backward pass: given the gradient of a loss with respect to the output, compute it for `Q`, `K` and `V`. The softmax rule is in [Build a GPT from Scratch](/ai/transformers/build-a-gpt/).

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
attention(X):                         # X: one vector per token
    Q = X · W_q                       # what each token is looking for
    K = X · W_k                       # what each token offers
    V = X · W_v                       # what each token passes on
    scores = Q · transpose(K) / sqrt(size of a key)
    if causal:
        scores[i][j] = -infinity wherever j > i
    weights = softmax of each row of scores
    return weights · V                # each token: a blend of all values
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Self-attention in a dozen lines: every word asks a question, every word answers."""
import numpy as np

def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)

def attention(Q: np.ndarray, K: np.ndarray, V: np.ndarray, causal: bool = False) -> tuple[np.ndarray, np.ndarray]:
    scores = Q @ K.T / np.sqrt(K.shape[-1])        # how well does each query match each key?
    if causal:                                     # hide the future: word i may only see 0..i
        scores = np.where(np.tri(len(Q), dtype=bool), scores, -np.inf)
    weights = softmax(scores)                      # each row sums to 1
    return weights @ V, weights                    # blend the values by those weights

def main() -> None:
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

    out, weights = attention(X @ W_q, X @ W_k, X @ W_v)
    print("who 'bank' attends to:")
    for word, w in zip(words, weights[1]):
        print(f"  {word:6s} {w:.2f}")
    print("bank before:", X[1].tolist())
    print("bank after: ", np.round(out[1], 2).tolist(), "<- more water than money now")

    _, causal_weights = attention(X @ W_q, X @ W_k, X @ W_v, causal=True)
    print("with the future hidden, 'bank' sees:", np.round(causal_weights[1], 2).tolist())

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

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

TODO-INCODE

<!--INCODE
`t3_attention.py`. The `attention` function is four lines. Output: the weights for "bank", its vector before and
after, and its weights with the causal mask (`[0.08, 0.92, 0, 0, 0]`).
INCODE-->

## Where it shows up

- **Every transformer:** LLMs, vision transformers, speech models, protein folding (AlphaFold's core is attention over residues and pairs).
- **Retrieval:** dot-product scoring between a query and keys is the same operation as vector search ([Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)).
- **Interpretability:** attention maps are the first thing people look at to see what a model is using, with caveats ([Interpretability and Safety](/ai/frontier/interpretability-and-safety/)).

## Limits

- Every token is compared with every other: cost grows with the square of the sequence length. This is the main cost of long contexts ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)).
- No notion of order by itself.
- Attention weights show where information was read from, not what was done with it. They are suggestive, not an explanation.

## Check yourself

<details class="check">
<summary>What are the query, key and value of a token, in one phrase each?</summary>
<p>What it is looking for; what it advertises; what it hands over when attended to.</p>
</details>

<details class="check">
<summary>Why softmax, and not simply taking the best-matching token?</summary>
<p>A hard choice has no gradient. A weighted blend is differentiable, so the model can learn what to attend to.</p>
</details>

<details class="check">
<summary>What does the causal mask do and why is it needed?</summary>
<p>It zeroes attention to later positions, so a model trained to predict the next token cannot look at the answer.</p>
</details>

<details class="check">
<summary>You reverse the order of the input tokens. What happens to the attention output for each token?</summary>
<p>Nothing; each token gets the same output. Attention alone does not know positions.</p>
</details>
