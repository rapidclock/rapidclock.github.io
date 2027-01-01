---
title: "LSTM and GRU"
description: "A plain recurrent network rewrites its whole memory at every step, so it forgets. Give the memory gates that decide what to keep, write and reveal, build the two classic designs by hand, and test all three on a task that needs remembering."
level: Intermediate
time: 35 min
prereqs:
  - /ai/neural-networks/recurrent-networks/
next:
  - /ai/neural-networks/sequence-to-sequence/
papers:
  - cho-2014
  - gers-2000
  - greff-2015
  - hochreiter-1997
  - jozefowicz-2015
  - zaremba-2014
---

## The problem

[Recurrent Networks](/ai/neural-networks/recurrent-networks/) ended with a measurement: in a plain RNN, the influence of step 1 on step 50 is practically zero.

The cause is in one line:

```text
h = tanh(W_h · h_previous + W_x · x)
```

At every step the *entire* memory goes through a matrix and a squashing function. Nothing passes through untouched. Imagine keeping a phone number in your head by reciting it to a stranger, who recites what they heard to the next stranger, fifty times over. No single retelling is bad. The number does not survive.

What we want is a memory more like a notepad: a value written once stays exactly as written until something decides to change it. And the network must learn for itself when to write, when to erase and when to read.

## Building the idea

### Step 1: Carry memory forward by addition

Keep a second vector alongside the hidden state, the **cell state**, and update it like this:

```text
cell = keep × cell + write × new_content
```

Set `keep` to 1 and `write` to 0 and the cell comes through the step exactly unchanged. Do that for fifty steps and the value written at step 1 is still there, to the last digit.

The same holds going backwards. The blame arriving at the cell is passed to the previous step multiplied by `keep` and by nothing else. No matrix, no squashing. It is the additive path of the residual connection in [Convolutional Networks](/ai/neural-networks/convolutional-networks/), laid along time.

### Step 2: Let the network decide, with gates

Fixed values of `keep` and `write` would be useless: a memory that never changes records nothing. They must depend on what is being read. A full stop might mean "wipe the subject of the sentence". A name might mean "write this down".

A **gate** is a small layer ending in a sigmoid, so each of its outputs is a number between 0 and 1. It is used as a dial: multiply something by it to let through all, none or part. Each gate looks at the current input and the previous hidden state, and its weights are learned by backpropagation like any others.

Notice that a gate has one dial *per number* in the memory. The network can keep some entries, erase others and overwrite a third group, all in the same step.

### Step 3: The LSTM

The **long short-term memory** cell, or LSTM, has three gates:

- The **forget gate** `f` scales the old cell. It is the `keep` above.
- The **input gate** `i` scales the new content `g`. It is the `write`.
- The **output gate** `o` decides how much of the cell to reveal as the hidden state, which is what the rest of the network sees.

```text
cell   = f × cell + i × g
hidden = o × tanh(cell)
```

One step with numbers. The cell holds 0.80. The input is noise, so the network has learned to set `f = 0.98` and `i = 0.02`, and the new content happens to be `g = 0.5`:

```text
cell = 0.98 × 0.80 + 0.02 × 0.5 = 0.794
```

Barely moved. After thirty such steps, 0.98³⁰ = 55% of the original value is still in the cell. A plain RNN has rewritten it thirty times.

The output gate lets the cell hold something without acting on it. A fact can sit silently in the cell for many steps and be revealed only when it becomes relevant.

### Step 4: Why the gradient survives

Go back one step along the cell and the blame is multiplied by `f`, and by nothing else: no weight matrix, no `tanh` slope. If the network keeps `f` near 1, blame crosses a hundred steps nearly intact, so the network *can learn* that something a hundred steps ago mattered. Blame also runs back through the hidden state and the gates, where the matrices are. That road can still fade or explode, which is why the program below clips its gradients.

Two historical notes show how much rides on that gate. The original 1997 LSTM had no forget gate: its cell could only accumulate. The gate was added three years later ({% include paper.html id="gers-2000" compact=true %}). And a large comparison of LSTM variants found the forget gate to be one of the two parts the design cannot do without ({% include paper.html id="greff-2015" compact=true %}).

A practical consequence: start the forget gate's bias at a positive value, so that `f` begins near 1. Remembering is then the default, and forgetting is what has to be learned.

### Step 5: The GRU, the same idea with fewer parts

The **gated recurrent unit**, or GRU, drops the separate cell and makes one gate do two jobs:

```text
h = keep × h + (1 − keep) × candidate
```

Whatever is not kept is overwritten. There is no separate decision about writing. A second gate, `reset`, controls how much of the old memory the candidate is allowed to see. (The paper applies it before the weight matrix, and so does our program. PyTorch's `nn.GRU` applies it after, for speed, so the same weights give different numbers there.)

Two gates in place of three, and three quarters of the LSTM's weights. Which is better? Neither, consistently. A search over thousands of recurrent designs found nothing that reliably beat both, and found that starting the LSTM's forget bias at 1 closes most of the gap between them ({% include paper.html id="jozefowicz-2015" compact=true %}). The program starts it at 3, because its gap is long. At 1 the gate keeps 73% per step, and 0.73³⁰ is less than a ten-thousandth.

### Step 6: Test it on a task that needs memory

Claims about memory should be tested on a task that needs it and nothing else. Show the network one of eight symbols. Follow it with N steps of noise. Then ask: which symbol came first?

The program trains each kind of cell three times, from different random starts:

| Noise steps | Plain RNN | GRU | LSTM |
| --- | --- | --- | --- |
| 5 | solved 3 of 3 | solved 3 of 3 | solved 3 of 3 |
| 30 | solved 1 of 3 | solved 3 of 3 | solved 3 of 3 |

Across five steps, anything works. Across thirty, the plain cell succeeds only when its random start happens to be lucky, and the gated cells succeed every time. (Three runs are few. From twelve starts the plain cell solved it 5 times, the GRU 12 and the LSTM 11.)

The gates are not free. With 32 hidden units, the plain cell has 1,568 weights, the GRU 4,704 and the LSTM 6,272. (PyTorch counts 1,600, 4,800 and 6,400, because it keeps two biases where one would do.)

### Step 7: Prove the gradients before trusting the result

This page's backward passes are written by hand, and a hand-written backward pass that is slightly wrong usually still trains. It just trains worse, and you blame the learning rate.

So the program checks itself. For a handful of weights, it nudges the weight, measures how the loss actually moves, and compares that with what the backward pass claimed. They agree to seven decimal places. This is a **gradient check**, and it is the habit to take away from this page.

## What people get wrong

- **"An LSTM has a long memory."** It has the *ability to learn* one. Whether it keeps a value depends on gates it must learn to set.
- **"Gates are switches."** They are dials between 0 and 1, one per number in the memory, and they are computed afresh at every step from the input.
- **"The cell state and the hidden state are the same thing."** The cell is the notepad. The hidden state is the part of it the output gate chooses to show at this step.
- **"The GRU is a weaker LSTM."** Fewer weights, and on most tasks the same accuracy. Neither wins consistently.
- **"Gates solve long-range dependence."** They push the limit from tens of steps to hundreds. Everything must still fit in one fixed-size vector, read one step at a time.
- **"If it trains, the gradients are right."** The experiment below plants one wrong sign. The network still learns something. Only the gradient check finds it.

## Try it yourself

{% include viz.html type="gated-cell" %}

"One LSTM step" works through a single step with small numbers. "Hold a value" puts the value 1 into the memory at step 1, then feeds in random noise. The top row is the memory at each step; the bars show how much of that first value is left, which is also how much gradient flows back to step 1.

1. Set keep to 0.9 and steps to 50 and read off what remains.
2. Find the keep value that still leaves half of the first value after 30 steps.
3. Switch the cell to Plain and look for a `w` that neither vanishes nor explodes over 50 steps. How wide is the safe range? (From 0.96 to 1.04, if anything between a tenth and ten times the first value will do.)

## Getting the data ready

- **Batch sequences of the same length.** A batch is one array of shape (steps, batch, features), so every sequence in it needs the same number of steps. The program generates fixed-length sequences to keep this simple.
- **Real sequences vary in length.** Extend the short ones with a reserved filler symbol, called **padding**, and keep a mask so that padded steps contribute nothing to the loss. Grouping sequences of similar length into the same batch wastes less computation.
- **Scale numeric sequences** such as sensor readings using statistics from the training period only ([Preparing Data](/ai/ml/preparing-data/)).
- **For time series, split by time.** Validate on a later stretch than you train on ([Evaluating Models](/ai/ml/evaluating-models/)).

## Build it by hand

**What you will have at the end.** Three recurrent cells (plain, LSTM and GRU) with hand-written forward and backward passes, a gradient check that proves the backward passes right, and a memory test that shows what the gates are for.

**Before you start.** [Recurrent Networks](/ai/neural-networks/recurrent-networks/). [NumPy for this track](/ai/math/numpy/), builds 2, 4 and 5.

### Build 1: Shared pieces, and the plain cell again

All three cells will plug into the same training code, so each is written as three functions: make the weights, take one step, undo one step.

```python
Params = dict[str, np.ndarray]
K = 8                                                  # symbols to remember; another K are noise

def sigmoid(a: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-a))
```

```python
def weights(rows: int, cols: int, n_hid: int, rng: np.random.Generator) -> np.ndarray:
    """Small random starting weights, the same recipe for all three cells."""
    limit = 1 / np.sqrt(n_hid)
    return rng.uniform(-limit, limit, (rows, cols))

def rnn_init(n_in: int, n_hid: int, rng: np.random.Generator) -> Params:
    return {"W": weights(n_hid + n_in, n_hid, n_hid, rng), "b": np.zeros(n_hid)}

def rnn_step(p: Params, x: np.ndarray, state: tuple) -> tuple[tuple, tuple]:
    (h,) = state
    z = np.hstack([h, x])                              # old memory and new input, side by side
    h_new = np.tanh(z @ p["W"] + p["b"])               # the memory is rewritten every step
    return (h_new,), (z, h_new)

def rnn_back(p: Params, cache: tuple, d_state: tuple) -> tuple[tuple, Params]:
    z, h_new = cache
    (dh,) = d_state
    da = dh * (1 - h_new ** 2)                         # back through tanh
    dz = da @ p["W"].T
    return (dz[:, :h_new.shape[1]],), {"W": z.T @ da, "b": da.sum(0)}
```

This is [Recurrent Networks](/ai/neural-networks/recurrent-networks/)'s cell in batch form: each row of `x` and `h` is one sequence. `np.hstack` puts the old memory and the new input side by side so one matrix handles both. `rnn_step` also returns a **cache**: the values the backward pass will need. `rnn_back` takes the blame arriving at the new state, pushes it back through tanh and the matrix, and returns the blame for the previous state together with the weight gradients.

### Build 2: The LSTM step: a memory carried by addition

The plain cell rewrites its whole memory at every step, which is why its gradient fades. The **long short-term memory** cell (LSTM) keeps a second state, the **cell state** `c`, and changes it only by scaling and adding.

```python
def lstm_init(n_in: int, n_hid: int, rng: np.random.Generator) -> Params:
    b = np.zeros(4 * n_hid)
    b[n_hid:2 * n_hid] = 3.0                           # forget gate starts open: remember by default
    return {"W": weights(n_hid + n_in, 4 * n_hid, n_hid, rng), "b": b}

def lstm_step(p: Params, x: np.ndarray, state: tuple) -> tuple[tuple, tuple]:
    h, c = state
    n = h.shape[1]
    z = np.hstack([h, x])
    a = z @ p["W"] + p["b"]                            # one matrix computes all four parts
    i, f, o = sigmoid(a[:, :n]), sigmoid(a[:, n:2 * n]), sigmoid(a[:, 2 * n:3 * n])
    g = np.tanh(a[:, 3 * n:])                          # candidate content
    c_new = f * c + i * g                              # keep some old, write some new: an addition
    h_new = o * np.tanh(c_new)                         # reveal part of the cell
    return (h_new, c_new), (z, c, i, f, o, g, c_new)
```

One matrix product computes four things at once, and the code slices them apart. Three are **gates**: sigmoids, so numbers between 0 and 1, used as dials. The **input gate** `i` says how much new content to write. The **forget gate** `f` says how much of the old cell to keep. The **output gate** `o` says how much of the cell to reveal. The fourth, `g`, is the candidate content. The line that matters is `c_new = f * c + i * g`: old memory times a dial, plus new content times a dial. If `f` is near 1 and `i` near 0, the cell passes through a step unchanged. The forget gate's bias starts at 3, so it begins about 95% open: remembering is the default and forgetting has to be learned.

### Build 3: The LSTM backward pass

The array version below looks like a wall. It is seven lines, mirrored, and then squeezed. So write it first for a memory of a single number, where nothing is squeezed. What enters each gate is called `a_f`, `a_i`, `a_g`, `a_o`:

| Forward line, read from the bottom up | Backward lines |
| --- | --- |
| `h = o * t` | `d_o = t * d_h` and `d_t = o * d_h` |
| `t = tanh(c_new)` | `d_c_new += (1 - t * t) * d_t` |
| `c_new = f * c + i * g` | `d_f = c * d_c_new`, `d_c = f * d_c_new`, `d_i = g * d_c_new`, `d_g = i * d_c_new` |
| `o = sigmoid(a_o)`, and `f` and `i` in the same way | `d_a_o = o * (1 - o) * d_o`, and so on |
| `g = tanh(a_g)` | `d_a_g = (1 - g * g) * d_g` |

Only the second row needs care. The new cell led to two places, to this step's output and to the next step, so it is blamed by both, and the two are added. That is why it says `+=`.

**Write it yourself first**, both passes, and nudge every input.

<details class="check" markdown="1">
<summary>The complete program</summary>

```python
"""One LSTM step with one number per part: forward, mirrored backward, and a nudge check."""
from math import exp, tanh

def sigmoid(a: float) -> float:
    return 1 / (1 + exp(-a))

def forward(c: float, a_f: float, a_i: float, a_g: float, a_o: float) -> tuple:
    f = sigmoid(a_f)
    i = sigmoid(a_i)
    g = tanh(a_g)
    o = sigmoid(a_o)
    c_new = f * c + i * g
    t = tanh(c_new)
    h = o * t
    return h, c_new, (c, f, i, g, o, t)

def backward(cache: tuple, d_h: float, d_c_new: float) -> tuple:
    """d_h: blame on the output. d_c_new: blame on the cell that arrives from later steps."""
    c, f, i, g, o, t = cache
    d_o = t * d_h                                      # h = o * t
    d_t = o * d_h
    d_c_new = d_c_new + (1 - t * t) * d_t              # t = tanh(c_new): a second route, so add
    d_f = c * d_c_new                                  # c_new = f * c + i * g
    d_c = f * d_c_new
    d_i = g * d_c_new
    d_g = i * d_c_new
    d_a_o = o * (1 - o) * d_o                          # the three gates and the new content
    d_a_g = (1 - g * g) * d_g
    d_a_i = i * (1 - i) * d_i
    d_a_f = f * (1 - f) * d_f
    return d_c, d_a_f, d_a_i, d_a_g, d_a_o

def main() -> None:
    start = [0.8, 4.0, -4.0, 0.55, 0.0]                # old cell, then what enters f, i, g and o
    h, c_new, cache = forward(*start)
    print(f"f {cache[1]:.3f}   i {cache[2]:.3f}   g {cache[3]:.3f}   cell 0.800 -> {c_new:.3f}   h {h:.3f}")

    # Pretend the loss is 1 * h + 3 * c_new, so the blame arriving is 1 and 3.
    blame = backward(cache, 1.0, 3.0)
    loss, e = lambda v: forward(*v)[0] + 3 * forward(*v)[1], 1e-5
    for k, name in enumerate(["old cell", "into f", "into i", "into g", "into o"]):
        up, down = list(start), list(start)
        up[k] += e
        down[k] -= e
        print(f"{name:9s} mirrored {blame[k]:7.4f}   nudged {(loss(up) - loss(down)) / (2 * e):7.4f}")

if __name__ == "__main__":
    main()
```

</details>

It prints:

```text
f 0.982   i 0.018   g 0.501   cell 0.800 -> 0.795   h 0.331
old cell  mirrored  3.2225   nudged  3.2225
into f    mirrored  0.0464   nudged  0.0464
into i    mirrored  0.0290   nudged  0.0290
into g    mirrored  0.0442   nudged  0.0442
into o    mirrored  0.1653   nudged  0.1653
```

Look at the first row. Blame of 3 arrived on the new cell from later steps, plus a little from the output, and 3.22 of it reached the old cell. Hardly anything was lost, because `f` is 0.98. That is the open road of Step 4, measured.

Now squeeze. Put `d_f` into the line for `d_a_f`, and you get `d_c_new * c * f * (1 - f)`. Do the same for the other three, set the four side by side, and you have the four rows of `da` below:

```python
def lstm_back(p: Params, cache: tuple, d_state: tuple) -> tuple[tuple, Params]:
    z, c, i, f, o, g, c_new = cache
    dh, dc = d_state
    n = c.shape[1]
    tc = np.tanh(c_new)
    dc = dc + dh * o * (1 - tc ** 2)                   # blame reaching the cell from h and from later steps
    da = np.hstack([dc * g * i * (1 - i),              # input gate
                    dc * c * f * (1 - f),              # forget gate
                    dh * tc * o * (1 - o),             # output gate
                    dc * i * (1 - g ** 2)])            # candidate
    dz = da @ p["W"].T
    return (dz[:, :n], dc * f), {"W": z.T @ da, "b": da.sum(0)}   # dc * f: the gradient's open road
```

Follow the blame. The cell receives it from two places: from later steps (`dc`, arriving along the cell's own path) and from this step's output through the output gate and a tanh. Each gate's share is the blame on what it multiplied, times the slope of its sigmoid, `gate * (1 - gate)`. The last line returns `dc * f` as the blame for the previous cell state. That is the whole point of the design: going back one step multiplies the cell's blame by `f`, a number the network can hold near 1, and not by a weight matrix and a tanh slope.

### Build 4: The GRU: the same idea with fewer parts

The **gated recurrent unit** (GRU, 2014) merges the cell and hidden state and uses two gates.

```python
def gru_init(n_in: int, n_hid: int, rng: np.random.Generator) -> Params:
    b = np.zeros(2 * n_hid)
    b[:n_hid] = 3.0                                    # keep gate starts open
    return {"W": weights(n_hid + n_in, 2 * n_hid, n_hid, rng), "b": b,
            "Wn": weights(n_hid + n_in, n_hid, n_hid, rng), "bn": np.zeros(n_hid)}

def gru_step(p: Params, x: np.ndarray, state: tuple) -> tuple[tuple, tuple]:
    (h,) = state
    n = h.shape[1]
    z = np.hstack([h, x])
    a = sigmoid(z @ p["W"] + p["b"])
    keep, reset = a[:, :n], a[:, n:]                   # two gates instead of three, no separate cell
    zn = np.hstack([reset * h, x])                     # reset decides how much old memory the candidate sees
    cand = np.tanh(zn @ p["Wn"] + p["bn"])
    h_new = keep * h + (1 - keep) * cand               # blend old memory with the candidate
    return (h_new,), (z, zn, h, keep, reset, cand)

def gru_back(p: Params, cache: tuple, d_state: tuple) -> tuple[tuple, Params]:
    z, zn, h, keep, reset, cand = cache
    (dh,) = d_state
    n = h.shape[1]
    d_cand = dh * (1 - keep) * (1 - cand ** 2)
    dzn = d_cand @ p["Wn"].T
    da = np.hstack([dh * (h - cand) * keep * (1 - keep),
                    dzn[:, :n] * h * reset * (1 - reset)])
    dz = da @ p["W"].T
    dh_prev = dh * keep + dzn[:, :n] * reset + dz[:, :n]
    return (dh_prev,), {"W": z.T @ da, "b": da.sum(0), "Wn": zn.T @ d_cand, "bn": d_cand.sum(0)}
```

`keep` plays the role of the forget gate and `1 - keep` the role of the input gate: what is not kept is overwritten, so one dial does both jobs. `reset` decides how much of the old memory the candidate is allowed to look at. The update `keep * h + (1 - keep) * cand` is again scale-and-add. The backward pass has three routes back to the old state: directly through `keep`, through the candidate via `reset`, and through the gates' own inputs.

### Build 5: One loop for any cell

```python
CELLS = {"plain RNN": (rnn_init, rnn_step, rnn_back, 1),
         "GRU": (gru_init, gru_step, gru_back, 1),
         "LSTM": (lstm_init, lstm_step, lstm_back, 2)}
```

```python
def loss_and_grads(cell: str, p: Params, readout: np.ndarray, xs: np.ndarray, y: np.ndarray):
    """xs: (steps, batch, n_in). Returns loss, accuracy and gradients for p and the readout."""
    _, step, back, n_states = CELLS[cell]
    state = tuple(np.zeros((xs.shape[1], readout.shape[0])) for _ in range(n_states))
    caches = []
    for x in xs:                                       # forward through time
        state, cache = step(p, x, state)
        caches.append(cache)
    logits = state[0] @ readout                        # read the answer off the final memory
    prob = np.exp(logits - logits.max(1, keepdims=True))
    prob /= prob.sum(1, keepdims=True)                 # softmax over the K possible answers
    rows = np.arange(len(y))
    loss = -np.mean(np.log(prob[rows, y] + 1e-9))      # cross-entropy
    d_logit = prob.copy()
    d_logit[rows, y] -= 1                              # softmax minus one-hot
    d_logit /= len(y)
    grads = {k: np.zeros_like(v) for k, v in p.items()}
    d_state = (d_logit @ readout.T,) + tuple(np.zeros_like(s) for s in state[1:])
    for cache in reversed(caches):                     # backward through time
        d_state, g = back(p, cache, d_state)
        for k in grads:
            grads[k] += g[k]                           # same weights at every step: gradients add up
    return loss, float(np.mean(prob.argmax(1) == y)), grads, state[0].T @ d_logit
```

Forward through all the steps, saving each cache. Read the answer off the final state with a softmax over the eight possible symbols. Then walk the caches in reverse, calling the cell's `back` function and adding up the weight gradients. This function never mentions which cell it is running.

### Build 6: A task that needs memory

```python
def make_batch(steps: int, batch: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """One-hot symbols: 0 to K-1 are answers, K to 2K-1 are noise. The first symbol is the answer."""
    ids = rng.integers(K, 2 * K, (steps, batch))
    y = rng.integers(0, K, batch)
    ids[0] = y
    return np.eye(2 * K)[ids], y
```

The first symbol is one of eight; everything after it is noise drawn from eight other symbols. The network is asked for the first symbol at the very end. With `steps=30`, the symbol's own step included, it must carry three bits of information through 29 steps of distraction.

### Build 7: Prove the backward passes are right

Hand-written gradients are easy to get subtly wrong, and a wrong gradient often still trains, only worse. Never skip this step.

```python
def gradient_check(cell: str, rng: np.random.Generator) -> float:
    """Compare the hand-written gradient with nudging one weight at a time."""
    init = CELLS[cell][0]
    p, readout = init(2 * K, 5, rng), rng.normal(0, 1, (5, K))
    xs, y = make_batch(6, 3, rng)
    _, _, grads, _ = loss_and_grads(cell, p, readout, xs, y)
    worst = 0.0
    for k in p:
        for _ in range(5):
            idx = tuple(rng.integers(0, s) for s in p[k].shape)
            old = p[k][idx]
            p[k][idx] = old + 1e-5
            up = loss_and_grads(cell, p, readout, xs, y)[0]
            p[k][idx] = old - 1e-5
            down = loss_and_grads(cell, p, readout, xs, y)[0]
            p[k][idx] = old
            worst = max(worst, abs((up - down) / 2e-5 - grads[k][idx]))
    return worst
```

For a handful of randomly chosen weights: nudge the weight up and down, measure the change in loss, and compare with what the backward pass claimed. Agreement to seven or more decimal places means the algebra is right.

### Build 8: Train and compare

```python
def train(cell: str, steps: int, seed: int, n_hid: int = 32, iterations: int = 500) -> float:
    rng = np.random.default_rng(seed)
    p = CELLS[cell][0](2 * K, n_hid, rng)
    readout = rng.normal(0, 0.1, (n_hid, K))
    learned = list(p.values()) + [readout]
    m = [np.zeros_like(w) for w in learned]            # Adam's running averages
    v = [np.zeros_like(w) for w in learned]
    for t in range(1, iterations + 1):
        xs, y = make_batch(steps, 32, rng)
        _, _, grads, d_readout = loss_and_grads(cell, p, readout, xs, y)
        for j, g in enumerate(list(grads.values()) + [d_readout]):
            g = np.clip(g, -1, 1)                      # gradient clipping: cap exploding gradients
            m[j] = 0.9 * m[j] + 0.1 * g
            v[j] = 0.999 * v[j] + 0.001 * g ** 2
            learned[j] -= 0.005 * (m[j] / (1 - 0.9 ** t)) / (np.sqrt(v[j] / (1 - 0.999 ** t)) + 1e-8)
    xs, y = make_batch(steps, 500, rng)                # fresh sequences it has never seen
    return loss_and_grads(cell, p, readout, xs, y)[1]

def main() -> None:
    rng = np.random.default_rng(0)
    for cell in CELLS:
        print(f"{cell:9s} gradient check: largest error {gradient_check(cell, rng):.1e}")

    print("remember the first symbol through N steps of noise: 3 training runs each")
    for steps in (5, 30):
        for cell in CELLS:
            scores = [train(cell, steps, seed) for seed in range(3)]
            solved = sum(s > 0.95 for s in scores)
            print(f"N={steps:2d} {cell:9s} solved {solved} of 3   accuracies " + " ".join(f"{s:4.0%}" for s in scores))

    n_hid, n_in = 32, 2 * K
    for cell in CELLS:
        size = sum(w.size for w in CELLS[cell][0](n_in, n_hid, rng).values())
        print(f"{cell:9s} weights for {n_hid} hidden units: {size}")
```

The same loop, Adam optimiser and budget for all three cells, three runs each with different random starts.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
plain RNN gradient check: largest error 2.2e-08
GRU       gradient check: largest error 9.7e-10
LSTM      gradient check: largest error 6.2e-09
remember the first symbol through N steps of noise: 3 training runs each
N= 5 plain RNN solved 3 of 3   accuracies 100% 100% 100%
N= 5 GRU       solved 3 of 3   accuracies 100% 100% 100%
N= 5 LSTM      solved 3 of 3   accuracies 100% 100% 100%
N=30 plain RNN solved 1 of 3   accuracies  13%  50% 100%
N=30 GRU       solved 3 of 3   accuracies 100% 100% 100%
N=30 LSTM      solved 3 of 3   accuracies 100% 100% 100%
plain RNN weights for 32 hidden units: 1568
GRU       weights for 32 hidden units: 4704
LSTM      weights for 32 hidden units: 6272
```

All three gradient checks should report an error below one in a million. Their digits are rounding noise and differ between processors. At 5 steps every cell solves the task. At 30 steps the gated cells solve it every time and the plain cell only when it gets a lucky start. The last three lines show the price: a GRU has three times the weights of a plain cell, an LSTM four times.

**Break it on purpose.** Change `np.hstack([dc * g * i * (1 - i),` to `np.hstack([dc * g * i * (1 + i),` and run it again. These lines change:

```text
LSTM      gradient check: largest error 4.7e-02
N= 5 LSTM      solved 0 of 3   accuracies  26%  33%  37%
N=30 LSTM      solved 2 of 3   accuracies  85% 100% 100%
```

One wrong sign in the input gate's slope. The LSTM's gradient check now reports a large error while the other two cells still pass, which tells you exactly where to look. Without the check you would only see an LSTM that trains worse than it should, and you might blame the learning rate.

### Take it further

- The gradient check leaves one gradient out, the readout's. Turn its sign round (`-state[0].T @ d_logit`) and run it: all three checks still pass. Then check `readout` as well.
- Set the forget gate's starting bias to 0 instead of 3 and rerun the 30-step test. The gates make long memory possible; the starting bias makes it the default. (13, 9 and 12%: it guesses.)
- Print the forget gate's average value during the noise steps for a trained LSTM. (About 0.96, hardly above the 0.95 it started with. The network learned to use the open gate, not to open it.)
- Raise the noise to 60 steps. Which cell copes, and how many more iterations does it need? (The GRU solves it at once, the LSTM with 1,000 iterations. The plain cell is still lost after 2,000 in two starts of three.)
- Add **peephole connections** (let the gates see the cell state) or tie the input gate to `1 - f`, and see whether anything changes. (Tied gates gave 100% in five starts of six, with a quarter of the weights saved.) A large 2015 study found the standard LSTM hard to beat and the forget gate its most important part.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
lstm_step(x, h, cell):
    f = sigmoid(layer_f(x, h))        # forget gate: how much old memory to keep
    i = sigmoid(layer_i(x, h))        # input gate: how much new content to write
    o = sigmoid(layer_o(x, h))        # output gate: how much to reveal
    g = tanh(layer_g(x, h))           # the new content
    cell = f * cell + i * g           # additive memory
    h = o * tanh(cell)
    return h, cell

gru_step(x, h):
    keep  = sigmoid(layer_k(x, h))
    reset = sigmoid(layer_r(x, h))
    candidate = tanh(layer_c(x, reset * h))
    return keep * h + (1 - keep) * candidate

gradient_check(weight):
    slope_measured = (loss(weight + tiny) - loss(weight - tiny)) / (2 * tiny)
    compare with the slope the backward pass computed
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""LSTM and GRU by hand: forward, backward, a gradient check, and a memory test.

The task: a sequence starts with one of eight symbols, followed by noise.
After the last step the network must say which symbol it started with.
"""
import numpy as np

Params = dict[str, np.ndarray]
K = 8                                                  # symbols to remember; another K are noise

def sigmoid(a: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-a))

# ---------------------------------------------------------------- plain RNN
def weights(rows: int, cols: int, n_hid: int, rng: np.random.Generator) -> np.ndarray:
    """Small random starting weights, the same recipe for all three cells."""
    limit = 1 / np.sqrt(n_hid)
    return rng.uniform(-limit, limit, (rows, cols))

def rnn_init(n_in: int, n_hid: int, rng: np.random.Generator) -> Params:
    return {"W": weights(n_hid + n_in, n_hid, n_hid, rng), "b": np.zeros(n_hid)}

def rnn_step(p: Params, x: np.ndarray, state: tuple) -> tuple[tuple, tuple]:
    (h,) = state
    z = np.hstack([h, x])                              # old memory and new input, side by side
    h_new = np.tanh(z @ p["W"] + p["b"])               # the memory is rewritten every step
    return (h_new,), (z, h_new)

def rnn_back(p: Params, cache: tuple, d_state: tuple) -> tuple[tuple, Params]:
    z, h_new = cache
    (dh,) = d_state
    da = dh * (1 - h_new ** 2)                         # back through tanh
    dz = da @ p["W"].T
    return (dz[:, :h_new.shape[1]],), {"W": z.T @ da, "b": da.sum(0)}

# ---------------------------------------------------------------- LSTM
def lstm_init(n_in: int, n_hid: int, rng: np.random.Generator) -> Params:
    b = np.zeros(4 * n_hid)
    b[n_hid:2 * n_hid] = 3.0                           # forget gate starts open: remember by default
    return {"W": weights(n_hid + n_in, 4 * n_hid, n_hid, rng), "b": b}

def lstm_step(p: Params, x: np.ndarray, state: tuple) -> tuple[tuple, tuple]:
    h, c = state
    n = h.shape[1]
    z = np.hstack([h, x])
    a = z @ p["W"] + p["b"]                            # one matrix computes all four parts
    i, f, o = sigmoid(a[:, :n]), sigmoid(a[:, n:2 * n]), sigmoid(a[:, 2 * n:3 * n])
    g = np.tanh(a[:, 3 * n:])                          # candidate content
    c_new = f * c + i * g                              # keep some old, write some new: an addition
    h_new = o * np.tanh(c_new)                         # reveal part of the cell
    return (h_new, c_new), (z, c, i, f, o, g, c_new)

def lstm_back(p: Params, cache: tuple, d_state: tuple) -> tuple[tuple, Params]:
    z, c, i, f, o, g, c_new = cache
    dh, dc = d_state
    n = c.shape[1]
    tc = np.tanh(c_new)
    dc = dc + dh * o * (1 - tc ** 2)                   # blame reaching the cell from h and from later steps
    da = np.hstack([dc * g * i * (1 - i),              # input gate
                    dc * c * f * (1 - f),              # forget gate
                    dh * tc * o * (1 - o),             # output gate
                    dc * i * (1 - g ** 2)])            # candidate
    dz = da @ p["W"].T
    return (dz[:, :n], dc * f), {"W": z.T @ da, "b": da.sum(0)}   # dc * f: the gradient's open road

# ---------------------------------------------------------------- GRU
def gru_init(n_in: int, n_hid: int, rng: np.random.Generator) -> Params:
    b = np.zeros(2 * n_hid)
    b[:n_hid] = 3.0                                    # keep gate starts open
    return {"W": weights(n_hid + n_in, 2 * n_hid, n_hid, rng), "b": b,
            "Wn": weights(n_hid + n_in, n_hid, n_hid, rng), "bn": np.zeros(n_hid)}

def gru_step(p: Params, x: np.ndarray, state: tuple) -> tuple[tuple, tuple]:
    (h,) = state
    n = h.shape[1]
    z = np.hstack([h, x])
    a = sigmoid(z @ p["W"] + p["b"])
    keep, reset = a[:, :n], a[:, n:]                   # two gates instead of three, no separate cell
    zn = np.hstack([reset * h, x])                     # reset decides how much old memory the candidate sees
    cand = np.tanh(zn @ p["Wn"] + p["bn"])
    h_new = keep * h + (1 - keep) * cand               # blend old memory with the candidate
    return (h_new,), (z, zn, h, keep, reset, cand)

def gru_back(p: Params, cache: tuple, d_state: tuple) -> tuple[tuple, Params]:
    z, zn, h, keep, reset, cand = cache
    (dh,) = d_state
    n = h.shape[1]
    d_cand = dh * (1 - keep) * (1 - cand ** 2)
    dzn = d_cand @ p["Wn"].T
    da = np.hstack([dh * (h - cand) * keep * (1 - keep),
                    dzn[:, :n] * h * reset * (1 - reset)])
    dz = da @ p["W"].T
    dh_prev = dh * keep + dzn[:, :n] * reset + dz[:, :n]
    return (dh_prev,), {"W": z.T @ da, "b": da.sum(0), "Wn": zn.T @ d_cand, "bn": d_cand.sum(0)}

CELLS = {"plain RNN": (rnn_init, rnn_step, rnn_back, 1),
         "GRU": (gru_init, gru_step, gru_back, 1),
         "LSTM": (lstm_init, lstm_step, lstm_back, 2)}

# ---------------------------------------------------------------- run a whole sequence
def loss_and_grads(cell: str, p: Params, readout: np.ndarray, xs: np.ndarray, y: np.ndarray):
    """xs: (steps, batch, n_in). Returns loss, accuracy and gradients for p and the readout."""
    _, step, back, n_states = CELLS[cell]
    state = tuple(np.zeros((xs.shape[1], readout.shape[0])) for _ in range(n_states))
    caches = []
    for x in xs:                                       # forward through time
        state, cache = step(p, x, state)
        caches.append(cache)
    logits = state[0] @ readout                        # read the answer off the final memory
    prob = np.exp(logits - logits.max(1, keepdims=True))
    prob /= prob.sum(1, keepdims=True)                 # softmax over the K possible answers
    rows = np.arange(len(y))
    loss = -np.mean(np.log(prob[rows, y] + 1e-9))      # cross-entropy
    d_logit = prob.copy()
    d_logit[rows, y] -= 1                              # softmax minus one-hot
    d_logit /= len(y)
    grads = {k: np.zeros_like(v) for k, v in p.items()}
    d_state = (d_logit @ readout.T,) + tuple(np.zeros_like(s) for s in state[1:])
    for cache in reversed(caches):                     # backward through time
        d_state, g = back(p, cache, d_state)
        for k in grads:
            grads[k] += g[k]                           # same weights at every step: gradients add up
    return loss, float(np.mean(prob.argmax(1) == y)), grads, state[0].T @ d_logit

def make_batch(steps: int, batch: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """One-hot symbols: 0 to K-1 are answers, K to 2K-1 are noise. The first symbol is the answer."""
    ids = rng.integers(K, 2 * K, (steps, batch))
    y = rng.integers(0, K, batch)
    ids[0] = y
    return np.eye(2 * K)[ids], y

def gradient_check(cell: str, rng: np.random.Generator) -> float:
    """Compare the hand-written gradient with nudging one weight at a time."""
    init = CELLS[cell][0]
    p, readout = init(2 * K, 5, rng), rng.normal(0, 1, (5, K))
    xs, y = make_batch(6, 3, rng)
    _, _, grads, _ = loss_and_grads(cell, p, readout, xs, y)
    worst = 0.0
    for k in p:
        for _ in range(5):
            idx = tuple(rng.integers(0, s) for s in p[k].shape)
            old = p[k][idx]
            p[k][idx] = old + 1e-5
            up = loss_and_grads(cell, p, readout, xs, y)[0]
            p[k][idx] = old - 1e-5
            down = loss_and_grads(cell, p, readout, xs, y)[0]
            p[k][idx] = old
            worst = max(worst, abs((up - down) / 2e-5 - grads[k][idx]))
    return worst

def train(cell: str, steps: int, seed: int, n_hid: int = 32, iterations: int = 500) -> float:
    rng = np.random.default_rng(seed)
    p = CELLS[cell][0](2 * K, n_hid, rng)
    readout = rng.normal(0, 0.1, (n_hid, K))
    learned = list(p.values()) + [readout]
    m = [np.zeros_like(w) for w in learned]            # Adam's running averages
    v = [np.zeros_like(w) for w in learned]
    for t in range(1, iterations + 1):
        xs, y = make_batch(steps, 32, rng)
        _, _, grads, d_readout = loss_and_grads(cell, p, readout, xs, y)
        for j, g in enumerate(list(grads.values()) + [d_readout]):
            g = np.clip(g, -1, 1)                      # gradient clipping: cap exploding gradients
            m[j] = 0.9 * m[j] + 0.1 * g
            v[j] = 0.999 * v[j] + 0.001 * g ** 2
            learned[j] -= 0.005 * (m[j] / (1 - 0.9 ** t)) / (np.sqrt(v[j] / (1 - 0.999 ** t)) + 1e-8)
    xs, y = make_batch(steps, 500, rng)                # fresh sequences it has never seen
    return loss_and_grads(cell, p, readout, xs, y)[1]

def main() -> None:
    rng = np.random.default_rng(0)
    for cell in CELLS:
        print(f"{cell:9s} gradient check: largest error {gradient_check(cell, rng):.1e}")

    print("remember the first symbol through N steps of noise: 3 training runs each")
    for steps in (5, 30):
        for cell in CELLS:
            scores = [train(cell, steps, seed) for seed in range(3)]
            solved = sum(s > 0.95 for s in scores)
            print(f"N={steps:2d} {cell:9s} solved {solved} of 3   accuracies " + " ".join(f"{s:4.0%}" for s in scores))

    n_hid, n_in = 32, 2 * K
    for cell in CELLS:
        size = sum(w.size for w in CELLS[cell][0](n_in, n_hid, rng).values())
        print(f"{cell:9s} weights for {n_hid} hidden units: {size}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
plain RNN gradient check: largest error 2.2e-08
GRU       gradient check: largest error 9.7e-10
LSTM      gradient check: largest error 6.2e-09
remember the first symbol through N steps of noise: 3 training runs each
N= 5 plain RNN solved 3 of 3   accuracies 100% 100% 100%
N= 5 GRU       solved 3 of 3   accuracies 100% 100% 100%
N= 5 LSTM      solved 3 of 3   accuracies 100% 100% 100%
N=30 plain RNN solved 1 of 3   accuracies  13%  50% 100%
N=30 GRU       solved 3 of 3   accuracies 100% 100% 100%
N=30 LSTM      solved 3 of 3   accuracies 100% 100% 100%
plain RNN weights for 32 hidden units: 1568
GRU       weights for 32 hidden units: 4704
LSTM      weights for 32 hidden units: 6272
```

The first three lines are the proof the code is right: for each cell, the backward pass agrees with a slope measured by nudging each weight, to within about one part in a hundred million. Then the memory task: the network sees a symbol, then N steps of noise, and must report the symbol at the end. Over 5 steps all three cells solve it every time. Over 30 steps the plain RNN succeeds in only one run of three (13% accuracy is chance level for this task's eight symbols), while GRU and LSTM succeed every time. The last lines are the price: with 32 hidden units, the GRU has three times the plain cell's weights and the LSTM four times, because each gate is a small layer of its own.

## Training it in practice

### One starting value decides whether it remembers

A new LSTM often fails at exactly what it was chosen for. Look at how its forget gate begins. With a bias of 0 the gate starts at 0.5, so the cell keeps half its content at every step. After 30 steps, `0.5³⁰` is a billionth. The gradient fades the same way, and the network cannot discover that remembering would help.

Start the bias higher and the gate starts open. This is the page's program on the 30-step test with the line `= 3.0` changed, three runs each, at three learning rates. Guessing scores 12%:

| Forget bias | Kept per step, at first | Rate 0.001 | Rate 0.005 | Rate 0.02 |
| --- | --- | --- | --- | --- |
| 0 | 50% | 15, 9, 13% | 13, 9, 12% | 11, 10, 11% |
| 1 | 73% | 26, 100, 24% | 25, 26, 26% | 9, 11, 11% |
| 3 | 95% | 100, 100, 100% | 100, 100, 100% | 95, 100, 100% |

No learning rate rescues a bias of 0, and a bias of 3 forgives all three. {% include paper.html id="jozefowicz-2015" compact=true %} recommended a bias of 1 after testing thousands of variations, and that is the usual default. If your links are long, go higher: aim for a gate that keeps most of its content over the distance you need. Check your library. Keras adds the 1 for you. PyTorch starts near 0, so open the gates yourself: `lstm.bias_ih_l0.data[H:2 * H] = 3`, where `H` is the hidden size, does it for the first layer.

### What to tune, in order

{% include paper.html id="greff-2015" compact=true %} trained 5,400 LSTMs with random settings and measured what mattered. The learning rate explained most of the variation, and the best one was much the same for small networks and large. That is useful: find it on a small network, then grow. The size of the hidden state came second, with steady but shrinking gains. Momentum hardly mattered.

A common starting point is one or two layers of 128 to 512 units, Adam at 0.001, the gradient clipped to a length of 1, and the forget bias at 1 or more.

### It memorises

Recurrent networks overfit quickly, and ordinary dropout made them worse. Random holes in the memory at every step add up to forgetting. {% include paper.html id="zaremba-2014" compact=true %} found the fix: apply dropout to what flows *upwards*, from input to layer and from layer to layer, and never to what flows *along time*. A later refinement uses the same random holes for the entire sequence.

### It trains slowly, on mixed lengths

Each step waits for the one before, so long sequences cannot be made parallel. Put sequences of similar length in the same batch, or most of the work is spent on padding. And make sure that the loss ignores the padding, and that you read the memory at each sequence's true last step. Reading it after the padding is one of the most common LSTM bugs, and no message warns you. With little padding the results are a bit worse. With a lot of it the network learns nothing ([Networks for Sequences](/ai/pytorch/sequences/) shows both).

## Where it shows up

- **Machine translation, 2016.** Google Translate's first neural system was a stack of eight LSTM layers on each side ([Sequence to Sequence](/ai/neural-networks/sequence-to-sequence/) covers the arrangement).
- **Speech and handwriting.** Phone keyboards, dictation and voice assistants ran on LSTMs through the late 2010s.
- **Time series today.** Sensor streams, demand forecasting and anomaly detection still use GRUs and LSTMs where data is small and steps are cheap.
- **Inside the transformer, as an idea.** The residual stream of [The Transformer](/ai/transformers/transformer-architecture/) is the same additive path, applied across layers instead of across time.

## The papers

Two cards here. Four follow-up papers are cited above.

{% include paper.html id="hochreiter-1997" %}

{% include paper.html id="cho-2014" %}

## Limits

- Still one step at a time: no parallelism across a sequence, so training on long text is slow.
- Long memory becomes possible, not guaranteed. In practice LSTMs use a few hundred steps of context well; an LLM uses hundreds of thousands of tokens.
- Three or four times the weights and computation of a plain cell per step.
- Everything remembered must still fit in one fixed-size state.

## Check yourself

<details class="check">
<summary>Which line of the LSTM lets a gradient survive many steps, and why?</summary>
<p><code>cell = f × cell + i × g</code>. Going back one step along the cell, the blame is multiplied only by <code>f</code>, with no weight matrix and no squashing. With <code>f</code> near 1 it barely shrinks.</p>
</details>

<details class="check">
<summary>The forget gate sits at 0.99 for 100 steps. How much of a stored value remains?</summary>
<p>0.99¹⁰⁰, about 37%. A gate at 0.9 would leave 0.003%. Long memory needs gates very close to 1.</p>
</details>

<details class="check">
<summary>What is a gate?</summary>
<p>A small layer ending in a sigmoid. Its outputs, between 0 and 1, multiply another vector entry by entry, letting each one through fully, partly or not at all.</p>
</details>

<details class="check">
<summary>Why is the forget gate's bias started positive?</summary>
<p>So the gate begins near 1 and the cell keeps what it holds by default. Otherwise early in training the memory leaks away before the network has had a chance to learn that it was useful.</p>
</details>

<details class="check">
<summary>How does a GRU get by with one fewer gate?</summary>
<p>It ties writing to forgetting: <code>h = keep × h + (1 − keep) × candidate</code>. What is not kept is replaced. It also has no separate cell, so it needs no output gate.</p>
</details>

<details class="check">
<summary>Your hand-written backward pass trains, but slowly. What do you run before touching the learning rate?</summary>
<p>A gradient check: nudge individual weights, measure the change in the loss, and compare with the gradient your code computed.</p>
</details>
