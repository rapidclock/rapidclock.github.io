---
title: "Entropy and Cross-Entropy"
description: "The loss function behind most classifiers and every language model, explained as one idea: how surprised was the model by what actually happened?"
level: Beginner
time: 15 min
math: true
prereqs:
  - /ai/math/exponentials-and-logarithms/
  - /ai/math/probability/
next:
  - /ai/math/softmax-and-likelihood/
  - /ai/ml/logistic-regression/
  - /ai/transformers/language-models/
papers:
  - shannon-1948
---

## The problem

A forecaster says: 60% sun, 30% cloud, 10% rain. It rains. How wrong was the forecast?

"Wrong" here cannot be yes or no. The forecaster did allow for rain. Saying 10% was better than saying 1%, and worse than saying 50%. To *train* anything that outputs probabilities, you need a number that captures exactly that: a score that is better the more probability was placed on what actually happened.

Try the obvious candidate: score the forecast by the probability it gave to the outcome. Then 10% scores 0.10 and 1% scores 0.01. The difference is 0.09, about the same as the gap between 60% and 51%. But those are not the same kind of mistake. A forecaster who says 1% and is caught in the rain has misled you far more seriously than one who shaded a likely outcome a little.

There is essentially one score that gets this right. It is the loss function of most classifiers and of every language model, and it comes from a single everyday idea: surprise.

## Building the idea

### Step 1: Surprise

How surprised are you when something happens? It depends on how likely you thought it was. Something you gave 50% is a mild surprise. Something you gave one chance in a thousand is a shock.

Define the **surprise** of an event with probability `p` as `−log(p)`.

| You said | Surprise (bits) |
| --- | --- |
| 100% | 0 |
| 50% | 1 |
| 10% | 3.3 |
| 1% | 6.6 |
| 0.1% | 10 |

No surprise at all when you were certain. More and more as `p` shrinks, without limit. Going from 10% to 1% now costs 3.3 extra, the same as going from 100% to 10%: each *tenfold* drop in probability costs the same amount. That is the behaviour the problem asked for.

With logs to base 2 the unit is the **bit**, and it has a concrete meaning: the number of yes-or-no questions needed to pin the outcome down. A coin flip is 1 bit. A one-in-a-thousand event is about 10 bits, because ten yes-or-no questions distinguish 1,024 possibilities.

### Step 2: Why a log?

Because surprises should add up, and a logarithm turns multiplying into adding ([Exponentials and Logarithms](/ai/math/exponentials-and-logarithms/)).

Flip two coins. Getting two heads is a one-in-four event. You would want its surprise to be the first coin's plus the second's: 1 + 1 = 2 bits. Probabilities of independent events multiply. The logarithm is the function that turns multiplying into adding. Nothing else has that property, which is why the choice is not arbitrary.

### Step 3: Entropy is average surprise when you know the truth

Suppose the weather really is sun 70% of the time, cloud 20% and rain 10%, and you know those figures exactly. You are still surprised a little each day, because you cannot know *which* will happen. On average:

```text
0.7 × 0.51  +  0.2 × 2.32  +  0.1 × 3.32  =  1.16 bits
```

Each term is how often the outcome occurs times how surprising it is, so this is an expectation. The total is the **entropy** of the weather, its built-in unpredictability. For a distribution p it is written:

$$H(p) = -\sum_x p(x) \log p(x)$$

Entropy is a floor. The best forecaster in the world, knowing the true probabilities, is still surprised by 1.16 bits a day. A place where it is always sunny has an entropy of 0. A place with an even three-way split has 1.58, the maximum for three outcomes.

### Step 4: Cross-entropy is average surprise when your beliefs are wrong

Now a forecaster who does not know the truth, and predicts 60/30/10 while reality is 70/20/10. The outcomes still occur with the *true* frequencies. But the surprise at each is computed from the *forecast*:

```text
0.7 × 0.74  +  0.2 × 1.74  +  0.1 × 3.32  =  1.20 bits
```

This is the **cross-entropy**: the average surprise of someone using one distribution, q, in a world that follows another, p.

$$H(p, q) = -\sum_x p(x) \log q(x)$$

Compare it with the entropy. Only the letter inside the log has changed: how often things happen is still p, and how surprising they are is now q.

```text
entropy of the truth:      1.157 bits
cross-entropy, good model: 1.195 bits
cross-entropy, bad model:  3.022 bits
```

The bad model forecasts 10/10/80. It is confident of rain in a place where it rarely rains, so nine days out of ten, the sunny and the cloudy ones, bring it a surprise of 3.3 bits.

Cross-entropy can never be lower than the entropy. It equals it only when the forecast matches reality exactly. So lowering cross-entropy means moving your beliefs towards the truth.

### Step 5: The gap is KL divergence

Subtract the entropy from the cross-entropy. What remains is the *extra* surprise you suffer purely because your distribution is wrong: 0.04 bits a day for the good forecaster, 1.87 for the bad one. This is the **KL divergence**, written $$D_{KL}(p \,\|\, q)$$.

It splits a model's loss into two parts. One is the unpredictability of the world, which no model can remove. The other is the model's own error, which training can. Since the first part is fixed, minimising cross-entropy and minimising the gap are the same thing.

It is not a distance, because it is not the same both ways round. Expecting sun and getting rain costs one amount; expecting rain and getting sun costs another. When you see it in a paper, check which distribution comes first.

### Step 6: In training, the truth is one answer, so the loss is one term

In training you do not know the true distribution. You know what actually happened: the next word *was* "mat". So the "truth" puts 100% on the correct answer and zero on everything else. Put that into the cross-entropy and every term but one vanishes:

```text
loss = −log(probability the model gave to the correct answer)
```

```text
loss when right word had p=0.60: 0.511 nats
loss when right word had p=0.05: 2.996 nats
```

That single expression is the loss for logistic regression ([Logistic Regression](/ai/ml/logistic-regression/)), for nearly every neural classifier and for every LLM ([Language Models](/ai/transformers/language-models/)). Training a language model is nothing more than: read a trillion words, and at each one, reduce the surprise.

[Softmax and Likelihood](/ai/math/softmax-and-likelihood/) shows where the probabilities come from and how this loss tells each score to move.

Machine-learning code uses the natural logarithm, so the unit is the **nat**, not the bit. One nat is about 1.44 bits. Nothing else changes.

## What people get wrong

- **"Cross-entropy measures whether the answer was right."** It measures how much probability was on the right answer. Two models that pick the same answer can have very different losses.
- **"A perfect model has zero loss."** Only if the world is perfectly predictable. The floor is the entropy of the data, and for language that is well above zero.
- **"Entropy is about disorder."** Here it is average surprise: how unpredictable the next outcome is, in bits.
- **"A loss of 3 is three times as bad as a loss of 1."** Losses are logs. A loss of 1 nat means about a 37% chance on the right answer. A loss of 3 means about 5%.
- **"Confident predictions are good."** Confident and right is cheap. Confident and wrong is ruinous, and a probability of exactly zero on something that happens costs infinity.
- **"Bits and nats are different measures."** The same measure in different units, like inches and centimetres.

## Try it yourself

{% include viz.html type="entropy-bars" %}

The top row is the truth: how often each kind of weather really happens, 70/20/10 as above. The middle row is a forecaster's prediction. The bottom row is how surprised the forecaster is by each outcome, in bits. The stacked bar splits cross-entropy into the entropy of the truth and the gap caused by predicting wrongly. The three sliders of a row are rescaled so that they add up to 1, so the number above a bar can differ from its slider.

1. Move the prediction sliders until the prediction matches the truth. The gap goes to 0. Does cross-entropy?
2. Flatten the truth to a third each. Entropy reaches its maximum for three outcomes, about 1.58 bits: nothing is more unpredictable than a fair three-way choice.
3. Switch the truth to **One-hot (training)**, which is what a training example looks like. Put 1% on the right answer (sun 0.01, cloud 0.50, rain 0.49) and watch the loss explode.

## Build it by hand

**What you will have at the end.** Three small functions that score any prediction, and the one-line loss that trains most classifiers and every language model in this track.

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
    p, q = p[p > 0], q[p > 0]
    return float(-(p * np.log2(q)).sum())
```

The change from `entropy` is `log2(q)` in place of `log2(p)`. The mask `p > 0` now picks from both arrays: an outcome that never happens costs nothing, whatever you said about it. **Cross-entropy** is never below entropy; the gap is the price of your wrong beliefs and is called the **KL divergence**.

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

A forecast of exactly zero for something that happens 70% of the time costs infinite surprise. This is why models are built never to give an exact zero, and why code guards the `log` against the zeros that rounding makes.

### Take it further

- Find the forecast `q` that minimises cross-entropy against `weather` by trying a few. What do you notice about the best one?
- Compute the entropy of a uniform distribution over 2, 4, 8 and 50,000 outcomes. The last one, 15.6 bits, is the loss of an untrained language model with a 50,000-word vocabulary. Training code shows it in nats, as 10.8.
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
    p, q = p[p > 0], q[p > 0]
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

## The paper

{% include paper.html id="shannon-1948" %}

## Limits

- Cross-entropy punishes confident mistakes without limit: one prediction of `p = 0` for something that happens gives infinite loss. Code has to guard against it.
- A low loss says the probabilities are good on average. It does not say the top answer is right, and it does not say the model is useful.

## Check yourself

<details class="check">
<summary>A model assigns the correct next word a probability of 1.0. What is the loss? What if it assigned 0.5?</summary>
<p>Zero for 1.0: no surprise. For 0.5 it is <code>−log(0.5)</code>, which is 1 bit or 0.69 nats: the surprise of a coin flip.</p>
</details>

<details class="check">
<summary>Why can cross-entropy never be lower than the entropy of the truth?</summary>
<p>Entropy is the average surprise of someone who knows the true probabilities, and nobody can do better than that. Any other set of beliefs adds extra surprise, the KL divergence, which is never negative.</p>
</details>

<details class="check">
<summary>Two models both pick the right class. One gave it 0.51, the other 0.99. Which has the lower loss, and is that reasonable?</summary>
<p>The second: 0.01 nats against 0.67. It is reasonable. The first model was nearly on the fence, and would be wrong on many similar cases.</p>
</details>

<details class="check">
<summary>A model outputs a probability of exactly 0 for the word that comes next. What is its loss, and what do real systems do about it?</summary>
<p>Infinite. Real models' outputs come from a softmax. On paper it never gives exactly zero, but a computer rounds very small numbers to 0. So libraries compute the loss straight from the model's scores, without forming the probability first. Simple programs add a tiny number inside the log.</p>
</details>

<details class="check">
<summary>A language model's loss on some text is 2.3 nats per token. If it gave every correct token the same probability, what would that be?</summary>
<p>About <code>e^(−2.3)</code>, which is 0.10. It pays as much as if it were choosing among ten equally likely tokens, which is what a perplexity of 10 means. This is not the plain average of its probabilities: a model that gives 0.9 and 0.011 in turn also loses 2.3 nats per token, and its average is 0.46.</p>
</details>
