---
title: "Entropy and Cross-Entropy"
description: "The loss function behind every classifier and every language model, explained as one idea: how surprised was the model by what actually happened?"
level: Beginner
time: 12 min
prereqs:
  - /ai/math/probability/
next:
  - /ai/ml/logistic-regression/
  - /ai/transformers/language-models/
papers:
  - shannon-1948
---

## The problem

A forecaster says 60% sun, 30% cloud, 10% rain. It rains. How wrong was that forecast, as a number? "Wrong" is not yes or no: saying 10% rain is less wrong than saying 1%. To train a model you need a score that rewards putting probability on what actually happens. There is essentially one sensible choice.

## Building the idea

### Step 1: Surprise

If something you gave 50% happens, you are mildly surprised. If something you gave 0.1% happens, you are very surprised. Define surprise as `−log(p)`. It is 0 when `p = 1` (no surprise), and grows without limit as `p` approaches 0. With log base 2 the unit is bits: a coin flip is 1 bit of surprise, a 1-in-1,000 event about 10 bits.

### Step 2: Why a log?

Because surprises should add. Two independent coin flips are a 1-in-4 event; you want that to be 1 + 1 = 2 bits, and the log is the function that turns multiplying probabilities into adding surprises.

### Step 3: Entropy is average surprise when you know the truth

If the real weather is 70/20/10 and you know it, your average surprise per day is 1.16 bits. That floor is the **entropy** of the weather: its built-in unpredictability. No forecaster can beat it.

### Step 4: Cross-entropy is average surprise when you predict with the wrong distribution

Reality is 70/20/10, you forecast 60/30/10: you average 1.20 bits. A confident, wrong forecaster (10/10/80) averages 3.02. Cross-entropy is always at least the entropy, and equal only when the forecast matches reality.

### Step 5: The gap is KL divergence

Cross-entropy minus entropy is the *extra* surprise you pay for having the wrong distribution: 0.04 bits for the good forecaster. Training cannot lower the entropy, so minimising cross-entropy is the same as minimising this gap.

### Step 6: In training, the truth is one answer, so the loss collapses to one term

The "true distribution" for a training example is 100% on the correct label. Cross-entropy becomes simply `−log(probability the model gave the correct answer)`. Gave it 0.6: loss 0.51. Gave it 0.05: loss 3.0. That single expression is the loss for logistic regression ([Logistic Regression](/ai/ml/logistic-regression/)), for neural classifiers, and for every LLM ([Language Models](/ai/transformers/language-models/)). ML code uses the natural log, so the unit is nats, not bits; nothing else changes.

## The paper

{% include paper.html id="shannon-1948" %}

**The problem he had.** Bell Labs needed to know how much a phone line could carry. Nobody had a unit for "amount of message".

**The idea.** Information is the resolution of uncertainty. Measure a message by how surprising it is, in bits. The average surprise of a source, its entropy, is the fewest bits per symbol any code can achieve.

**What to read.** The introduction and section 6 (the definition of entropy). Section 3 builds sentences from letter and word statistics by sampling, which is a 1948 language model and a direct ancestor of [Language Models](/ai/transformers/language-models/).

**What it changed.** It founded information theory, gave us compression and error-correcting codes, and supplied the loss function of modern machine learning.

## Try it yourself

{% include viz.html type="entropy-bars" %}

The top row is the truth: how often each kind of weather really happens, 70/20/10 as above. The middle row is a forecaster's prediction. The bottom row is how surprised the forecaster is by each outcome, in bits. The stacked bar splits cross-entropy into the entropy of the truth and the gap caused by predicting wrongly.

1. Move the prediction sliders until the prediction matches the truth. The gap goes to 0. Does cross-entropy?
2. Flatten the truth to a third each. Entropy reaches its maximum for three outcomes, about 1.58 bits: nothing is more unpredictable than a fair three-way choice.
3. Switch the truth to **One-hot (training)**, which is what a training example looks like. Put 1% on the right answer and watch the loss explode.

## Build it by hand

**What you will have at the end.** Three small functions that score any prediction, and the one-line loss that trains every classifier and language model in this track.

**Before you start.** [Probability](/ai/math/probability/). [NumPy for this track](/ai/math/numpy/), build 2 (masks).

### Build 1: Surprise

To score predictions you need a number for how wrong one is. Start with a single event: the less likely you said it was, the more surprised you should be when it happens.

```python
def surprise(p: float) -> float:
    """Bits of surprise when something with probability p happens."""
    return float(-np.log2(p))
```

`-log2(p)` is zero for a certainty and grows without limit as `p` approaches zero. With base-2 logarithms the unit is the **bit**: a fair coin flip is exactly 1 bit of surprise.

### Build 2: Entropy: average surprise

A source of events that are all predictable is boring; one with many equally likely outcomes is not. **Entropy** is the average surprise, weighting each outcome by how often it happens.

```python
def entropy(p: np.ndarray) -> float:
    """Average surprise if you know the true distribution."""
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())
```

`p[p > 0]` drops impossible outcomes, because `log2(0)` is minus infinity and they contribute nothing anyway. Entropy is a property of the world, not of any model: it is the best average score anyone could achieve.

### Build 3: Cross-entropy: average surprise with the wrong beliefs

Now suppose reality follows `p` but you predicted `q`. Events still happen as often as `p` says, but each one surprises you by the amount `q` implies.

```python
def cross_entropy(p: np.ndarray, q: np.ndarray) -> float:
    """Average surprise if reality is p but you predicted q."""
    return float(-(p * np.log2(q)).sum())
```

The only change from `entropy` is `log2(q)` in place of `log2(p)`. **Cross-entropy** is never below entropy; the gap is the price of your wrong beliefs and is called the **KL divergence**.

### Build 4: Score two forecasters

Put numbers on it.

```python
print(f"coin flip: {surprise(0.5):.2f} bits, 1-in-1000 event: {surprise(0.001):.2f} bits")

weather = np.array([0.7, 0.2, 0.1])            # sun, cloud, rain: the truth
good = np.array([0.6, 0.3, 0.1])               # a decent forecaster
bad = np.array([0.1, 0.1, 0.8])                # a confident, wrong one
print(f"entropy of the truth:      {entropy(weather):.3f} bits")
print(f"cross-entropy, good model: {cross_entropy(weather, good):.3f} bits")
print(f"cross-entropy, bad model:  {cross_entropy(weather, bad):.3f} bits")
print(f"KL (extra bits), good:     {cross_entropy(weather, good) - entropy(weather):.3f}")
```

The truth has 1.16 bits of entropy. A decent forecaster pays 1.20; a confident wrong one pays 3.02. Being confidently wrong is punished far more than being vaguely right.

### Build 5: The loss used everywhere

In training, the "true distribution" for one example is certain: the next word was `mat`. All of the probability sits on one answer, so the sum in cross-entropy has one term left.

```python
# The loss used to train classifiers and LLMs: the truth is one-hot,
# so cross-entropy collapses to "minus log of the probability of the right answer".
predicted = np.array([0.6, 0.25, 0.05, 0.10])  # model's next-word guess
right_answer = 0
print(f"loss when right word had p=0.60: {-np.log(predicted[right_answer]):.3f} nats")
print(f"loss when right word had p=0.05: {-np.log(predicted[2]):.3f} nats")
```

The loss is minus the log of the probability the model gave to what actually happened. It uses the natural logarithm, whose unit is the **nat**; that changes the scale and nothing else. Giving the right word probability 0.6 costs 0.51; giving it 0.05 costs 3.0.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
coin flip: 1.00 bits, 1-in-1000 event: 9.97 bits
entropy of the truth:      1.157 bits
cross-entropy, good model: 1.195 bits
cross-entropy, bad model:  3.022 bits
KL (extra bits), good:     0.039
loss when right word had p=0.60: 0.511 nats
loss when right word had p=0.05: 2.996 nats
```

Cross-entropy for both forecasters must be larger than the entropy of the truth.

**Break it on purpose.** Change `bad = np.array([0.1, 0.1, 0.8])` to `bad = np.array([0.0, 0.2, 0.8])` and run it again. These lines change:

```text
cross-entropy, bad model:  inf bits
```

A forecast of exactly zero for something that happens 70% of the time costs infinite surprise. This is why real models never output exact zeros, and why code adds a tiny number inside `log`.

### Take it further

- Find the forecast `q` that minimises cross-entropy against `weather` by trying a few. What do you notice about the best one?
- Compute the entropy of a uniform distribution over 2, 4, 8 and 50,000 outcomes. The last one is the loss of an untrained language model with a 50,000-word vocabulary.
- Write `kl(p, q)` directly and confirm it equals `cross_entropy(p, q) - entropy(p)`.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
surprise(p):
    return -log(p)

cross_entropy(truth, prediction):
    return sum over outcomes of truth[o] * surprise(prediction[o])

training_loss(prediction, correct_answer):
    return surprise(prediction[correct_answer])
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Surprise, entropy, cross-entropy and KL: how wrong is a prediction?"""
import numpy as np

def surprise(p: float) -> float:
    """Bits of surprise when something with probability p happens."""
    return float(-np.log2(p))

def entropy(p: np.ndarray) -> float:
    """Average surprise if you know the true distribution."""
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())

def cross_entropy(p: np.ndarray, q: np.ndarray) -> float:
    """Average surprise if reality is p but you predicted q."""
    return float(-(p * np.log2(q)).sum())

def main() -> None:
    print(f"coin flip: {surprise(0.5):.2f} bits, 1-in-1000 event: {surprise(0.001):.2f} bits")

    weather = np.array([0.7, 0.2, 0.1])            # sun, cloud, rain: the truth
    good = np.array([0.6, 0.3, 0.1])               # a decent forecaster
    bad = np.array([0.1, 0.1, 0.8])                # a confident, wrong one
    print(f"entropy of the truth:      {entropy(weather):.3f} bits")
    print(f"cross-entropy, good model: {cross_entropy(weather, good):.3f} bits")
    print(f"cross-entropy, bad model:  {cross_entropy(weather, bad):.3f} bits")
    print(f"KL (extra bits), good:     {cross_entropy(weather, good) - entropy(weather):.3f}")

    # The loss used to train classifiers and LLMs: the truth is one-hot,
    # so cross-entropy collapses to "minus log of the probability of the right answer".
    predicted = np.array([0.6, 0.25, 0.05, 0.10])  # model's next-word guess
    right_answer = 0
    print(f"loss when right word had p=0.60: {-np.log(predicted[right_answer]):.3f} nats")
    print(f"loss when right word had p=0.05: {-np.log(predicted[2]):.3f} nats")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
coin flip: 1.00 bits, 1-in-1000 event: 9.97 bits
entropy of the truth:      1.157 bits
cross-entropy, good model: 1.195 bits
cross-entropy, bad model:  3.022 bits
KL (extra bits), good:     0.039
loss when right word had p=0.60: 0.511 nats
loss when right word had p=0.05: 2.996 nats
```

A fair coin flip carries 1 bit of surprise; a one-in-a-thousand event carries almost 10. The weather's own entropy is 1.157 bits. A decent forecaster's cross-entropy is only 0.039 bits above that, while a confident, wrong one pays 3.022 bits. The last two lines are the training loss in natural-log units (nats): 0.511 when the right word had probability 0.6, and 2.996 when it had 0.05. Being confidently wrong is what the loss punishes most.

## Where it shows up

- **The training loss** of classifiers and language models is cross-entropy.
- **Perplexity**, the standard language-model score, is `exp(cross-entropy)` ([Language Models](/ai/transformers/language-models/)).
- **Compression:** a good predictor is a good compressor, because predictable symbols need few bits. zip, PNG and video codecs rely on this.
- **Decision trees** choose splits that reduce entropy or its cousin, Gini impurity ([Decision Trees and Random Forests](/ai/ml/trees-and-forests/)).

## Limits

- Cross-entropy punishes confident mistakes without limit: one prediction of `p = 0` for something that happens gives infinite loss. Implementations clip.
- A low loss says the probabilities are good on average. It does not say the top answer is right, and it does not say the model is useful.

## Check yourself

<details class="check">
<summary>A model assigns the correct next word a probability of 1.0. What is the loss?</summary>
<p>Zero. No surprise.</p>
</details>

<details class="check">
<summary>Why can cross-entropy never be lower than the entropy of the truth?</summary>
<p>The truth's own distribution is the best possible forecast; any other forecast adds surprise. The floor is the data's built-in randomness.</p>
</details>

<details class="check">
<summary>Two models both pick the right class. One gave it 0.51, the other 0.99. Which has the lower loss, and is that reasonable?</summary>
<p>The 0.99 model. It was right and knew it; the loss rewards justified confidence.</p>
</details>
