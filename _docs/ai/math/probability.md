---
title: "Probability"
description: "Models do not output answers, they output how sure they are of each possible answer. Learn to read a distribution, combine and condition probabilities, update them with evidence, and sample from them."
level: Beginner
time: 20 min
math: true
prereqs:
  - /ai/math/exponentials-and-logarithms/
  - /ai/math/numpy/
next:
  - /ai/math/spread-and-estimates/
  - /ai/math/entropy-and-cross-entropy/
  - /ai/transformers/language-models/
---

## The problem

Ask a language model to continue "the cat sat on the" and, inside, it does not answer "mat". It answers:

| Next word | Probability |
| --- | --- |
| mat | 60% |
| sofa | 25% |
| dog | 10% |
| moon | 5% |

That table *is* the model's output. Everything that happens afterwards is phrased in terms of it. Choosing a word means drawing from it. Training means making it put more weight on what really came next. Measuring a model means asking how surprised it was.

So to follow the rest of this track you need to be comfortable with tables like this one. Not probability theory: seven ideas, each small. One of them, Bayes' rule, will also change how you read every test result and accuracy figure you meet.

## Building the idea

### Step 1: A distribution is a list of non-negative numbers that add up to 1

One number for each possible outcome, none negative, summing to 1. That is the whole definition of a **probability distribution**.

A spam classifier outputs one over two outcomes. A language model outputs one over its entire vocabulary, on the order of 100,000 entries, every time it produces a token.

The constraint that they add up to 1 has a consequence worth noticing: probability is a fixed budget. To make "mat" more likely, something else must become less likely.

Two rules follow at once. For outcomes that cannot happen together, **"or" adds**: the next word is "mat" *or* "sofa" with probability 0.60 + 0.25 = 0.85. And **"not" subtracts from 1**: it is something other than "mat" with probability 1 − 0.60 = 0.40.

### Step 2: "Given" shrinks the world

Here are 100 emails, sorted by whether they are spam and whether they contain the word "free".

| | Has "free" | Does not | Total |
| --- | --- | --- | --- |
| **Spam** | 30 | 10 | 40 |
| **Not spam** | 6 | 54 | 60 |
| **Total** | 36 | 64 | 100 |

Three kinds of question can be asked of this table, and telling them apart is most of probability.

- **How common is spam?** 40 of 100: $$P(\text{spam}) = 0.40$$.
- **How often do both happen?** 30 of 100: $$P(\text{spam and free}) = 0.30$$. This is a **joint probability**.
- **Among spam only, how often does "free" appear?** Now look at the spam row and at nothing else. 30 of 40: $$P(\text{free} \mid \text{spam}) = 0.75$$. This is a **conditional probability**. The bar is read "given", and it means: shrink the world to the cases where this is true, then count.

Turn the last one round and the answer changes. Among emails with "free", 30 of 36 are spam: $$P(\text{spam} \mid \text{free}) = 0.83$$. **What is given matters.** Most shark-attack victims were swimming, and most swimmers are never attacked. Confusing "given A" with "given B" is the commonest mistake there is.

A language model is a conditional distribution and nothing else. $$P(\text{mat} \mid \text{the cat sat on the})$$ is 60%. Change what is given to "the astronaut landed on the", and "moon" is no longer at 5%.

### Step 3: "And" multiplies

How do you get from one kind to the other? 40% of emails are spam, and 75% of those have "free". So 75% of 40% have both: 0.40 × 0.75 = 0.30. In general:

$$P(A \text{ and } B) = P(A) \times P(B \mid A)$$

Repeat it and you can take a whole sentence apart, one word at a time:

$$P(\text{the cat sat}) = P(\text{the}) \times P(\text{cat} \mid \text{the}) \times P(\text{sat} \mid \text{the cat})$$

This is the **chain rule of probability** (no relation to the one for slopes). It is the reason a model that only ever predicts *the next word* can assign a probability to an entire book, and write one.

Sometimes the condition makes no difference. A second coin flip does not care about the first, so $$P(B \mid A) = P(B)$$ and you may simply multiply the plain probabilities. Such events are **independent**. "Spam" and "free" are not: independence would predict 0.40 × 0.36 = 0.144 for both, and the table says 0.30. Before you multiply two probabilities, ask whether one tells you anything about the other.

### Step 4: Bayes' rule turns evidence into an updated belief

A test for a rare condition is 99% accurate. One person in 1,000 has the condition. You test positive. How likely is it that you have it?

Most people, including many doctors, say 99%. The answer is about 9%.

Do not reach for a formula. Count people. Imagine 100,000 of them take the test.

| | Number | Test positive |
| --- | --- | --- |
| Have the condition | 100 | 99 |
| Do not have it | 99,900 | 999 |
| **All positives** | | **1,098** |

Of the 100 who are ill, the test catches 99. Of the 99,900 who are healthy, it wrongly flags 1%, and 1% of a very large number is 999. So 1,098 people test positive, and only 99 of them are ill: 9%.

The healthy group is a thousand times bigger, so even a 1% error rate there swamps the true cases. This is **Bayes' rule**, and its lesson is that evidence does not replace what you knew before. It updates it. What you knew before, here that the condition is rare, is called the **prior**. Rare things stay fairly unlikely even after good evidence.

As a formula, it is Step 3 written both ways round. "Ill and positive" is $$P(\text{positive}) \times P(\text{ill} \mid \text{positive})$$, and it is also $$P(\text{ill}) \times P(\text{positive} \mid \text{ill})$$. Set them equal and divide:

$$P(\text{ill} \mid \text{positive}) = \frac{P(\text{positive} \mid \text{ill}) \times P(\text{ill})}{P(\text{positive})}$$

Make the condition common, 30% of people, and the same test becomes trustworthy: a positive result then means a 98% chance. Nothing about the test changed.

### Step 5: Expectation is the long-run average

Multiply each outcome by its probability and add. For a fair die, `1 × ⅙ + 2 × ⅙ + … + 6 × ⅙ = 3.5`. You will never roll 3.5. It is the average you would get over a great many rolls, and it is called the **expectation** or **expected value**, written $$\mathbb{E}[X] = \sum_x x\,P(x)$$.

This is what a "loss" in machine learning is: the expected error, averaged over all the examples the model might meet. When you see a single loss number for a model, read it as a long-run average.

### Step 6: Sampling means drawing an outcome in proportion to its probability

To **sample** from a distribution is to pick an outcome at random, so that each comes up as often as its probability says.

```text
mat   p=0.60 sampled=0.60
sofa  p=0.25 sampled=0.25
dog   p=0.10 sampled=0.10
moon  p=0.05 sampled=0.05
```

Draw 10,000 times and "mat" comes up about 6,000 times, "moon" about 500. Draw only 20 times and the shares are rough: "moon" may not appear at all. Counts from samples approach the true probabilities only as the number of samples grows.

When a language model writes, this is what it is doing, once for every token ([Sampling: Choosing the Next Token](/ai/transformers/sampling/)).

### Step 7: In practice, add logs

By Step 3, the probability of a sentence is a product with one factor per word. Four words with probabilities 0.2, 0.1, 0.6 and 0.05 already give 0.0006, and [Exponentials and Logarithms](/ai/math/exponentials-and-logarithms/) showed that a thousand-word document underflows to exactly zero. So nobody multiplies. They add **log-probabilities**, which carry the same information and stay ordinary numbers.

This is why "log probability" appears everywhere in machine learning, and why the measure of surprise in [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/) is built from logs.

## What people get wrong

- **"The model outputs an answer."** It outputs a distribution over answers. Something else picks one.
- **"A 99% accurate test means a positive is 99% likely to be right."** Only if the condition is common. How rare the thing is matters as much as how good the test is.
- **"Probability 0.9 means the model is right."** It means that, if the model is well calibrated, about nine in ten such cases turn out true. One in ten does not.
- **"P(A given B) and P(B given A) are about the same."** They can be wildly different. Nearly everyone with the condition tests positive, and nearly everyone who tests positive does not have it.
- **"To get the probability of two things, multiply."** Only if neither affects the other. Otherwise the second factor must be a *conditional* probability.
- **"A 5% outcome will not happen."** It happens one time in twenty. Generate enough text and you will see plenty of them.
- **"Twenty samples show what the distribution looks like."** They show a rough sketch. Rare outcomes may be missing altogether.
- **"Log-probabilities are a mathematical nicety."** Without them, the probability of any long text is stored as zero.

## Try it yourself

{% include viz.html type="probability-sampler" %}

**Sampling** shows a model's guess for the next word in "the cat sat on the ...", and a histogram that fills as you draw from it. **Bayes' rule** shows 1,000 people, a condition, and a test for it.

1. Press Draw 10 a few times. The histogram is ragged. Then press Draw 1000 and watch it settle onto the distribution.
2. Set one word's probability to 0 and confirm it is never drawn.
3. In Bayes mode, step through with the default settings: a rare condition and a good test. What does a positive result mean?
4. Make the condition common (30%) and step through again. The same test is now trustworthy. Why?

## Build it by hand

**What you will have at the end.** Six short experiments: a distribution, a table of counts read three ways, Bayes' rule, an expected value, ten thousand samples, and a sentence scored with logs.

**Before you start.** [NumPy for this track](/ai/math/numpy/), builds 7 and 8.

### Build 1: A distribution

A model that predicts the next word does not name one word. It gives every candidate a share of its belief. A list of non-negative numbers that add up to 1 is a **probability distribution**.

```python
# 1. A distribution: non-negative numbers that sum to 1.
words = ["mat", "sofa", "moon", "dog"]
p = np.array([0.6, 0.25, 0.05, 0.10])    # P(next word | "the cat sat on the")
print("sums to", p.sum(), "| P(mat or sofa) =", round(float(p[0] + p[1]), 2), "| P(not mat) =", round(float(1 - p[0]), 2))
```

"Or" adds two entries, and "not" subtracts from 1.

### Build 2: Joint and conditional from counts

```python
# 2. 100 emails, counted two ways: rows spam / not spam, columns has "free" / does not.
emails = np.array([[30, 10],
                   [6, 54]])
joint = emails / emails.sum()
p_spam, p_free = joint[0].sum(), joint[:, 0].sum()
print(f"P(spam) = {p_spam:.2f}, P(free) = {p_free:.2f}, P(spam and free) = {joint[0, 0]:.2f}")
print(f"P(free | spam) = {joint[0, 0] / p_spam:.2f}, P(spam | free) = {joint[0, 0] / p_free:.2f}")
print(f"if they were independent, P(spam and free) would be {p_spam * p_free:.3f}")
```

Dividing the counts by their total gives the joint probabilities. `joint[0].sum()` adds along the spam row, ignoring the word, and `joint[:, 0].sum()` adds down the "free" column, ignoring the label. Dividing the same 0.30 by each of them gives the two different conditionals.

### Build 3: Update a belief with Bayes' rule

```python
def bayes(prior: float, hit_rate: float, false_alarm: float) -> float:
    """P(condition | positive test)."""
    positive = hit_rate * prior + false_alarm * (1 - prior)
    return hit_rate * prior / positive
```

`positive` counts every way to test positive: ill and detected (`hit_rate * prior`), or healthy and wrongly flagged (`false_alarm * (1 - prior)`). The answer is the share of positives that are real.

```python
# 3. Bayes: a 99%-accurate test for a 1-in-1000 condition.
print(f"P(sick | positive) = {bayes(0.001, 0.99, 0.01):.3f}")
```

About 9%. Out of 1,000 people, 1 is ill and tests positive, and about 10 healthy people test positive too.

### Build 4: The long-run average

```python
# 4. Expectation: the long-run average. A fair die averages 3.5.
faces = np.arange(1, 7)
print("expected roll:", faces @ np.full(6, 1 / 6))
```

Each outcome times its probability, summed: a dot product. A loss averaged over training examples is an expected value too.

### Build 5: Draw samples

```python
# 5. Sampling: draw outcomes in proportion to their probability.
rng = np.random.default_rng(0)
draws = rng.choice(len(words), size=10_000, p=p)
counts = np.bincount(draws, minlength=len(words)) / len(draws)
for w, target, got in zip(words, p, counts):
    print(f"{w:5s} p={target:.2f} sampled={got:.2f}")
```

`rng.choice` draws positions with the given probabilities. Over ten thousand draws, the observed shares land within a percentage point of the targets. `np.bincount` counts how often each position came up.

### Build 6: Score a sentence

```python
# 6. A sentence: each word's probability given the words before it, multiplied.
given_previous = np.array([0.2, 0.1, 0.6, 0.05])
print(f"product={given_previous.prod():.5f}  sum of logs={np.log(given_previous).sum():.3f}")
```

Each number is a conditional probability, the word given everything before it, so multiplying them is allowed. The product is 0.0006 and the sum of logs is −7.4. They say the same thing, and only the second survives a long document.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
sums to 1.0 | P(mat or sofa) = 0.85 | P(not mat) = 0.4
P(spam) = 0.40, P(free) = 0.36, P(spam and free) = 0.30
P(free | spam) = 0.75, P(spam | free) = 0.83
if they were independent, P(spam and free) would be 0.144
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
conditional(A given B):
    return count(A and B) / count(B)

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
"""Probability for ML: distributions, joint and conditional, Bayes, expectation, sampling."""
import numpy as np

def bayes(prior: float, hit_rate: float, false_alarm: float) -> float:
    """P(condition | positive test)."""
    positive = hit_rate * prior + false_alarm * (1 - prior)
    return hit_rate * prior / positive

def main() -> None:
    # 1. A distribution: non-negative numbers that sum to 1.
    words = ["mat", "sofa", "moon", "dog"]
    p = np.array([0.6, 0.25, 0.05, 0.10])    # P(next word | "the cat sat on the")
    print("sums to", p.sum(), "| P(mat or sofa) =", round(float(p[0] + p[1]), 2), "| P(not mat) =", round(float(1 - p[0]), 2))

    # 2. 100 emails, counted two ways: rows spam / not spam, columns has "free" / does not.
    emails = np.array([[30, 10],
                       [6, 54]])
    joint = emails / emails.sum()
    p_spam, p_free = joint[0].sum(), joint[:, 0].sum()
    print(f"P(spam) = {p_spam:.2f}, P(free) = {p_free:.2f}, P(spam and free) = {joint[0, 0]:.2f}")
    print(f"P(free | spam) = {joint[0, 0] / p_spam:.2f}, P(spam | free) = {joint[0, 0] / p_free:.2f}")
    print(f"if they were independent, P(spam and free) would be {p_spam * p_free:.3f}")

    # 3. Bayes: a 99%-accurate test for a 1-in-1000 condition.
    print(f"P(sick | positive) = {bayes(0.001, 0.99, 0.01):.3f}")

    # 4. Expectation: the long-run average. A fair die averages 3.5.
    faces = np.arange(1, 7)
    print("expected roll:", faces @ np.full(6, 1 / 6))

    # 5. Sampling: draw outcomes in proportion to their probability.
    rng = np.random.default_rng(0)
    draws = rng.choice(len(words), size=10_000, p=p)
    counts = np.bincount(draws, minlength=len(words)) / len(draws)
    for w, target, got in zip(words, p, counts):
        print(f"{w:5s} p={target:.2f} sampled={got:.2f}")

    # 6. A sentence: each word's probability given the words before it, multiplied.
    given_previous = np.array([0.2, 0.1, 0.6, 0.05])
    print(f"product={given_previous.prod():.5f}  sum of logs={np.log(given_previous).sum():.3f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
sums to 1.0 | P(mat or sofa) = 0.85 | P(not mat) = 0.4
P(spam) = 0.40, P(free) = 0.36, P(spam and free) = 0.30
P(free | spam) = 0.75, P(spam | free) = 0.83
if they were independent, P(spam and free) would be 0.144
P(sick | positive) = 0.090
expected roll: 3.5
mat   p=0.60 sampled=0.60
sofa  p=0.25 sampled=0.25
moon  p=0.05 sampled=0.05
dog   p=0.10 sampled=0.10
product=0.00060  sum of logs=-7.419
```

The distribution adds up to 1. The same 30 emails give 0.30, 0.75 or 0.83, depending on what you divide by. Bayes' rule turns a test that is right 99% of the time into a 9% chance of being ill, because the condition is rare. A fair die averages 3.5. Ten thousand seeded draws land within a percentage point of the target probabilities. And the last line is why models work with logarithms: multiplying four probabilities gives 0.0006, a number heading for zero, while adding their logs gives a comfortable -7.4 that carries the same information.

## Where it shows up

- **Most classifiers' output** is a distribution (logistic regression, [Logistic Regression](/ai/ml/logistic-regression/); softmax, [Language Models](/ai/transformers/language-models/)).
- **Language models** are conditional distributions over the next token.
- **Spam filters and medical screening** are Bayes' rule in production.
- **Evaluation:** the base rate decides whether 99% accuracy is impressive ([Evaluating Models](/ai/ml/evaluating-models/)).

## Limits

- A model's probabilities are only useful if they are **calibrated**: of the things it calls 70% likely, about 70% should happen. Many models are overconfident.
- Independence is an assumption, and it is usually false for words in a sentence. Models that assume too much of it are weak ([Language Models](/ai/transformers/language-models/)).
- Everything here has separate outcomes you can list. Quantities that vary smoothly, such as heights or a network's weights, need a curve in place of a list, which is the bell curve of [Averages, Spread and Estimates](/ai/math/spread-and-estimates/).

## Check yourself

<details class="check">
<summary>A model says P(spam) = 0.9 for an email. What does that mean, if the model is well calibrated?</summary>
<p>Of all the emails it gives 0.9 to, about 90% really are spam. For this one email it is a statement of confidence, not a verdict.</p>
</details>

<details class="check">
<summary>Why does a 99%-accurate test for a 1-in-1,000 condition give mostly false positives?</summary>
<p>The healthy group is about a thousand times larger than the ill group. One per cent of it, wrongly flagged, is about ten times the number of people who are actually ill.</p>
</details>

<details class="check">
<summary>The same test is used where 1 person in 10 has the condition. Of 1,000 people, how many positives are real?</summary>
<p>100 are ill and 99 test positive. 900 are healthy and 9 test positive. So 99 of 108 positives are real: about 92%.</p>
</details>

<details class="check">
<summary>In the email table, what is the probability that an email without "free" is spam?</summary>
<p>Shrink the world to the 64 emails without the word. 10 of them are spam: about 16%.</p>
</details>

<details class="check">
<summary>A loaded die shows 6 half the time and each other face one time in ten. What is its expected roll?</summary>
<p><code>6 × 0.5 + (1 + 2 + 3 + 4 + 5) × 0.1 = 3 + 1.5 = 4.5</code>.</p>
</details>

<details class="check">
<summary>Why do ML systems store log-probabilities?</summary>
<p>The probability of a long sequence is a product of many small numbers and underflows to zero. Its logarithm is a sum of moderate negative numbers, which a computer handles without trouble.</p>
</details>
