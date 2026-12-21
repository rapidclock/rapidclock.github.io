---
title: "Language Models"
description: "A language model does one thing: given some text, it says how likely each possible next piece is. Build the simplest one by counting, score it, generate from it, and see exactly what it lacks."
level: Beginner
time: 15 min
prereqs:
  - /ai/math/probability/
  - /ai/math/entropy-and-cross-entropy/
next:
  - /ai/transformers/tokenization/
  - /ai/transformers/sampling/
papers:
  - bengio-2003
  - shannon-1948
---

## The problem

Your phone's keyboard suggests the next word. A translation system must choose between "I saw her duck" and "I saw her dock". A chatbot writes an essay. All three need the same capability: judging which continuations of a text are plausible. What is the simplest program that has it?

## Building the idea

### Step 1: The definition

A **language model** takes a sequence of tokens and returns a probability distribution ([Probability](/ai/math/probability/)) over what comes next. That is the whole interface. GPT-2, GPT-6 and the model on this page differ in how good the distribution is, not in what kind of thing they are.

### Step 2: The training data labels itself

Take any text. Every position gives a training example for free: the words so far are the input, the word that actually came next is the label. No human annotation. This is **self-supervised** learning, and it is why language models can be trained on a large part of the internet.

### Step 3: The simplest model: count pairs

For every word, count which words follow it in the training text, and turn the counts into probabilities. In the program's tiny corpus, after "the" comes "cat" or "dog" a third of the time each, "mat" or "rug" a sixth each. After "sat" comes "on", always. This is a **bigram** model: it looks at one previous word.

### Step 4: Generate by sampling, repeatedly

Start with a word. Look up its distribution, sample the next word ([Probability](/ai/math/probability/)), append it, repeat. The program produces "the rug . the cat chased the dog sat on the rug ." Every adjacent pair is plausible; the whole is not. Generating one token at a time, each conditioned on what came before, is called **autoregressive** generation, and every LLM does exactly this.

### Step 5: Score it with cross-entropy

Run the model over held-out text and average `−log(probability it gave the word that actually came next)`: the loss from [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/). Its exponent is **perplexity**: roughly, how many words the model is torn between at each step. The bigram model scores 1.86 on its tiny corpus; guessing uniformly over nine words scores 9. Lower is better.

### Step 6: Why counting fails

Look at more context (three words, five) and the table explodes: with 50,000 words there are 10¹⁴ possible three-word contexts, almost none of which appear in any corpus. And the table cannot generalise: having seen "the cat sat" tells it nothing about "the kitten sat", because to a table those are unrelated keys.

### Step 7: The neural fix

Replace the table with a network: embed each context word ([Embeddings](/ai/neural-networks/embeddings/)), feed the embeddings to a network, output a distribution over the vocabulary with softmax ([Logistic Regression](/ai/ml/logistic-regression/)), train with cross-entropy by backpropagation. Similar words have similar embeddings, so what is learned for "cat" transfers to "kitten". Bengio's 2003 model did this with a fixed window of a few words. The rest of this section is about one question: how to let that network use *all* the previous words well.

## The paper

{% include paper.html id="bengio-2003" %}

**The problem they had.** Count-based models hit "the curse of dimensionality": almost every long context is new.

**The idea.** Learn a vector for each word and a network that predicts the next word from the vectors of the previous few, both at once. Words used alike get similar vectors, so the model generalises to contexts it has never seen.

**What to read.** Sections 1 and 2; figure 1 is the architecture, and it is recognisably the ancestor of GPT: embeddings in, softmax over the vocabulary out.

**What it changed.** It introduced learned word embeddings and the neural language model. Everything since is scaling and better architecture. Also link {% include paper.html id="shannon-1948" compact=true %} ([Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/)): section 3 of that paper generates English from letter and word n-gram statistics, by hand, seventy years before GPT.

## Try it yourself

{% include viz.html type="bigram-model" %}

The table is the whole model: row "the", column "cat" holds the probability that "cat" comes next after "the", counted from the corpus. Press Generate to watch it write, one weighted die roll per word, or Score the sentence to see the probability it gives each word of a sentence you type. The panel shows the model's loss on its own corpus, the same 0.622 nats as the program below.

1. Generate with a few different seeds and read the twelve words. Each pair makes sense; the sentence as a whole often does not, because the model only ever looks one word back.
2. Score "the mat sat on the dog .". The corpus never has "mat" followed by "sat", so that word gets probability 0 and the whole sentence becomes impossible.
3. Edit the corpus: add "the cat sat on the dog ." and press Generate. The row for "the" and the loss both change, because the table is nothing but counts.

## Getting the data ready

- **A language model reproduces its corpus.** Count-based or neural, it can only predict what resembles the text it was built from. Choosing that text is the main design decision; [Data for Language Models](/ai/llms/training-data/) covers how it is done at scale.
- **Decide the unit.** This page splits on spaces, so "cat" and "cat." are different words. [Tokenization](/ai/transformers/tokenization/) replaces that with tokens.
- **Plan for the unseen.** Any pair of words that never occurred gets probability zero, and one zero makes a whole sentence impossible. Reserve a little probability for unseen events, which is called **smoothing**.
- **Hold text out.** Measure perplexity on text that was not used for counting, or the number rewards memorising.

## Build it by hand

**What you will have at the end.** The smallest possible language model: it learns from six sentences which word follows which, scores itself, and writes new text.

**Before you start.** [Probability](/ai/math/probability/) and [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/).

### Build 1: Some text to learn from

```python
TEXT = """
the cat sat on the mat . the dog sat on the rug . the cat chased the dog .
the dog chased the cat . the cat sat on the rug . the dog sat on the mat .
"""
```

A **language model** assigns probabilities to what comes next in a piece of text. Splitting text into units is **tokenisation**; here a **token** is simply a word or a full stop, obtained with `TEXT.split()`.

### Build 2: Train by counting

The simplest prediction rule looks only at the previous token. A model built on pairs of neighbouring tokens is a **bigram** model.

```python
def train(tokens: list[str]) -> dict[str, dict[str, float]]:
    counts: dict[str, Counter[str]] = defaultdict(Counter)
    for prev, nxt in zip(tokens, tokens[1:]):
        counts[prev][nxt] += 1
    return {prev: {w: c / sum(nxts.values()) for w, c in nxts.items()} for prev, nxts in counts.items()}
```

`zip(tokens, tokens[1:])` pairs each token with the one after it. The first line counts, for every token, what followed it. The last line turns each row of counts into a probability distribution by dividing by the row's total. That is the whole of training: there are no weights and no gradient descent, and the counts are the model.

### Build 3: Score the model

```python
def loss(model: dict[str, dict[str, float]], tokens: list[str]) -> float:
    """Average cross-entropy: mean of -log P(the word that actually came next)."""
    total = 0.0
    for prev, nxt in zip(tokens, tokens[1:]):
        total += -math.log(model[prev].get(nxt, 1e-9))
    return total / (len(tokens) - 1)
```

The same cross-entropy as [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/): for each position, minus the log of the probability the model gave to the token that actually came next, averaged. `.get(nxt, 1e-9)` gives a tiny probability to pairs never seen, to avoid `log(0)`.

### Build 4: Generate

```python
def generate(model: dict[str, dict[str, float]], start: str, n: int, rng: random.Random) -> str:
    out = [start]
    for _ in range(n):
        options = model[out[-1]]
        out.append(rng.choices(list(options), weights=list(options.values()))[0])   # sample the next word
    return " ".join(out)
```

Look up the distribution for the last token, draw from it, append, repeat. Generating one token at a time, each conditioned on what came before, is called **autoregressive** generation. Every LLM does this; only the model that supplies the distribution differs.

### Build 5: Look inside, score, and sample

```python
tokens = TEXT.split()
model = train(tokens)
print("P(next | 'the'):", {w: round(p, 2) for w, p in sorted(model["the"].items())})
print("P(next | 'sat'):", model["sat"])

nll = loss(model, tokens)
print(f"loss={nll:.3f} nats, perplexity={math.exp(nll):.2f} (like choosing between ~2 words each step)")
uniform = math.log(len(set(tokens)))
print(f"a model that guesses uniformly: loss={uniform:.3f}, perplexity={len(set(tokens))}")

print("sample:", generate(model, "the", 12, random.Random(0)))
```

After "the" the model has four options, because that is what the text contains. After "sat" it is certain. **Perplexity** is `exp(loss)`: the number of equally likely choices the model is, on average, torn between. A value near 2 against 9 for blind guessing says the model has learned a great deal from very little.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
P(next | 'the'): {'cat': 0.33, 'dog': 0.33, 'mat': 0.17, 'rug': 0.17}
P(next | 'sat'): {'on': 1.0}
loss=0.622 nats, perplexity=1.86 (like choosing between ~2 words each step)
a model that guesses uniformly: loss=2.197, perplexity=9
sample: the rug . the cat chased the dog sat on the rug .
```

The row for "the" must sum to 1. The loss must be well below the uniform model's.

**Break it on purpose.** Change `out.append(rng.choices(list(options), weights=list(options.values()))[0])` to `out.append(max(options, key=options.get))` and run it again. These lines change:

```text
sample: the cat sat on the cat sat on the cat sat on the
```

Always taking the single likeliest word is called greedy decoding. With only one word of memory, the model falls into a loop and repeats the same phrase for ever. This failure, and the fixes for it, are the subject of [Sampling: Choosing the Next Token](/ai/transformers/sampling/).

### Take it further

- Score the model on a sentence it has not seen, such as "the dog sat on the cat .". Then on "the mat chased the rug .". Explain both numbers.
- Extend to a **trigram** model that conditions on the previous two tokens. The loss on the training text drops. Why is that not purely good news? (Count how many contexts were seen only once.)
- Add **smoothing**: add 1 to every count before normalising, so no pair has probability zero.
- The model cannot learn that "the cat ... sat on the mat" and "the dog ... sat on the rug" go together across a gap. Make such a corpus and confirm it. Closing that gap takes the rest of this section.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train(tokens):
    for each adjacent pair (previous, next):
        count[previous][next] += 1
    probability[previous][next] = count[previous][next] / total for previous

loss(tokens):
    return average of -log(probability[previous][next]) over the text

generate(start, n):
    text = [start]
    repeat n times:
        next = sample from probability[last token of text]
        append next to text
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""The smallest language model: count which word follows which, then predict and generate."""
import math
import random
from collections import Counter, defaultdict

TEXT = """
the cat sat on the mat . the dog sat on the rug . the cat chased the dog .
the dog chased the cat . the cat sat on the rug . the dog sat on the mat .
"""

def train(tokens: list[str]) -> dict[str, dict[str, float]]:
    counts: dict[str, Counter[str]] = defaultdict(Counter)
    for prev, nxt in zip(tokens, tokens[1:]):
        counts[prev][nxt] += 1
    return {prev: {w: c / sum(nxts.values()) for w, c in nxts.items()} for prev, nxts in counts.items()}

def loss(model: dict[str, dict[str, float]], tokens: list[str]) -> float:
    """Average cross-entropy: mean of -log P(the word that actually came next)."""
    total = 0.0
    for prev, nxt in zip(tokens, tokens[1:]):
        total += -math.log(model[prev].get(nxt, 1e-9))
    return total / (len(tokens) - 1)

def generate(model: dict[str, dict[str, float]], start: str, n: int, rng: random.Random) -> str:
    out = [start]
    for _ in range(n):
        options = model[out[-1]]
        out.append(rng.choices(list(options), weights=list(options.values()))[0])   # sample the next word
    return " ".join(out)

def main() -> None:
    tokens = TEXT.split()
    model = train(tokens)
    print("P(next | 'the'):", {w: round(p, 2) for w, p in sorted(model["the"].items())})
    print("P(next | 'sat'):", model["sat"])

    nll = loss(model, tokens)
    print(f"loss={nll:.3f} nats, perplexity={math.exp(nll):.2f} (like choosing between ~2 words each step)")
    uniform = math.log(len(set(tokens)))
    print(f"a model that guesses uniformly: loss={uniform:.3f}, perplexity={len(set(tokens))}")

    print("sample:", generate(model, "the", 12, random.Random(0)))

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
P(next | 'the'): {'cat': 0.33, 'dog': 0.33, 'mat': 0.17, 'rug': 0.17}
P(next | 'sat'): {'on': 1.0}
loss=0.622 nats, perplexity=1.86 (like choosing between ~2 words each step)
a model that guesses uniformly: loss=2.197, perplexity=9
sample: the rug . the cat chased the dog sat on the rug .
```

After "the", the corpus has "cat" and "dog" four times each and "mat" and "rug" twice each, so the model's probabilities are a third, a third, a sixth and a sixth. After "sat" it has only ever seen "on", so that probability is 1.0. The loss of 0.622 nats is the average surprise per word on the corpus itself; its exponential, the perplexity of 1.86, says the model is about as uncertain as a choice between two words at each step, against nine for a model that guesses uniformly among the nine words. The sample shows the model's limit: every pair in "the cat chased the dog sat on the rug" appears in the corpus, but the sentence does not.

## Where it shows up

- **Every LLM** is trained with this objective and generates this way.
- **n-gram models** still run in keyboards, spelling correction and speech recognition where memory and latency are tight (KenLM).
- **Compression:** a language model plus arithmetic coding is a text compressor, and the best text compressors today are LLMs.

## Limits

- A fixed, short context cannot capture agreement or reference across a sentence, let alone a document.
- Zero counts: anything unseen gets probability 0 unless smoothed.
- No sharing between similar words.

## Check yourself

<details class="check">
<summary>What does a language model output?</summary>
<p>A probability for every token in the vocabulary, given the tokens so far.</p>
</details>

<details class="check">
<summary>Why is no labelling needed to train one?</summary>
<p>The next token in the text is the label.</p>
</details>

<details class="check">
<summary>A model has perplexity 20 on some text. What does that mean informally?</summary>
<p>On average it is about as uncertain as if choosing uniformly among 20 tokens at each step.</p>
</details>

<details class="check">
<summary>Why can a bigram model produce "the dog sat on the rug . the cat chased the dog sat on"?</summary>
<p>Each pair of adjacent words is likely; it has no memory of anything before the previous word.</p>
</details>
