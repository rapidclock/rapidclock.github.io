# Build it by hand: G1. GPT-1, GPT-2, GPT-3

Program: `code/g1_gpt_sizes.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A twelve-line function that reproduces the published parameter counts of GPT-1, GPT-2 and GPT-3 from four numbers each, and shows where those parameters sit.

**Before you start.** T4 and T6. No NumPy needed.

## Build 1: Count the parameters of a GPT

A model's size is the number of adjustable weights, its **parameters**. You have built every part of a GPT, so you can count them.

```python
def gpt_params(vocab: int, context: int, d: int, layers: int, tied_output: bool = True) -> int:
    embeddings = vocab * d + context * d                 # token table + position table
    attention = 4 * (d * d + d)                          # Q, K, V and output projections (+ biases)
    mlp = (d * 4 * d + 4 * d) + (4 * d * d + d)          # widen 4x, then narrow back
    norms = 2 * 2 * d                                    # two LayerNorms, each a gain and a bias
    block = attention + mlp + norms
    final_norm = 2 * d
    output = 0 if tied_output else vocab * d             # GPT reuses the token table to predict
    return embeddings + layers * block + final_norm + output
```

Go through it against T6. Embeddings: one vector of width `d` per vocabulary entry and one per position. Attention: four `d × d` matrices plus a bias vector each. Feed-forward: a matrix up to `4d` and one back down, with biases. Two layer norms per block, each with a gain and an offset per dimension. One more layer norm at the end. The output matrix costs nothing extra because GPT reuses the token embedding table for it, which is called **weight tying**.

## Build 2: Feed in the published shapes

```python
models = [
    ("GPT-1 (2018)", 40_478, 512, 768, 12),
    ("GPT-2 small (2019)", 50_257, 1024, 768, 12),
    ("GPT-2 XL (2019)", 50_257, 1024, 1600, 48),
    ("GPT-3 davinci (2020)", 50_257, 2048, 12_288, 96),
]
for name, vocab, context, d, layers in models:
    n = gpt_params(vocab, context, d, layers)
    print(f"{name:21s} layers={layers:2d} width={d:5d} context={context:4d} params={n / 1e6:9.1f}M")
```

Vocabulary size, context length, width and depth for each model come from the papers. The printed totals should match the famous figures: 117 million, 124 million, 1.5 billion, 175 billion.

## Build 3: Where the parameters are

```python
n_small = gpt_params(50_257, 1024, 768, 12)
print(f"GPT-2 small exactly: {n_small:,}")
print(f"share of GPT-3's parameters inside the blocks: "
      f"{1 - (50_257 + 2048) * 12_288 / gpt_params(50_257, 2048, 12_288, 96):.1%}")
```

For GPT-3, more than 99% of the parameters are inside the blocks and under 1% in the embedding tables. In the tiny GPT it was the other way about. Width matters most: block parameters grow with the square of `d`.

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
GPT-1 (2018)          layers=12 width=  768 context= 512 params=    116.5M
GPT-2 small (2019)    layers=12 width=  768 context=1024 params=    124.4M
GPT-2 XL (2019)       layers=48 width= 1600 context=1024 params=   1557.6M
GPT-3 davinci (2020)  layers=96 width=12288 context=2048 params= 174604.3M
GPT-2 small exactly: 124,439,808
share of GPT-3's parameters inside the blocks: 99.6%
```

`GPT-2 small exactly: 124,439,808` is the number reported by every implementation of that model. Matching it to the last digit means your understanding of the architecture is complete.

**Break it on purpose.** Change `attention = 4 * (d * d + d)` to `attention = 3 * (d * d + d)` and run it again. These lines change:

```text
GPT-1 (2018)          layers=12 width=  768 context= 512 params=    109.4M
GPT-2 small (2019)    layers=12 width=  768 context=1024 params=    117.4M
GPT-2 XL (2019)       layers=48 width= 1600 context=1024 params=   1434.7M
GPT-3 davinci (2020)  layers=96 width=12288 context=2048 params= 160107.6M
GPT-2 small exactly: 117,352,704
```

This forgets the output matrix that recombines the attention heads. GPT-2 small comes out seven million short. Being able to check an exact count is what tells you a piece is missing.

## Take it further

- Add GPT-2 medium (1024 wide, 24 layers) and large (1280 wide, 36 layers) and check them against the published 355 and 774 million.
- At 2 bytes per parameter, how much memory does each model need? Which fit on a laptop?
- Compute how the count changes if the context length doubles, and if the width doubles. Which is cheap?
- Load the real GPT-2 weights with a library and count them, to confirm the figure independently.
