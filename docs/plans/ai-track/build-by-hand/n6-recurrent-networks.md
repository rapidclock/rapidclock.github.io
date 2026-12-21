# Build it by hand: N6. Recurrent networks

Program: `code/n6_rnn.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A network that reads text one character at a time and learns, by gradients you compute yourself, that "the dog sat on the" ends in "rug"; then a measurement of why that memory fades with distance.

**Before you start.** N2 and N3 (backward passes), M4 (cross-entropy). [NumPy for this track](m0-numpy.md), builds 2 and 6.

## Build 1: Text whose ending depends on its beginning

```python
SENTENCES = ["the cat sat on the mat. ", "the dog sat on the rug. "]   # 24 characters each
TEXT = "".join(SENTENCES[i] for i in np.random.default_rng(1).integers(0, 2, 40))   # random order
CHARS = sorted(set(TEXT))
V, H = len(CHARS), 32                                 # vocabulary size, hidden state size
```

Forty sentences in random order, each one of two kinds. To predict the "m" of "mat" or the "r" of "rug", a model must remember an animal it read fifteen characters earlier. Nothing closer gives it away: both sentences are identical in between. `V` is the number of distinct characters and `H` the size of the network's memory.

## Build 2: The weights

```python
def init(rng: np.random.Generator) -> dict[str, np.ndarray]:
    return {"Wx": rng.normal(0, 0.1, (H, V)),         # input -> hidden
            "Wh": rng.normal(0, 0.1, (H, H)),         # hidden -> hidden: the loop
            "bh": np.zeros(H),
            "Wy": rng.normal(0, 0.1, (V, H)),         # hidden -> scores for the next character
            "by": np.zeros(V)}
```

Three matrices: input to memory, memory to memory, and memory to prediction. The memory-to-memory matrix `Wh` is what makes the network **recurrent**: its output loops back as its own input.

## Build 3: One step: read a character, update the memory

```python
def step(P: dict[str, np.ndarray], char_id: int, h: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Read one character: update the memory, predict the next character."""
    h = np.tanh(P["Wx"][:, char_id] + P["Wh"] @ h + P["bh"])   # column char_id = Wx @ one-hot
    scores = P["Wy"] @ h + P["by"]
    probs = np.exp(scores - scores.max())
    return h, probs / probs.sum()
```

The memory `h` is called the **hidden state**. The new state mixes the incoming character with the old state and squashes the result with tanh. The character would normally enter as a **one-hot vector** (all zeros except a 1 at the character's position); multiplying a matrix by that just selects one column, so the code takes the column directly. The scores are turned into probabilities for the next character with a softmax. The same weights are used at every step.

## Build 4: Forward through a sentence, then backward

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

## Build 5: Train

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

## Build 6: Generate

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

## Build 7: Measure how far back the network can see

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

## Check it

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

## Take it further

- Run `train` with seeds 0 to 5. About one run in three never learns the link and its loss stalls near 0.065. A fifteen-step dependency is at the edge of what a plain RNN picks up; the next page fixes that.
- Lengthen both sentences ("the cat sat down on the big mat.") and watch the success rate fall.
- Sample from the probabilities with `rng.choice` in `generate` instead of taking the top character.
- Check `loss_and_grads` against the nudge test from M2 on a few weights. N7 has a ready-made gradient check to copy.
