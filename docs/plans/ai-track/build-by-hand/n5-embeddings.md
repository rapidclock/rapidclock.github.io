# Build it by hand: N5. Embeddings

Program: `code/n5_embeddings.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** Word vectors built from nothing but a few sentences, in which king lands next to queen and dog next to cat.

**Before you start.** M1. [NumPy for this track](m0-numpy.md), builds 3, 4 and 6.

## Build 1: A small corpus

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

## Build 2: Words to numbers

```python
sentences = [[w for w in s.split() if w not in FILLER] for s in SENTENCES if s.strip()]
vocab = sorted({w for s in sentences for w in s})
index = {w: i for i, w in enumerate(vocab)}
```

`vocab` is the sorted list of distinct words, the **vocabulary**, and `index` maps each word to its position. From here on a word is an integer.

## Build 3: Count who appears near whom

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

## Build 4: Keep only the surprising co-occurrences

Raw counts are dominated by words that are common everywhere.

```python
# 2. Keep only pairs that co-occur more than chance predicts (positive PMI).
total = counts.sum()
expected = counts.sum(1, keepdims=True) * counts.sum(0, keepdims=True) / total
ppmi = np.log(np.maximum(counts / expected, 1.0))    # log 1 = 0 for the rest
```

`expected` is how often each pair would co-occur if words were scattered at random, given how common each is. The ratio of actual to expected, logged, is **pointwise mutual information** (PMI): positive when two words appear together more than chance predicts. `np.maximum(..., 1.0)` before the log clips everything else to zero.

## Build 5: Compress each row

Each word now has a row of 25 numbers, mostly zeros. Compress it.

```python
# 3. Compress each row to 5 numbers: the word's embedding.
u, s, _ = np.linalg.svd(ppmi)
vectors = u[:, :5] * s[:5]
vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)
```

The singular value decomposition finds the few directions that explain most of the table; keeping five gives every word a short, dense vector. That vector is the word's **embedding**. The last line scales each to length 1 so that a dot product is a cosine similarity.

## Build 6: Ask it questions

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

## Check it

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

## Take it further

- Add ten sentences of your own about a new topic and check that its words cluster.
- Empty the `FILLER` set so that "the" and "a" stay in. The neighbours do not change. Which step makes common words harmless?
- Compute `king - man + woman` and find the nearest word. With a corpus this small it may or may not be queen; explain what would have to be true of the data for it to work.
- Implement **word2vec**: give each word a random vector and, for each word and neighbour in the corpus, nudge the two vectors together and a few random pairs apart, by gradient descent on a logistic loss. It learns similar vectors without ever building the count table, which is what let it scale to billions of words.
