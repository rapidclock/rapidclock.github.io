---
title: "The Transformer"
description: "Attention plus five supporting parts makes the architecture that runs modern AI. Walk a sentence through one block, see why each part is there, and count the parameters."
level: Intermediate
time: 25 min
prereqs:
  - /ai/transformers/attention/
  - /ai/neural-networks/backpropagation/
next:
  - /ai/transformers/build-a-gpt/
  - /ai/llms/gpt-1-2-3/
  - /ai/frontier/modern-transformer-stack/
  - /ai/frontier/mixture-of-experts/
  - /ai/frontier/multimodal-models/
  - /ai/frontier/interpretability-and-safety/
papers:
  - vaswani-2017
---

## The problem

Attention lets tokens exchange information. A model needs more: a sense of word order, the ability to look for several kinds of relationship at once, some computation on each token after it has gathered context, and a way to stack dozens of layers without training falling apart. The 2017 transformer is a specific, simple answer to each of these.

## Building the idea

### Step 1: The residual stream

Picture each token as a lane on a motorway. The token's vector enters at the bottom (its embedding) and travels up through the layers. Each layer *reads* from the lane and *adds* something back: `x = x + layer(x)`. Nothing is ever overwritten. This is the residual connection from ResNet ([Convolutional Networks](/ai/neural-networks/convolutional-networks/)), and it is why 100-layer transformers train. The running vector is called the **residual stream**.

### Step 2: Tell it where each token is

Add a **position** vector to each token's embedding before the first layer, so "dog bites man" and "man bites dog" differ. The original paper used fixed sine and cosine waves of different frequencies; GPT-1 to GPT-3 learned one vector per position. (Modern models rotate the queries and keys instead: [The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/).) The program shows the effect: without positions, swapping two input tokens leaves the last position's output unchanged; with positions, it changes.

### Step 3: Several heads

One attention operation can track one kind of relationship. So run several in parallel, each with its own smaller query, key and value matrices: **multi-head attention**. One head may follow subject-verb links, another the previous token, another matching quotes. The heads' outputs are concatenated and mixed by one more matrix. The total cost is about the same as one big head.

### Step 4: Let each token think

After attention, every token passes *separately* through a small two-layer network ([From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/)): widen to four times the size, apply a non-linearity, narrow back. This **feed-forward** or MLP block holds about two thirds of a transformer's parameters and is where much of its factual knowledge appears to be stored. A useful summary: **attention moves information between tokens; the MLP processes it within a token**.

### Step 5: Keep the numbers tame

Before each sub-layer, **layer normalisation** rescales each token's vector to zero mean and unit spread ([Training in Practice](/ai/neural-networks/training-in-practice/)). It keeps activations in a workable range through many layers.

### Step 6: One block, then many

A **block** is: normalise, attend, add; normalise, MLP, add. A transformer is N identical blocks stacked (12 in GPT-2 small, 96 in GPT-3). Input and output have the same shape, so blocks stack like bricks.

### Step 7: Read off the prediction

After the last block, normalise once more and multiply by the **unembedding** matrix to get one score (logit) per vocabulary token, then softmax. The output at position *i* is the prediction for token *i + 1*. One forward pass over a 1,000-token text yields 1,000 predictions, and so 1,000 training examples, at once. That parallelism over positions is what RNNs lacked.

### Step 8: The three family shapes

The original transformer had an **encoder** (unmasked attention: every token sees every token) and a **decoder** (masked, plus attention to the encoder's output) for translation. **Encoder-only** models (BERT) understand text. **Decoder-only** models (GPT) generate it, and they are what "LLM" means today. This page describes the decoder-only form.

## The paper

{% include paper.html id="vaswani-2017" %}

**The problem they had.** The best translation systems were RNNs with attention. RNNs process tokens one after another, which made training slow and long-range learning hard.

**The idea.** Remove the recurrence entirely. Use self-attention so every token can reach every other in one step, add position information, and process all positions in parallel. Eight authors at Google; training took 3.5 days on 8 GPUs and beat every earlier system.

**What to read.** Section 3 (the architecture, with figure 1) and section 4 ("Why self-attention"). Read figure 1 from the bottom up. The attention visualisations in the appendix are worth a look.

**What it changed.** Within two years it had replaced RNNs in language; within five, CNNs in vision. Every model named in sections 6 and 7 of this track is a transformer.

## Try it yourself

TODO-TRY transformer-block

<!--SPEC
Stage 760×440. An architecture diagram that is also a debugger. Five token
lanes run bottom to top. Boxes for each operation span the lanes. A side
panel shows the selected lane's vector as a strip of `cell`s at the current
stage, and the tensor shape at each stage.

- Frames (one per stage): token ids → embeddings (lookup rows light up) → add positions → layer norm → attention (arcs between lanes for the selected head, masked upper triangle) → add back into the lane (the "+" node flashes) → layer norm → MLP (each lane lights independently, no arcs) → add → repeat for block 2 (collapsed to a single step, "× N") → unembed → `bars` of the top five next-token probabilities for the last lane.
- Runs the real forward pass of a tiny model in JavaScript (16-number vectors, 2 heads, 2 blocks, seeded random weights) so every cell shown is a real number.
- Fields: sentence preset, head to display (1, 2), "Positions" on or off, "Swap the first two tokens" action, which lane to inspect.
- Panel: shape at this stage, for example "5 tokens × 16 numbers"; parameter count of the highlighted component.

Things to try: follow one lane and note that its vector is only ever added to; in the MLP step, see that lanes do not interact; turn positions off, swap two tokens and compare the final prediction. SPEC-->

## Build it by hand

**What you will have at the end.** One complete transformer block, forward pass only, with three experiments that show what each part is for.

**Before you start.** [Attention](/ai/transformers/attention/). [NumPy for this track](/ai/math/numpy/), builds 4, 5 and 6.

### Build 1: Two helpers

```python
def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)

def layer_norm(x: np.ndarray) -> np.ndarray:
    return (x - x.mean(-1, keepdims=True)) / (x.std(-1, keepdims=True) + 1e-5)
```

**Layer normalisation** rescales each token's vector to mean 0 and spread 1. It keeps the numbers flowing through a deep stack in a steady range, which makes training stable.

### Build 2: Tell the model where each token is

Attention treats its input as an unordered set. Order has to be added to the input.

```python
def positions(seq_len: int, d_model: int) -> np.ndarray:
    """The sine/cosine position signal from the 2017 paper."""
    pos = np.arange(seq_len)[:, None]
    freq = 1 / 10000 ** (np.arange(0, d_model, 2) / d_model)
    out = np.zeros((seq_len, d_model))
    out[:, 0::2], out[:, 1::2] = np.sin(pos * freq), np.cos(pos * freq)
    return out
```

Each position gets its own vector of sines and cosines at different frequencies, added to the token's embedding. Nearby positions get similar vectors and distant ones different vectors. This is the 2017 paper's **positional encoding**; [The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/) covers the rotary scheme current models use.

### Build 3: The block's weights

```python
class Block:
    def __init__(self, d_model: int, n_heads: int, rng: np.random.Generator) -> None:
        self.n_heads, self.d_head = n_heads, d_model // n_heads
        init = lambda *shape: rng.normal(0, 0.1, shape)
        self.W_q, self.W_k, self.W_v, self.W_o = (init(d_model, d_model) for _ in range(4))
        self.W_up, self.W_down = init(d_model, 4 * d_model), init(4 * d_model, d_model)
```

Four matrices for attention (queries, keys, values, and an output matrix that recombines the heads) and two for the feed-forward part, which widens each vector to four times its size and narrows it back.

### Build 4: Multi-head attention

```python
    def attend(self, x: np.ndarray) -> np.ndarray:
        T = len(x)
        split = lambda m: (x @ m).reshape(T, self.n_heads, self.d_head).transpose(1, 0, 2)
        q, k, v = split(self.W_q), split(self.W_k), split(self.W_v)      # (heads, T, d_head)
        scores = q @ k.transpose(0, 2, 1) / np.sqrt(self.d_head)         # (heads, T, T)
        scores = np.where(np.tri(T, dtype=bool), scores, -np.inf)        # causal mask
        mixed = softmax(scores) @ v                                       # (heads, T, d_head)
        return mixed.transpose(1, 0, 2).reshape(T, -1) @ self.W_o        # glue heads back together
```

Several attention operations run side by side, each on a slice of the vector; each is a **head**. `split` reshapes a `(T, d_model)` result into `(heads, T, d_head)` so that the single line `q @ k.transpose(0, 2, 1)` computes every head's score table at once. The causal mask is applied, each head blends its values, and the last line glues the heads back into one vector per token and mixes them with `W_o`.

### Build 5: Assemble the block

```python
    def __call__(self, x: np.ndarray) -> np.ndarray:
        x = x + self.attend(layer_norm(x))                               # 1. words talk to each other
        hidden = np.maximum(0, layer_norm(x) @ self.W_up)                # 2. each word thinks alone
        return x + hidden @ self.W_down                                  # "+" is the residual stream
```

Two steps, each of the form `x = x + something(layer_norm(x))`. First attention: tokens exchange information. Then the feed-forward network: each token processes what it gathered, alone. The `x +` is a **residual connection**: each step adds a correction to the running vector instead of replacing it. That running vector is often called the **residual stream**.

### Build 6: Three experiments

```python
rng = np.random.default_rng(0)
d_model, seq_len = 16, 5
tokens = rng.normal(0, 1, (seq_len, d_model))                        # 5 token embeddings
block = Block(d_model, n_heads=4, rng=rng)

out = block(tokens + positions(seq_len, d_model))
print("in:", tokens.shape, "out:", out.shape)
```

Shape in equals shape out, which is why blocks can be stacked.

```python
# Causal: changing the last token must not change earlier outputs.
changed = tokens.copy()
changed[-1] = rng.normal(0, 1, d_model)                              # a different last token
out2 = block(changed + positions(seq_len, d_model))
print("earlier positions unchanged:", bool(np.allclose(out[:-1], out2[:-1])))
```

Change the last token and no earlier output moves: the mask works.

```python
# Without positions, attention cannot tell order: swap two tokens and
# the last position's output stays the same.
swapped = tokens[[1, 0, 2, 3, 4]]
same_without = np.allclose(block(tokens)[-1], block(swapped)[-1])
same_with = np.allclose(out[-1], block(swapped + positions(seq_len, d_model))[-1])
print("order ignored without positions:", bool(same_without), "| with positions:", bool(same_with))
```

Without position vectors, swapping the first two tokens leaves the last position's output unchanged, so the block cannot tell the orders apart. With them, it can.

```python
n_params = 4 * d_model * d_model + 2 * 4 * d_model * d_model
print(f"parameters in this block: {n_params:,}")
```

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
in: (5, 16) out: (5, 16)
earlier positions unchanged: True
order ignored without positions: True | with positions: False
parameters in this block: 3,072
```

`earlier positions unchanged: True`, then `True | with positions: False`.

**Break it on purpose.** Change `scores = np.where(np.tri(T, dtype=bool), scores, -np.inf)` to `scores = np.where(np.ones((T, T), dtype=bool), scores, -np.inf)` and run it again. These lines change:

```text
earlier positions unchanged: False
```

With the mask removed every token can see the whole sequence, so changing the last token changes the earlier outputs. The causality test now prints False. That test is worth keeping in any transformer you write.

### Take it further

- Stack three blocks and confirm that the causality test still passes.
- Add the bias terms and the learnable gain and offset of layer norm that this version leaves out, and recount the parameters ([GPT-1, GPT-2, GPT-3](/ai/llms/gpt-1-2-3/) counts them for the real GPTs).
- Replace ReLU with GELU, the smoother activation GPT uses.
- Put an embedding table in front and an unembedding matrix behind, and you have the forward pass of a GPT. [Build a GPT from Scratch](/ai/transformers/build-a-gpt/) adds the training.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
transformer(token_ids):
    x = token_embedding[token_ids] + position_embedding[0 .. n-1]
    for each block:
        x = x + multi_head_attention(layer_norm(x), causal mask)
        x = x + mlp(layer_norm(x))
    logits = layer_norm(x) · unembedding
    return softmax(logits)            # at each position: distribution over the next token

multi_head_attention(x):
    for each head h:
        out_h = attention(x) using head h's own W_q, W_k, W_v
    return concatenate(all out_h) · W_o

mlp(x):
    return relu(x · W_up) · W_down    # widen 4x, bend, narrow
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""One complete transformer block, forward pass only, with shapes printed."""
import numpy as np

def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)

def layer_norm(x: np.ndarray) -> np.ndarray:
    return (x - x.mean(-1, keepdims=True)) / (x.std(-1, keepdims=True) + 1e-5)

def positions(seq_len: int, d_model: int) -> np.ndarray:
    """The sine/cosine position signal from the 2017 paper."""
    pos = np.arange(seq_len)[:, None]
    freq = 1 / 10000 ** (np.arange(0, d_model, 2) / d_model)
    out = np.zeros((seq_len, d_model))
    out[:, 0::2], out[:, 1::2] = np.sin(pos * freq), np.cos(pos * freq)
    return out

class Block:
    def __init__(self, d_model: int, n_heads: int, rng: np.random.Generator) -> None:
        self.n_heads, self.d_head = n_heads, d_model // n_heads
        init = lambda *shape: rng.normal(0, 0.1, shape)
        self.W_q, self.W_k, self.W_v, self.W_o = (init(d_model, d_model) for _ in range(4))
        self.W_up, self.W_down = init(d_model, 4 * d_model), init(4 * d_model, d_model)

    def attend(self, x: np.ndarray) -> np.ndarray:
        T = len(x)
        split = lambda m: (x @ m).reshape(T, self.n_heads, self.d_head).transpose(1, 0, 2)
        q, k, v = split(self.W_q), split(self.W_k), split(self.W_v)      # (heads, T, d_head)
        scores = q @ k.transpose(0, 2, 1) / np.sqrt(self.d_head)         # (heads, T, T)
        scores = np.where(np.tri(T, dtype=bool), scores, -np.inf)        # causal mask
        mixed = softmax(scores) @ v                                       # (heads, T, d_head)
        return mixed.transpose(1, 0, 2).reshape(T, -1) @ self.W_o        # glue heads back together

    def __call__(self, x: np.ndarray) -> np.ndarray:
        x = x + self.attend(layer_norm(x))                               # 1. words talk to each other
        hidden = np.maximum(0, layer_norm(x) @ self.W_up)                # 2. each word thinks alone
        return x + hidden @ self.W_down                                  # "+" is the residual stream

def main() -> None:
    rng = np.random.default_rng(0)
    d_model, seq_len = 16, 5
    tokens = rng.normal(0, 1, (seq_len, d_model))                        # 5 token embeddings
    block = Block(d_model, n_heads=4, rng=rng)

    out = block(tokens + positions(seq_len, d_model))
    print("in:", tokens.shape, "out:", out.shape)

    # Causal: changing the last token must not change earlier outputs.
    changed = tokens.copy()
    changed[-1] = rng.normal(0, 1, d_model)                              # a different last token
    out2 = block(changed + positions(seq_len, d_model))
    print("earlier positions unchanged:", bool(np.allclose(out[:-1], out2[:-1])))

    # Without positions, attention cannot tell order: swap two tokens and
    # the last position's output stays the same.
    swapped = tokens[[1, 0, 2, 3, 4]]
    same_without = np.allclose(block(tokens)[-1], block(swapped)[-1])
    same_with = np.allclose(out[-1], block(swapped + positions(seq_len, d_model))[-1])
    print("order ignored without positions:", bool(same_without), "| with positions:", bool(same_with))

    n_params = 4 * d_model * d_model + 2 * 4 * d_model * d_model
    print(f"parameters in this block: {n_params:,}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
in: (5, 16) out: (5, 16)
earlier positions unchanged: True
order ignored without positions: True | with positions: False
parameters in this block: 3,072
```

TODO-INCODE

<!--INCODE
`t4_transformer_block.py`: a complete block in a 25-line class. Checks printed: shape in equals shape
out; changing the last token leaves earlier outputs untouched (causality);
order is ignored without positions and respected with them; 3,072 parameters
for width 16.
INCODE-->

## Where it shows up

- **Every LLM** (GPT, Claude, Gemini, Llama, DeepSeek, Qwen, Mistral).
- **Vision** (ViT), **speech** (Whisper), **biology** (AlphaFold, ESM), **robotics** (action transformers), **weather** (GraphCast-style models).
- **Hardware:** GPU and accelerator design since 2018 has been shaped by the need to run this block quickly.

## Limits

- Attention cost grows with the square of sequence length.
- A fixed context window: the model sees nothing beyond it.
- No built-in memory between calls; no built-in way to keep learning after training.
- Depth is fixed per token, so the amount of computation per token is fixed. "Reasoning" models work around this by generating more tokens ([Reasoning Models](/ai/frontier/reasoning-models/)).

## Check yourself

<details class="check">
<summary>In one sentence each, what do attention and the MLP do?</summary>
<p>Attention moves information between token positions. The MLP transforms each position's vector independently.</p>
</details>

<details class="check">
<summary>Why are residual connections essential in a deep transformer?</summary>
<p>They give gradients a direct additive path to early layers and let each block add a small refinement.</p>
</details>

<details class="check">
<summary>Why does a transformer train faster than an RNN on the same data?</summary>
<p>All positions are processed in parallel, and each forward pass yields a prediction, and a training signal, at every position.</p>
</details>

<details class="check">
<summary>What breaks if you remove the position information?</summary>
<p>The model cannot distinguish word orders: "dog bites man" and "man bites dog" look the same.</p>
</details>
