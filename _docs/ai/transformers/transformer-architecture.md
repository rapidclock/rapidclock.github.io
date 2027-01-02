---
title: "The Transformer"
description: "Attention plus five supporting parts makes the architecture that runs modern AI. Add the parts one at a time, each to fix something that breaks without it, walk a sentence through one block, and stack twenty-four of them."
level: Intermediate
time: 30 min
prereqs:
  - /ai/transformers/attention/
  - /ai/neural-networks/backpropagation/
next:
  - /ai/transformers/build-a-gpt/
  - /ai/llms/gpt-1-2-3/
  - /ai/frontier/modern-transformer-stack/
  - /ai/frontier/mixture-of-experts/
  - /ai/images/vision-transformers/
  - /ai/frontier/interpretability-and-safety/
papers:
  - vaswani-2017
  - wortsman-2023
  - xiong-2020
---

## The problem

[Attention](/ai/transformers/attention/) lets the words of a sentence exchange information. Try to build a language model from attention alone and four things go wrong.

1. **It barely sees word order.** To one layer of attention, "dog bites man" and "man bites dog" are the same three words.
2. **It can look for only one kind of thing at a time.** A word may need its subject, its adjective and the previous word all at once.
3. **It only mixes.** The output is a weighted average of inputs. Nothing ever *computes* anything from what was gathered.
4. **It does not stack.** Put many layers of it in a row and the signal degrades until every word looks the same.

The 2017 transformer is one small, specific fix for each. Nothing in it is deep. The achievement is that these few parts, together, scale.

## Building the idea

### Step 1: The residual stream

Start with the fix for stacking, because it organises everything else.

Give each token a notebook. At the start the notebook holds the token's embedding. Every layer may *read* the notebook and *add a note* to it. No layer may erase. In code: `x = x + layer(x)`.

That running vector is called the **residual stream**, and the additions are **residual connections**. A layer no longer has to reproduce everything worth keeping. It only contributes what is new, and by default information passes through untouched.

The program shows what the `+` is worth. Stack 24 blocks and compare a token's vector at the top with what it was at the bottom, and with its neighbour's:

```text
24 blocks, residual True : last token still resembles its input +0.84, tokens 3 and 4 resemble each other +0.08
24 blocks, residual False: last token still resembles its input +0.09, tokens 3 and 4 resemble each other +1.00
```

With the residual, a token still knows what it was (similarity 0.84) and is distinct from its neighbour. Without it, the token has lost all trace of its input, and two different tokens have become *the same vector* (similarity 1.00). Repeated averaging washes everything into one blur. The same additive path carries gradients straight back to early layers during training, which is why hundred-layer transformers can be trained at all.

### Step 2: Tell it where each token is

Attention treats its input as a bag of words. So order has to be written into the notebooks before the first layer: add a **position** vector to each token's embedding.

The 2017 paper built these from sine and cosine waves of different frequencies, a little like the hands of a clock: some dimensions cycle quickly and separate neighbouring positions, others cycle slowly and separate distant ones. GPT-1 to GPT-3 simply learned one vector per position. Current models use a different scheme again ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)).

The program checks that it matters. Swap the first two tokens and look at the last token's output:

```text
order ignored without positions: True | with positions: False
```

Without positions the block cannot tell the two orders apart. With them it can. (A stack of masked blocks can, a little, even without them: each token sees a different part of the text, and the next block reads that off.)

### Step 3: Several heads

One attention operation gives each token one query, so it can ask one question. A verb may need to find its subject *and* its object *and* a "not" somewhere before it.

So run several attention operations side by side, each with its own smaller query, key and value matrices. Each is a **head**. One head may end up tracking subject and verb, another the previous token, another matching brackets. Their outputs are joined into one vector and mixed by one more matrix. This is **multi-head attention**.

It costs about the same as one large head, because each head works on a slice of the vector: 4 heads of 4 numbers in place of 1 head of 16.

### Step 4: Let each token think

Attention's output is a weighted average. Averaging can move information from one token to another. It cannot work anything out. Knowing that "the Eiffel Tower is in" has gathered "Eiffel Tower" at the last position is not yet knowing "Paris".

So after attention, each token passes, on its own, through a small two-layer network ([From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/)): widen to four times the size, apply a non-linearity, narrow back. This is the **feed-forward** or **MLP** block. It holds about two thirds of a block's parameters, and it is where much of the model's factual knowledge appears to be stored.

The division of labour is worth memorising: **attention moves information between tokens. The MLP processes it within a token.**

### Step 5: Keep the numbers tame

Every layer adds to the notebook, so the numbers in it drift and grow as they pass up the stack, and a layer that receives inputs at an unpredictable scale is hard to train. **Layer normalisation** rescales each token's vector to mean 0 and spread 1 before each sub-layer reads it ([Training in Practice](/ai/neural-networks/training-in-practice/)). Every layer then sees inputs in the same range, however deep it sits.

### Step 6: One block, then many

Put the parts together and you have a **block**:

```text
x = x + attention(normalise(x))        # tokens talk to each other
x = x + mlp(normalise(x))              # each token thinks alone
```

Input and output have the same shape, so blocks stack like bricks. A transformer is N identical blocks: 12 in the smallest GPT-2, 96 in GPT-3. Early blocks tend to resolve local things like word forms, later ones meaning and what to say next.

### Step 7: Read off the prediction

After the last block, normalise once more and multiply by the **unembedding** matrix. That gives one score, a **logit**, for every token in the vocabulary, and softmax turns the scores into probabilities.

The output at position *i* is the prediction for token *i + 1*. And every position produces one. A single pass over a 1,000-token text gives 1,000 predictions, each of which can be compared with the real next token: 1,000 training examples at once, computed in parallel. A recurrent network had to walk through the text one step at a time. This parallelism is the practical reason the transformer won.

The causal mask ([Attention](/ai/transformers/attention/)) is what makes it legitimate. Each position sees only what came before, so none of those 1,000 predictions can cheat. The program checks that too: change the last token and no earlier output moves.

### Step 8: The three family shapes

The original transformer was built for translation and had two halves. An **encoder** read the source sentence with unmasked attention, every token seeing every other. A **decoder** wrote the translation with masked attention, and also attended to the encoder's output.

Later models kept one half. **Encoder-only** models such as BERT read text and are used for classification and search. **Decoder-only** models such as GPT generate text, and they are what "LLM" means today. This page describes the decoder-only form.

## What people get wrong

- **"The transformer is attention."** Attention is one of two sub-layers. Most of the parameters, and much of the knowledge, are in the MLPs.
- **"Each layer transforms the previous layer's output."** Each layer *adds* to a shared stream. A late layer can read what an early layer wrote, directly.
- **"Attention knows the order by itself."** It is blind to order. Position is extra information. Here it is added to the input. Current models turn the queries and keys by it instead ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)).
- **"More heads means more capacity."** The heads share a fixed vector width. More heads means more, narrower questions, not a bigger model.
- **"A transformer processes a sentence word by word."** In training it processes every position at once. Only *generation* is one token at a time, because each new token depends on the last.
- **"It is a complicated architecture."** One block is about twenty lines. What is large is the number of times it is repeated and the data it is trained on.

## Try it yourself

{% include viz.html type="transformer-block" %}

This is a real forward pass through a tiny transformer: 16 numbers per token, two heads, two blocks, built like the block of the program below (which has four heads). Five lanes, one per token, run from the bottom to the top; each frame moves up one step, and every cell drawn is a number the model computed (teal positive, rose negative). The panel on the right enlarges one lane. The weights are random rather than trained, so the final prediction is noise; what is real is the path every vector takes.

1. Follow one lane from bottom to top. At each "add" step its numbers change by addition, never by replacement: the lane is a running total, the residual stream.
2. Stop at the MLP step. Every lane changes, but no arcs connect them: attention is the only place where tokens exchange information.
3. Turn positions off and press Swap the first two tokens. After block 1 the last lane is exactly the same as before the swap. Turn positions back on and swap again: now the numbers change.

## Build it by hand

You will write one complete transformer block, forward pass only, and run four experiments on it: shapes, causality, word order, and what the residual connection does to a stack of 24. About 75 lines of NumPy.

You need [Attention](/ai/transformers/attention/), and [NumPy for this track](/ai/math/numpy/), builds 2 to 7.

### Build 1: Two helpers

```python
def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)

def layer_norm(x: np.ndarray) -> np.ndarray:
    return (x - x.mean(-1, keepdims=True)) / (x.std(-1, keepdims=True) + 1e-5)
```

Softmax as before. `layer_norm` rescales each token's vector to mean 0 and spread 1.

### Build 2: Tell the model where each token is

```python
def positions(seq_len: int, d_model: int) -> np.ndarray:
    """The sine/cosine position signal from the 2017 paper."""
    pos = np.arange(seq_len)[:, None]
    freq = 1 / 10000 ** (np.arange(0, d_model, 2) / d_model)
    out = np.zeros((seq_len, d_model))
    out[:, 0::2], out[:, 1::2] = np.sin(pos * freq), np.cos(pos * freq)
    return out
```

Each position gets a vector of sines and cosines. `freq` runs from 1 down towards 1/10,000 (with 16 numbers the last is 1/3,162), so the first dimensions change quickly from one position to the next and the last ones slowly. Nearby positions get similar vectors and distant positions different ones. This is the 2017 paper's **positional encoding**.

### Build 3: The block's weights

```python
class Block:
    def __init__(self, d_model: int, n_heads: int, rng: np.random.Generator) -> None:
        self.n_heads, self.d_head = n_heads, d_model // n_heads
        init = lambda *shape: rng.normal(0, 0.1, shape)
        self.W_q, self.W_k, self.W_v, self.W_o = (init(d_model, d_model) for _ in range(4))
        self.W_up, self.W_down = init(d_model, 4 * d_model), init(4 * d_model, d_model)
```

Four matrices for attention: queries, keys, values, and an output matrix that recombines the heads. Two for the MLP, which widens each vector to four times its size and narrows it back.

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

`split` computes queries (or keys, or values) for all tokens and reshapes the `(T, d_model)` result into `(heads, T, d_head)`: each head gets its own slice. The single line `q @ k.transpose(0, 2, 1)` then computes every head's table of scores at once. The causal mask is applied, each head blends its values, and the last line joins the heads back into one vector per token and mixes them with `W_o`.

### Build 5: Assemble the block

```python
    def __call__(self, x: np.ndarray, residual: bool = True) -> np.ndarray:
        keep = x if residual else 0                                      # the "+ x" is the residual stream
        x = keep + self.attend(layer_norm(x))                            # 1. words talk to each other
        keep = x if residual else 0
        hidden = np.maximum(0, layer_norm(x) @ self.W_up)                # 2. each word thinks alone
        return keep + hidden @ self.W_down
```

Two steps of the form "normalise, compute, add". `keep` is what is carried forward: the running vector itself, or nothing when `residual` is switched off for the experiment. Leave it on and this is exactly the block of Step 6.

### Build 6: Three experiments on one block

```python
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
```

First, shape in equals shape out, which is why blocks stack. Second, causality: replace the last token and check that no earlier output moved. Third, order: swap the first two tokens, with and without position vectors, and see whether the last token's output notices.

### Build 7: Stack 24 blocks

```python
def cosine(a: np.ndarray, b: np.ndarray) -> float:
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
```

```python
# Stack 24 blocks, with and without the residual "+".
stack = [Block(d_model, n_heads=4, rng=rng) for _ in range(24)]
start = tokens + positions(seq_len, d_model)
for residual in (True, False):
    x = start
    for layer in stack:
        x = layer(x, residual)
    print(f"24 blocks, residual {str(residual):5s}: last token still resembles its input {cosine(start[4], x[4]):+.2f}, "
          f"tokens 3 and 4 resemble each other {cosine(x[3], x[4]):+.2f}")

n_params = 4 * d_model * d_model + 2 * 4 * d_model * d_model
print(f"parameters in this block: {n_params:,}")
```

The same five tokens go through 24 blocks twice, once with the residual `+` and once without. `cosine` measures how alike two vectors are: 1 for the same direction, 0 for unrelated.

### Check it

Run the complete program (it is under "In code"). It prints:

```text
in: (5, 16) out: (5, 16)
earlier positions unchanged: True
order ignored without positions: True | with positions: False
24 blocks, residual True : last token still resembles its input +0.84, tokens 3 and 4 resemble each other +0.08
24 blocks, residual False: last token still resembles its input +0.09, tokens 3 and 4 resemble each other +1.00
parameters in this block: 3,072
```

- `earlier positions unchanged: True`: the mask works.
- `True | with positions: False`: order is invisible until positions are added.
- With the residual a token keeps its identity through 24 blocks. Without it, tokens 3 and 4 end up identical.

**Break it on purpose.** In `attend`, change `np.tri(T, dtype=bool)` to `np.ones((T, T), dtype=bool)`. Two lines change, and the first one matters:

```text
earlier positions unchanged: False
24 blocks, residual True : last token still resembles its input +0.85, tokens 3 and 4 resemble each other +0.05
```

With the mask gone every token sees the whole sequence, so changing the last token changes the earlier outputs. A model trained like this would learn to read the answer off the next position. Nothing crashes and the loss looks wonderful. Keep this causality test in any transformer you write.

### Take it further

1. In the 24-block experiment, print the two similarities after every block. How quickly do the tokens collapse without the residual? (Almost at once. Tokens 3 and 4 resemble each other +0.87 after one block, +0.98 after two and +1.00 after three. With the residual they never pass +0.23.)
2. Remove `layer_norm` from both steps and print the average size of the numbers in `x`, `np.abs(x).mean()`, after each of the 24 blocks. (With the residual it grows from 1.0 to 2.2. With `layer_norm` in place it ends at 1.2. Without the residual it falls to about 1e-35, because every block shrinks what it gets and nothing restores the size.)
3. Add the bias terms and the learnable gain and offset of layer norm that this version leaves out, and recount the parameters. (144 biases, 64 gains and offsets, 3,280 in all. [GPT-1, GPT-2, GPT-3](/ai/llms/gpt-1-2-3/) counts them for the real models.)
4. Put an embedding table in front and an unembedding matrix behind, and you have the forward pass of a GPT. [Build a GPT from Scratch](/ai/transformers/build-a-gpt/) adds the training.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
transformer(tokens):
    x = embed(tokens) + position(0 .. length-1)
    for each block:
        x = x + multi_head_attention(normalise(x))    # causal: each token sees only earlier ones
        x = x + mlp(normalise(x))                     # widen 4x, non-linearity, narrow back
    return normalise(x) × unembedding                 # one score per vocabulary token, at every position

multi_head_attention(x):
    for each head: q, k, v = x × W_q, x × W_k, x × W_v   (that head's slice)
                   out = softmax(mask(q · k / √d)) × v
    return join(all heads) × W_o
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

    def __call__(self, x: np.ndarray, residual: bool = True) -> np.ndarray:
        keep = x if residual else 0                                      # the "+ x" is the residual stream
        x = keep + self.attend(layer_norm(x))                            # 1. words talk to each other
        keep = x if residual else 0
        hidden = np.maximum(0, layer_norm(x) @ self.W_up)                # 2. each word thinks alone
        return keep + hidden @ self.W_down

def cosine(a: np.ndarray, b: np.ndarray) -> float:
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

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

    # Stack 24 blocks, with and without the residual "+".
    stack = [Block(d_model, n_heads=4, rng=rng) for _ in range(24)]
    start = tokens + positions(seq_len, d_model)
    for residual in (True, False):
        x = start
        for layer in stack:
            x = layer(x, residual)
        print(f"24 blocks, residual {str(residual):5s}: last token still resembles its input {cosine(start[4], x[4]):+.2f}, "
              f"tokens 3 and 4 resemble each other {cosine(x[3], x[4]):+.2f}")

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
24 blocks, residual True : last token still resembles its input +0.84, tokens 3 and 4 resemble each other +0.08
24 blocks, residual False: last token still resembles its input +0.09, tokens 3 and 4 resemble each other +1.00
parameters in this block: 3,072
```

## Training it in practice

A transformer is easy to write and, at size, touchy to train. Most of what people learned is about keeping one thing healthy: the residual stream.

### Leave out the normalisation and learning crawls

The model from [Build a GPT](/ai/transformers/build-a-gpt/), stretched to 16 blocks and trained for 200 steps:

| Where layer normalisation goes | Loss on unseen text |
| --- | --- |
| Nowhere | 0.73 |
| After each addition, as in 2017 (**post-norm**) | 0.18 |
| On each sub-layer's input, as in this page's block (**pre-norm**) | 0.23 |

Without normalisation the model lags far behind. It is not stuck, only slow: after 1,200 steps it is down to about 0.13. Both placements work here, and post-norm is even slightly ahead. So why does nearly every large model use pre-norm?

Because this model is tiny. In {% include paper.html id="xiong-2020" compact=true %}, a full-sized translation model with post-norm failed completely unless the learning rate was raised slowly from zero at the start, a **warm-up**. With pre-norm it trained without one. In post-norm, every signal has to pass through a normalisation in every block, and early in training the gradients near the output are very large. In pre-norm there is a clean path from top to bottom.

Two lessons, then. Use pre-norm and a warm-up. And do not trust a small experiment to reveal a problem that only appears at size.

### The sum grows with depth

Each block adds two notes to the stream. A hundred blocks add 200, so the stream grows and each new note matters less. GPT-2's fix is one line: divide the starting weights of each sub-layer's *last* matrix by `sqrt(2 × number of blocks)`. Then the total has the same size at any depth. If you change the depth of a model, change this too.

### The loss was fine for days, then jumped

Two parts can run away slowly. Attention scores can grow until softmax puts everything on one token and passes back no gradient. And the logits can drift away together, often far below zero, since softmax ignores a number added to all of them. {% include paper.html id="wortsman-2023" compact=true %} showed that both appear in *small* models too if you raise the learning rate, which makes them cheap to study. The repair for the scores is to normalise the queries and keys before their dot product (**QK-norm**). The repair for the logits is a small penalty that holds the sum under the softmax near 1 (**z-loss**), or weight decay. Clipping the gradient and a longer warm-up are good precautions against both.

### Choosing the shape

You rarely start from a blank page. Copy the shape of a published model near your size and change little.

- **Width and depth** grow together. Real models have a width about 100 times the number of blocks: Llama 3 8B has 32 blocks and a width of 4,096. The optimum is flat, so this is a budget question more than a quality one. [Choosing a Network's Layers](/ai/neural-networks/choosing-layers/) has the evidence and what is still disputed.
- **Heads**: keep each head at 64 to 128 numbers and let the count follow from the width.
- **The MLP** is 4 times the width with ReLU or GELU. SwiGLU has a third matrix, so 2.7 times the width holds the same number of weights. Many models take more: Llama 3 8B has 3.5.
- **Context length** is set by the use. Attention's cost grows with its square, so do not pay for what your data does not contain.
- **Round numbers.** Widths that divide by 64 or 128 run faster on GPUs. Padding the vocabulary up to such a number is a free speed-up.

If you must choose between a larger model and more data, [GPT-1, 2 and 3](/ai/llms/gpt-1-2-3/) covers the scaling laws.

## Where it shows up

- **Nearly every LLM** (GPT, Claude, Gemini, Llama, DeepSeek, Qwen, Mistral).
- **Vision** (ViT), **speech** (Whisper), **biology** (AlphaFold, ESM), **robotics** (action transformers), **weather** (Pangu-Weather, ECMWF's AIFS).
- **Hardware:** GPU and accelerator design since 2018 has been shaped by the need to run this block quickly.

## The paper

{% include paper.html id="vaswani-2017" %}

## Limits

- **Quadratic attention.** Cost grows with the square of sequence length.
- **A fixed window.** The model sees nothing beyond its context.
- **No memory between calls,** and no built-in way to keep learning after training.
- **Fixed depth.** Every token gets the same number of blocks, so the same amount of computation. "Reasoning" models work round this by generating more tokens ([Reasoning Models](/ai/frontier/reasoning-models/)).

## Check yourself

<details class="check">
<summary>In one sentence each, what do attention and the MLP do?</summary>
<p>Attention moves information between token positions. The MLP transforms each position's vector on its own, working on what attention gathered.</p>
</details>

<details class="check">
<summary>You stack 24 blocks without residual connections and find that all tokens have nearly the same vector at the top. Why?</summary>
<p>Each attention layer replaces a token with a weighted average of tokens. Averaging repeatedly pulls every token towards the same blend, and with no additive path nothing preserves what each token originally was.</p>
</details>

<details class="check">
<summary>Why does a transformer train faster than a recurrent network on the same data?</summary>
<p>All positions are processed in parallel, and one pass yields a prediction and a training signal at every position. A recurrent network must step through the sequence in order.</p>
</details>

<details class="check">
<summary>What breaks if you remove the position information?</summary>
<p>One block can no longer tell word orders apart. Swap two earlier tokens and the last one gets the same output, because attention sees a set of tokens and not a sequence. A stack of blocks with a causal mask still picks up a little order, because each token sees a different part of the text.</p>
</details>

<details class="check">
<summary>A model has 16 numbers per token and 4 heads. A colleague proposes 8 heads "for more capacity". What actually changes?</summary>
<p>Each head now works with 2 numbers instead of 4. The model can ask more separate questions per layer, each with a cruder query and key. The parameter count is the same.</p>
</details>
