---
title: "Embeddings"
description: "Words are not numbers, and networks only eat numbers. Embeddings give each word a vector such that words with similar meaning are close, learned from nothing but which words appear near which."
level: Intermediate
time: 15 min
prereqs:
  - /ai/neural-networks/perceptron-to-mlp/
  - /ai/math/vectors-and-matrices/
next:
  - /ai/neural-networks/recurrent-networks/
  - /ai/transformers/attention/
  - /ai/llms/retrieval-augmented-generation/
papers:
  - mikolov-2013
---

## The problem

To feed text to a network you must turn words into vectors. The obvious way: number the vocabulary and give word 4,217 a vector of 50,000 zeros with a single 1 at position 4,217 (a **one-hot** vector). Every pair of words is then equally different: "cat" is as far from "kitten" as from "carburettor". Nothing the network learns about one word carries over to another.

## Building the idea

### Step 1: What we want

A short, dense vector per word, a few hundred numbers, placed so that distance reflects meaning. Then anything learned about "cat" partly applies to "kitten" for free.

### Step 2: Meaning from company

"You shall know a word by the company it keeps" (J. R. Firth, 1957). Words that appear in the same contexts tend to mean similar things: *the ___ chased the mouse*, *the ___ sleeps*. You never need a dictionary; you need a lot of text.

### Step 3: The counting version

Build a table: for each word, how often each other word appears within two positions of it. Each row is a long vector describing the word's company. Compress the rows to a few numbers (with the same linear algebra as PCA, [Clustering and PCA](/ai/ml/clustering-and-pca/)), keeping the strongest patterns. The program does this on a 25-word toy corpus and recovers king next to queen, dog next to cat, man next to woman, prince next to princess.

### Step 4: The learning version, word2vec

Skip the table. Give every word a random vector. Slide a window over the text, and train a tiny network to predict a word's neighbours from its vector (or to tell real neighbour pairs from random pairs). Backpropagation nudges vectors of words that share contexts towards each other. The vectors are the product; the prediction task is thrown away. This is **self-supervised learning**: the text supplies its own labels.

### Step 5: Directions carry meaning

In the learned space, the step from "man" to "woman" is nearly the same vector as the step from "king" to "queen". So `king − man + woman` lands near `queen`. Relationships have become directions. This was the result that made people take notice in 2013.

### Step 6: An embedding layer is a lookup table

Inside a network it is a matrix with one row per vocabulary item. "Embedding a token" means fetching its row. The rows are ordinary weights, trained by backpropagation along with everything else. The first layer of every LLM is this table.

### Step 7: One vector per word is not enough

"Bank" gets a single vector that must serve for rivers and for money. The fix is to let each word's vector be adjusted by the words around it, which is precisely what attention does ([Attention](/ai/transformers/attention/)). Modern embedding models output one vector for a whole sentence or document, computed with a transformer, and those power semantic search ([Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)).

## The paper

{% include paper.html id="mikolov-2013" %}

**The problem they had.** Neural language models learned good word vectors but were too slow to train on billions of words.

**The idea.** Strip the model down to almost nothing, one lookup and one prediction, so it can be trained on a huge corpus in hours. Quality comes from data volume, not model depth.

**What to read.** Sections 3 and 4, and the analogy table. The follow-up paper (same year) adds negative sampling and is the version people use.

**What it changed.** Pretrained embeddings became the standard first layer for language tasks, and "pretrain on raw text, reuse everywhere" became the plan that led to BERT and GPT.

## Try it yourself

{% include viz.html type="embedding-space" %}

Each dot is one of the 25 words from the program's corpus, placed by a flat view of its five numbers. Similarities are computed from all five numbers, so trust them over distances on the map. Click a word to see its three nearest neighbours; the bars on the right are its five numbers.

1. Click around and name the groups that form: royalty, people, animals, actions. Why would "crown" sit near "king"?
2. Switch to Analogy and try both presets. The second one "works" for a suspicious reason that the caption explains. Then build one of your own that fails and say why (look at which sentences in the corpus mention those words).
3. Switch to One-hot to see the starting point: 25 words, all equally far apart.

## Getting the data ready

- **The corpus is the model.** Word vectors record which words keep company in the text you give them. Vectors learned from news will not know your product names; vectors learned from support tickets will.
- **Decide what a word is.** Lower-case or not, how punctuation is split off, whether "don't" is one word or two. The choice must be the same when the vectors are used.
- **Drop the rarest words.** A word seen twice has no reliable company. Set a minimum count and map everything below it to one "unknown" token.
- **Tame the commonest words.** "the" co-occurs with everything and says little. The program removes a short list of filler words; word2vec instead randomly skips very frequent words while training.
- **Choose the window.** A window of two words each side captures grammar-like similarity; ten each side captures topic.

## Build it by hand

**What you will have at the end.** Word vectors built from nothing but a few sentences, in which king lands next to queen and dog next to cat.

**Before you start.** [Vectors and Matrices](/ai/math/vectors-and-matrices/). [NumPy for this track](/ai/math/numpy/), builds 3, 4 and 6.

### Build 1: A small corpus

```python
SENTENCES = """
the king rules the kingdom . the queen rules the kingdom .
the king wears a crown . the queen wears a crown .
the man walks to work . the woman walks to work .
the man eats bread . the woman eats bread .
the dog chases the cat . the cat chases the mouse .
the dog eats meat . the cat eats fish .
the king is a man . the queen is a woman .
the dog sleeps . the cat sleeps .
the prince is a boy . the princess is a girl .
the boy plays . the girl plays .
the king has a prince . the queen has a princess .
""".split(" .")
FILLER = {"the", "a", "to", "is"}
```

Twenty-two short sentences. A body of text used for training is called a **corpus**. `FILLER` lists words such as "the" that appear next to everything and so say nothing about meaning.

### Build 2: Words to numbers

```python
sentences = [[w for w in s.split() if w not in FILLER] for s in SENTENCES if s.strip()]
vocab = sorted({w for s in sentences for w in s})
index = {w: i for i, w in enumerate(vocab)}
```

`vocab` is the sorted list of distinct words, the **vocabulary**, and `index` maps each word to its position. From here on a word is an integer.

### Build 3: Count who appears near whom

The idea behind every word vector: a word is known by the company it keeps.

```python
# 1. Count how often each pair of words shares a sentence, within 2 words.
counts = np.zeros((len(vocab), len(vocab)))
for s in sentences:
    for i, word in enumerate(s):
        for j in range(max(0, i - 2), min(len(s), i + 3)):
            if i != j:
                counts[index[word], index[s[j]]] += 1
```

For each word, look at the two words either side (its **context window**) and add 1 to a table: row for the word, column for the neighbour. Row "king" ends up describing which words king is found near.

### Build 4: Keep only the surprising co-occurrences

Raw counts are dominated by words that are common everywhere.

```python
# 2. Keep only pairs that co-occur more than chance predicts (positive PMI).
total = counts.sum()
expected = counts.sum(1, keepdims=True) * counts.sum(0, keepdims=True) / total
ppmi = np.log(np.maximum(counts / expected, 1.0))    # log 1 = 0 for the rest
```

`expected` is how often each pair would co-occur if words were scattered at random, given how common each is. The ratio of actual to expected, logged, is **pointwise mutual information** (PMI): positive when two words appear together more than chance predicts. `np.maximum(..., 1.0)` before the log clips everything else to zero.

### Build 5: Compress each row

Each word now has a row of 25 numbers, mostly zeros. Compress it.

```python
# 3. Compress each row to 5 numbers: the word's embedding.
u, s, _ = np.linalg.svd(ppmi)
vectors = u[:, :5] * s[:5]
vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)
```

The singular value decomposition finds the few directions that explain most of the table; keeping five gives every word a short, dense vector. That vector is the word's **embedding**. The last line scales each to length 1 so that a dot product is a cosine similarity.

### Build 6: Ask it questions

```python
def similarity(a: str, b: str) -> float:
    return float(vectors[index[a]] @ vectors[index[b]])   # cosine: rows have length 1

for word in ("king", "dog", "man", "prince"):
    ranked = sorted((w for w in vocab if w != word), key=lambda w: -similarity(word, w))
    print(f"{word:6s} is closest to {ranked[0]}")
print(f"king~queen {similarity('king', 'queen'):.2f}   king~bread {similarity('king', 'bread'):.2f}")
print(f"vocabulary: {len(vocab)} words, each stored as {vectors.shape[1]} numbers")
```

King's nearest word is queen, though the two never appear in the same sentence: they are close because they appear in the same contexts (rules, wears a crown, has a prince).

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
king   is closest to queen
dog    is closest to cat
man    is closest to woman
prince is closest to princess
king~queen 1.00   king~bread 0.17
vocabulary: 25 words, each stored as 5 numbers
```

The four nearest-neighbour lines should read queen, cat, woman, princess.

**Break it on purpose.** Change `vectors = u[:, :5] * s[:5]` to `vectors = u[:, :1] * s[:1]` and run it again. These lines change:

```text
king   is closest to boy
dog    is closest to boy
man    is closest to boy
prince is closest to boy
king~queen 1.00   king~bread 1.00
vocabulary: 25 words, each stored as 1 numbers
```

Each word is now a single number. After scaling to length 1 that number is +1 or -1, so every word is either identical or opposite to every other and the neighbours are meaningless. Meaning needs room: several independent directions, so that king can be close to queen in one respect and close to man in another.

### Take it further

- Add ten sentences of your own about a new topic and check that its words cluster.
- Empty the `FILLER` set so that "the" and "a" stay in. The neighbours do not change. Which step makes common words harmless?
- Compute `king - man + woman` and find the nearest word. With a corpus this small it may or may not be queen; explain what would have to be true of the data for it to work.
- Implement **word2vec**: give each word a random vector and, for each word and neighbour in the corpus, nudge the two vectors together and a few random pairs apart, by gradient descent on a logistic loss. It learns similar vectors without ever building the count table, which is what let it scale to billions of words.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
# word2vec, skip-gram with negative sampling
give every word a random vector
for each word w in the text:
    for each neighbour c within the window:
        push vector[w] and vector[c] closer          # they did appear together
        for a few random words r:
            push vector[w] and vector[r] apart       # they did not

similar(a, b) = cosine(vector[a], vector[b])
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Word vectors from co-occurrence: words that keep the same company end up close."""
import numpy as np

SENTENCES = """
the king rules the kingdom . the queen rules the kingdom .
the king wears a crown . the queen wears a crown .
the man walks to work . the woman walks to work .
the man eats bread . the woman eats bread .
the dog chases the cat . the cat chases the mouse .
the dog eats meat . the cat eats fish .
the king is a man . the queen is a woman .
the dog sleeps . the cat sleeps .
the prince is a boy . the princess is a girl .
the boy plays . the girl plays .
the king has a prince . the queen has a princess .
""".split(" .")
FILLER = {"the", "a", "to", "is"}

def main() -> None:
    sentences = [[w for w in s.split() if w not in FILLER] for s in SENTENCES if s.strip()]
    vocab = sorted({w for s in sentences for w in s})
    index = {w: i for i, w in enumerate(vocab)}

    # 1. Count how often each pair of words shares a sentence, within 2 words.
    counts = np.zeros((len(vocab), len(vocab)))
    for s in sentences:
        for i, word in enumerate(s):
            for j in range(max(0, i - 2), min(len(s), i + 3)):
                if i != j:
                    counts[index[word], index[s[j]]] += 1

    # 2. Keep only pairs that co-occur more than chance predicts (positive PMI).
    total = counts.sum()
    expected = counts.sum(1, keepdims=True) * counts.sum(0, keepdims=True) / total
    ppmi = np.log(np.maximum(counts / expected, 1.0))    # log 1 = 0 for the rest

    # 3. Compress each row to 5 numbers: the word's embedding.
    u, s, _ = np.linalg.svd(ppmi)
    vectors = u[:, :5] * s[:5]
    vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)

    def similarity(a: str, b: str) -> float:
        return float(vectors[index[a]] @ vectors[index[b]])   # cosine: rows have length 1

    for word in ("king", "dog", "man", "prince"):
        ranked = sorted((w for w in vocab if w != word), key=lambda w: -similarity(word, w))
        print(f"{word:6s} is closest to {ranked[0]}")
    print(f"king~queen {similarity('king', 'queen'):.2f}   king~bread {similarity('king', 'bread'):.2f}")
    print(f"vocabulary: {len(vocab)} words, each stored as {vectors.shape[1]} numbers")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
king   is closest to queen
dog    is closest to cat
man    is closest to woman
prince is closest to princess
king~queen 1.00   king~bread 0.17
vocabulary: 25 words, each stored as 5 numbers
```

Every nearest neighbour is the word that plays the same part in the corpus: king and queen both rule, wear crowns and have children; dog and cat both chase, eat and sleep. Nobody told the program that kings and queens are related. It saw them in the same company and compressed that into five numbers. king~queen comes out at 1.00, as similar as two vectors can be, and king~bread at 0.17.

Be clear about what this is: a toy. Twenty-two sentences that repeat the same patterns make the neighbours look perfect. Real embeddings are learned from billions of words, where the patterns are noisier but far richer, and they use hundreds of numbers per word rather than five.

## Where it shows up

- **The input layer of every language model.**
- **Semantic search and RAG:** documents and queries embedded into the same space, retrieved by nearest neighbour ([Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)).
- **Recommenders:** users and items as vectors (Spotify, YouTube, Airbnb all published "X2vec" systems).
- **Beyond words:** products, code, proteins, images (CLIP, [Multimodal Models](/ai/frontier/multimodal-models/)).

## Limits

- Static embeddings give one vector per word regardless of sense.
- They absorb the biases of the text they are trained on: the famous "man is to programmer as woman is to homemaker" result.
- Similar-context is not same-meaning: "hot" and "cold" end up close because they appear in the same sentences.

## Check yourself

<details class="check">
<summary>Why are one-hot vectors a poor input for learning?</summary>
<p>Every pair is equally dissimilar, so nothing learned about one word transfers to related words.</p>
</details>

<details class="check">
<summary>word2vec is trained to predict neighbours. Is that prediction what we want?</summary>
<p>No. The task is a pretext; the vectors it forces the model to learn are the product.</p>
</details>

<details class="check">
<summary>Why do "hot" and "cold" get similar embeddings?</summary>
<p>They occur in nearly the same contexts ("the water is ___"), and context is all the method sees.</p>
</details>

<details class="check">
<summary>What single matrix operation does an embedding layer perform?</summary>
<p>It selects a row: equivalently, a one-hot vector times the embedding matrix.</p>
</details>
