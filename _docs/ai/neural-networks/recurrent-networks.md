---
title: "Recurrent Networks"
description: "Before transformers, sequences were read one step at a time by a network with a memory. Build one that reads text character by character, train it by hand, and measure why its memory fades with distance."
level: Intermediate
time: 20 min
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

A sentence has an order and no fixed length. A plain network takes a fixed-size input and has no notion of "earlier". To finish "the dog sat on the ..." with "rug" and "the cat sat on the ..." with "mat", something must remember an animal it read fifteen characters ago, across text that is identical in both sentences.

## Building the idea

### Step 1: A network with a memory

Keep a vector, the **hidden state**: the network's memory of what it has read so far. At each step, combine the current input with the previous hidden state through one layer, producing the new hidden state: `h = tanh(W_x · x + W_h · h_previous)`. The same weights are used at every step. A network whose output loops back as its own input is called **recurrent**, and this one is a recurrent neural network (RNN).

### Step 2: Predict at every step

A second matrix turns the hidden state into scores for the next character, and a softmax ([Logistic Regression](/ai/ml/logistic-regression/)) turns scores into probabilities. The loss is the average surprise at the true next character, the cross-entropy of [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/).

### Step 3: Unroll it in your head

Processing 24 characters is a 24-layer network that shares its weights across layers, with a new input arriving at each layer. Backpropagation ([Backpropagation](/ai/neural-networks/backpropagation/)) runs through all 24 steps in reverse. At each step the hidden state receives blame from two places: this step's prediction, and every later step. Running backpropagation over the steps of a sequence is called **backpropagation through time**. Because the weights are shared, their gradients add up over the steps.

### Step 4: It works on a short link

The program trains on forty short sentences. The loss per character falls from 1.66 to 0.033, and the network completes "the cat sat on the " with "mat." and "the dog sat on the " with "rug.". It learned a connection across fifteen steps from gradients alone. The loss cannot reach zero: nothing predicts which animal starts the next sentence, and that coin flip costs `ln 2 / 24 = 0.029` per character.

### Step 5: The memory fades

The gradient that connects step 50's error to step 1 passes through 49 multiplications by roughly the same factor. Slightly below 1 and it vanishes: `0.9⁵⁰ = 0.005`. Slightly above 1 and it explodes: `1.1⁵⁰ = 117`. The program measures it on a real RNN: with small weights, the influence of step 1 on step 50 is about 10⁻²⁴; even with carefully chosen weights, 10⁻⁹. This shrinking is the **vanishing gradient**. The network cannot learn long-range connections because no learning signal survives the trip. Fifteen steps is already at the edge: about one training run in three never learns the cat-and-dog link.

### Step 6: The opposite failure has a cheap fix

When the factor is above 1 the gradient occasionally becomes enormous and one update wrecks the weights. Limiting the size of the gradient before each update is called **gradient clipping**. It cures explosions and does nothing for vanishing.

### Step 7: A hint of the cure

The last row of the program's table carries 90% of the old memory forward untouched at each step. Step 1's influence at step 50 is then 0.14 instead of 10⁻²⁴. The next page builds that idea properly.

## The papers

{% include paper.html id="elman-1990" %}

**The problem they had.** Networks of the time needed fixed-size input, so time had to be faked by sliding a window over the sequence.

**The idea.** Feed the hidden layer's previous values back in as extra input, so the network carries its own context. Trained only to predict the next word, the hidden states grouped words into nouns and verbs without being told about grammar.

**What to read.** The introduction and the word-prediction experiment.

**What it changed.** It made "predict the next item, and structure appears in the hidden state" a research programme. Every language model in this track is a descendant of that sentence.

{% include paper.html id="pascanu-2012" %}

**The problem they had.** RNNs were known to be hard to train and the reasons were folklore.

**The idea.** Work out exactly when gradients vanish or explode (it depends on the size of the recurrent matrix's largest stretch factor), and fix explosions by scaling the gradient down whenever its length exceeds a threshold.

**What to read.** Sections 1 and 2 and the clipping algorithm; skip the dynamical-systems section.

**What it changed.** Gradient clipping became standard in every sequence model, transformers included. The program clips each entry to ±5, the simplest variant; the paper's version rescales the whole gradient and keeps its direction.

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
- **Order matters within a sequence and must not matter between them.** Shuffle the sequences, never the steps.

## Build it by hand

**What you will have at the end.** A network that reads text one character at a time and learns, by gradients you compute yourself, that "the dog sat on the" ends in "rug"; then a measurement of why that memory fades with distance.

**Before you start.** [Backpropagation](/ai/neural-networks/backpropagation/) and [Training in Practice](/ai/neural-networks/training-in-practice/) (backward passes), [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/) (cross-entropy). [NumPy for this track](/ai/math/numpy/), builds 2 and 6.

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
        d_scores[targets[t]] -= 1                      # softmax minus one-hot (M4)
        G["Wy"] += np.outer(d_scores, hs[t + 1])
        G["by"] += d_scores
        dh = P["Wy"].T @ d_scores + dh_later           # blame from this step's output and from the future
        da = dh * (1 - hs[t + 1] ** 2)                 # back through tanh
        G["Wx"][:, ids[t]] += da
        G["Wh"] += np.outer(da, hs[t])
        G["bh"] += da
        dh_later = P["Wh"].T @ da                      # hand the blame one step back
    return loss / len(ids), G, hs[-1]
```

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

Without `dh_later`, no blame travels back in time. Each step is trained only to predict the very next character from whatever the memory happens to hold. The network still learns the spelling of the words, but nothing ever tells the early steps that the animal matters later, so it gives the same ending whichever animal it read.

### Take it further

- Run `train` with seeds 0 to 5. About one run in three never learns the link and its loss stalls near 0.065. A fifteen-step dependency is at the edge of what a plain RNN picks up; the next page fixes that.
- Lengthen both sentences ("the cat sat down on the big mat.") and watch the success rate fall.
- Sample from the probabilities with `rng.choice` in `generate` instead of taking the top character.
- Check `loss_and_grads` against the nudge test from [Derivatives and Gradients](/ai/math/derivatives-and-gradients/) on a few weights. [LSTM and GRU](/ai/neural-networks/lstm-and-gru/) has a ready-made gradient check to copy.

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
        d_scores[targets[t]] -= 1                      # softmax minus one-hot (M4)
        G["Wy"] += np.outer(d_scores, hs[t + 1])
        G["by"] += d_scores
        dh = P["Wy"].T @ d_scores + dh_later           # blame from this step's output and from the future
        da = dh * (1 - hs[t + 1] ** 2)                 # back through tanh
        G["Wx"][:, ids[t]] += da
        G["Wh"] += np.outer(da, hs[t])
        G["bh"] += da
        dh_later = P["Wh"].T @ da                      # hand the blame one step back
    return loss / len(ids), G, hs[-1]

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

## Where it shows up

- **Historically everywhere:** text prediction, speech recognition and handwriting recognition were RNN territory from about 2013 to 2018.
- **Today:** small on-device models and streaming signals with tight latency and memory limits, where one cheap step per input matters. State-space models such as Mamba ([Beyond the Transformer](/ai/frontier/beyond-the-transformer/)) revive the "running state" idea with modern training.
- **Conceptually:** an LLM generating token by token with a KV cache ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)) has the same outer loop. What changed is that it can look at everything so far instead of a single state.

## Limits

- Sequential by construction: step 50 cannot start until step 49 is done, so there is no parallelism across time steps.
- Vanishing gradients put long-range connections out of reach. Gates ([LSTM and GRU](/ai/neural-networks/lstm-and-gru/)) push the limit out; they do not remove it.
- The fixed-size state must hold everything worth remembering ([Sequence to Sequence](/ai/neural-networks/sequence-to-sequence/) measures what that costs).

## Check yourself

<details class="check">
<summary>Why do gradients vanish in a plain RNN and not in a 3-layer network?</summary>
<p>The gradient is multiplied by a similar factor once per time step; over 50 steps a factor slightly below 1 shrinks to nearly zero.</p>
</details>

<details class="check">
<summary>At each step of backpropagation through time, where does a hidden state's blame come from?</summary>
<p>From that step's own prediction error and from all later steps, passed back through the recurrent matrix.</p>
</details>

<details class="check">
<summary>What does gradient clipping fix, and what does it not?</summary>
<p>It stops rare huge gradients from wrecking the weights. It cannot restore a gradient that has shrunk to nothing.</p>
</details>

<details class="check">
<summary>Why can the loss on the cat-and-dog text never reach zero?</summary>
<p>The first animal of each sentence is random, so no model can predict it.</p>
</details>
