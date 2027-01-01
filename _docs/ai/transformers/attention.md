---
title: "Attention"
description: "The mechanism at the heart of nearly every large AI model. Each word asks a question, every other word offers an answer, and the word updates itself with a weighted blend of what it found. Work one example by hand, number by number, then write it in ten lines."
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

What does "bank" mean in "the bank of the river"?

Its embedding ([Embeddings](/ai/neural-networks/embeddings/)) cannot say. A word has one embedding, so "bank" starts as the same vector here as in "the bank raised interest rates". Somewhere between input and output, the vector for "bank" has to be *adjusted* by the word "river", three positions away.

A recurrent network ([Recurrent Networks](/ai/neural-networks/recurrent-networks/)) does this by passing a summary along the sentence one word at a time, and the summary fades with distance. We want something more direct. "bank" should be able to reach straight to "river", however far away it is. And the model should *learn* which words are worth reaching for, because nobody can write those rules by hand.

## Building the idea

### Step 1: A lookup that returns a blend

Start from something familiar. A dictionary lookup takes a key, finds the one entry that matches exactly, and returns its value. All or nothing.

Attention is a lookup with the "exactly" relaxed. Every entry is compared with what you asked for and gets a score for how well it matches. You get back a **blend** of all the values, weighted by those scores. A good match contributes a lot and a poor match almost nothing.

Why a blend and not just the best match? Because picking a winner is a jump: nudge the scores slightly and the answer either stays the same or changes completely. Training needs to know which way to nudge, and a jump has no slope to follow ([Backpropagation](/ai/neural-networks/backpropagation/)). A blend changes smoothly, so it can be trained.

### Step 2: Every word plays three roles

In a sentence, every word is both asking and being asked. So from each word's vector the model computes three new vectors, using three learned matrices.

- A **query**: what am I looking for?
- A **key**: what do I have to offer?
- A **value**: what do I hand over, if someone attends to me?

For "bank", the query says something like "I am a place of some kind; which kind?". For "river", the key says "I am a place, and I am about water".

The example on this page uses vectors of four hand-made numbers, `[place, money, water, filler]`, so you can read them. "bank" is `[1, 0.5, 0.5, 0]`: a place, half money, half water. "river" is `[1, 0, 1, 0]`. "the" and "of" are `[0, 0, 0, 1]`.

### Step 3: Score every pair with a dot product

How relevant is word *j* to word *i*? Take the dot product ([Vectors](/ai/math/vectors/)) of *i*'s query with *j*'s key. The dot product is large when two vectors point the same way, which is exactly "what I want matches what you offer".

In the example the query and key matrices keep only "place" and "water", doubled. So "bank" asks with `[2, 0, 1, 0]`, and its scores against each word's key are:

| "bank" against | Key | Dot product | Divided by 2 |
| --- | --- | --- | --- |
| the | `[0, 0, 0, 0]` | 0 | 0 |
| bank | `[2, 0, 1, 0]` | 5 | 2.5 |
| of | `[0, 0, 0, 0]` | 0 | 0 |
| the | `[0, 0, 0, 0]` | 0 | 0 |
| river | `[2, 0, 2, 0]` | 6 | 3 |

"river" scores highest. (The division by 2 is explained in Step 6.) Doing this for all five words at once gives a 5×5 table of scores, which in code is one line: `scores = Q @ K.T`.

### Step 4: Turn scores into weights

Scores can be any size. Weights for a blend should be positive and add up to 1. Softmax ([Softmax and Likelihood](/ai/math/softmax-and-likelihood/)) does the conversion: raise *e* to each score and divide by the total.

`e^0 = 1` three times, `e^2.5 = 12.2`, `e^3 = 20.1`. The total is 35.3. So "bank" gives:

```text
  the    0.03
  bank   0.35
  of     0.03
  the    0.03
  river  0.57
```

More than half of its attention goes to "river", a third to itself, and almost none to the filler words.

### Step 5: Blend the values

The new vector for "bank" is the weighted average of every word's value, using those weights. Here values are just the original vectors.

`0.57 × river + 0.35 × bank + 0.03 × the + 0.03 × of + 0.03 × the`

```text
bank before: [1.0, 0.5, 0.5, 0.0]
bank after:  [0.91, 0.17, 0.74, 0.09] <- more water than money now
```

Water went from 0.5 to 0.74 and money from 0.5 to 0.17. The vector for "bank" has absorbed its context. It is now a river bank. That is all attention does: every word rewrites itself as a mixture of the words it found relevant.

### Step 6: One line, and why the square root

The whole computation is:

`output = softmax(Q @ K.T / √d) @ V`

where `d` is the size of the key vectors. This is **scaled dot-product attention**. When queries, keys and values all come from the same sentence it is **self-attention**.

Why divide? A dot product adds up one term per dimension, so longer vectors give larger scores: about √d times larger ([Averages, Spread and Estimates](/ai/math/spread-and-estimates/)). With 4 numbers per vector, typical scores are a few units apart. With 1,024 they are dozens apart, and softmax of scores 30 apart puts essentially 100% on one word. That is the hard pick-a-winner lookup of Step 1 again, with no slope to train on. Dividing by `√d` keeps the scores in the same modest range whatever the vector size. In the example `d = 4`, hence the division by 2.

### Step 7: Nobody tells it what to look for

The three matrices are weights, learned like any others. No one programs "bank should look at river". Training on next-token prediction ([Language Models](/ai/transformers/language-models/)) finds that a model which does so predicts better, and the gradient pushes the matrices that way.

What trained models end up doing with this is varied and often readable: a verb finding its subject, a pronoun finding the noun it stands for, a closing bracket finding its opener.

### Step 8: Hide the future

A language model is trained to predict token 6 from tokens 1 to 5. If token 5's attention could look at token 6, the model would simply copy the answer and learn nothing.

So before the softmax, set the score for every *later* position to minus infinity. Softmax turns minus infinity into a weight of exactly zero. This is the **causal mask**. With it, "bank" can see only "the" and itself:

```text
with the future hidden, 'bank' sees: [0.08, 0.92, 0.0, 0.0, 0.0]
```

"river" comes later, so here "bank" cannot use it. In a model that reads left to right, the disambiguation happens the other way round: when "river" arrives, it can look back at "bank".

### Step 9: What attention cannot see

Take the mask off again and shuffle the words of the sentence. Each word still has the same query, the same keys to compare with, the same values to blend. Each word gets exactly the same output as before.

Attention treats its input as a bag of words, not a sequence. "Dog bites man" and "man bites dog" look the same to it. (The mask lets a little order through, because a word that moves sees other words. That is a side effect, not a sense of order.) Word order has to be supplied separately, which is the first job of the next page.

## What people get wrong

- **"Attention picks the most relevant word."** It blends all of them. The weights are rarely all on one word, and the smoothness is what makes it trainable.
- **"Query, key and value are three different inputs."** In self-attention they are three views of the same word vectors, each produced by its own learned matrix.
- **"The attention weights explain the model's decision."** They show where information was read from. They do not show what was done with it afterwards, and a model has dozens of layers of this.
- **"Attention knows that 'river' comes after 'bank'."** By itself it has no idea of order. Position is added separately.
- **"The causal mask is a property of the model."** It is a choice made for a left-to-right predictor. A model trained with the mask also needs it while it writes, or its answers go wrong. Models that only read, such as BERT, leave it off.
- **"Every part of attention is equally expensive."** Two of its products involve every pair of words: `Q @ K.T` and `weights @ V`. Double the length and these two take four times the work, and the table of scores four times the memory. The products with `W_q`, `W_k` and `W_v` only double.

## Try it yourself

{% include viz.html type="attention" %}

This is the program's attention function on hand-made word vectors, one step per frame. The matrix holds every word's attention weights: row i, column j is how much word i takes from word j. One word is followed in detail: its query, its scores against every key, the softmax weights (the arcs over the sentence) and the blended output on the right. Click any word to follow it instead.

1. Follow "bank" in "the bank of the river", then in "the bank raised interest rates". The word starts with the same vector both times and comes out different, because what it blends in depends on its neighbours.
2. Turn the causal mask on and follow the last word, then the first. The last word can see everything before it; the first can see only itself, so its output is its own value.
3. Press Shuffle word order a few times with the mask off. Every word's output stays exactly the same: attention on its own has no idea of order.
4. In the pronoun sentence, follow "it" and then drag the temperature down to 0.25 and up to 3. Low temperature makes "it" take almost everything from "animal"; high temperature spreads its attention over the whole sentence.

## Build it by hand

**What you will have at the end.** Self-attention in ten lines, run on a five-word sentence where you can watch the word "bank" work out that it is next to a river.

**Before you start.** [Matrices](/ai/math/vectors-and-matrices/). [NumPy for this track](/ai/math/numpy/), builds 3 to 6.

### Build 1: Softmax

Attention turns its scores into weights that sum to 1.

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

- Change the sentence to "the bank of the loan" (give "loan" a money feature) and choose `W_q` and `W_k` so that "bank" resolves the other way. (`np.diag([2.0, 2.0, 0.0, 0.0])` is not enough. A loan is no place, so "bank" puts 68% on itself and its money stays at 0.49. Let both matrices look at money alone, `np.diag([0.0, 4.0, 0.0, 0.0])`, and "bank" comes out as `[0.11, 0.9, 0.06, 0.05]`.)
- Add a second **head**: a second set of `W_q`, `W_k`, `W_v` asking a different question, with the two outputs joined together. (Joined, they are 5 × 8. One more matrix, 8 × 4, brings each word back to 4 numbers.) [The Transformer](/ai/transformers/transformer-architecture/) does this properly.
- Shuffle the order of the words and compare the output for "bank". Then do it with `causal=True`. (Without the mask it is the same in every order. With the mask it depends on which words now stand before "bank".) Attention by itself has no idea of word order. [The Transformer](/ai/transformers/transformer-architecture/) fixes that.
- Write the backward pass: given the gradient of a loss with respect to the output, compute it for `Q`, `K` and `V`. The softmax rule is in [Build a GPT from Scratch](/ai/transformers/build-a-gpt/). (With `A` for the weights and `G` for the gradient of the output: `dV = A.T @ G`, `dA = G @ V.T`, `dS = A * (dA - (A * dA).sum(axis=1, keepdims=True))`. Then `dQ = dS @ K / np.sqrt(d)` and `dK = dS.T @ Q / np.sqrt(d)`. Compare them with finite differences.)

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
"""Self-attention in ten lines: every word asks a question, every word answers."""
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

"bank" puts 57% of its attention on "river" and 35% on itself, because those are the only words with any "place" or "water" in their keys; the three filler words get 3% each. Its output is the weighted blend of every value vector, so its water component rises from 0.5 to 0.74 and its money component falls from 0.5 to 0.17. With the causal mask, "bank" may only look at "the" and itself, so it keeps 92% of itself and learns nothing about rivers yet.

## Where it shows up

- **Every transformer:** LLMs, vision transformers, speech models, protein folding (AlphaFold's core is attention over residues and pairs).
- **Retrieval:** dot-product scoring between a query and keys is the same operation as vector search ([Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)).
- **Interpretability:** attention maps are the first thing people look at to see what a model is using. They can mislead: [Build a GPT from Scratch](/ai/transformers/build-a-gpt/) shows a model that is right without looking.

## The paper

{% include paper.html id="bahdanau-2014" %}

## Limits

- Every token is compared with every other: the number of comparisons grows with the square of the sequence length. While a model writes, memory is the tighter limit, because it keeps a key and a value for every earlier token ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)).
- No notion of order by itself.
- Attention weights show where information was read from, not what was done with it. They are suggestive, not an explanation.

## Check yourself

<details class="check">
<summary>What are the query, key and value of a token, in one phrase each?</summary>
<p>What it is looking for; what it offers to others looking; what it hands over when attended to.</p>
</details>

<details class="check">
<summary>"bank" scores 2.5 against itself, 3 against "river" and 0 against three filler words. Without a calculator, which gets the larger weight, and roughly how do the two compare?</summary>
<p>"river". Softmax weights are proportional to e raised to the score, so a score 0.5 higher means a weight about e^0.5 ≈ 1.65 times larger: 0.57 against 0.35.</p>
</details>

<details class="check">
<summary>Why softmax, and not simply taking the best-matching token?</summary>
<p>A hard choice jumps when the scores change and gives no gradient. A weighted blend changes smoothly, so training can adjust what each word attends to.</p>
</details>

<details class="check">
<summary>What goes wrong if the scores are not divided by √d in a model with 1,024-dimensional vectors?</summary>
<p>Dot products of long vectors are large, so the scores are far apart and softmax puts nearly all the weight on one token. The blend becomes a hard choice, gradients vanish, and training stalls.</p>
</details>

<details class="check">
<summary>What does the causal mask do, and what would a language model learn without it?</summary>
<p>It sets attention to later positions to zero, so each position sees only what came before. Without it the model would learn to copy the next token from the input, score perfectly in training, and be unable to generate anything.</p>
</details>

<details class="check">
<summary>You reverse the order of the input tokens, with no mask. What happens to each token's attention output?</summary>
<p>Nothing. Each token meets the same set of keys and values, so its output is unchanged. Attention alone does not know positions. With the causal mask the outputs do change, because each token now sees other tokens.</p>
</details>
