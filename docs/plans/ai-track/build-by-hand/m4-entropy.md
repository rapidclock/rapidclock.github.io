# Build it by hand: M4. Entropy and cross-entropy

Program: `code/m4_entropy.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** Three small functions that score any prediction, and the one-line loss that trains every classifier and language model in this track.

**Before you start.** M3. [NumPy for this track](m0-numpy.md), build 2 (masks).

## Build 1: Surprise

To score predictions you need a number for how wrong one is. Start with a single event: the less likely you said it was, the more surprised you should be when it happens.

```python
def surprise(p: float) -> float:
    """Bits of surprise when something with probability p happens."""
    return float(-np.log2(p))
```

`-log2(p)` is zero for a certainty and grows without limit as `p` approaches zero. With base-2 logarithms the unit is the **bit**: a fair coin flip is exactly 1 bit of surprise.

## Build 2: Entropy: average surprise

A source of events that are all predictable is boring; one with many equally likely outcomes is not. **Entropy** is the average surprise, weighting each outcome by how often it happens.

```python
def entropy(p: np.ndarray) -> float:
    """Average surprise if you know the true distribution."""
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())
```

`p[p > 0]` drops impossible outcomes, because `log2(0)` is minus infinity and they contribute nothing anyway. Entropy is a property of the world, not of any model: it is the best average score anyone could achieve.

## Build 3: Cross-entropy: average surprise with the wrong beliefs

Now suppose reality follows `p` but you predicted `q`. Events still happen as often as `p` says, but each one surprises you by the amount `q` implies.

```python
def cross_entropy(p: np.ndarray, q: np.ndarray) -> float:
    """Average surprise if reality is p but you predicted q."""
    return float(-(p * np.log2(q)).sum())
```

The only change from `entropy` is `log2(q)` in place of `log2(p)`. **Cross-entropy** is never below entropy; the gap is the price of your wrong beliefs and is called the **KL divergence**.

## Build 4: Score two forecasters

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

## Build 5: The loss used everywhere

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

## Check it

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

## Take it further

- Find the forecast `q` that minimises cross-entropy against `weather` by trying a few. What do you notice about the best one?
- Compute the entropy of a uniform distribution over 2, 4, 8 and 50,000 outcomes. The last one is the loss of an untrained language model with a 50,000-word vocabulary.
- Write `kl(p, q)` directly and confirm it equals `cross_entropy(p, q) - entropy(p)`.
