---
title: "Language Models"
description: "A language model does one thing: given some text, it says how likely each possible next piece is. Build the simplest one by counting, score it, generate from it, and see exactly what it lacks."
level: Beginner
time: 18 min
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

Your phone suggests the next word as you type. A speech recogniser must decide between "I saw her duck" and "I saw her dock". A chatbot writes an essay.

These look like three different abilities. They are one: judging which continuations of a piece of text are plausible. The keyboard shows the most plausible next word. The recogniser picks the more plausible sentence. The chatbot keeps choosing plausible next words until it has an essay.

So what is the *simplest* program that can judge how plausible a continuation is? Building it shows exactly what a language model is, and exactly what the rest of this section has to improve.

## Building the idea

### Step 1: The definition

A **language model** takes a sequence of tokens and returns a probability for every possible next token ([Probability](/ai/math/probability/)). After "the cat sat on the", it might give "mat" 30%, "rug" 20%, "roof" 5%, "of" almost nothing.

That is the entire interface. The model on this page and the largest model in the world are the same kind of object. They differ in how good the probabilities are.

### Step 2: The training data labels itself

Where do examples of "text, and what comes next" come from? From any text at all. Take "the cat sat on the mat". It contains five examples for free:

| Input | Correct next word |
| --- | --- |
| the | cat |
| the cat | sat |
| the cat sat | on |
| the cat sat on | the |
| the cat sat on the | mat |

Nobody had to label anything. The text is its own answer key. This is **self-supervised** learning, and it is why a language model can be trained on a large part of everything ever written.

### Step 3: The simplest model: count pairs

Here is the least clever thing that could work. For every word, count which words follow it in the training text, and turn the counts into probabilities.

The program's training text is six short sentences about a cat and a dog. "the" appears twelve times. It is followed by "cat" four times, "dog" four times, "mat" twice and "rug" twice:

```text
P(next | 'the'): {'cat': 0.33, 'dog': 0.33, 'mat': 0.17, 'rug': 0.17}
P(next | 'sat'): {'on': 1.0}
```

After "sat" comes "on", every time. This is a **bigram** model. It looks at exactly one previous word. Training took one pass and no arithmetic harder than division.

### Step 4: Generate by sampling, again and again

To write with it: start with a word, look up its distribution, pick the next word at random according to those probabilities, append it, and repeat from the new word.

```text
sample: the rug . the cat chased the dog sat on the rug .
```

Read it closely. Every *pair* of neighbouring words is sensible: "the cat", "cat chased", "chased the", "the dog", "dog sat". The whole is not: "the cat chased the dog sat on the rug" is two sentences that collided. The model cannot notice, because by the time it reaches "dog" it has forgotten there was a "chased".

Producing one token at a time, each chosen in light of what came before, is **autoregressive** generation. Nearly every LLM writes this way ([Beyond the Transformer](/ai/frontier/beyond-the-transformer/) shows an exception). The difference is how much of "what came before" it can use, and how well.

### Step 5: Score it

How good is a language model? Show it text and see how surprised it is by what actually comes next.

For each word, take the probability the model gave it and compute `−log(probability)` ([Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/)). After "sat" the model gave "on" probability 1, so its surprise is `−log 1 = 0`. After "the" it gave "cat" one third, so its surprise is `−log(1/3) = 1.10`. Average over the whole text and you have the **loss**:

```text
loss=0.622 nats, perplexity=1.86 (like choosing between ~2 words each step)
a model that guesses uniformly: loss=2.197, perplexity=9
```

**Perplexity** is *e* raised to the loss, and it has a plain meaning: the number of words the model is effectively torn between at each step. Guessing among nine words with no idea gives 9. The bigram model is down to about 2. Lower is better, and 1 would be a model that is never surprised.

Every language model, of any size, is trained to push this one number down.

### Step 6: Why counting cannot go further

One word of memory is obviously too little. So look at two previous words, or five. Two things go wrong, and they are the two reasons neural networks took over.

**The table explodes.** With a vocabulary of 50,000 words there are 2.5 billion possible two-word contexts and 10¹⁴ three-word ones. No text is long enough to see more than a sliver of them. For two words that does little harm, because people use the same pairs again and again. After reading 16 million words of Wikipedia, a table has met 83% of the two-word contexts in new text. Of the five-word contexts it has met only 10%, and for the rest it has nothing to say.

**The table cannot generalise.** Suppose it has seen "the cat sat" a thousand times and "the kitten sat" never. To a table those are unrelated keys. Everything learned about one tells it nothing about the other. A person sees at once that they should behave alike.

### Step 7: The neural fix

Replace the table with a function that *computes* the probabilities.

Give each word a learned vector, its embedding ([Embeddings](/ai/neural-networks/embeddings/)). Feed the vectors of the context words to a neural network. Have it output a score for every word in the vocabulary, turn the scores into probabilities with softmax ([Softmax and Likelihood](/ai/math/softmax-and-likelihood/)), and train the whole thing to lower the loss of Step 5.

Both problems ease at once. There is no table to explode, only a fixed set of weights. And words that are used alike end up with similar vectors, so "kitten" inherits most of what was learned about "cat" without ever having been seen in that sentence.

Bengio's 2003 model did exactly this, with a window of a few previous words. One question remained, and it took fourteen years to answer well: how do you let the network use *all* the previous words, not a fixed few? Recurrent networks were one answer. Attention, two pages on, is the one that won.

## What people get wrong

- **"A language model stores sentences and retrieves them."** It stores a way of computing probabilities. The bigram model above wrote a sentence that appears nowhere in its training text.
- **"Predicting the next word is a toy problem."** It is easy to do badly and has no ceiling. Doing it well requires whatever the text is about: grammar, facts, reasoning.
- **"Bigger models are a different kind of thing."** Same interface, same training signal, same generation loop. Better probabilities.
- **"The model outputs a word."** It outputs a probability for every word. Choosing one is a separate step with its own settings ([Sampling: Choosing the Next Token](/ai/transformers/sampling/)).
- **"Low perplexity means the text it writes is true."** Perplexity measures how well the model predicts text like its training text. Fluent and false is entirely possible.
- **"It needs labelled data."** The next word is the label. That is the whole trick.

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
import math
import random
from collections import Counter, defaultdict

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

Look up the distribution for the last token, draw from it, append, repeat. Generating one token at a time, each conditioned on what came before, is called **autoregressive** generation. Nearly every LLM does this; only the model that supplies the distribution differs.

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

- Score the model on a sentence it has not seen, such as "the dog sat on the cat .". Then on "the mat chased the rug .". Explain both numbers. (0.713 and 4.861. In the first sentence every pair is known. In the second, "mat chased" never occurred, and the stand-in `1e-9` costs 20.7 nats at that one place. With `1e-6` the number would be 3.480, so it says more about the stand-in than about the sentence.)
- Extend to a **trigram** model that conditions on the previous two tokens. The loss on the training text drops. Why is that not purely good news? Count how many contexts were seen only once. (The loss falls to 0.417. But 5 of the 16 contexts occurred only once, and there the model is certain after a single example. On "the dog sat on the cat ." it scores 4.561, because "on the cat" never occurred.)
- Add **smoothing**: before normalising, add 1 to the count of every pair that the nine words can form, also of those that never occurred. Then no pair has probability zero. (The loss on the training text rises to 1.341, and the probability of "on" after "sat" falls from 1 to 5/13 = 0.385. "the mat chased the rug ." now scores 1.778. Add 0.1 instead of 1 and the two losses are 0.766 and 1.529.)
- The model cannot learn that "the cat ... sat on the mat" and "the dog ... sat on the rug" go together across a gap. Make such a corpus and confirm it. (Train on "the cat that we saw sat on the mat . the dog that we saw sat on the rug ." After "the", cat, dog, mat and rug get 0.25 each. At "on the" the model no longer knows which animal it was.) Closing that gap takes the rest of this section.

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

- **Nearly every LLM** is first trained with this objective, and generates this way.
- **n-gram models** still run in keyboards, spelling correction and speech recognition where memory and latency are tight (KenLM).
- **Compression:** a language model plus arithmetic coding is a text compressor. Transformers lead the [Large Text Compression Benchmark](https://www.mattmahoney.net/dc/text.html). They are small ones, because there the program that unpacks the file counts too.

## The papers

{% include paper.html id="bengio-2003" %}

{% include paper.html id="shannon-1948" %}

## Limits

- A fixed, short context cannot capture agreement or reference across a sentence, let alone a document.
- Zero counts: anything unseen gets probability 0 unless smoothed.
- No sharing between similar words.

## Check yourself

<details class="check">
<summary>What does a language model output?</summary>
<p>A probability for every token in the vocabulary, given the tokens so far. Not a word: a distribution over words.</p>
</details>

<details class="check">
<summary>How many training examples does the sentence "the dog chased the cat" contain, and who labelled them?</summary>
<p>Four: each word after the first is the correct answer for the words before it. Nobody labelled them. The text supplies its own answers.</p>
</details>

<details class="check">
<summary>A model gives the word that actually came next a probability of 1/20, at every step. What is its perplexity, and what does that mean?</summary>
<p>20. On average the model is as uncertain as if it were choosing evenly among 20 words at each step.</p>
</details>

<details class="check">
<summary>Why can a bigram model produce "the cat chased the dog sat on the rug"?</summary>
<p>Every pair of adjacent words is likely. The model remembers only the previous word, so at "dog" it has no idea a verb has already been used.</p>
</details>

<details class="check">
<summary>A count-based model has seen "the cat sat" often and "the kitten sat" never. What probability does it give "sat" after "the kitten", and why does a neural model do better?</summary>
<p>Zero, or whatever small value smoothing assigns, because the context is a key it has no entry for. A neural model represents "kitten" by a vector close to "cat", so what it learned about one largely carries over to the other.</p>
</details>
