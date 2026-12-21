---
title: "Sequence to Sequence"
description: "Recurrent cells are building blocks. Stack them, run them in both directions, and pair an encoder with a decoder to turn one sequence into another. Then measure the bottleneck that led directly to attention."
level: Intermediate
time: 20 min
prereqs:
  - /ai/neural-networks/lstm-and-gru/
next:
  - /ai/transformers/attention/
papers:
  - cho-2014
  - peters-2018
  - schuster-1997
  - sutskever-2014
---

## The problem

One recurrent cell reading left to right gives one memory per step. Real tasks ask for more. Labelling each word of a sentence needs the words on both sides. Translation needs an output of a different length from the input, in a different order. How are cells combined to do that, and what breaks?

## Building the idea

### Step 1: Stack layers

Feed the sequence of hidden states from one recurrent layer into a second as its input sequence. In the program, six steps of 9 numbers become six steps of 16, then six steps of 16 again. Lower layers tend to track short-range detail and higher layers longer structure. Several layers on top of each other are called a **stacked** (or deep) RNN.

### Step 2: Read in both directions

At word 3, a left-to-right network knows nothing about word 4. When the whole input is available up front, run a second network right to left and join the two memories at each position. The result is a **bidirectional** RNN. The program shows the difference directly: change the input at position 4 and, with one direction, only the outputs at positions 4 and 5 move; with both, every position moves. A bidirectional network cannot generate text, because while generating there is no right-hand side to read yet.

### Step 3: Encoder and decoder

To turn one sequence into another, use two networks. The **encoder** reads the source, and its final memory becomes the starting memory of the **decoder**, which writes the output one item at a time, feeding each output back in as its next input. This arrangement is **sequence to sequence** (seq2seq). In 2014 it matched the best hand-built translation systems.

### Step 4: Train with a teacher

During training the decoder's input at each step is the correct previous item, whatever the decoder itself just predicted. That is **teacher forcing**. It keeps early mistakes from derailing the rest of the sequence while the model is still poor. When the model is used there is no teacher, so each prediction is fed back in; taking the single likeliest item each time is **greedy decoding** ([Sampling: Choosing the Next Token](/ai/transformers/sampling/) covers the alternatives).

### Step 5: Measure the bottleneck

The program trains an encoder-decoder on the simplest possible translation, reproducing the source, and counts perfect copies:

| Memory size | Length 4 | Length 8 | Length 12 |
| --- | --- | --- | --- |
| 8 numbers | 89% | 3% | 0% |
| 32 numbers | 94% | 24% | 0% |

Short sequences come through and long ones do not, and a larger memory only moves the cliff. The whole source, however long, has to fit through one fixed-size vector, and the decoder sees nothing else. This is the **bottleneck**.

### Step 6: The question that leads to the next section

What if the decoder could look back at every encoder state, and choose which ones matter for the item it is producing now? That is attention ([Attention](/ai/transformers/attention/)).

## The papers

{% include paper.html id="sutskever-2014" %}

**The idea.** One four-layer LSTM encodes the input into a vector, another decodes the output from it. No hand-built linguistic pipeline. A detail that helped: feeding the source sentence in reverse, which shortens the distance between matching words.

**What to read.** Sections 1 to 3; it is eight pages.

**What it changed.** It showed a single neural network could do translation end to end, and it exposed the fixed-vector bottleneck that attention then removed. The encoder-decoder arrangement itself appeared a few months earlier in {% include paper.html id="cho-2014" compact=true %}.

{% include paper.html id="schuster-1997" %}

**The problem they had.** In speech recognition, the sounds that follow help identify the sound being heard, and a one-way network cannot use them.

**The idea.** Two networks, one per direction, with their states joined.

**What to read.** Sections I and II.

**What it changed.** Bidirectional LSTMs became the standard encoder for any task where the full input is known. The line continues to ELMo ({% include paper.html id="peters-2018" compact=true %}), which pre-trained stacked bidirectional LSTMs on plain text to get word vectors that depend on context, and from there to BERT ([GPT-1, GPT-2, GPT-3](/ai/llms/gpt-1-2-3/)).

## Try it yourself

TODO-TRY seq2seq-bottleneck

<!--SPEC
Stage 720×380, three stepped modes.

- **Stack mode.** Two rows of state boxes above the input. Frames compute the bottom row left to right, then the top row from it.
- **Both directions mode.** Two rows, one filled left to right and one right to left, joined at each position. Clicking an input (or choosing it in a field) changes it and highlights every output that moves, with a switch for one direction or both. The module runs a small seeded RNN in JavaScript so the highlights are computed, not drawn.
- **Encoder-decoder mode.** Encoder states on the left funnel into one highlighted vector, drawn narrow; the decoder unrolls to the right from it. Fields: source length (2 to 12), memory size (8 or 32). A panel shows the share of sequences copied perfectly at that length and size, read from `assets/data/n8_copy.json`, which `scripts/export_n8_copy.py` produces by calling the page program's `train` and `translate` for every length. Caption on long inputs: "Twelve items, one vector. The decoder has no other view of the source."

Things to try: in both-directions mode change the last input with one direction selected and see that nothing moves; in encoder-decoder mode find the length where copying falls below half for each memory size. SPEC-->

## Getting the data ready

- **Training data is pairs.** Each example is a source sequence and the target it should produce. For translation, a collection of sentences with their translations is called a **parallel corpus**; its size and quality limit the system.
- **Add markers.** A START symbol tells the decoder to begin and an END symbol lets it say it has finished. The program adds START; a real system needs both.
- **Shift the target by one for teacher forcing.** The decoder's input is the target moved one step right behind START. The deliberate bug in this page's walkthrough shows what an off-by-one here does.
- **Pad and mask** both sides, and batch pairs of similar length ([LSTM and GRU](/ai/neural-networks/lstm-and-gru/)).
- **Filter bad pairs**: targets that are empty, in the wrong language, or wildly different in length from their source are usually alignment mistakes.

## Build it by hand

**What you will have at the end.** Recurrent cells combined three ways: stacked in layers, run in both directions, and as an encoder-decoder pair, trained by hand, that copies a sequence through a single vector and shows where that design breaks.

**Before you start.** [LSTM and GRU](/ai/neural-networks/lstm-and-gru/) (the GRU cell and its backward pass).

### Build 1: The GRU cell, reused

```python
Params = dict[str, np.ndarray]
K = 8                                                  # symbols 0..7; id 8 is the START signal

def sigmoid(a: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-a))
```

```python
def gru_init(n_in: int, n_hid: int, rng: np.random.Generator) -> Params:
    limit = 1 / np.sqrt(n_hid)
    w = lambda rows, cols: rng.uniform(-limit, limit, (rows, cols))
    b = np.zeros(2 * n_hid)
    b[:n_hid] = 1.0                                    # keep gate starts fairly open
    return {"W": w(n_hid + n_in, 2 * n_hid), "b": b, "Wn": w(n_hid + n_in, n_hid), "bn": np.zeros(n_hid)}

def gru_step(p: Params, x: np.ndarray, h: np.ndarray) -> tuple[np.ndarray, tuple]:
    n = h.shape[1]
    z = np.hstack([h, x])
    a = sigmoid(z @ p["W"] + p["b"])
    keep, reset = a[:, :n], a[:, n:]
    zn = np.hstack([reset * h, x])
    cand = np.tanh(zn @ p["Wn"] + p["bn"])
    return keep * h + (1 - keep) * cand, (z, zn, h, keep, reset, cand)

def gru_back(p: Params, cache: tuple, dh: np.ndarray) -> tuple[np.ndarray, Params]:
    z, zn, h, keep, reset, cand = cache
    n = h.shape[1]
    d_cand = dh * (1 - keep) * (1 - cand ** 2)
    dzn = d_cand @ p["Wn"].T
    da = np.hstack([dh * (h - cand) * keep * (1 - keep), dzn[:, :n] * h * reset * (1 - reset)])
    dh_prev = dh * keep + dzn[:, :n] * reset + (da @ p["W"].T)[:, :n]
    return dh_prev, {"W": z.T @ da, "b": da.sum(0), "Wn": zn.T @ d_cand, "bn": d_cand.sum(0)}

def run(p: Params, xs: np.ndarray, h: np.ndarray) -> np.ndarray:
    """Feed a whole sequence (steps, batch, n_in); return the memory after every step."""
    states = []
    for x in xs:
        h, _ = gru_step(p, x, h)
        states.append(h)
    return np.stack(states)
```

The cell from [LSTM and GRU](/ai/neural-networks/lstm-and-gru/) with the state passed directly. `run` feeds a whole sequence through and returns the memory after every step, shape `(steps, batch, hidden)`.

### Build 2: Stack two layers

```python
xs = one_hot(rng.integers(0, K, (6, 1)))           # one sequence of 6 symbols

# 1. Stacked: the second layer reads the first layer's memories, not the raw input.
layer1, layer2 = gru_init(K + 1, 16, rng), gru_init(16, 16, rng)
low = run(layer1, xs, np.zeros((1, 16)))
high = run(layer2, low, np.zeros((1, 16)))
print("stacked: input", xs.shape, "-> layer 1", low.shape, "-> layer 2", high.shape)
```

The second layer's input at each step is the first layer's memory at that step. Lower layers tend to track short-range detail and higher layers longer-range structure. Networks with several such layers are called **stacked** or deep RNNs.

### Build 3: Read in both directions

A network reading left to right knows nothing, at word 3, about word 4. For tasks where the whole input is available up front, such as labelling each word of a sentence, run a second network from right to left and join the two memories.

```python
# 2. Bidirectional: one network reads left to right, another right to left; glue the two.
back = gru_init(K + 1, 16, rng)

def both_ways(seq: np.ndarray) -> np.ndarray:
    forward = run(layer1, seq, np.zeros((1, 16)))
    backward = run(back, seq[::-1], np.zeros((1, 16)))[::-1]
    return np.concatenate([forward, backward], axis=2)

changed = xs.copy()
changed[4] = one_hot(np.array([(xs[4].argmax() + 1) % K]))   # alter the symbol at position 4
moved_one_way = np.abs(run(layer1, changed, np.zeros((1, 16))) - low).max(axis=(1, 2)) > 1e-9
moved_both = np.abs(both_ways(changed) - both_ways(xs)).max(axis=(1, 2)) > 1e-9
print("change position 4; positions whose output moves, one direction: ", np.flatnonzero(moved_one_way).tolist())
print("change position 4; positions whose output moves, both directions:", np.flatnonzero(moved_both).tolist())
```

The test alters the symbol at position 4 and reports which positions' outputs moved. One direction: only positions 4 and 5, the ones that come after the change. Both directions: every position. A **bidirectional** RNN cannot be used to generate text, because when generating there is no right-hand side to read yet.

### Build 4: An encoder and a decoder

To turn one sequence into another, such as a sentence into its translation, use two networks. The **encoder** reads the source and its final memory becomes the starting memory of the **decoder**, which writes the output one symbol at a time.

```python
def one_hot(ids: np.ndarray) -> np.ndarray:
    return np.eye(K + 1)[ids]

def init_model(n_hid: int, rng: np.random.Generator) -> dict[str, Params]:
    return {"enc": gru_init(K + 1, n_hid, rng), "dec": gru_init(K + 1, n_hid, rng),
            "out": {"W": rng.normal(0, 0.1, (n_hid, K))}}
```

`K` is a ninth symbol, START, fed to the decoder to tell it to begin.

### Build 5: Forward and backward through both networks

```python
def loss_and_grads(model: dict[str, Params], src: np.ndarray):
    """src: (steps, batch) symbol ids. The decoder must reproduce src."""
    steps, batch = src.shape
    n_hid = model["out"]["W"].shape[0]
    h, enc_caches = np.zeros((batch, n_hid)), []
    for x in one_hot(src):                             # encoder: read the source
        h, cache = gru_step(model["enc"], x, h)
        enc_caches.append(cache)
    # h is now the only thing the decoder knows about the source.
    dec_in = np.vstack([np.full((1, batch), K), src[:-1]])   # teacher forcing: START, then the right answers
    dec_caches, states, d_logits, loss = [], [], [], 0.0
    for x, target in zip(one_hot(dec_in), src):        # decoder: write it out again
        h, cache = gru_step(model["dec"], x, h)
        dec_caches.append(cache)
        states.append(h)
        logits = h @ model["out"]["W"]
        prob = np.exp(logits - logits.max(1, keepdims=True))
        prob /= prob.sum(1, keepdims=True)
        loss -= np.mean(np.log(prob[np.arange(batch), target] + 1e-9)) / steps
        prob[np.arange(batch), target] -= 1            # softmax minus one-hot
        d_logits.append(prob / (batch * steps))
    grads = {name: {k: np.zeros_like(v) for k, v in p.items()} for name, p in model.items()}
    dh = np.zeros((batch, n_hid))
    for cache, state, d in zip(reversed(dec_caches), reversed(states), reversed(d_logits)):
        grads["out"]["W"] += state.T @ d
        dh, g = gru_back(model["dec"], cache, dh + d @ model["out"]["W"].T)
        for k in g:
            grads["dec"][k] += g[k]
    for cache in reversed(enc_caches):                 # the blame crosses the bridge into the encoder
        dh, g = gru_back(model["enc"], cache, dh)
        for k in g:
            grads["enc"][k] += g[k]
    return loss, grads
```

The task here is the simplest possible translation: reproduce the source. After the encoder loop, `h` is the only thing the decoder will ever know about the source. During training the decoder's input at each step is the correct previous symbol, whatever the decoder itself predicted; that is **teacher forcing**, and `dec_in` builds it by shifting the target one place to the right behind a START. The backward pass runs through the decoder's steps in reverse, then carries the remaining blame across the bridge into the encoder: the encoder is trained purely by how useful its final memory was to the decoder.

### Build 6: Decode without a teacher

```python
def translate(model: dict[str, Params], src: np.ndarray) -> np.ndarray:
    """No teacher now: the decoder is fed its own previous output."""
    steps, batch = src.shape
    h = run(model["enc"], one_hot(src), np.zeros((batch, model["out"]["W"].shape[0])))[-1]
    token, out = np.full(batch, K), []
    for _ in range(steps):
        h, _ = gru_step(model["dec"], one_hot(token), h)
        token = (h @ model["out"]["W"]).argmax(1)
        out.append(token)
    return np.stack(out)
```

At use time there are no correct answers to feed in, so each predicted symbol becomes the next input. Taking the single likeliest symbol each time is **greedy decoding**.

### Build 7: Train, and test at three lengths

```python
def train(n_hid: int, rng: np.random.Generator, iterations: int = 3000) -> dict[str, Params]:
    model = init_model(n_hid, rng)
    learned = [w for p in model.values() for w in p.values()]
    m, v = [np.zeros_like(w) for w in learned], [np.zeros_like(w) for w in learned]
    for t in range(1, iterations + 1):
        src = rng.integers(0, K, (rng.integers(2, 13), 32))   # a batch of one random length, 2 to 12
        _, grads = loss_and_grads(model, src)
        for j, g in enumerate(g for p in grads.values() for g in p.values()):
            g = np.clip(g, -1, 1)
            m[j] = 0.9 * m[j] + 0.1 * g
            v[j] = 0.999 * v[j] + 0.001 * g ** 2
            learned[j] -= 0.005 * (m[j] / (1 - 0.9 ** t)) / (np.sqrt(v[j] / (1 - 0.999 ** t)) + 1e-8)
    return model
```

```python
# 3. Encoder-decoder: copy a sequence through one vector, for two vector sizes.
print("copying a sequence through one vector: share of sequences copied perfectly")
print("memory   length 4   length 8   length 12")
for n_hid in (8, 32):
    model = train(n_hid, rng)
    scores = []
    for length in (4, 8, 12):
        src = rng.integers(0, K, (length, 500))
        scores.append(np.mean((translate(model, src) == src).all(axis=0)))
    print(f"{n_hid:6d}   " + "   ".join(f"{s:8.0%}" for s in scores))
src = np.array([[3], [1], [4], [1], [5]])
print("source", src[:, 0].tolist(), "-> output", translate(model, src)[:, 0].tolist())
```

Each model trains on random sequences of 2 to 12 symbols, then is asked to copy 500 fresh sequences of length 4, 8 and 12.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
stacked: input (6, 1, 9) -> layer 1 (6, 1, 16) -> layer 2 (6, 1, 16)
change position 4; positions whose output moves, one direction:  [4, 5]
change position 4; positions whose output moves, both directions: [0, 1, 2, 3, 4, 5]
copying a sequence through one vector: share of sequences copied perfectly
memory   length 4   length 8   length 12
     8        89%         3%         0%
    32        94%        24%         0%
source [3, 1, 4, 1, 5] -> output [3, 1, 4, 1, 5]
```

Short sequences are copied almost perfectly and long ones almost never, and the larger memory holds out longer. Twelve symbols out of eight is 36 bits of information, and all of it has to fit through one fixed-size vector. This is the **bottleneck** that attention ([Attention](/ai/transformers/attention/)) was invented to remove.

**Break it on purpose.** Change `dec_in = np.vstack([np.full((1, batch), K), src[:-1]])` to `dec_in = src` and run it again. These lines change:

```text
     8         0%         0%         0%
    32         0%         0%         0%
source [3, 1, 4, 1, 5] -> output [2, 2, 2, 2, 2]
```

The decoder is now fed the very symbol it is supposed to predict. Training loss drops to nearly zero at once, because copying the input is trivial. At use time there is no answer to copy and the model fails completely. An off-by-one in teacher forcing produces a model that looks perfect in training and is useless afterwards; always evaluate by decoding without the teacher.

### Take it further

- Feed the source to the encoder in reverse order (`src[::-1]`) and leave the target alone. Perfect copies at length 8 rise from about a quarter to about three quarters, because the first symbol the decoder needs is now the last one the encoder read. The 2014 sequence-to-sequence paper used this trick for translation.
- Use the two-layer stack from build 2 as the encoder.
- Give the decoder access to every encoder state, not just the last, weighted by how relevant each is to the current step. You will have invented attention; [Attention](/ai/transformers/attention/) builds it.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
stacked(inputs):
    states_1 = run(layer_1, inputs)
    states_2 = run(layer_2, states_1)          # layer 2 reads layer 1's memories
    return states_2

bidirectional(inputs):
    forward  = run(cell_a, inputs)
    backward = reverse(run(cell_b, reverse(inputs)))
    return join(forward, backward) at each position

translate(source):
    state = final state of run(encoder, source)   # everything squeezed into one vector
    item = START
    until item is END:
        state = decoder_step(item, state)
        item = likeliest next item given state
        emit item
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Recurrent networks in combination: stacked, bidirectional, and an encoder-decoder
trained by hand to copy a sequence through one fixed-size vector."""
import numpy as np

Params = dict[str, np.ndarray]
K = 8                                                  # symbols 0..7; id 8 is the START signal

def sigmoid(a: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-a))

# ---------------------------------------------------------------- the GRU cell from N7
def gru_init(n_in: int, n_hid: int, rng: np.random.Generator) -> Params:
    limit = 1 / np.sqrt(n_hid)
    w = lambda rows, cols: rng.uniform(-limit, limit, (rows, cols))
    b = np.zeros(2 * n_hid)
    b[:n_hid] = 1.0                                    # keep gate starts fairly open
    return {"W": w(n_hid + n_in, 2 * n_hid), "b": b, "Wn": w(n_hid + n_in, n_hid), "bn": np.zeros(n_hid)}

def gru_step(p: Params, x: np.ndarray, h: np.ndarray) -> tuple[np.ndarray, tuple]:
    n = h.shape[1]
    z = np.hstack([h, x])
    a = sigmoid(z @ p["W"] + p["b"])
    keep, reset = a[:, :n], a[:, n:]
    zn = np.hstack([reset * h, x])
    cand = np.tanh(zn @ p["Wn"] + p["bn"])
    return keep * h + (1 - keep) * cand, (z, zn, h, keep, reset, cand)

def gru_back(p: Params, cache: tuple, dh: np.ndarray) -> tuple[np.ndarray, Params]:
    z, zn, h, keep, reset, cand = cache
    n = h.shape[1]
    d_cand = dh * (1 - keep) * (1 - cand ** 2)
    dzn = d_cand @ p["Wn"].T
    da = np.hstack([dh * (h - cand) * keep * (1 - keep), dzn[:, :n] * h * reset * (1 - reset)])
    dh_prev = dh * keep + dzn[:, :n] * reset + (da @ p["W"].T)[:, :n]
    return dh_prev, {"W": z.T @ da, "b": da.sum(0), "Wn": zn.T @ d_cand, "bn": d_cand.sum(0)}

def run(p: Params, xs: np.ndarray, h: np.ndarray) -> np.ndarray:
    """Feed a whole sequence (steps, batch, n_in); return the memory after every step."""
    states = []
    for x in xs:
        h, _ = gru_step(p, x, h)
        states.append(h)
    return np.stack(states)

# ---------------------------------------------------------------- encoder-decoder
def one_hot(ids: np.ndarray) -> np.ndarray:
    return np.eye(K + 1)[ids]

def init_model(n_hid: int, rng: np.random.Generator) -> dict[str, Params]:
    return {"enc": gru_init(K + 1, n_hid, rng), "dec": gru_init(K + 1, n_hid, rng),
            "out": {"W": rng.normal(0, 0.1, (n_hid, K))}}

def loss_and_grads(model: dict[str, Params], src: np.ndarray):
    """src: (steps, batch) symbol ids. The decoder must reproduce src."""
    steps, batch = src.shape
    n_hid = model["out"]["W"].shape[0]
    h, enc_caches = np.zeros((batch, n_hid)), []
    for x in one_hot(src):                             # encoder: read the source
        h, cache = gru_step(model["enc"], x, h)
        enc_caches.append(cache)
    # h is now the only thing the decoder knows about the source.
    dec_in = np.vstack([np.full((1, batch), K), src[:-1]])   # teacher forcing: START, then the right answers
    dec_caches, states, d_logits, loss = [], [], [], 0.0
    for x, target in zip(one_hot(dec_in), src):        # decoder: write it out again
        h, cache = gru_step(model["dec"], x, h)
        dec_caches.append(cache)
        states.append(h)
        logits = h @ model["out"]["W"]
        prob = np.exp(logits - logits.max(1, keepdims=True))
        prob /= prob.sum(1, keepdims=True)
        loss -= np.mean(np.log(prob[np.arange(batch), target] + 1e-9)) / steps
        prob[np.arange(batch), target] -= 1            # softmax minus one-hot
        d_logits.append(prob / (batch * steps))
    grads = {name: {k: np.zeros_like(v) for k, v in p.items()} for name, p in model.items()}
    dh = np.zeros((batch, n_hid))
    for cache, state, d in zip(reversed(dec_caches), reversed(states), reversed(d_logits)):
        grads["out"]["W"] += state.T @ d
        dh, g = gru_back(model["dec"], cache, dh + d @ model["out"]["W"].T)
        for k in g:
            grads["dec"][k] += g[k]
    for cache in reversed(enc_caches):                 # the blame crosses the bridge into the encoder
        dh, g = gru_back(model["enc"], cache, dh)
        for k in g:
            grads["enc"][k] += g[k]
    return loss, grads

def translate(model: dict[str, Params], src: np.ndarray) -> np.ndarray:
    """No teacher now: the decoder is fed its own previous output."""
    steps, batch = src.shape
    h = run(model["enc"], one_hot(src), np.zeros((batch, model["out"]["W"].shape[0])))[-1]
    token, out = np.full(batch, K), []
    for _ in range(steps):
        h, _ = gru_step(model["dec"], one_hot(token), h)
        token = (h @ model["out"]["W"]).argmax(1)
        out.append(token)
    return np.stack(out)

def train(n_hid: int, rng: np.random.Generator, iterations: int = 3000) -> dict[str, Params]:
    model = init_model(n_hid, rng)
    learned = [w for p in model.values() for w in p.values()]
    m, v = [np.zeros_like(w) for w in learned], [np.zeros_like(w) for w in learned]
    for t in range(1, iterations + 1):
        src = rng.integers(0, K, (rng.integers(2, 13), 32))   # a batch of one random length, 2 to 12
        _, grads = loss_and_grads(model, src)
        for j, g in enumerate(g for p in grads.values() for g in p.values()):
            g = np.clip(g, -1, 1)
            m[j] = 0.9 * m[j] + 0.1 * g
            v[j] = 0.999 * v[j] + 0.001 * g ** 2
            learned[j] -= 0.005 * (m[j] / (1 - 0.9 ** t)) / (np.sqrt(v[j] / (1 - 0.999 ** t)) + 1e-8)
    return model

def main() -> None:
    rng = np.random.default_rng(0)
    xs = one_hot(rng.integers(0, K, (6, 1)))           # one sequence of 6 symbols

    # 1. Stacked: the second layer reads the first layer's memories, not the raw input.
    layer1, layer2 = gru_init(K + 1, 16, rng), gru_init(16, 16, rng)
    low = run(layer1, xs, np.zeros((1, 16)))
    high = run(layer2, low, np.zeros((1, 16)))
    print("stacked: input", xs.shape, "-> layer 1", low.shape, "-> layer 2", high.shape)

    # 2. Bidirectional: one network reads left to right, another right to left; glue the two.
    back = gru_init(K + 1, 16, rng)

    def both_ways(seq: np.ndarray) -> np.ndarray:
        forward = run(layer1, seq, np.zeros((1, 16)))
        backward = run(back, seq[::-1], np.zeros((1, 16)))[::-1]
        return np.concatenate([forward, backward], axis=2)

    changed = xs.copy()
    changed[4] = one_hot(np.array([(xs[4].argmax() + 1) % K]))   # alter the symbol at position 4
    moved_one_way = np.abs(run(layer1, changed, np.zeros((1, 16))) - low).max(axis=(1, 2)) > 1e-9
    moved_both = np.abs(both_ways(changed) - both_ways(xs)).max(axis=(1, 2)) > 1e-9
    print("change position 4; positions whose output moves, one direction: ", np.flatnonzero(moved_one_way).tolist())
    print("change position 4; positions whose output moves, both directions:", np.flatnonzero(moved_both).tolist())

    # 3. Encoder-decoder: copy a sequence through one vector, for two vector sizes.
    print("copying a sequence through one vector: share of sequences copied perfectly")
    print("memory   length 4   length 8   length 12")
    for n_hid in (8, 32):
        model = train(n_hid, rng)
        scores = []
        for length in (4, 8, 12):
            src = rng.integers(0, K, (length, 500))
            scores.append(np.mean((translate(model, src) == src).all(axis=0)))
        print(f"{n_hid:6d}   " + "   ".join(f"{s:8.0%}" for s in scores))
    src = np.array([[3], [1], [4], [1], [5]])
    print("source", src[:, 0].tolist(), "-> output", translate(model, src)[:, 0].tolist())

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
stacked: input (6, 1, 9) -> layer 1 (6, 1, 16) -> layer 2 (6, 1, 16)
change position 4; positions whose output moves, one direction:  [4, 5]
change position 4; positions whose output moves, both directions: [0, 1, 2, 3, 4, 5]
copying a sequence through one vector: share of sequences copied perfectly
memory   length 4   length 8   length 12
     8        89%         3%         0%
    32        94%        24%         0%
source [3, 1, 4, 1, 5] -> output [3, 1, 4, 1, 5]
```

TODO-INCODE

<!--INCODE
`n8_seq2seq.py` reuses [LSTM and GRU](/ai/neural-networks/lstm-and-gru/)'s GRU cell. It prints the shapes through a
two-layer stack, runs the change-one-position test in one and both
directions, then trains two encoder-decoder models and tests them at three
lengths. It takes about eight seconds.
INCODE-->

## Where it shows up

- **Machine translation, 2014 to 2017.** Google's 2016 production system was an encoder-decoder of stacked LSTMs, with a bidirectional first encoder layer and attention.
- **Speech recognition and tagging.** Bidirectional LSTMs labelled sounds and words wherever the whole input was available before an answer was needed.
- **The transformer's vocabulary.** "Encoder", "decoder", teacher forcing and greedy decoding all carry over unchanged to [The Transformer](/ai/transformers/transformer-architecture/) and [Sampling: Choosing the Next Token](/ai/transformers/sampling/). BERT is an encoder, GPT is a decoder.

## Limits

- One fixed-size vector between encoder and decoder limits what can be carried across, as measured above.
- Teacher forcing means the model never practises recovering from its own mistakes, so errors can compound at use time. This gap between training and use is called **exposure bias**.
- Bidirectional networks need the full input first, so they cannot stream or generate.
- Still sequential, still slow to train.

## Check yourself

<details class="check">
<summary>Why can a bidirectional RNN label words but not write a story?</summary>
<p>Labelling has the whole sentence available. Writing has no right-hand context to read yet.</p>
</details>

<details class="check">
<summary>In encoder-decoder translation, what limits quality on long inputs?</summary>
<p>The entire source must be compressed into one fixed-size vector.</p>
</details>

<details class="check">
<summary>What is teacher forcing, and what goes wrong if the decoder input is not shifted by one position?</summary>
<p>The decoder is fed the correct previous item during training. Unshifted, it is fed the very item it must predict, so training looks perfect and the model is useless.</p>
</details>

<details class="check">
<summary>Raising the memory from 8 to 32 numbers helped at length 8 and not at 12. What does that tell you?</summary>
<p>A bigger vector moves the limit without removing it; the design needs a way to look back at the source.</p>
</details>
