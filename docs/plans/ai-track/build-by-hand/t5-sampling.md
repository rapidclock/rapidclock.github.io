# Build it by hand: T5. Sampling

Program: `code/t5_sampling.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** The three dials every LLM interface exposes (temperature, top-k and top-p), each as a few lines of NumPy.

**Before you start.** M3. [NumPy for this track](m0-numpy.md), build 8.

## Build 1: A model's raw output

```python
VOCAB = ["mat", "sofa", "floor", "roof", "moon", "piano"]
LOGITS = np.array([4.0, 3.0, 2.5, 1.0, 0.0, -1.0])         # the model's raw scores for the next token

def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max())
    return e / e.sum()
```

A model ends by producing one score per vocabulary entry: its **logits**. Softmax turns them into probabilities. Everything on this page happens after the model has run.

## Build 2: Temperature

```python
def with_temperature(logits: np.ndarray, t: float) -> np.ndarray:
    return softmax(logits / t)                              # t < 1 sharpens, t > 1 flattens
```

Divide the logits by a number `t` before the softmax. Below 1, the gaps between scores grow and the top choice takes more of the probability. Above 1, the gaps shrink and unlikely tokens get more. As `t` approaches 0 this becomes "always take the top token".

## Build 3: Top-k

A long tail of very unlikely tokens carries, added together, a real chance of something absurd being chosen.

```python
def top_k(p: np.ndarray, k: int) -> np.ndarray:
    keep = np.argsort(-p)[:k]                               # the k most likely tokens
    out = np.zeros_like(p)
    out[keep] = p[keep]
    return out / out.sum()
```

Keep the `k` likeliest tokens, zero the rest, and rescale so the kept ones sum to 1.

## Build 4: Top-p

A fixed `k` is too many when the model is sure and too few when it is not.

```python
def top_p(p: np.ndarray, threshold: float) -> np.ndarray:
    order = np.argsort(-p)
    cumulative = np.cumsum(p[order])
    cut = int(np.searchsorted(cumulative, threshold)) + 1   # smallest set that covers `threshold`
    out = np.zeros_like(p)
    out[order[:cut]] = p[order[:cut]]
    return out / out.sum()
```

Sort by probability, add them up in order, and keep the smallest set whose total reaches the threshold. The set shrinks when the model is confident and grows when it is not. This is **nucleus sampling**.

## Build 5: Compare

```python
def show(name: str, p: np.ndarray) -> None:
    print(f"{name:16s}", "  ".join(f"{w}={q:.2f}" for w, q in zip(VOCAB, p)))
```

```python
base = softmax(LOGITS)
show("temperature 1.0", base)
show("temperature 0.5", with_temperature(LOGITS, 0.5))
show("temperature 2.0", with_temperature(LOGITS, 2.0))
show("top-k, k=2", top_k(base, 2))
show("top-p, p=0.9", top_p(base, 0.9))

rng = np.random.default_rng(0)
for name, p in (("greedy", None), ("t=1.0", base), ("t=2.0", with_temperature(LOGITS, 2.0))):
    picks = [VOCAB[int(np.argmax(LOGITS))] if p is None else VOCAB[rng.choice(len(VOCAB), p=p)] for _ in range(8)]
    print(f"8 draws, {name:7s}", " ".join(picks))
```

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
temperature 1.0  mat=0.60  sofa=0.22  floor=0.13  roof=0.03  moon=0.01  piano=0.00
temperature 0.5  mat=0.84  sofa=0.11  floor=0.04  roof=0.00  moon=0.00  piano=0.00
temperature 2.0  mat=0.40  sofa=0.24  floor=0.19  roof=0.09  moon=0.05  piano=0.03
top-k, k=2       mat=0.73  sofa=0.27  floor=0.00  roof=0.00  moon=0.00  piano=0.00
top-p, p=0.9     mat=0.63  sofa=0.23  floor=0.14  roof=0.00  moon=0.00  piano=0.00
8 draws, greedy  mat mat mat mat mat mat mat mat
8 draws, t=1.0   sofa mat mat mat sofa floor sofa sofa
8 draws, t=2.0   sofa moon floor mat roof mat floor mat
```

At temperature 0.5 "mat" should take over 80%; at 2.0 it should fall to about 40% and "piano" should become possible. Greedy gives eight identical draws.

**Break it on purpose.** Change `return softmax(logits / t)` to `return softmax(logits * t)` and run it again. These lines change:

```text
temperature 0.5  mat=0.40  sofa=0.24  floor=0.19  roof=0.09  moon=0.05  piano=0.03
temperature 2.0  mat=0.84  sofa=0.11  floor=0.04  roof=0.00  moon=0.00  piano=0.00
8 draws, t=2.0   mat sofa mat mat sofa mat mat mat
```

Multiplying instead of dividing inverts the dial: a "low temperature" now flattens the distribution and a high one sharpens it. Check any sampling code with the two extremes before trusting it.

## Take it further

- Apply temperature, then top-p, then sample, in that order, as real systems do.
- Generate 20 words from T1's bigram model with greedy decoding, then with temperature 1 and top-p 0.9, and compare.
- Add a **repetition penalty**: lower the logit of any token that already appeared in the output.
- Implement **beam search**: keep the 3 best partial sequences at every step instead of one. It finds higher-probability text and, for open-ended writing, duller text. Why?
