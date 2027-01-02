---
title: "Embeddings"
description: "Words are not numbers, and networks only eat numbers. Embeddings give each word a vector such that words with similar meaning are close, learned from nothing but which words appear near which."
level: Intermediate
time: 31 min
prereqs:
  - /ai/neural-networks/backpropagation/
  - /ai/math/vectors-and-matrices/
next:
  - /ai/neural-networks/recurrent-networks/
  - /ai/transformers/attention/
  - /ai/llms/retrieval-augmented-generation/
papers:
  - levy-2015
  - mikolov-2013
---

## The problem

A network eats numbers. Text is words. Something has to turn one into the other, and the obvious way is quietly disastrous.

The obvious way: number the vocabulary, and represent word 4,217 as a list of 50,000 zeros with a single 1 at position 4,217. This is a **one-hot** vector.

Now ask how similar two words are. Every pair of one-hot vectors is exactly as different as every other pair. "cat" is as far from "kitten" as it is from "carburettor". So when the network learns something about "cat", from a thousand sentences, none of it transfers to "kitten". Every word has to be learned from scratch, as though the others did not exist.

A person who knows what a cat is needs one sentence to learn most of what matters about a kitten. We want vectors that let a network do the same.

## Building the idea

### Step 1: What we want

A short, dense vector for each word: a few hundred numbers, none of them reserved for a single word, placed so that words with similar meanings are close together. Such a vector is an **embedding**.

Then whatever the network learns about the region around "cat" applies, for free, to "kitten", which lives there too.

The question is where those numbers come from. Nobody can write down the meaning of 50,000 words as coordinates.

### Step 2: Meaning from company

A linguist's slogan from 1957 gives the way in: "You shall know a word by the company it keeps."

Fill in the blank: *the ___ chased the mouse*. *The ___ purred*. *She fed the ___*. Words that fit the same blanks tend to mean similar things. "cat" and "kitten" fit all three. "carburettor" fits none.

So you never need a dictionary. You need a great deal of text, and a way to summarise the company each word keeps.

### Step 3: The counting version

Do it literally. For every word, count how often each other word appears within two positions of it. Each word now has a long row of counts, one per vocabulary word: a description of its company. Words used alike have similar rows.

The rows are still as long as the vocabulary, and mostly zeros. So compress them: find the few directions along which the rows differ most and describe each word by its position along those ([Clustering and PCA](/ai/ml/clustering-and-pca/) explains the method). The program does this on a toy corpus of 25 words and keeps five numbers per word:

```text
king   is closest to queen
dog    is closest to cat
man    is closest to woman
prince is closest to princess
king~queen 1.00   king~bread 0.17
```

Nothing told the program that kings and queens are related. It counted neighbours.

### Step 4: The learning version, word2vec

For a million distinct words the full table has a million rows and a million columns, and compressing all of it is heavy work. So skip the table and learn the vectors directly.

Give every word a random vector. Slide a window along the text. At each position, train a very small network to predict the neighbouring words from the centre word's vector. When the prediction is poor, backpropagation adjusts the vector.

Think about what that does. "cat" and "kitten" must each predict much the same neighbours. The only way two words can make the same predictions is to have similar vectors. So training pulls them together, without anyone asking it to.

When training ends, throw the prediction network away. The vectors were the point. This is **self-supervised learning**: the text supplied both the questions and the answers.

### Step 5: Directions carry meaning

Something unexpected falls out. In the learned space, the step from "man" to "woman" points roughly the same way as the step from "king" to "queen". So:

```text
king − man + woman ≈ queen
```

Relationships have become *directions*. There is, roughly, a direction for gender, another for tense, another for "capital city of". The model was never told these concepts exist. They emerged because they explain which words appear where.

Read the small print, though. The search that answers "queen" leaves out the three words of the question. In one published set of vectors, learned from Wikipedia and news, the word nearest to `king − man + woman` is "king" itself (similarity 0.84), and "queen" comes second (0.77). The directions are real, but rough.

This is the result that made people take notice in 2013, and the idea that concepts are directions in a vector space is still how researchers look inside large models ([Interpretability and Safety](/ai/frontier/interpretability-and-safety/)).

### Step 6: Inside a network, it is a lookup table

In a neural network, an embedding layer is a matrix with one row per vocabulary item. "Embedding a token" means fetching its row. Nothing more.

The rows are ordinary weights. They start random and are trained by backpropagation along with everything else, so each model learns the embeddings that suit its own task. The first layer of every language model is this table.

### Step 7: One vector per word is not enough

"bank" gets a single vector, and it has to serve for rivers and for money. It ends up somewhere between the two, right for neither.

The fix is to let each word's vector be adjusted by the words around it. That is exactly what attention does ([Attention](/ai/transformers/attention/)), and it is why the embedding table is only the first layer of a language model and not the whole of it.

Today's embedding models go further and output one vector for a whole sentence or document, computed by a transformer. Those are what power semantic search ([Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)).

## What people get wrong

- **"Each number in the vector means something."** Single coordinates are rarely interpretable. Meaning lives in directions and distances, which usually involve many coordinates at once.
- **"Close vectors mean the same thing."** They mean *used in the same contexts*. "hot" and "cold" end up near each other, because you can say both about soup.
- **"The model was taught that king relates to queen."** It was asked to predict neighbouring words. The structure is a by-product.
- **"An embedding layer computes something."** It looks up a row.
- **"The analogy trick always works."** It works for common, regular relationships and fails often elsewhere, and it is never allowed to answer with a word from the question. Both examples in the visual below "work" for a bad reason.
- **"Embeddings are neutral."** They summarise their training text, including its prejudices.

## Try it yourself

{% include viz.html type="embedding-space" %}

Each dot is one of the 25 words from the program's corpus, placed by a flat view of its five numbers. Similarities are computed from all five numbers, so trust them over distances on the map. Click a word to see its three nearest neighbours; the bars on the right are its five numbers.

1. Click around and name the groups that form: the court, the grown-ups, the children, the animals. There is no group of verbs. Why do "crown" and "rules" sit near "king", and "chases" near "cat"?
2. Switch to Analogy and try both presets. Each "works" for a suspicious reason that the caption explains. Then build one of your own that fails and say why (look at which sentences in the corpus mention those words).
3. Switch to One-hot to see the starting point: 25 words, all equally far apart.

## Getting the data ready

- **The corpus is the model.** Word vectors record which words keep company in the text you give them. Vectors learned from news will not know your product names; vectors learned from support tickets will.
- **Decide what a word is.** Lower-case or not, how punctuation is split off, whether "don't" is one word or two. The choice must be the same when the vectors are used.
- **Drop the rarest words.** A word seen twice has no reliable company. Set a minimum count and map everything below it to one "unknown" token.
- **Tame the commonest words.** "the" co-occurs with everything and says little. The program removes a short list of filler words; word2vec instead randomly skips very frequent words while training.
- **Choose the window.** A window of two words each side captures grammar-like similarity; ten each side captures topic.

## Build it by hand

**What you will have at the end.** Word vectors built from nothing but a few sentences, in which king lands next to queen. You will build them twice: by counting, and then by learning, the way word2vec does.

**Before you start.** [Vectors](/ai/math/vectors/) and [Matrices](/ai/math/vectors-and-matrices/). [NumPy for this track](/ai/math/numpy/), builds 3, 4 and 6.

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

The singular value decomposition ([Rank and the SVD](/ai/math/rank-and-svd/)) finds the few directions that explain most of the table; keeping five gives every word a short, dense vector. That vector is the word's **embedding**. The last line scales each to length 1 so that a dot product is a cosine similarity.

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

King's nearest word is queen, though the two never appear in the same sentence: they are close because they appear in the same contexts (rules the kingdom, wears a crown).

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

Each word is now a single number. After scaling to length 1 that number can only be +1 or -1. Here all 25 have the same sign, so every word is identical to every other and the neighbours are meaningless: "boy" wins because it comes first in the alphabet. Meaning needs room: several independent directions, so that king can be close to queen in one respect and close to man in another.

### Now learn the vectors: word2vec

Step 4 claimed that a network can learn these vectors by guessing neighbours. That method is **word2vec**. Here is its network, and it is smaller than you may expect.

**One guess.** Take a word and another word. Question: are they neighbours? Multiply their two vectors together and squash the sum to a probability:

```text
z = centre · context          p = sigmoid(z)
```

Look at the shape of that. Multiply, add, bend. It is [one neuron](/ai/neural-networks/one-neuron/), with one word's vector as the inputs and the other's as the weights. So you already know how it learns. With cross-entropy as the loss, the blame on `z` is `p − truth` ([Logistic Regression](/ai/ml/logistic-regression/)). Then each side of a multiplication gets the other side times that:

| Forward line | It read | Backward line |
| --- | --- | --- |
| `loss = cross_entropy(p, truth)`, `p = sigmoid(z)` | `z` | `d_z = p - truth` |
| `z = centre @ context` | `centre` | `d_centre = d_z * context` |
| | `context` | `d_context = d_z * centre` |

**With numbers.** Centre `(1, 0)`, context `(0, 2)`, and they *are* neighbours. z = 0, so p = 0.5 and the blame on z is −0.5. The centre gets −0.5 × (0, 2) = (0, −1). Step against it and the centre moves *towards* the context vector. For two words that are *not* neighbours the sign flips, and they move apart. That is all of "push closer, push apart".

**Why wrong pairs are needed.** If every answer were "yes", the network could win by making all vectors point the same way. So each true pair comes with a few random words, whose answer is "no". This is **negative sampling**. Our program draws them evenly. word2vec draws common words more often, in proportion to their count raised to the power 0.75, which worked best in its authors' tests.

**Why two tables.** Each word has one vector for when it is in the centre and one for when it is the neighbour. A word is rarely its own neighbour, and with a single table it could never say so, because a vector times itself is never negative. The second table is thrown away at the end.

**The lookup, backward.** Fetching a row is a layer too. Its mirror: the blame goes to the row that was fetched and to no other. In code, `centres[word] -= rate * d_centre`. That is how the lookup learns in every language model. (Many of them use the same table once more at the far end, to score the next word. That second use sends blame to every row.)

**Write it yourself first.** Write `pair_step(centre, context, truth)`, returning the loss and both blames, and check it with the numbers above. Then loop over the pairs of the corpus.

<details class="check" markdown="1">
<summary>The complete program</summary>

```python
"""word2vec: learn word vectors by guessing which words are neighbours."""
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
SIZE = 5                                               # numbers per word

def pair_step(centre: np.ndarray, context: np.ndarray, truth: float) -> tuple[float, np.ndarray, np.ndarray]:
    """One guess: are these two words neighbours? Loss, and the blame on both vectors."""
    z = centre @ context
    p = 1 / (1 + np.exp(-z))
    loss = -np.log(p if truth else 1 - p)
    d_z = p - truth
    return loss, d_z * context, d_z * centre

def main() -> None:
    sentences = [[w for w in s.split() if w not in FILLER] for s in SENTENCES if s.strip()]
    vocab = sorted({w for s in sentences for w in s})
    index = {w: i for i, w in enumerate(vocab)}
    pairs = [(index[s[i]], index[s[j]]) for s in sentences for i in range(len(s))
             for j in range(max(0, i - 2), min(len(s), i + 3)) if i != j]

    rng = np.random.default_rng(0)
    centres = rng.normal(0, 0.1, (len(vocab), SIZE))   # the vectors we keep
    contexts = rng.normal(0, 0.1, (len(vocab), SIZE))  # a second set, thrown away at the end

    # The example from the page.
    loss, d_centre, d_context = pair_step(np.array([1.0, 0.0]), np.array([0.0, 2.0]), 1)
    print(f"by hand: loss {loss:.2f}  blame on centre {d_centre.tolist()}  on context {d_context.tolist()}")

    print(f"{len(vocab)} words, {len(pairs)} true pairs")
    for epoch in range(1, 201):
        total = 0.0
        for k in rng.permutation(len(pairs)):
            word, neighbour = pairs[k]
            tests = [(neighbour, 1.0)] + [(r, 0.0) for r in rng.integers(0, len(vocab), 3)]
            for other, truth in tests:                 # one true neighbour, three random words
                loss, d_centre, d_context = pair_step(centres[word], contexts[other], truth)
                centres[word] -= 0.05 * d_centre       # only two rows move
                contexts[other] -= 0.05 * d_context
                total += loss
        if epoch in (1, 20, 200):
            print(f"epoch {epoch:3d}  loss per guess {total / (4 * len(pairs)):.3f}")

    unit = centres / np.linalg.norm(centres, axis=1, keepdims=True)
    for word in ("king", "dog", "man", "prince"):
        scores = unit @ unit[index[word]]
        scores[index[word]] = -1                       # a word is not its own neighbour
        print(f"{word:6s} is closest to {vocab[int(scores.argmax())]}")
    print(f"king~queen {unit[index['king']] @ unit[index['queen']]:.2f}   king~bread {unit[index['king']] @ unit[index['bread']]:.2f}")

if __name__ == "__main__":
    main()
```

</details>

It prints:

```text
by hand: loss 0.69  blame on centre [-0.0, -1.0]  on context [-0.5, -0.0]
25 words, 100 true pairs
epoch   1  loss per guess 0.693
epoch  20  loss per guess 0.539
epoch 200  loss per guess 0.307
king   is closest to queen
dog    is closest to meat
man    is closest to woman
prince is closest to plays
king~queen 0.99   king~bread 0.58
```

"king" found "queen" and "man" found "woman", from vectors that began as noise, and nobody counted anything. We ran it from six different starts, and those two came out right every time. "dog" is less lucky: only one start in six gave "cat". The others settled on a word from the same few sentences, such as "meat" or "fish". In the run above "prince" went astray in the same way. One hundred pairs are very little to learn from, and here the counting version is better, because it sees the whole table at once. The learning version earns its place at the other end of the scale: it never needs the table, and it can read text for as long as you have text.

### Take it further

- Add ten sentences of your own about a new topic and check that its words cluster. Put a space before every full stop, and at least two words that are not filler in every sentence. (Ours were about cars and trucks. All the new words landed on one spot, because five numbers have no room for detail inside one more topic. With 8 numbers "car" and "truck" became twins, apart from "road" and "fuel".)
- Empty the `FILLER` set so that "the" and "a" stay in. The neighbours do not change. Which step makes common words harmless? (Build 4. "the" stands beside everything about as often as chance predicts, so its largest score is 0.84, where the others reach 3.08.)
- Compute `king - man + woman` and find the nearest word, first with those three words left out, then with all 25. Explain both answers, and say what the corpus would have to contain for the trick to mean something. (Queen, then a tie of king and queen at 1.00. "man" and "woman" have the same vector here, so nothing was added to king.)
- Train the word2vec program from several seeds and compare the neighbours of "dog". Then write twenty more sentences about animals. How many does it take before "cat" wins every time? (Six, when we wrote them in pairs such as "the dog drinks water . the cat drinks water .". Twenty sentences that gave every animal its own habits never got there. The method learns shared company, not zoology.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
# word2vec, skip-gram with negative sampling
give every word two random vectors, centre[w] and context[w]
for each word w in the text:
    for each neighbour c within the window:
        push centre[w] and context[c] closer         # they did appear together
        for a few random words r:
            push centre[w] and context[r] apart      # they did not
throw context away

similar(a, b) = cosine(centre[a], centre[b])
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

## Training it in practice

### How long should the vectors be?

Change both 5s of `vectors = u[:, :5] * s[:5]` in the counting program above, and count how often a word's nearest neighbour is the partner you would expect: king and queen, man and woman, dog and cat, prince and princess, boy and girl, asked in both directions.

| Numbers per word | 1 | 2 | 3 | 5 | 8 | 12 | All 25 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Right, out of 10 | 1 | 9 | 9 | 9 | 8 | 5 | 8 |

With one number there is no room for meaning. With too many, the vectors also keep the accidents of this tiny corpus. The shape is typical: a steep rise, then a long flat stretch, sometimes a slow fall. For real corpora 100 to 300 is the usual range for word vectors, and sentence embeddings use several hundred to a few thousand. More data supports more numbers. Since storage and search time grow with length, take the shortest that scores within noise of the best on *your* task.

### Neighbours are related, not alike

Your nearest neighbours of "coffee" are "cup" and "drink", and you wanted "tea". That is the **window**. A wide window rewards words that share a topic. A narrow one, of one or two words, rewards words that can replace each other. Neither is wrong. Choose the one that matches the use.

### Rare words are nonsense

A word seen three times has a vector made of three accidents. Drop words below about five occurrences, or build words from pieces so that rare ones borrow from common ones ([Tokenization](/ai/transformers/tokenization/)). In the counting version, rare words also get inflated surprise scores. The standard repair is to raise the context counts to the power 0.75 before dividing.

### The settings matter more than the method

When word2vec appeared, it beat counting methods clearly, and people credited the neural network. {% include paper.html id="levy-2015" compact=true %} took word2vec's *settings* apart, among them the 0.75 power and the way it treats distant words, and applied them to the counting methods. Most of the difference disappeared. The lesson applies far beyond word vectors: when a new method wins, ask whether the old one was given the same care.

### Start from trained ones

For most work today you do not train embeddings at all. You take a published model and test it on your own data: fifty questions with known right answers tell you more than any leaderboard. If it struggles with your vocabulary, fine-tune it on pairs that should match ([Images and Text in One Space](/ai/multimodal/images-and-text/) shows the loss). And never compare vectors from two different models. Change the model and you must embed everything again.

## Where it shows up

- **The input layer of every language model.**
- **Semantic search and RAG:** documents and queries embedded into the same space, retrieved by nearest neighbour ([Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)).
- **Recommenders:** users and items as vectors (Microsoft's item2vec and Yahoo's prod2vec run word2vec on what people bought or played instead of on sentences).
- **Beyond words:** products, code, proteins, images (CLIP, [Images and Text in One Space](/ai/multimodal/images-and-text/)).

## The paper

{% include paper.html id="mikolov-2013" %}

## Limits

- Static embeddings give one vector per word regardless of sense.
- They absorb the biases of the text they are trained on. In the published vectors of Step 5, "nurse" is closer to "woman" (0.61) than to "man" (0.46), and "engineer" is closer to "man" (0.43 against 0.33). The famous "man is to programmer as woman is to homemaker" is weaker evidence: that search was not allowed to answer "programmer".
- Similar-context is not same-meaning: "hot" and "cold" end up close because the same words stand around both.

## Check yourself

<details class="check">
<summary>Why are one-hot vectors a poor input for learning?</summary>
<p>Every pair of words is equally far apart, so nothing learned about one word transfers to any other. They are also enormous: one dimension per vocabulary word.</p>
</details>

<details class="check">
<summary>word2vec is trained to predict a word's neighbours. Is that prediction what we want?</summary>
<p>No. The prediction task is an excuse. To predict the same neighbours, words used alike must get similar vectors, and the vectors are what we keep.</p>
</details>

<details class="check">
<summary>Why do "hot" and "cold" get similar embeddings?</summary>
<p>They appear in the same contexts: weather, food, water. Embeddings capture shared usage, and opposites share most of it: whatever can be hot can be cold.</p>
</details>

<details class="check">
<summary>What does <code>king − man + woman ≈ queen</code> tell you about the space?</summary>
<p>That the step from "man" to "woman" points roughly the same way as the step from "king" to "queen": a relationship has become a direction that can be added and subtracted. Only roughly, because "queen" wins only when the three words of the question are left out of the search.</p>
</details>

<details class="check">
<summary>What single operation does an embedding layer perform, and how are its values set?</summary>
<p>It selects a row of a matrix by the token's id. The rows are weights, learned by backpropagation like any others.</p>
</details>

<details class="check">
<summary>Why is one fixed vector per word not enough for "bank"?</summary>
<p>The word has several senses and a single vector must average them. The vector needs to change with the surrounding words, which is what attention provides.</p>
</details>
