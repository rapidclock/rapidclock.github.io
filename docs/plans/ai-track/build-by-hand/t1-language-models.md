# Build it by hand: T1. Language models

Program: `code/t1_bigram_lm.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** The smallest possible language model: it learns from six sentences which word follows which, scores itself, and writes new text.

**Before you start.** M3 and M4.

## Build 1: Some text to learn from

```python
TEXT = """
the cat sat on the mat . the dog sat on the rug . the cat chased the dog .
the dog chased the cat . the cat sat on the rug . the dog sat on the mat .
"""
```

A **language model** assigns probabilities to what comes next in a piece of text. Splitting text into units is **tokenisation**; here a **token** is simply a word or a full stop, obtained with `TEXT.split()`.

## Build 2: Train by counting

The simplest prediction rule looks only at the previous token. A model built on pairs of neighbouring tokens is a **bigram** model.

```python
def train(tokens: list[str]) -> dict[str, dict[str, float]]:
    counts: dict[str, Counter[str]] = defaultdict(Counter)
    for prev, nxt in zip(tokens, tokens[1:]):
        counts[prev][nxt] += 1
    return {prev: {w: c / sum(nxts.values()) for w, c in nxts.items()} for prev, nxts in counts.items()}
```

`zip(tokens, tokens[1:])` pairs each token with the one after it. The first line counts, for every token, what followed it. The last line turns each row of counts into a probability distribution by dividing by the row's total. That is the whole of training: there are no weights and no gradient descent, and the counts are the model.

## Build 3: Score the model

```python
def loss(model: dict[str, dict[str, float]], tokens: list[str]) -> float:
    """Average cross-entropy: mean of -log P(the word that actually came next)."""
    total = 0.0
    for prev, nxt in zip(tokens, tokens[1:]):
        total += -math.log(model[prev].get(nxt, 1e-9))
    return total / (len(tokens) - 1)
```

The same cross-entropy as M4: for each position, minus the log of the probability the model gave to the token that actually came next, averaged. `.get(nxt, 1e-9)` gives a tiny probability to pairs never seen, to avoid `log(0)`.

## Build 4: Generate

```python
def generate(model: dict[str, dict[str, float]], start: str, n: int, rng: random.Random) -> str:
    out = [start]
    for _ in range(n):
        options = model[out[-1]]
        out.append(rng.choices(list(options), weights=list(options.values()))[0])   # sample the next word
    return " ".join(out)
```

Look up the distribution for the last token, draw from it, append, repeat. Generating one token at a time, each conditioned on what came before, is called **autoregressive** generation. Every LLM does this; only the model that supplies the distribution differs.

## Build 5: Look inside, score, and sample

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

## Check it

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

Always taking the single likeliest word is called greedy decoding. With only one word of memory, the model falls into a loop and repeats the same phrase for ever. This failure, and the fixes for it, are the subject of T5.

## Take it further

- Score the model on a sentence it has not seen, such as "the dog sat on the cat .". Then on "the mat chased the rug .". Explain both numbers.
- Extend to a **trigram** model that conditions on the previous two tokens. The loss on the training text drops. Why is that not purely good news? (Count how many contexts were seen only once.)
- Add **smoothing**: add 1 to every count before normalising, so no pair has probability zero.
- The model cannot learn that "the cat ... sat on the mat" and "the dog ... sat on the rug" go together across a gap. Make such a corpus and confirm it. Closing that gap takes the rest of this section.
