---
title: "Sampling: Choosing the Next Token"
description: "A model outputs probabilities; something has to pick a token. Temperature, top-k and top-p are the three dials that decide how. See exactly what each one does to the distribution."
level: Beginner
time: 15 min
prereqs:
  - /ai/transformers/language-models/
next:
  - /ai/transformers/build-a-gpt/
  - /ai/frontier/reasoning-models/
papers:
  - holtzman-2019
---

## The problem

A model has read "the cat sat on the" and says: mat 60%, sofa 22%, floor 13%, roof 3%, moon 1%, piano under 1%. It has done its job. Somebody still has to pick a word.

**Always take the top one?** Then the same prompt always gives the same text, and long passages go flat and fall into loops, repeating a phrase forever, because the likeliest continuation of a repeated phrase is the phrase again.

**Roll the dice exactly as the model says?** Then about one token in twenty comes from the unlikely tail: "roof", "moon", "piano". That sounds harmless. Over a 100-token paragraph, the chance that at least one tail token slipped in is 1 − 0.95¹⁰⁰, over 99%. And the model must then carry on from "the cat sat on the piano" as if it were intended.

Good text lives between those two. Three dials, temperature, top-k and top-p, are ways of choosing where.

## Building the idea

### Step 1: Greedy decoding

Take the most probable token, every time. It is deterministic and it is the right choice when there is one correct answer: extracting a date, writing code to a specification, answering a factual question. Models that reason at length before they answer are an exception. Qwen3's model card warns that greedy decoding can send them into endless repetition.

For open-ended prose it is dull at best. The Language Models page showed the worst case: a model that writes "the cat sat on the cat sat on the cat" until stopped.

### Step 2: Temperature reshapes the distribution

The model does not produce probabilities directly. It produces raw scores, called **logits**, and softmax turns them into probabilities ([Softmax and Likelihood](/ai/math/softmax-and-likelihood/)). What softmax cares about is the *gap* between two scores: a gap of 1 means one token is about 2.7 times as likely as the other.

**Temperature** divides every logit by a number `T` before the softmax, which stretches or shrinks every gap.

| | mat | sofa | gap | mat is … as likely as sofa |
| --- | --- | --- | --- | --- |
| Raw logits (`T` = 1) | 4.0 | 3.0 | 1.0 | 2.7 times |
| Divided by `T` = 0.5 | 8.0 | 6.0 | 2.0 | 7.4 times |
| Divided by `T` = 2 | 2.0 | 1.5 | 0.5 | 1.6 times |

Across all six tokens:

```text
temperature 1.0  mat=0.60  sofa=0.22  floor=0.13  roof=0.03  moon=0.01  piano=0.00
temperature 0.5  mat=0.84  sofa=0.11  floor=0.04  roof=0.00  moon=0.00  piano=0.00
temperature 2.0  mat=0.40  sofa=0.24  floor=0.19  roof=0.09  moon=0.05  piano=0.03
```

Below 1, the favourite pulls ahead and the tail all but vanishes. Above 1, everything is pulled towards equal, and the tail grows: at `T` = 2 the three unlikely words hold 17% between them. As `T` approaches 0 the favourite takes everything, which is greedy decoding.

The order of the tokens never changes. Temperature changes how adventurous the pick is, not what the model believes.

### Step 3: Top-k cuts off the tail

Temperature alone cannot solve the tail problem, because it treats every token the same way. So cut the tail off directly: keep the `k` most probable tokens, discard the rest, rescale the survivors to add up to 1, and sample.

```text
top-k, k=2       mat=0.73  sofa=0.27  floor=0.00  roof=0.00  moon=0.00  piano=0.00
```

Its weakness is that `k` is one number for every situation. After "the capital of France is", one token is sensible, and `k` = 40 lets in thirty-nine bad ones. After "my favourite food is", hundreds are fine, and `k` = 40 cuts off most of them.

### Step 4: Top-p adapts the cut

**Top-p**, also called nucleus sampling, fixes that. Sort the tokens from most to least probable and keep adding them until their total reaches `p`. Sample from that set.

With `p` = 0.9: mat brings the total to 0.60, sofa to 0.82, floor to 0.95. Three tokens, and the tail is gone:

```text
top-p, p=0.9     mat=0.63  sofa=0.23  floor=0.14  roof=0.00  moon=0.00  piano=0.00
```

When the model is sure, one token may already exceed 0.9 and it is the only one kept. When the model is unsure, the set grows to dozens. The cut follows the model's own confidence, which is why top-p is widely used. Do not count on it being on. Unless you or the model's own settings say otherwise, Hugging Face's library samples with top-k 50 and no top-p, vLLM with no cut at all, and llama.cpp with top-k 40 and top-p 0.95.

### Step 5: The whole loop

Generation is one loop. Run the model on the text so far. Take the logits for the next position. Apply temperature, then the cut. Sample one token. Append it. Stop at an end-of-text token or a length limit.

Every dial acts at every step, and every choice is final. There is no going back to revise token 12 because token 40 turned out badly.

### Step 6: What follows from this

**The same prompt gives different answers on different runs**, unless temperature is 0. On a shared server not even that is certain. Your request is computed together with others, the size of that batch changes the last digits of the scores, and one flipped near-tie changes everything after it. In [a test of 2025](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/), 1,000 runs of one prompt at temperature 0 gave 80 different texts.

**Variety and errors rise together.** A "creative" setting does not make the model more imaginative. It makes unlikely tokens more likely, the good surprises and the mistakes alike.

**You can exploit the randomness.** Sample several answers and compare them: if they agree, trust rises. [Reasoning Models](/ai/frontier/reasoning-models/) turns that into a method.

### Step 7: Constrained decoding

One more cut is possible. Suppose the output must be valid JSON. At each step, work out which tokens could legally come next, set every other token's probability to zero, and sample from what remains. No token can break the format, because every invalid one was removed before it could be chosen. That is how APIs guarantee structured output. Two things stay open: the length limit can cut the document off in the middle, and the values in it can be wrong.

## What people get wrong

- **"Temperature 0 makes the model accurate."** It makes it repeat itself. If the model's top choice is wrong, you get the same wrong answer nearly every time.
- **"High temperature makes the model more creative."** It makes it more random. The model's knowledge and its ranking of tokens are unchanged.
- **"The model decided to say that."** The model produced a distribution. A random draw, with settings somebody chose, produced the word.
- **"Top-k and top-p are alternatives to temperature."** They compose. Temperature reshapes, the cut removes the tail, and most systems apply both.
- **"Sampling can recover from a bad token."** There is no backtracking. Everything after a bad token is conditioned on it.
- **"The dials are always yours to set."** Not any more. In December 2026 the newest models of Anthropic, Google and OpenAI refuse or ignore temperature and top-p when they reason. You steer them with the prompt instead. With an open model on your own server the dials are yours.

## Try it yourself

{% include viz.html type="sampling" %}

The grey bars are the model's own probabilities for the next word; the teal bars are what is left after your settings, and only words under the bracket can be drawn. All three sliders act at once: temperature first, then top-k, then top-p. Press Draw 20 to sample twenty words and see how varied they are.

1. Choose Unsure and compare top-k 3 with top-p 0.9. Top-k keeps three words whatever the shape; top-p keeps however many it takes to reach 90%, which here is most of them.
2. Switch top-k and top-p off, push the temperature down to 0.1 and press Draw 20. About one draw in three is still another word, because the best scores lie only 0.1 apart. Now choose The program's six words and draw again: every draw is the favourite. A very low temperature is greedy decoding only if the favourite is clearly ahead.
3. Find settings under which "piano" can be drawn at all. With the program's scores top-p has to be off and top-k at 6 or more, and it still takes a high temperature before it turns up in twenty draws.

## Build it by hand

**What you will have at the end.** The three dials of text generation (temperature, top-k and top-p), each as a few lines of NumPy.

**Before you start.** [Probability](/ai/math/probability/). [NumPy for this track](/ai/math/numpy/), builds 2, 3, 7 and 8.

### Build 1: A model's raw output

```python
VOCAB = ["mat", "sofa", "floor", "roof", "moon", "piano"]
LOGITS = np.array([4.0, 3.0, 2.5, 1.0, 0.0, -1.0])         # the model's raw scores for the next token

def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max())
    return e / e.sum()
```

A model ends by producing one score per vocabulary entry: its **logits**. Softmax turns them into probabilities. Everything on this page happens after the model has run.

### Build 2: Temperature

```python
def with_temperature(logits: np.ndarray, t: float) -> np.ndarray:
    return softmax(logits / t)                              # t < 1 sharpens, t > 1 flattens
```

Divide the logits by a number `t` before the softmax. Below 1, the gaps between scores grow and the top choice takes more of the probability. Above 1, the gaps shrink and unlikely tokens get more. As `t` approaches 0 this becomes "always take the top token". At exactly 0 the division fails and every probability is `nan`. So servers treat a temperature of 0 as a case of its own: take the top token, skip the softmax.

### Build 3: Top-k

A long tail of very unlikely tokens carries, added together, a real chance of something absurd being chosen.

```python
def top_k(p: np.ndarray, k: int) -> np.ndarray:
    keep = np.argsort(-p)[:k]                               # the k most likely tokens
    out = np.zeros_like(p)
    out[keep] = p[keep]
    return out / out.sum()
```

Keep the `k` likeliest tokens, zero the rest, and rescale so the kept ones sum to 1.

### Build 4: Top-p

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

### Build 5: Compare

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

### Check it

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

### Take it further

- Apply temperature, then top-p, then sample, in that order, as Hugging Face's library does. Then cut first and apply the temperature last, as llama.cpp does. (At temperature 2 and p = 0.9 the first order keeps four words, the second only three: mat 0.48, sofa 0.29, floor 0.23.)
- Generate 20 words from [Language Models](/ai/transformers/language-models/)'s bigram model with greedy decoding, then with temperature 1 and top-p 0.9, then with top-p 0.6, and compare. (Greedy repeats "the cat sat on". At 0.9 top-p cuts nothing, because even the rarest word after "the" has a share of 1/6. At 0.6 "mat" and "rug" drop out.)
- Add a **repetition penalty**: lower the logit of any token that already appeared in the output. (Subtract a number from it. Libraries divide by a penalty such as 1.3, and only if the logit is positive. A negative one they multiply, because −1 / 1.3 = −0.77 would be a reward.)
- Implement **beam search**: keep the 3 best partial sequences at every step instead of one. It finds higher-probability text and, for open-ended writing, duller text. Why? (The likeliest sentence is the one that anybody would say. People keep choosing less likely words. On the bigram model three beams find nothing better than greedy decoding, "the cat sat on the cat sat on".)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
next_token(logits, temperature, top_k, top_p):
    probs = softmax(logits / temperature)
    if top_k: keep the k largest, set the rest to 0, rescale to a total of 1
    if top_p: sort descending; keep the shortest prefix whose sum >= top_p
    renormalise probs
    return a sample from probs

generate(prompt):
    tokens = tokenize(prompt)
    until end token or length limit:
        logits = model(tokens) at the last position
        append next_token(logits, ...) to tokens
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""From scores to a chosen token: temperature, top-k and top-p (nucleus) sampling."""
import numpy as np

VOCAB = ["mat", "sofa", "floor", "roof", "moon", "piano"]
LOGITS = np.array([4.0, 3.0, 2.5, 1.0, 0.0, -1.0])         # the model's raw scores for the next token

def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max())
    return e / e.sum()

def with_temperature(logits: np.ndarray, t: float) -> np.ndarray:
    return softmax(logits / t)                              # t < 1 sharpens, t > 1 flattens

def top_k(p: np.ndarray, k: int) -> np.ndarray:
    keep = np.argsort(-p)[:k]                               # the k most likely tokens
    out = np.zeros_like(p)
    out[keep] = p[keep]
    return out / out.sum()

def top_p(p: np.ndarray, threshold: float) -> np.ndarray:
    order = np.argsort(-p)
    cumulative = np.cumsum(p[order])
    cut = int(np.searchsorted(cumulative, threshold)) + 1   # smallest set that covers `threshold`
    out = np.zeros_like(p)
    out[order[:cut]] = p[order[:cut]]
    return out / out.sum()

def show(name: str, p: np.ndarray) -> None:
    print(f"{name:16s}", "  ".join(f"{w}={q:.2f}" for w, q in zip(VOCAB, p)))

def main() -> None:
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

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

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

The first three rows are the same six scores at three temperatures: at 0.5, "mat" goes from 60% to 84%; at 2.0 it falls to 40% and even "piano" gets 3%. Top-k with k = 2 keeps "mat" and "sofa" and rescales them to add up to 1. Top-p with p = 0.9 keeps three words, because "mat" and "sofa" together reach only 82% and adding "floor" crosses 90%. The draws show the effect in practice: greedy decoding repeats "mat" eight times, temperature 1 mixes the likely words, and temperature 2 reaches "moon" and "roof".

## Where it shows up

- **Servers for open models** (vLLM, llama.cpp) expose all three dials, and the publisher of a model recommends values. Qwen3 asks for temperature 0.6, top-k 20 and top-p 0.95 when it reasons. Code assistants run cool; brainstorming tools run warm.
- **Structured output** relies on constrained decoding, and so does tool calling in its strict mode. Without that mode the format of a call is only the model's best effort.
- **Evaluation:** benchmark scores depend on these settings, a common source of results that will not reproduce ([Evaluating LLMs](/ai/llms/evaluating-llms/)).

## The paper

{% include paper.html id="holtzman-2019" %}

## Limits

- Sampling cannot fix a wrong distribution. If the model's top choice is a fabrication, no dial helps.
- Choices are made one token at a time with no look-ahead. Beam search looks ahead but produces dull text for open-ended tasks.
- Hosted reasoning models often refuse or ignore these dials. Open ones accept them, but can get worse away from the recommended setting.

## Check yourself

<details class="check">
<summary>You set temperature to 0. What strategy is that, and what does it not guarantee?</summary>
<p>Greedy decoding: always the most probable token. It does not guarantee that the answer is right. On a shared server it does not even guarantee the same answer every time, because the scores shift a little with the other requests in the batch.</p>
</details>

<details class="check">
<summary>Two tokens have logits 5 and 3. Roughly how many times more likely is the first at temperature 1, and at temperature 2?</summary>
<p>At 1 the gap is 2, so e² ≈ 7.4 times. At 2 the logits become 2.5 and 1.5, the gap is 1, and the ratio falls to about 2.7.</p>
</details>

<details class="check">
<summary>When does top-p = 0.9 keep more tokens than top-k = 5, and when fewer?</summary>
<p>More when the model is unsure and probability is spread over many tokens, so it takes more than five to reach 0.9. Fewer when the model is confident and one or two tokens already hold 0.9.</p>
</details>

<details class="check">
<summary>Does raising temperature make the model more knowledgeable or less?</summary>
<p>Neither. The model's scores are unchanged. Only the way a token is drawn from them changes.</p>
</details>

<details class="check">
<summary>A sampled token has a 2% chance of being a poor choice. Why does that matter more for a 500-token answer than it sounds?</summary>
<p>The chance that all 500 are fine is 0.98⁵⁰⁰, about 0.004%. Some poor choice is nearly certain, and the model must continue from it. That is why the tail is cut off.</p>
</details>

<details class="check">
<summary>How can an API promise that a model's output is valid JSON?</summary>
<p>At each step it removes every token that would make the output invalid, then samples from the rest. So no token can break the format. The program that reads it must still check that the length limit did not cut the document off.</p>
</details>
