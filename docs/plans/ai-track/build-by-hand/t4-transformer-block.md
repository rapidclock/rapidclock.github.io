# Build it by hand: T4. The transformer block

Program: `code/t4_transformer_block.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** One complete transformer block, forward pass only, with three experiments that show what each part is for.

**Before you start.** T3. [NumPy for this track](m0-numpy.md), builds 4, 5 and 6.

## Build 1: Two helpers

```python
def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)

def layer_norm(x: np.ndarray) -> np.ndarray:
    return (x - x.mean(-1, keepdims=True)) / (x.std(-1, keepdims=True) + 1e-5)
```

**Layer normalisation** rescales each token's vector to mean 0 and spread 1. It keeps the numbers flowing through a deep stack in a steady range, which makes training stable.

## Build 2: Tell the model where each token is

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

Each position gets its own vector of sines and cosines at different frequencies, added to the token's embedding. Nearby positions get similar vectors and distant ones different vectors. This is the 2017 paper's **positional encoding**; F1 covers the rotary scheme current models use.

## Build 3: The block's weights

```python
class Block:
    def __init__(self, d_model: int, n_heads: int, rng: np.random.Generator) -> None:
        self.n_heads, self.d_head = n_heads, d_model // n_heads
        init = lambda *shape: rng.normal(0, 0.1, shape)
        self.W_q, self.W_k, self.W_v, self.W_o = (init(d_model, d_model) for _ in range(4))
        self.W_up, self.W_down = init(d_model, 4 * d_model), init(4 * d_model, d_model)
```

Four matrices for attention (queries, keys, values, and an output matrix that recombines the heads) and two for the feed-forward part, which widens each vector to four times its size and narrows it back.

## Build 4: Multi-head attention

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

## Build 5: Assemble the block

```python
    def __call__(self, x: np.ndarray) -> np.ndarray:
        x = x + self.attend(layer_norm(x))                               # 1. words talk to each other
        hidden = np.maximum(0, layer_norm(x) @ self.W_up)                # 2. each word thinks alone
        return x + hidden @ self.W_down                                  # "+" is the residual stream
```

Two steps, each of the form `x = x + something(layer_norm(x))`. First attention: tokens exchange information. Then the feed-forward network: each token processes what it gathered, alone. The `x +` is a **residual connection**: each step adds a correction to the running vector instead of replacing it. That running vector is often called the **residual stream**.

## Build 6: Three experiments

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

## Check it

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

## Take it further

- Stack three blocks and confirm that the causality test still passes.
- Add the bias terms and the learnable gain and offset of layer norm that this version leaves out, and recount the parameters (G1 counts them for the real GPTs).
- Replace ReLU with GELU, the smoother activation GPT uses.
- Put an embedding table in front and an unembedding matrix behind, and you have the forward pass of a GPT. T6 adds the training.
