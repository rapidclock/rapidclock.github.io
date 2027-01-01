---
title: "Sequence to Sequence"
description: "Recurrent cells are building blocks. Stack them, run them in both directions, and pair an encoder with a decoder to turn one sequence into another. Then measure the bottleneck that led directly to attention."
level: Intermediate
time: 25 min
prereqs:
  - /ai/neural-networks/lstm-and-gru/
next:
  - /ai/transformers/attention/
papers:
  - bengio-2015
  - cho-2014
  - peters-2018
  - schuster-1997
  - sutskever-2014
---

## The problem

A gated cell reading left to right gives you one memory per step. Two everyday tasks need more than that.

**Labelling.** Is "bank" in this sentence a noun or a verb? "Bank with us" and "Bank charges are rising" differ only in the words that come *after*. A left-to-right reader has to decide before it has seen them.

**Translating.** "The black cat" becomes "le chat noir". The output has its own length and its own word order. There is no step-by-step alignment where output word 2 comes from input word 2, so a network that emits one output per input cannot do it.

How do you combine cells to handle both? And when you do, what breaks? The answer to the second question is the reason attention was invented.

## Building the idea

### Step 1: Stack layers

A recurrent layer turns a sequence of inputs into a sequence of hidden states. That output is itself a sequence, so feed it to a second recurrent layer as *its* input.

In the program, six steps of 9 numbers become six steps of 16, then six steps of 16 again. As with the layers of any deep network, the first tends to track local detail and later ones longer-range structure. Several layers on top of each other make a **stacked**, or deep, RNN.

### Step 2: Read in both directions

At word 3, a left-to-right network knows nothing about word 4. If the whole input is available before any answer is due, there is a simple fix: run a second network from right to left, and at each position join the two memories. Each position now has a summary of everything before it *and* everything after. This is a **bidirectional** RNN.

The program shows the difference directly. Change the input at position 4 of a six-step sequence, counting from 0. With one direction, only the outputs at positions 4 and 5 change. With both, every position changes, because the backward network carries the news leftwards.

One restriction follows at once. A bidirectional network cannot write text. While generating, the right-hand side does not exist yet.

### Step 3: Encoder and decoder

For translation, split the job between two networks.

The **encoder** reads the source sentence and produces nothing along the way. Its final memory is a summary of the whole sentence. That summary becomes the starting memory of the **decoder**, which writes the output one item at a time, feeding each item it produces back in as its next input, until it emits an end marker.

The two halves are free to have different lengths, different vocabularies and different word orders. This arrangement is **sequence to sequence**, or seq2seq. In 2014 five networks of this kind, working together and with no linguistic knowledge built in, beat a standard translation system built from years of engineering. One alone did not yet manage it.

### Step 4: Train with a teacher

A decoder's inputs are its own previous outputs. Early in training those outputs are rubbish. If word 1 is wrong, the decoder is asked to continue from a wrong start, and learns little from the attempt.

So during training, cheat. At each step feed the decoder the *correct* previous item, whatever it actually predicted. This is **teacher forcing**. Every step gets a sensible input and a useful lesson.

When the model is used there is no teacher, and each prediction really is fed back in. Taking the single likeliest item each time is **greedy decoding** ([Sampling: Choosing the Next Token](/ai/transformers/sampling/) covers the alternatives).

The teacher's input must be shifted by one: to predict item 3, the decoder is shown items 1 and 2. Get the shift wrong and the decoder is shown the answer it is supposed to predict. The experiment below does exactly that.

### Step 5: Measure the bottleneck

Look again at Step 3. *Everything* the decoder knows about the source passes through one vector of fixed size. A four-word sentence and a forty-word one get the same number of numbers.

Does that matter? Measure it. The program trains an encoder-decoder on the easiest translation there is, copying the source exactly, and counts perfect copies:

| Memory size | Length 4 | Length 8 | Length 12 |
| --- | --- | --- | --- |
| 8 numbers | 89% | 3% | 0% |
| 32 numbers | 94% | 24% | 0% |

Short sequences get through. Long ones do not. Making the memory four times larger moves the cliff a little and does not remove it. The vector is not simply full: the same 32 numbers, trained ten times as long, copy more than 90% at length 8 and 32% to 47% at length 12. What gets harder with every symbol is *learning* to pack the whole sequence into one vector, and to unpack it again.

This is the **bottleneck**, and it showed up in real translation too. One group found in September 2014 that quality fell quickly as sentences got longer. In the same month another group used a much larger network that read its source backwards, and that one held out far longer.

### Step 6: The question that leads to the next section

The encoder computed a memory at *every* position of the source. The decoder is given only the last one, and the rest are thrown away.

What if the decoder could look back at all of them, and at each step choose the ones that matter for the word it is writing now? Then nothing would need to be squeezed through a single vector. That idea is [Attention](/ai/transformers/attention/).

## What people get wrong

- **"A bigger memory vector fixes the bottleneck."** It moves the cliff. Any fixed size is too small for a long enough input.
- **"Bidirectional is simply better."** Only when the whole input exists before an answer is needed. It cannot generate, and it cannot work on a live stream.
- **"The encoder translates and the decoder tidies up."** The encoder only summarises. All of the writing is the decoder's.
- **"Teacher forcing is how the model runs."** It is a training aid. In use, the model continues from its own outputs, mistakes included.
- **"A low training loss means the decoder works."** With the teacher's input off by one position the loss is nearly zero and the model is useless. Always test by decoding without the teacher.
- **"Encoder and decoder are RNN ideas."** The words carried straight over to transformers. BERT is an encoder. GPT is a decoder.

## Try it yourself

{% include viz.html type="seq2seq-bottleneck" %}

Three ways to arrange recurrent networks. Stack shows one layer reading another. Both directions changes one input and marks every state that moves. Encoder-decoder shows a whole sequence being squeezed through one vector, with the copy accuracy of the models the program trains.

1. In Both directions with One direction selected, change the last input: nothing before it moves. Then switch to Both directions.
2. In Encoder-decoder, find the length where copying falls below half, for each memory size.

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
def one_hot(ids: np.ndarray) -> np.ndarray:
    return np.eye(K + 1)[ids]
```

Each symbol goes in as nine numbers: a 1 in its own place and 0 elsewhere. The ninth place belongs to START, which the decoder will need.

```python
rng = np.random.default_rng(0)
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

The test alters the symbol at position 4 and reports which positions' outputs moved. One direction: only positions 4 and 5, the change itself and the one step after it. Both directions: every position. A **bidirectional** RNN cannot be used to generate text, because when generating there is no right-hand side to read yet.

### Build 4: An encoder and a decoder

To turn one sequence into another, such as a sentence into its translation, use two networks. The **encoder** reads the source and its final memory becomes the starting memory of the **decoder**, which writes the output one symbol at a time.

```python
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

Short sequences are copied almost perfectly and long ones almost never, and the larger memory holds out longer. The 24% is the least certain number here: on another processor the same program prints 15% to 25%, and other random starts give 8% to 40%. The fall from left to right is there every time. Twelve symbols out of eight is 36 bits of information, and 32 numbers have room for far more than that. What the network has not learned in 3,000 rounds is to pack them all into one fixed-size vector and to unpack them again. This is the **bottleneck** that attention ([Attention](/ai/transformers/attention/)) was invented to remove.

**Break it on purpose.** Change `dec_in = np.vstack([np.full((1, batch), K), src[:-1]])` to `dec_in = src` and run it again. These lines change:

```text
     8         0%         0%         0%
    32         0%         0%         0%
source [3, 1, 4, 1, 5] -> output [2, 2, 2, 2, 2]
```

The decoder is now fed the very symbol it is supposed to predict. Training loss drops to nearly zero at once, because copying the input is trivial. At use time there is no answer to copy and the model fails completely. An off-by-one in teacher forcing produces a model that looks perfect in training and is useless afterwards; always evaluate by decoding without the teacher.

### Take it further

- Feed the source to the encoder in reverse order (`src[::-1]`) and leave the target alone. Perfect copies at length 8 rise from about a quarter to about a half, because the first symbol the decoder needs is now the last one the encoder read. The 2014 sequence-to-sequence paper used this trick for translation.
- Use the two-layer stack from build 2 as the encoder. Going backward, layer 1 needs the blame for layer 2's *input*, which `gru_back` does not return yet: it is `dzn[:, n:] + (da @ p["W"].T)[:, n:]`. (Averaged over eight starts, perfect copies at length 8 rise from 26% to 60%, through a vector of the same size.)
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

# ---------------------------------------------------------------- the GRU cell from "LSTM and GRU"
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

The first line shows stacking at the level of shapes: six steps, one sequence, the input's nine numbers becoming sixteen in layer 1 and sixteen again in layer 2. The next two lines are the bidirectional test: change the symbol at position 4 (counting from 0) and, reading one way, only positions 4 and 5 move; reading both ways, every position moves.

The table is the bottleneck in numbers. With 8 numbers of memory, the trained model copies 89% of four-symbol sequences perfectly, 3% of eight-symbol ones, and none of twelve. Four times the memory helps, to 94% and 24%, but at twelve symbols it still copies none. The last line is the model with 32 numbers getting a short sequence exactly right. However big the vector, a long enough input will not fit, and the next section's idea, attention, removes the need to squeeze everything into one vector.

## Training it in practice

### Good training loss, poor output

In training, the decoder always sees the *right* previous symbol. In use it sees its own. One mistake puts it in a situation it never met in training, which makes the next mistake more likely. This gap is called **exposure bias**. Here is the page's 32-number network on new sequences, marked both ways. One training is partly luck, so these are averages of eight:

| Length | Symbols right, with a teacher | Symbols right, alone | Last symbol, with a teacher | Last symbol, alone |
| --- | --- | --- | --- | --- |
| 4 | 99% | 97% | 100% | 97% |
| 8 | 86% | 69% | 86% | 46% |
| 12 | 68% | 47% | 51% | 15% |

The training loss only ever sees the "with a teacher" columns. So the first rule is to **measure what you will use**: decode freely on validation data, score the results, and choose when to stop by that score.

Can you train the gap away? {% include paper.html id="bengio-2015" compact=true %} proposed feeding the decoder its own output some of the time, more often as training goes on. It helped in their tests, and feeding it its own output *always*, from the start, failed badly. In practice most systems keep plain teacher forcing. With more data and a better model there are fewer mistakes to begin with, and searching over several candidate outputs hides some of the rest.

### A trick that costs one line

Feed the source to the encoder *backwards*. In the program, use `src[::-1]` in the two places where the encoder reads. Averages of eight trainings again:

| Whole sequences copied perfectly | Length 4 | Length 8 | Length 12 |
| --- | --- | --- | --- |
| Forwards | 95% | 26% | 0% |
| Backwards | 100% | 63% | 3% |

The original translation paper did this, and its authors were surprised by how much it helped. Forwards, the first symbol is read first and needed first, with the whole sequence in between. Backwards, it is the last thing read and the first thing written. The *average* distance has not changed. But some links are now very short, training gets hold of those, and works outwards from there. If learning does not start, look for a way to give it something easy first.

The trick also tells you what is wrong with the design. If the order of reading matters this much, the single vector is the problem. Attention removes it.

### It stops too early, or never

The end of a sequence is a symbol like any other, and the model must learn to produce it. If outputs run on for ever, check that the end marker is really in the training targets and that the loss counts it. If they stop too early, remember that a search that multiplies probabilities prefers short answers. Divide the score by the length.

## Where it shows up

- **Machine translation, 2014 to 2017.** Google's 2016 production system was an encoder-decoder of stacked LSTMs, with a bidirectional first encoder layer and attention.
- **Speech recognition and tagging.** Bidirectional LSTMs labelled sounds and words wherever the whole input was available before an answer was needed.
- **The transformer's vocabulary.** "Encoder", "decoder", teacher forcing and greedy decoding all carry over unchanged to [The Transformer](/ai/transformers/transformer-architecture/) and [Sampling: Choosing the Next Token](/ai/transformers/sampling/). BERT is an encoder, GPT is a decoder.

## The papers

The encoder-decoder made of two recurrent networks first appeared a few months before the first paper below, in {% include paper.html id="cho-2014" compact=true %}. The second paper's line of work led to ELMo ({% include paper.html id="peters-2018" compact=true %}) and from there to BERT.

{% include paper.html id="sutskever-2014" %}

{% include paper.html id="schuster-1997" %}

## Limits

- One fixed-size vector between encoder and decoder limits what can be carried across, as measured above.
- Teacher forcing means the model never practises recovering from its own mistakes, so errors can compound at use time. This gap between training and use is called **exposure bias**.
- Bidirectional networks need the full input first, so they cannot stream or generate.
- Still sequential, still slow to train.

## Check yourself

<details class="check">
<summary>Why can a bidirectional RNN label words but not write a story?</summary>
<p>Labelling has the whole sentence available, so a right-to-left pass has something to read. When writing, the words to the right have not been produced yet.</p>
</details>

<details class="check">
<summary>In encoder-decoder translation, what limits quality on long inputs?</summary>
<p>The whole source must fit in one fixed-size vector, the encoder's final memory. The longer the input, the more is lost.</p>
</details>

<details class="check">
<summary>What is teacher forcing, and what goes wrong if the decoder input is not shifted by one position?</summary>
<p>Feeding the decoder the correct previous item during training, whatever it predicted. Without the shift it is fed the very item it must predict, learns to copy its input, and fails when no answer is supplied.</p>
</details>

<details class="check">
<summary>Raising the memory from 8 to 32 numbers helped at length 8 and not at 12. What does that tell you?</summary>
<p>A bigger vector moves the cliff and does not remove it. Longer training moves it too, so the 32 numbers were not full. Every further symbol makes it harder to learn to pack everything into one place and to unpack it again. The design needs changing, not the size.</p>
</details>

<details class="check">
<summary>The encoder computes a memory at every source position. How many of them does the decoder get to use, and what does that suggest?</summary>
<p>One, the last. The others are discarded. Letting the decoder consult all of them, choosing what is relevant at each step, removes the bottleneck. That is attention.</p>
</details>
