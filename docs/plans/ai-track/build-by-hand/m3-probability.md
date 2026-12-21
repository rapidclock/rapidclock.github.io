# Build it by hand: M3. Probability

Program: `code/m3_probability.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** Five short experiments: a distribution, Bayes' rule, an expected value, ten thousand samples, and the reason models work with logarithms.

**Before you start.** [NumPy for this track](m0-numpy.md), builds 7 and 8.

## Build 1: A distribution

A model that predicts the next word does not name one word. It gives every candidate a share of its belief. A list of non-negative numbers that add up to 1 is a **probability distribution**.

```python
# 1. A distribution: non-negative numbers that sum to 1.
words = ["mat", "sofa", "moon", "dog"]
p = np.array([0.6, 0.25, 0.05, 0.10])    # P(next word | "the cat sat on the")
print("sums to", p.sum())
```

`p` reads "given the words so far, `mat` has probability 0.6". The bar in `P(next word | ...)` means "given": a probability that depends on what is already known is a **conditional probability**.

## Build 2: Update a belief with Bayes' rule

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

## Build 3: The long-run average

If you repeated a random experiment forever, what would the results average out to? That number is the **expected value**: each outcome times its probability, summed.

```python
# 3. Expectation: the long-run average. A fair die averages 3.5.
faces = np.arange(1, 7)
print("expected roll:", faces @ np.full(6, 1 / 6))
```

It is a dot product between the outcomes and their probabilities. A loss averaged over training examples is an expected value too.

## Build 4: Draw samples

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

## Build 5: Why everything is done in logarithms

The probability of a whole sentence is the product of the probabilities of its words, and products of many small numbers underflow to zero.

```python
# 5. Independent events multiply, so we add logs to avoid tiny numbers.
sentence = np.array([0.2, 0.1, 0.6, 0.05])
print(f"product={sentence.prod():.5f}  sum of logs={np.log(sentence).sum():.3f}")
```

A logarithm turns a product into a sum: `log(a * b) = log(a) + log(b)`. Four probabilities multiply to 0.0006; their logs add to -7.4. A thousand-word document would underflow as a product and is an ordinary number as a sum of logs. This is why losses are written with `log`.

## Check it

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

## Take it further

- In `bayes`, raise the prior from 0.001 to 0.1 and predict the result before running.
- Estimate the expected roll of a die by sampling 100, 10,000 and 1,000,000 rolls. How fast does the estimate close in on 3.5?
- Write `sample(p, rng)` yourself using `np.cumsum` and one call to `rng.random()`, and check it against `rng.choice`.
