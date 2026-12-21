---
title: "Probability"
description: "Models do not output answers, they output how sure they are of each possible answer. Learn to read a distribution, update it with evidence, average over it and sample from it."
level: Beginner
time: 15 min
prereqs:
  - /ai/math/numpy/
next:
  - /ai/math/entropy-and-cross-entropy/
  - /ai/transformers/language-models/
---

## The problem

Ask a language model to continue "the cat sat on the" and it does not reply "mat". Internally it replies: mat 60%, sofa 25%, dog 10%, moon 5%. Everything it does next, and everything about how it was trained, is phrased in terms of that list. To follow the rest of the track you need four operations on such a list.

## Building the idea

### Step 1: A distribution is a list of non-negative numbers that sum to 1

One number per possible outcome. That is all. A classifier outputs one over classes; a language model outputs one over its whole vocabulary, around 100,000 entries, at every step.

### Step 2: Conditional probability means "given what I already know"

`P(mat
| the cat sat on the)` is read "probability of mat, given the words so far". Change the given and the whole distribution changes. A language model is a function from context to distribution, nothing more.

### Step 3: Bayes' rule turns evidence into an updated belief

A test for a rare condition (1 in 1,000 people) is 99% accurate. You test positive. The chance you are ill is about 9%, not 99%. Picture 100,000 people: 100 are ill and 99 of them test positive; 99,900 are healthy and 999 of them test positive too. Of 1,098 positives, 99 are real. Rare things stay unlikely even after good evidence; the prior matters. The program computes this in three lines.

### Step 4: Expectation is the long-run average

Weight each outcome by its probability and add: a fair die averages 3.5. A "loss" in machine learning is always an expectation: the average error over all the examples you might see.

### Step 5: Sampling means drawing an outcome in proportion to its probability

Draw from the next-word distribution 10,000 times and "mat" comes up about 6,000 times. Generation is sampling, repeated ([Sampling: Choosing the Next Token](/ai/transformers/sampling/)).

### Step 6: Multiply probabilities of independent steps; in practice, add their logs

A sentence's probability is the product of its words' probabilities, and products of many small numbers underflow to zero. Logs turn the product into a sum and keep the numbers manageable. This is why you will see "log probability" everywhere.

## Try it yourself

TODO-TRY probability-sampler

<!--SPEC
Stage 640×340, two modes.

- **Sampling.** Top: bars for four words with editable probabilities (four `range` sliders that renormalise to sum to 1). Bottom: an empty histogram. "Draw 1", "Draw 10", "Draw 1000" actions drop tokens into the histogram (seeded RNG); with few draws the histogram is ragged, with many it matches the bars. Panel: draws so far, largest gap between target and observed.
- **Bayes.** A 50×20 grid of 1,000 dots, one person each. Sliders: how common the condition is, hit rate, false-alarm rate. Frames: colour the ill (rose), then mark everyone who tests positive (amber ring), then fade everyone else. The caption counts: "10 positives are ill, 50 positives are healthy: a positive test means a 17% chance."

Things to try: set one word's probability to 0 and confirm it is never drawn; make the condition common (30%) and watch the same test become trustworthy. SPEC-->

## Build it by hand

**What you will have at the end.** Five short experiments: a distribution, Bayes' rule, an expected value, ten thousand samples, and the reason models work with logarithms.

**Before you start.** [NumPy for this track](/ai/math/numpy/), builds 7 and 8.

### Build 1: A distribution

A model that predicts the next word does not name one word. It gives every candidate a share of its belief. A list of non-negative numbers that add up to 1 is a **probability distribution**.

```python
# 1. A distribution: non-negative numbers that sum to 1.
words = ["mat", "sofa", "moon", "dog"]
p = np.array([0.6, 0.25, 0.05, 0.10])    # P(next word | "the cat sat on the")
print("sums to", p.sum())
```

`p` reads "given the words so far, `mat` has probability 0.6". The bar in `P(next word | ...)` means "given": a probability that depends on what is already known is a **conditional probability**.

### Build 2: Update a belief with Bayes' rule

A test is 99% accurate and you test positive for something one person in a thousand has. How worried should you be?

```python
def bayes(prior: float, hit_rate: float, false_alarm: float) -> float:
    """P(condition | positive test)."""
    positive = hit_rate * prior + false_alarm * (1 - prior)
    return hit_rate * prior / positive
```

The denominator counts every way to test positive: truly sick and detected (`hit_rate * prior`), or healthy and wrongly flagged (`false_alarm * (1 - prior)`). The answer is the share of positives that are real. The **prior** is what you believed before the evidence.

```python
# 2. Bayes: a 99%-accurate test for a 1-in-1000 condition.
print(f"P(sick | positive) = {bayes(0.001, 0.99, 0.01):.3f}")   # 0.090
```

About 9%. Out of 1,000 people, 1 is sick and tests positive, and about 10 healthy people test positive too. Rare things stay unlikely even after good evidence.

### Build 3: The long-run average

If you repeated a random experiment forever, what would the results average out to? That number is the **expected value**: each outcome times its probability, summed.

```python
# 3. Expectation: the long-run average. A fair die averages 3.5.
faces = np.arange(1, 7)
print("expected roll:", faces @ np.full(6, 1 / 6))
```

It is a dot product between the outcomes and their probabilities. A loss averaged over training examples is an expected value too.

### Build 4: Draw samples

Generating text means repeatedly drawing one word according to a distribution, which is called **sampling**.

```python
# 4. Sampling: draw outcomes in proportion to their probability.
rng = np.random.default_rng(0)
draws = rng.choice(len(words), size=10_000, p=p)
counts = np.bincount(draws, minlength=len(words)) / len(draws)
for w, target, got in zip(words, p, counts):
    print(f"{w:5s} p={target:.2f} sampled={got:.2f}")
```

`rng.choice` draws positions with the given probabilities. Over ten thousand draws, the observed shares land within a percentage point of the targets. `np.bincount` counts how often each position came up.

### Build 5: Why everything is done in logarithms

The probability of a whole sentence is the product of the probabilities of its words, and products of many small numbers underflow to zero.

```python
# 5. Independent events multiply, so we add logs to avoid tiny numbers.
sentence = np.array([0.2, 0.1, 0.6, 0.05])
print(f"product={sentence.prod():.5f}  sum of logs={np.log(sentence).sum():.3f}")
```

A logarithm turns a product into a sum: `log(a * b) = log(a) + log(b)`. Four probabilities multiply to 0.0006; their logs add to -7.4. A thousand-word document would underflow as a product and is an ordinary number as a sum of logs. This is why losses are written with `log`.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
sums to 1.0
P(sick | positive) = 0.090
expected roll: 3.5
mat   p=0.60 sampled=0.60
sofa  p=0.25 sampled=0.25
moon  p=0.05 sampled=0.05
dog   p=0.10 sampled=0.10
product=0.00060  sum of logs=-7.419
```

The sampled shares should be close to, and not exactly equal to, the targets.

**Break it on purpose.** Change `draws = rng.choice(len(words), size=10_000, p=p)` to `draws = rng.choice(len(words), size=20, p=p)` and run it again. These lines change:

```text
mat   p=0.60 sampled=0.50
sofa  p=0.25 sampled=0.30
moon  p=0.05 sampled=0.10
```

With 20 draws the shares are rough: a word with probability 0.05 may never appear. Estimates from samples only become trustworthy with many samples, a point the evaluation pages return to.

### Take it further

- In `bayes`, raise the prior from 0.001 to 0.1 and predict the result before running.
- Estimate the expected roll of a die by sampling 100, 10,000 and 1,000,000 rolls. How fast does the estimate close in on 3.5?
- Write `sample(p, rng)` yourself using `np.cumsum` and one call to `rng.random()`, and check it against `rng.choice`.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
bayes(prior, hit_rate, false_alarm_rate):
    true_positives  = hit_rate * prior
    false_positives = false_alarm_rate * (1 - prior)
    return true_positives / (true_positives + false_positives)

expectation(values, probabilities):
    return sum of value * probability over all outcomes

sample(outcomes, probabilities):
    r = random number between 0 and 1
    walk through outcomes, subtracting each probability from r
    return the outcome where r drops below 0
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Probability for ML: distributions, conditioning, Bayes, expectation, sampling."""
import numpy as np

def bayes(prior: float, hit_rate: float, false_alarm: float) -> float:
    """P(condition | positive test)."""
    positive = hit_rate * prior + false_alarm * (1 - prior)
    return hit_rate * prior / positive

def main() -> None:
    # 1. A distribution: non-negative numbers that sum to 1.
    words = ["mat", "sofa", "moon", "dog"]
    p = np.array([0.6, 0.25, 0.05, 0.10])    # P(next word | "the cat sat on the")
    print("sums to", p.sum())

    # 2. Bayes: a 99%-accurate test for a 1-in-1000 condition.
    print(f"P(sick | positive) = {bayes(0.001, 0.99, 0.01):.3f}")   # 0.090

    # 3. Expectation: the long-run average. A fair die averages 3.5.
    faces = np.arange(1, 7)
    print("expected roll:", faces @ np.full(6, 1 / 6))

    # 4. Sampling: draw outcomes in proportion to their probability.
    rng = np.random.default_rng(0)
    draws = rng.choice(len(words), size=10_000, p=p)
    counts = np.bincount(draws, minlength=len(words)) / len(draws)
    for w, target, got in zip(words, p, counts):
        print(f"{w:5s} p={target:.2f} sampled={got:.2f}")

    # 5. Independent events multiply, so we add logs to avoid tiny numbers.
    sentence = np.array([0.2, 0.1, 0.6, 0.05])
    print(f"product={sentence.prod():.5f}  sum of logs={np.log(sentence).sum():.3f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
sums to 1.0
P(sick | positive) = 0.090
expected roll: 3.5
mat   p=0.60 sampled=0.60
sofa  p=0.25 sampled=0.25
moon  p=0.05 sampled=0.05
dog   p=0.10 sampled=0.10
product=0.00060  sum of logs=-7.419
```

TODO-INCODE

<!--INCODE
`m3_probability.py`: the distribution sums to 1; Bayes gives 0.090; a die
averages 3.5; 10,000 seeded draws match the target to two decimals; a product
of four probabilities equals the exponent of the sum of their logs.
INCODE-->

## Where it shows up

- **Every classifier's output** is a distribution (logistic regression, [Logistic Regression](/ai/ml/logistic-regression/); softmax, [Language Models](/ai/transformers/language-models/)).
- **Language models** are conditional distributions over the next token.
- **Spam filters and medical screening** are Bayes' rule in production.
- **Evaluation:** the base rate decides whether 99% accuracy is impressive ([Evaluating Models](/ai/ml/evaluating-models/)).

## Limits

- A model's probabilities are only useful if they are **calibrated**: of the things it calls 70% likely, about 70% should happen. Many models are overconfident.
- Independence is an assumption, and it is usually false for words in a sentence. That is why bigram models ([Language Models](/ai/transformers/language-models/)) are weak.

## Check yourself

<details class="check">
<summary>A model says P(spam) = 0.9 for an email. What does that mean, if the model is well calibrated?</summary>
<p>Of all emails it scores 0.9, about nine in ten are spam.</p>
</details>

<details class="check">
<summary>Why does a 99%-accurate test for a 1-in-1,000 condition give mostly false positives?</summary>
<p>Healthy people outnumber ill people 999 to 1, so 1% of the healthy is a much larger group than 99% of the ill.</p>
</details>

<details class="check">
<summary>Why do ML systems store log-probabilities?</summary>
<p>Products of many probabilities underflow to zero in floating point; sums of logs do not.</p>
</details>
