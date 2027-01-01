---
title: "Recurrent Networks"
description: "Before transformers, sequences were read one step at a time by a network with a memory. Build one that reads text character by character, train it by hand, and measure why its memory fades with distance."
level: Intermediate
time: 31 min
prereqs:
  - /ai/neural-networks/backpropagation/
  - /ai/neural-networks/embeddings/
next:
  - /ai/neural-networks/lstm-and-gru/
papers:
  - elman-1990
  - pascanu-2012
---

## The problem

Every network so far takes an input of fixed size and has no notion of order. A sentence has neither property: it can be any length, and "dog bites man" is not "man bites dog".

You could cut the text into fixed windows and feed each one to an ordinary network. But then whatever falls outside the window does not exist. Consider two sentences:

```text
the cat sat on the mat.
the dog sat on the rug.
```

To write the last word correctly, something must remember an animal it read fifteen characters ago, across a stretch of text that is *identical* in both sentences. A window of eleven characters sees "sat on the " and cannot know.

What is needed is a network that reads one item at a time and carries a memory forward. That is a recurrent network. It ruled language processing until 2017. Its two weaknesses, a memory that fades and steps that must wait for each other, are the reason transformers exist.

## Building the idea

### Step 1: A network with a memory

Keep a vector called the **hidden state**: the network's memory of everything it has read so far. At each step, combine the new input with the old memory to make the new memory:

```text
h = tanh(W_x · x + W_h · h_previous)
```

`x` is the current character's vector. `W_x` decides what to take from it. `W_h` decides what to keep from the old memory. `tanh` squashes the result to between −1 and 1 so it cannot grow without limit.

The same two matrices are used at every step. That is why the network can read a sequence of any length. Because its output loops back in as its next input, it is called **recurrent**, and this is a recurrent neural network, an RNN.

### Step 2: Predict at every step

A third matrix turns the hidden state into a score for every possible next character, and softmax turns the scores into probabilities ([Logistic Regression](/ai/ml/logistic-regression/)). The loss is the average surprise at the character that actually came next, the cross-entropy of [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/).

So the hidden state has one job: hold whatever about the past helps predict the future.

### Step 3: Unroll it in your head

Reading 24 characters is the same computation as a 24-layer network in which every layer has the same weights and a new input arrives at each layer. Seen that way, training needs nothing new. Backpropagation ([Backpropagation](/ai/neural-networks/backpropagation/)) runs through the 24 steps in reverse. This is **backpropagation through time**.

Do it once with single numbers, and leave out the `tanh`. The memory is `h = w × h_previous + u × x`, with w = 0.5 and u = 1. The inputs are 2, 0, 1, and after the last one the memory should be 1.

```text
step   forward, going down      blame, going up
1      h1 = 0.5×0 + 2 = 2       0.5 × 0.5     = 0.25
2      h2 = 0.5×2 + 0 = 1       0.5 × 1       = 0.5
3      h3 = 0.5×1 + 1 = 1.5     2 × (1.5 − 1) = 1
```

Read the last column from the bottom up. Going back one step multiplies the blame by `w`, because that is what the memory was multiplied by on the way out. Now blame the weights. Both were used three times, so each collects three times: what it carried × the blame where it led.

| Step | `w` carried | `w` collects | `u` carried | `u` collects |
| --- | --- | --- | --- | --- |
| 3 | h2 = 1 | 1 × 1 = 1 | 1 | 1 × 1 = 1 |
| 2 | h1 = 2 | 2 × 0.5 = 1 | 0 | 0 |
| 1 | 0 | 0 | 2 | 2 × 0.25 = 0.5 |
| **Total** | | **2** | | **1.5** |

These are the three moves of ordinary backpropagation. The one new thing is that the "layers" share their weights. (Problem 5 of the [Workshop](/ai/neural-networks/backpropagation-workshop/) is the same thing with two steps.) Notice the column of blame, too: 1, 0.5, 0.25. Step 5 is about what is left of it after fifty steps.

In a network that predicts at every step, the hidden state is blamed from two directions: for this step's own prediction, and, through the next hidden state, for every later prediction. That second route is how the network finds out that the animal matters fifteen steps on. Since the weights are shared, their gradients from all the steps add up.

### Step 4: It works on a short link

The program trains on forty short sentences.

```text
epoch  1 loss per character: 1.663
epoch 60 loss per character: 0.033
after 'the cat sat on the ' -> 'mat.'
after 'the dog sat on the ' -> 'rug.'
```

It learned a connection across fifteen steps from gradients alone. Somewhere in its 32 numbers of memory it now stores "cat or dog" and holds it through "sat on the".

The loss cannot reach zero. Nothing predicts which animal starts the next sentence, and that coin flip, once per 24 characters, costs `ln 2 / 24 = 0.029` per character. At 0.033 the network is close to the best possible.

### Step 5: The memory fades

Now stretch the gap. For an error at step 50 to teach step 1 anything, the blame must travel back through 49 steps, and each step multiplies it by roughly the same factor.

Repeated multiplication is merciless. If the factor is 0.9, fifty steps leave `0.9⁵⁰ = 0.005`. If it is 1.1, they give `1.1⁵⁰ = 117`. Only a factor of exactly 1 survives, and a network has no reason to sit there.

The program measures it on a real RNN: how much does step 1 still influence a later step?

```text
how much step 1 still matters at step:   10       25       50
plain RNN, small weights               2.2e-04  5.1e-12  8.8e-25
plain RNN, careful weights             8.2e-02  2.6e-05  5.0e-10
```

By step 50 the influence is a millionth of a millionth of a millionth of a millionth, or half a billionth with a loop matrix that keeps lengths unchanged. This is the **vanishing gradient**. Larger weights are no way out. With twice that matrix 23% of the influence survives in this run, and with two and a half times it grows to 120. The network is not forgetful by choice. No learning signal survives the trip, so it never finds out that remembering would have helped.

Even fifteen steps is near the edge. About one training run in three on this toy never learns the cat-and-dog link.

### Step 6: The opposite failure has a cheap fix

When the factor is above 1, the gradient occasionally becomes enormous, and a single update throws the weights somewhere useless. The cure is blunt: if the gradient is larger than a threshold, scale it down before using it. This is **gradient clipping**.

It stops explosions. It does nothing for vanishing. Scaling the gradient up would enlarge the blame from nearby steps just as much, and the signal from far back would stay as tiny beside it as before.

### Step 7: A hint of the cure

The program's table has a third row:

```text
gated: carry 90% forward               7.5e-01  3.9e-01  1.4e-01
```

Here each step keeps 90% of the old memory exactly as it was and blends in 10% of new content. Step 1's influence at step 50 is 0.14, not 10⁻²⁴.

The difference is the route. In a plain RNN the memory is rewritten at every step, passed through a matrix and a `tanh` each time. With a carry, most of it is simply copied, so the factor per step stays close to 1. The next page builds that idea properly, and you have already met its relative: the residual connection.

## What people get wrong

- **"An RNN remembers the whole sequence."** It keeps a fixed-size summary, and overwrites part of it at every step.
- **"Vanishing gradients mean the network forgets."** They mean it cannot *learn* what to remember, because the signal that would teach it does not arrive.
- **"Clipping fixes gradient problems."** It fixes explosions only.
- **"A longer sequence just needs more training."** A gradient of 10⁻²⁴ is zero in practice. No amount of training recovers a signal that is not there.
- **"RNNs are a dead end."** The loop "read one item, update a state, predict" is exactly how an LLM generates text. What changed is that the model can look back at everything, not at one summary vector.
- **"The weights differ at each time step."** One set of weights, reused. That is what makes any length possible, and it is also why the same factor gets multiplied again and again.

## Try it yourself

{% include viz.html type="rnn-unroll" %}

This is the network the program below trains, with its learned weights. In Read mode it reads a sentence one character at a time: each column of small squares is part of its memory after that character, and the letter above is what it expects next. Blame mode runs the backward pass, and Memory mode measures how much the first step still matters later on.

1. In Read mode, step to the second "the " and look at what it expects next. How does it know whether "mat" or "rug" is coming?
2. In Blame mode, count how many multiplications separate the last error from the first step's memory.
3. In Memory mode, set the length to 50 on Small weights and find the step where step 1's influence drops below one in a million. Then switch to Carry 90%.

## Getting the data ready

- **Text becomes a sequence of ids.** Build the list of distinct characters (or tokens, [Tokenization](/ai/transformers/tokenization/)) and replace each by its position in the list.
- **Cut the text into training sequences.** Backpropagating through a whole book is impossible, so the text is cut into pieces of a fixed number of steps and the backward pass stops at each cut. The program uses one sentence per piece.
- **Decide what the memory starts with.** Start each piece from a blank hidden state, as the program does, or carry the state over from the previous piece when pieces are consecutive.
- **Order matters within a sequence and must not matter between them.** Shuffle the sequences, never the steps. Pieces whose memory you carry over must stay in their order too, or each one starts with the memory of some other text.

## Build it by hand

**What you will have at the end.** A network that reads text one character at a time and learns, by gradients you compute yourself, that "the dog sat on the" ends in "rug"; then a measurement of why that memory fades with distance.

**Before you start.** [Backpropagation](/ai/neural-networks/backpropagation/) and [Training in Practice](/ai/neural-networks/training-in-practice/) (backward passes), [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/) (cross-entropy). [NumPy for this track](/ai/math/numpy/), builds 2 and 6.

### Build 0: One number of memory

Before the matrices, write the example of Step 3 as code. The forward pass is one line in a loop, so the backward pass is the mirror of one line, in a loop that runs the other way:

| Forward line | It read | Backward line |
| --- | --- | --- |
| `h_new = w * h_old + u * x` | `w` | `d_w += h_old * d_h_new` |
| | `u` | `d_u += x * d_h_new` |
| | `h_old` | `d_h_old = w * d_h_new` |

Two things to watch. The weights use `+=`, because every step adds to the same total. And the backward loop needs every old memory, so the forward loop must **keep them all** in a list.

**Write it yourself first**, and check for d_w = 2 and d_u = 1.5.

<details class="check" markdown="1">
<summary>The complete program</summary>

```python
"""Backpropagation through time with single numbers, checked by nudging."""

def forward(w: float, u: float, xs: list[float]) -> list[float]:
    hs = [0.0]                                         # hs[0] is the blank memory before step 1
    for x in xs:
        hs.append(w * hs[-1] + u * x)
    return hs

def backward(w: float, u: float, xs: list[float], hs: list[float], truth: float) -> tuple[float, float, list[float]]:
    d_w = d_u = 0.0
    d_h = 2 * (hs[-1] - truth)                         # the loss reads the last memory only
    arrived = []
    for t in reversed(range(len(xs))):                 # step t made hs[t + 1] from hs[t] and xs[t]
        arrived.append(d_h)
        d_w += hs[t] * d_h
        d_u += xs[t] * d_h
        d_h = w * d_h                                  # now it is the blame on hs[t]
    return d_w, d_u, arrived

def main() -> None:
    w, u, xs, truth = 0.5, 1.0, [2.0, 0.0, 1.0], 1.0
    hs = forward(w, u, xs)
    d_w, d_u, arrived = backward(w, u, xs, hs, truth)
    print("memory after each step:", hs[1:])
    print("blame, from the last step to the first:", arrived)
    print(f"d_w {d_w}   d_u {d_u}")
    loss, e = lambda w, u: (forward(w, u, xs)[-1] - truth) ** 2, 1e-5
    print(f"nudged: w {(loss(w + e, u) - loss(w - e, u)) / (2 * e):.4f}   u {(loss(w, u + e) - loss(w, u - e)) / (2 * e):.4f}")

if __name__ == "__main__":
    main()
```

</details>

It prints:

```text
memory after each step: [2.0, 1.0, 1.5]
blame, from the last step to the first: [1.0, 0.5, 0.25]
d_w 2.0   d_u 1.5
nudged: w 2.0000   u 1.5000
```

### Build 1: Text whose ending depends on its beginning

```python
SENTENCES = ["the cat sat on the mat. ", "the dog sat on the rug. "]   # 24 characters each
TEXT = "".join(SENTENCES[i] for i in np.random.default_rng(1).integers(0, 2, 40))   # random order
CHARS = sorted(set(TEXT))
V, H = len(CHARS), 32                                 # vocabulary size, hidden state size
```

Forty sentences in random order, each one of two kinds. To predict the "m" of "mat" or the "r" of "rug", a model must remember an animal it read fifteen characters earlier. Nothing closer gives it away: both sentences are identical in between. `V` is the number of distinct characters and `H` the size of the network's memory.

### Build 2: The weights

```python
def init(rng: np.random.Generator) -> dict[str, np.ndarray]:
    return {"Wx": rng.normal(0, 0.1, (H, V)),         # input -> hidden
            "Wh": rng.normal(0, 0.1, (H, H)),         # hidden -> hidden: the loop
            "bh": np.zeros(H),
            "Wy": rng.normal(0, 0.1, (V, H)),         # hidden -> scores for the next character
            "by": np.zeros(V)}
```

Three matrices: input to memory, memory to memory, and memory to prediction. The memory-to-memory matrix `Wh` is what makes the network **recurrent**: its output loops back as its own input.

### Build 3: One step: read a character, update the memory

```python
def step(P: dict[str, np.ndarray], char_id: int, h: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Read one character: update the memory, predict the next character."""
    h = np.tanh(P["Wx"][:, char_id] + P["Wh"] @ h + P["bh"])   # column char_id = Wx @ one-hot
    scores = P["Wy"] @ h + P["by"]
    probs = np.exp(scores - scores.max())
    return h, probs / probs.sum()
```

The memory `h` is called the **hidden state**. The new state mixes the incoming character with the old state and squashes the result with tanh. The character would normally enter as a **one-hot vector** (all zeros except a 1 at the character's position); multiplying a matrix by that just selects one column, so the code takes the column directly. The scores are turned into probabilities for the next character with a softmax. The same weights are used at every step.

### Build 4: Forward through a sentence, then backward

```python
def loss_and_grads(P: dict[str, np.ndarray], ids: list[int], targets: list[int], h: np.ndarray):
    """Forward over a window of characters, then backward through the same steps."""
    hs, ps, loss = [h], [], 0.0
    for char_id, target in zip(ids, targets):          # forward through time
        h, probs = step(P, char_id, h)
        hs.append(h)
        ps.append(probs)
        loss -= np.log(probs[target])
    G = {k: np.zeros_like(v) for k, v in P.items()}
    dh_later = np.zeros(H)                             # blame arriving from later steps
    for t in reversed(range(len(ids))):                # backward through time
        d_scores = ps[t].copy()
        d_scores[targets[t]] -= 1                      # softmax minus one-hot
        G["Wy"] += np.outer(d_scores, hs[t + 1])
        G["by"] += d_scores
        dh = P["Wy"].T @ d_scores + dh_later           # blame from this step's output and from the future
        da = dh * (1 - hs[t + 1] ** 2)                 # back through tanh
        G["Wx"][:, ids[t]] += da
        G["Wh"] += np.outer(da, hs[t])
        G["bh"] += da
        dh_later = P["Wh"].T @ da                      # hand the blame one step back
    return loss / len(ids), G, hs[-1]                  # loss per character; G belongs to the sum
```

This is Build 0 with matrices. Find each of its lines:

| One number (Build 0) | Whole memory (here) | What is new |
| --- | --- | --- |
| `d_h` at the start | `P["Wy"].T @ d_scores + dh_later` | every step predicts, so blame comes from two places |
| | `da = dh * (1 - hs[t + 1] ** 2)` | the bend, `tanh`, which Build 0 left out |
| `d_w += hs[t] * d_h` | `G["Wh"] += np.outer(da, hs[t])` | every pair of memory cells has its own weight |
| `d_u += xs[t] * d_h` | `G["Wx"][:, ids[t]] += da` | a one-hot input carried a 1 in one column and 0 elsewhere |
| `d_h = w * d_h` | `dh_later = P["Wh"].T @ da` | turned over, because the blame travels the other way |

The forward loop calls `step` for each character, saving every hidden state and adding up the surprise at each true next character. The backward loop walks the same steps in reverse. At each one, the hidden state receives blame from two places: from this step's prediction (`P["Wy"].T @ d_scores`) and from every later step (`dh_later`). After going back through tanh, the blame is credited to the three matrices and then passed to the previous step through `Wh`. Because the same matrices are used at every step, their gradients add up over the sentence. Running backpropagation over the steps of a sequence is called **backpropagation through time** (BPTT).

### Build 5: Train

```python
def train(rng: np.random.Generator, window: int = 24, epochs: int = 60) -> dict[str, np.ndarray]:
    P = init(rng)
    data = [CHARS.index(c) for c in TEXT]
    for epoch in range(1, epochs + 1):
        total, n = 0.0, 0
        for start in range(0, len(data) - window - 1, window):   # one sentence per window
            ids, targets = data[start:start + window], data[start + 1:start + window + 1]
            loss, G, _ = loss_and_grads(P, ids, targets, np.zeros(H))   # blank memory for each sentence
            for k in P:
                P[k] -= 0.02 * np.clip(G[k], -5, 5)    # clip: one huge gradient must not wreck the weights
            total, n = total + loss, n + 1
        if epoch in (1, 10, 60):
            print(f"epoch {epoch:2d} loss per character: {total / n:.3f}")
    return P
```

One sentence per update, starting each from a blank memory. `np.clip` limits every gradient entry to the range -5 to 5: in a recurrent network a gradient occasionally becomes enormous, and one such step can wreck the weights. Capping it is called **gradient clipping**.

### Build 6: Generate

```python
def generate(P: dict[str, np.ndarray], prompt: str, n: int) -> str:
    h = np.zeros(H)
    for c in prompt:                                   # warm up the memory on the prompt
        h, probs = step(P, CHARS.index(c), h)
    out = []
    for _ in range(n):
        nxt = int(np.argmax(probs))                    # greedy: take the likeliest character
        out.append(CHARS[nxt])
        h, probs = step(P, nxt, h)
    return "".join(out)
```

Feed the prompt through to build up the memory, then repeatedly take the likeliest next character and feed it back in as the next input.

### Build 7: Measure how far back the network can see

The network above learned a link across fifteen steps. How much further could it go?

```python
def influence_of_first_step(xs: np.ndarray, Wx: np.ndarray, Wh: np.ndarray, keep: float) -> list[float]:
    """Run a network and track the size of d(h_t)/d(h_1).

    keep = 0 is a plain RNN: the memory is rewritten at every step.
    keep = 0.9 is the gated idea behind LSTM and GRU: carry 90% of the old
    memory forward untouched and blend in 10% new.
    """
    n = Wh.shape[0]
    h, jac, sizes = np.zeros(n), np.eye(n), []
    for t, x in enumerate(xs):
        candidate = np.tanh(Wx @ x + Wh @ h)
        step_jac = keep * np.eye(n) + (1 - keep) * np.diag(1 - candidate ** 2) @ Wh
        h = keep * h + (1 - keep) * candidate
        if t > 0:
            jac = step_jac @ jac                       # chain rule: one more factor per step
            sizes.append(float(np.linalg.norm(jac, 2)))
    return sizes
```

```python
rng = np.random.default_rng(0)                     # part two: a fresh, untrained network
steps = 50
xs = rng.normal(0, 1, (steps, 4))
Wx = rng.normal(0, 0.5, (16, 4))
Wh = np.linalg.qr(rng.normal(0, 1, (16, 16)))[0]   # keeps vector lengths unchanged
print("how much step 1 still matters at step:   10       25       50")
for name, scale, keep in (("plain RNN, small weights", 0.5, 0.0),
                          ("plain RNN, careful weights", 1.0, 0.0),
                          ("gated: carry 90% forward", 1.0, 0.9)):
    s = influence_of_first_step(xs, Wx, scale * Wh, keep)
    print(f"{name:38s} {s[8]:.1e}  {s[23]:.1e}  {s[48]:.1e}")
print(f"multiply by 0.9 fifty times: {0.9 ** 50:.4f}; by 1.1: {1.1 ** 50:.0f}")
```

`jac` tracks how much a small change to the state at step 1 would change the state at step `t` (a table of such sensitivities is called a **Jacobian**). Each step multiplies it by one more factor, exactly as the backward pass multiplies `dh_later` by `Wh` and a tanh slope. With `keep = 0` this is the plain network above. `keep = 0.9` previews the next page: carry 90% of the old memory forward untouched.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
960 characters of text, 15 distinct, 32 numbers of memory
epoch  1 loss per character: 1.663
epoch 10 loss per character: 0.073
epoch 60 loss per character: 0.033
after 'the cat sat on the ' -> 'mat.'
after 'the dog sat on the ' -> 'rug.'
how much step 1 still matters at step:   10       25       50
plain RNN, small weights               2.2e-04  5.1e-12  8.8e-25
plain RNN, careful weights             8.2e-02  2.6e-05  5.0e-10
gated: carry 90% forward               7.5e-01  3.9e-01  1.4e-01
multiply by 0.9 fifty times: 0.0052; by 1.1: 117
```

The loss falls to about 0.03 and the two completions are `mat.` and `rug.`. The loss cannot reach zero: nothing predicts which animal the next sentence will start with, and that one coin flip per 24 characters costs `ln 2 / 24 = 0.029`. In the table, the plain network's sensitivity to step 1 falls by many powers of ten; that shrinking is the **vanishing gradient**.

**Break it on purpose.** Change `dh = P["Wy"].T @ d_scores + dh_later` to `dh = P["Wy"].T @ d_scores` and run it again. These lines change:

```text
epoch  1 loss per character: 1.855
epoch 10 loss per character: 0.084
epoch 60 loss per character: 0.064
after 'the cat sat on the ' -> 'rug.'
```

Without `dh_later`, no blame travels back in time. Each step is trained only to predict the very next character from whatever the memory happens to hold. The network still learns the spelling of the words, but nothing ever tells the early steps that the animal matters later. In this run it gives the same ending whichever animal it read. From another start it may look better than it is: a faint trace of the animal can survive in the memory by accident, and the last step learns to read it. We trained both versions from 24 starts. The broken one named both endings 15 times but was sure of them, with 95% or more on the right letter, only 3 times. The whole one named them 17 times and was sure every time.

### Take it further

- Run `train` with seeds 0 to 5. About one run in three never learns the link and its loss stalls near 0.065. A fifteen-step dependency is at the edge of what a plain RNN picks up; the next page fixes that.
- Lengthen both sentences ("the cat sat down on the big mat.") and watch the success rate fall. Each now has 33 characters, so train with `window=33`, or the windows cut across the sentences. (None of six starts learns it. The animal now lies 24 characters back.)
- Sample from the probabilities with `rng.choice` in `generate` instead of taking the top character, and write 100 characters after "the ". (The top character writes about the cat for ever, because the cat has 58% there. Sampling lets the dog in.)
- Check `loss_and_grads` against the nudge test from [Gradients and the Chain Rule](/ai/math/derivatives-and-gradients/) on a few weights. [LSTM and GRU](/ai/neural-networks/lstm-and-gru/) has a ready-made gradient check to copy. (At first every weight is off by a factor of exactly 24. The function returns the loss *per character*, and the gradient of the *sum* over the 24 characters. Nudge `24 * loss`.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
rnn_step(x, h):
    h = tanh(W_x · x + W_h · h)              # new memory from input and old memory
    probabilities = softmax(W_y · h)         # guess the next item
    return h, probabilities

train_on(sequence):
    h = zeros
    for each position t:                     # forward, remembering every h
        h, p = rnn_step(sequence[t], h)
        loss += -log(p[sequence[t + 1]])
    blame_from_later = zeros
    for each position t, last to first:      # backward through time
        blame = blame_from_prediction(t) + blame_from_later
        add this step's share to the gradients of W_x, W_h, W_y
        blame_from_later = blame passed back through tanh and W_h
    clip the gradients, then update the weights
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""A recurrent network by hand: read text one character at a time, learn by
backpropagation through time, then measure why its memory fades."""
import numpy as np

SENTENCES = ["the cat sat on the mat. ", "the dog sat on the rug. "]   # 24 characters each
TEXT = "".join(SENTENCES[i] for i in np.random.default_rng(1).integers(0, 2, 40))   # random order
CHARS = sorted(set(TEXT))
V, H = len(CHARS), 32                                 # vocabulary size, hidden state size

def init(rng: np.random.Generator) -> dict[str, np.ndarray]:
    return {"Wx": rng.normal(0, 0.1, (H, V)),         # input -> hidden
            "Wh": rng.normal(0, 0.1, (H, H)),         # hidden -> hidden: the loop
            "bh": np.zeros(H),
            "Wy": rng.normal(0, 0.1, (V, H)),         # hidden -> scores for the next character
            "by": np.zeros(V)}

def step(P: dict[str, np.ndarray], char_id: int, h: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Read one character: update the memory, predict the next character."""
    h = np.tanh(P["Wx"][:, char_id] + P["Wh"] @ h + P["bh"])   # column char_id = Wx @ one-hot
    scores = P["Wy"] @ h + P["by"]
    probs = np.exp(scores - scores.max())
    return h, probs / probs.sum()

def loss_and_grads(P: dict[str, np.ndarray], ids: list[int], targets: list[int], h: np.ndarray):
    """Forward over a window of characters, then backward through the same steps."""
    hs, ps, loss = [h], [], 0.0
    for char_id, target in zip(ids, targets):          # forward through time
        h, probs = step(P, char_id, h)
        hs.append(h)
        ps.append(probs)
        loss -= np.log(probs[target])
    G = {k: np.zeros_like(v) for k, v in P.items()}
    dh_later = np.zeros(H)                             # blame arriving from later steps
    for t in reversed(range(len(ids))):                # backward through time
        d_scores = ps[t].copy()
        d_scores[targets[t]] -= 1                      # softmax minus one-hot
        G["Wy"] += np.outer(d_scores, hs[t + 1])
        G["by"] += d_scores
        dh = P["Wy"].T @ d_scores + dh_later           # blame from this step's output and from the future
        da = dh * (1 - hs[t + 1] ** 2)                 # back through tanh
        G["Wx"][:, ids[t]] += da
        G["Wh"] += np.outer(da, hs[t])
        G["bh"] += da
        dh_later = P["Wh"].T @ da                      # hand the blame one step back
    return loss / len(ids), G, hs[-1]                  # loss per character; G belongs to the sum

def train(rng: np.random.Generator, window: int = 24, epochs: int = 60) -> dict[str, np.ndarray]:
    P = init(rng)
    data = [CHARS.index(c) for c in TEXT]
    for epoch in range(1, epochs + 1):
        total, n = 0.0, 0
        for start in range(0, len(data) - window - 1, window):   # one sentence per window
            ids, targets = data[start:start + window], data[start + 1:start + window + 1]
            loss, G, _ = loss_and_grads(P, ids, targets, np.zeros(H))   # blank memory for each sentence
            for k in P:
                P[k] -= 0.02 * np.clip(G[k], -5, 5)    # clip: one huge gradient must not wreck the weights
            total, n = total + loss, n + 1
        if epoch in (1, 10, 60):
            print(f"epoch {epoch:2d} loss per character: {total / n:.3f}")
    return P

def generate(P: dict[str, np.ndarray], prompt: str, n: int) -> str:
    h = np.zeros(H)
    for c in prompt:                                   # warm up the memory on the prompt
        h, probs = step(P, CHARS.index(c), h)
    out = []
    for _ in range(n):
        nxt = int(np.argmax(probs))                    # greedy: take the likeliest character
        out.append(CHARS[nxt])
        h, probs = step(P, nxt, h)
    return "".join(out)

def influence_of_first_step(xs: np.ndarray, Wx: np.ndarray, Wh: np.ndarray, keep: float) -> list[float]:
    """Run a network and track the size of d(h_t)/d(h_1).

    keep = 0 is a plain RNN: the memory is rewritten at every step.
    keep = 0.9 is the gated idea behind LSTM and GRU: carry 90% of the old
    memory forward untouched and blend in 10% new.
    """
    n = Wh.shape[0]
    h, jac, sizes = np.zeros(n), np.eye(n), []
    for t, x in enumerate(xs):
        candidate = np.tanh(Wx @ x + Wh @ h)
        step_jac = keep * np.eye(n) + (1 - keep) * np.diag(1 - candidate ** 2) @ Wh
        h = keep * h + (1 - keep) * candidate
        if t > 0:
            jac = step_jac @ jac                       # chain rule: one more factor per step
            sizes.append(float(np.linalg.norm(jac, 2)))
    return sizes

def main() -> None:
    rng = np.random.default_rng(0)
    print(f"{len(TEXT)} characters of text, {V} distinct, {H} numbers of memory")
    P = train(rng)
    print("after 'the cat sat on the ' ->", repr(generate(P, "the cat sat on the ", 4)))
    print("after 'the dog sat on the ' ->", repr(generate(P, "the dog sat on the ", 4)))

    rng = np.random.default_rng(0)                     # part two: a fresh, untrained network
    steps = 50
    xs = rng.normal(0, 1, (steps, 4))
    Wx = rng.normal(0, 0.5, (16, 4))
    Wh = np.linalg.qr(rng.normal(0, 1, (16, 16)))[0]   # keeps vector lengths unchanged
    print("how much step 1 still matters at step:   10       25       50")
    for name, scale, keep in (("plain RNN, small weights", 0.5, 0.0),
                              ("plain RNN, careful weights", 1.0, 0.0),
                              ("gated: carry 90% forward", 1.0, 0.9)):
        s = influence_of_first_step(xs, Wx, scale * Wh, keep)
        print(f"{name:38s} {s[8]:.1e}  {s[23]:.1e}  {s[48]:.1e}")
    print(f"multiply by 0.9 fifty times: {0.9 ** 50:.4f}; by 1.1: {1.1 ** 50:.0f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
960 characters of text, 15 distinct, 32 numbers of memory
epoch  1 loss per character: 1.663
epoch 10 loss per character: 0.073
epoch 60 loss per character: 0.033
after 'the cat sat on the ' -> 'mat.'
after 'the dog sat on the ' -> 'rug.'
how much step 1 still matters at step:   10       25       50
plain RNN, small weights               2.2e-04  5.1e-12  8.8e-25
plain RNN, careful weights             8.2e-02  2.6e-05  5.0e-10
gated: carry 90% forward               7.5e-01  3.9e-01  1.4e-01
multiply by 0.9 fifty times: 0.0052; by 1.1: 117
```

The network learns quickly: by epoch 10 it barely makes mistakes on this two-sentence world, and it completes both prompts correctly. "mat." after "cat" and "rug." after "dog" means its memory carried one fact, which animal, across 15 characters.

The table is the warning. It measures, for a fresh network, how much a nudge to the memory at step 1 still changes the memory at step 10, 25 and 50. With small weights the effect is 0.0002 after ten steps and 10⁻²⁵ after fifty: gone. With carefully scaled weights it lasts longer but still fades. Carrying 90% of the memory forward unchanged at each step keeps 14% after fifty steps. The last line is the whole problem in one sum: anything multiplied by itself fifty times either vanishes or explodes.

## Training it in practice

Recurrent networks have a reputation for being fussy. Here is what that looks like, measured with this page's program. The test: after "the cat sat on the" and "the dog sat on the", does it finish both sentences correctly? Each setting was trained from 24 different random starts.

| What was changed | Biggest single entry of a gradient | Right, out of 24 |
| --- | --- | --- |
| Clip each entry at 5 (the program as it is) | 149 | 17 |
| Clip each entry at 1 | 37 | 17 |
| No clipping | 172 | 13 |
| Clip the whole length at 5 | 28 | 23 |
| Clip the whole length at 1 | 45 | 10 |
| No clipping, rate 0.05 | 62,000 | 1 |

On another processor, rounding sends a few runs another way. We saw 19 in the first row, 14 in the third, and an entry of 86,000 there.

### The loss is fine, then leaps

That is an exploding gradient. Clipping is not optional for a recurrent network, and as the table shows, the limit matters. Choose it by looking: print the gradient's length for a few hundred steps, and clip a little above the typical value. (Here half of all lengths are below 4 and nine in ten below 7, so 5 is a good limit and 1 is far too tight.) A limit that is never reached does nothing, and one that is always reached is only a strange learning rate.

The program clips each entry separately because that is one short line. The better habit is to clip the *whole* gradient's length, which shortens the step and keeps its direction. In the table it lifts 17 to 23.

### It works for some seeds and not for others

With 17 of 24, a single run tells you success or failure by luck. Six runs can fool you too: in the first six starts, clipping each entry at 1 was right 6 times and clipping at 5 only 4 times. Over 24 starts the two are equal. Run many seeds before you conclude that a change helped. An unstable result usually means the learning rate is too high or the clip too loose, and the fix is there, not in a lucky seed.

Starting weights for the loop matter too, because that matrix is multiplied by itself once per step. An **orthogonal** matrix, which turns vectors and does not stretch them, is the usual choice. Keras and Flax start with one. PyTorch does not: its `nn.RNN` starts from small random numbers that fade faster, so set it yourself with `nn.init.orthogonal_(rnn.weight_hh_l0)`. A related trick that works with ReLU is to start from "copy the memory unchanged", the identity matrix ([Le and others, 2015](https://arxiv.org/abs/1504.00941)).

### It cannot learn anything far back

Text is long, so nobody runs backpropagation over all of it. The sequence is cut into **windows**. The memory is carried from one window to the next, but the blame is not. This is **truncated backpropagation through time**. It has a cost:

| Window, in characters | 24 | 12 | 6 |
| --- | --- | --- | --- |
| Right, out of 24 (each entry clipped at 1) | 22 | 1 | 3 |

"Cat" comes 15 characters before "mat". With a window of 12, no gradient ever connects the two, so the network is never told to remember the animal. The few successes are luck: the memory that is carried over happened to hold a trace of it. The loss still looks respectable, since only one character per sentence is hard to guess.

So the window must be longer than the longest link you need. If that makes the gradient fade, you have reached the limit of the plain recurrent network, and the next page is the answer.

## Where it shows up

- **Historically everywhere:** text prediction, speech recognition and handwriting recognition were RNN territory from about 2013 to 2018.
- **Today:** small on-device models and streaming signals with tight latency and memory limits, where one cheap step per input matters. State-space models such as Mamba ([Beyond the Transformer](/ai/frontier/beyond-the-transformer/)) revive the "running state" idea with modern training.
- **Conceptually:** an LLM generating token by token with a KV cache ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)) has the same outer loop. What changed is that it can look at everything so far instead of a single state.

## The papers

{% include paper.html id="elman-1990" %}

{% include paper.html id="pascanu-2012" %}

## Limits

- Sequential by construction: step 50 cannot start until step 49 is done, so there is no parallelism across time steps.
- Vanishing gradients put long-range connections out of reach. Gates ([LSTM and GRU](/ai/neural-networks/lstm-and-gru/)) push the limit out; they do not remove it.
- The fixed-size state must hold everything worth remembering ([Sequence to Sequence](/ai/neural-networks/sequence-to-sequence/) measures what that costs).

## Check yourself

<details class="check">
<summary>Why do gradients vanish in a plain RNN and not in a 3-layer network?</summary>
<p>Both multiply the gradient by a factor per layer. Three factors do little harm. An RNN over 50 steps multiplies by nearly the same factor 49 times, and anything other than exactly 1 shrinks or grows exponentially.</p>
</details>

<details class="check">
<summary>The per-step factor is 0.8. How much of the signal is left after 20 steps?</summary>
<p>0.8²⁰, about 0.01. One per cent of the blame arrives, and after 40 steps it is one hundredth of that.</p>
</details>

<details class="check">
<summary>At each step of backpropagation through time, where does a hidden state's blame come from?</summary>
<p>From this step's prediction, and from the next hidden state, which carries the blame of every later step.</p>
</details>

<details class="check">
<summary>What does gradient clipping fix, and what does it not?</summary>
<p>It caps exploding gradients so one update cannot wreck the weights. It cannot restore a vanished gradient.</p>
</details>

<details class="check">
<summary>Why can the loss on the cat-and-dog text never reach zero?</summary>
<p>The animal that starts each sentence is random. That one unpredictable choice per 24 characters sets a floor of <code>ln 2 / 24 = 0.029</code>.</p>
</details>

<details class="check">
<summary>Why does carrying 90% of the memory forward unchanged help so much?</summary>
<p>The carried part is copied, not passed through a matrix and a squashing function, so the factor per step stays close to 1. In the program's measurement, 14% of step 1's influence survives to step 50, where the rewritten memory's has all but vanished.</p>
</details>
