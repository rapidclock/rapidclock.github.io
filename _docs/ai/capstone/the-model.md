---
title: "Stage 3: The Model"
description: "Write the transformer of a 2026 language model in 230 lines of PyTorch, at laptop size. Then prove with six checks that the model you wrote is the model you meant, before you spend a night training it."
level: Advanced
time: 40 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/transformers/build-a-gpt/
  - /ai/images/pytorch/
  - /ai/frontier/modern-transformer-stack/
  - /ai/capstone/the-tokenizer/
next:
  - /ai/capstone/pre-training/
papers:
  - su-2021
  - shazeer-2020
  - ainslie-2023
  - xiong-2020
---

## The problem

You have built a transformer before, in [Build a GPT](/ai/transformers/build-a-gpt/). Writing this one takes an afternoon. It runs, and the loss falls. Is it right?

We wrote the model on this page, then removed one argument from one line, so that attention may look at later tokens as well as earlier ones. Nothing crashed. We trained both versions on the same small batch for 150 steps:

| | Loss after 150 steps | Continues its own first 8 tokens correctly |
| --- | --- | --- |
| The model as intended | 0.010 | yes |
| One argument missing | 0.012 | no |

By the loss the two are equally good. Only one of them can write. In training, the answer to every question is the next token, and the broken model could see it. When it writes there is no next token to look at.

On real data this bug shows up hours later, as a loss that is better than you hoped and text that is nonsense. You then spend the next day looking for the cause in the data, the tokenizer and the learning rate.

**How do you know that the model you wrote is the model you meant, before you train it?**

## Building the idea

### Step 1: What goes into a block in 2026

The model is a stack of blocks, as in [The Transformer](/ai/transformers/transformer-architecture/). The parts inside a block changed between GPT-2 and today, and [The Modern Stack](/ai/frontier/modern-transformer-stack/) explains why. Here you build the current version. The last column is what each choice costs or saves in the model of this capstone, which has 5,364,992 weights.

| Part | GPT-2, 2019 | Here | At our size |
| --- | --- | --- | --- |
| Where a token is | a learned vector per position, added once | queries and keys are turned by their position in every block (RoPE) | 65,536 weights fewer, and no last position |
| Normalisation | layer norm | RMSNorm, before each sublayer | a little faster |
| The MLP | four times as wide, GELU | SwiGLU: one half of a layer switches the other half on and off | the same number of weights by design |
| Keys and values | one set per head | 4 sets shared by 8 heads (grouped-query attention) | 393,216 weights fewer, and half the cache |
| Biases | everywhere | none | about 18,000 weights fewer |
| Output layer | the embedding table, used again | the same | 1,048,576 weights saved |
| Dropout | 10% | none | see [Stage 4](/ai/capstone/pre-training/) |

None of these is dramatic alone at this size. You use them because you will find them in the open models of 2026, though not every model uses all of them, and because each one is a place where a wiring mistake can hide.

### Step 2: A model small enough to count

For this page the model is shrunk until you can check it with a pencil: 300 tokens, vectors of 64 numbers, 3 blocks, 4 heads sharing 2 sets of keys and values, texts of 32 tokens.

Count its weights before you build it.

- **Embedding.** One row of 64 numbers per token: 300 × 64 = 19,200.
- **Attention, per block.** A matrix for the queries, 64 × 64. One for keys and values together: 2 sets of each, 16 numbers per head, so 64 × 64 again. One that writes the result back, 64 × 64. Together 12,288, and 36,864 for three blocks.
- **MLP, per block.** Its middle has 168 numbers (8/3 of the width, rounded to a multiple of 8). The way up makes two halves of 168, the way down takes one: 64 × 336 + 168 × 64 = 32,256, and 96,768 for three blocks.
- **Norms.** Two per block and one at the end, 64 numbers each: 448.

That makes 153,280. The first check builds the model and counts what PyTorch made:

```text
1. weights: 153,280 counted, 153,280 by hand
```

It looks too simple to be worth a line. We left `bias=False` off a single layer, as you would by forgetting it, and the count became 153,472. The same check finds an output layer that was meant to share the embedding table and does not. In the full model that is a fifth of all the weights.

### Step 3: What a model that knows nothing should score

Before any training the model has no reason to prefer one token. It should spread its bets evenly over all 300, and an even bet costs [ln(300) = 5.704](/ai/math/entropy-and-cross-entropy/).

```text
2. loss before any training: 5.701, and a model that knows nothing should score ln(300) = 5.704
```

This is a check of the starting weights. They are drawn at random with a spread of 0.02, and the two layers in each block that write into the stream start smaller still, so that six of them added together do not swamp the token's own vector. With a spread of 0.2 the same check reads:

```text
2. loss before any training: 7.062, and a model that knows nothing should score ln(300) = 5.704
```

A model that starts above the even bet is confidently wrong about something it has never seen. The first steps of training go into unlearning that.

### Step 4: The future must not leak

A language model at position 20 may use tokens 0 to 20 and nothing after. The **causal mask** enforces it, and the opening of this page showed what happens without it.

The test is direct. Change token 20 and see which scores move.

```text
3. change token 20: scores before it move by 0.0e+00, scores from it on by 1.52
```

Exactly zero before, and a lot after. Without the mask, the scores before position 20 moved by 0.03. The number is small, because an untrained model attends to everything a little. A good check does not need it to be large. It needs it to be zero.

### Step 5: Two ways to run it must agree

To write, the model is run once per new token. Reading the whole text again each time works and is slow. With a [KV cache](/ai/frontier/modern-transformer-stack/) each block keeps the keys and values of the tokens it has seen, and only the new token is computed. For the full-size model on one processor core, writing 240 tokens took 7.1 seconds without a cache and 1.1 seconds with it.

A cache is a second path through the same code, and a second path is a second chance to get it wrong. Three things must hold on that path. The keys and values must be stored. A token must see all of the stored past and none of its future. And the new token must be turned by its true position, which is the number of tokens already stored.

The check feeds the same 32 tokens in four pieces through a cache and compares with one pass over all of them. Then it writes 16 tokens both ways.

```text
4. with a cache, scores differ by at most 2.4e-07, and 16 generated tokens are the same as without: True
```

We broke each of the three in turn:

| Planted bug | Scores differ by |
| --- | --- |
| keys and values are never stored | 0.38 |
| with a cache, a token sees one token ahead | 0.31 |
| with a cache, positions start again from 0 | 0.003 |

In all three cases the 16 tokens still came out the same. An untrained model's choices hang on its last token far more than on anything else. So compare the **scores**. Comparing only the chosen tokens would have passed all three bugs.

### Step 6: Distance counts, place does not

[Rotary positions](/ai/frontier/modern-transformer-stack/) turn each query and key by an angle that grows with its position. The score between two tokens then depends on how far apart they are and not on where they stand. That gives two things to test.

**Move the whole text.** Give the same 32 tokens the positions 64 to 95. Every distance is unchanged, so every score must be.

**Swap two tokens.** Exchange tokens 3 and 4. To a model without positions a text is a bag of tokens, and the last position's scores would not change at all.

```text
5. the same text 64 places further along: scores move by 2.4e-07. Two early tokens swapped, in a model of one block: the last scores move by 0.019
```

The swap is tested in a model of one block whose weights are made four times larger. In a fresh model attention is spread almost evenly, and the order of two tokens changes the result only in the fourth decimal. Larger weights make its attention choosy enough to measure.

| Planted bug | Moved along | Swapped |
| --- | --- | --- |
| none | 0.0000002 | 0.019 |
| only the queries are turned | 0.006 | 0.000 |
| nothing is turned | 0 | 0.000 |

Both broken models passed every other check on this page, including the last one. They learn a small batch by heart perfectly well.

### Step 7: Can it learn at all?

The last check trains. One batch of two texts, 62 predictions, the same batch 150 times. A model with 153,280 weights should learn 62 answers by heart in seconds. Then it is given the first 8 tokens of a text and must continue with the right 24.

```text
6. loss on one batch after 150 steps: 0.010; continues its first 8 tokens with the right 24: True
```

It is the only check that runs the whole machine: gradients flow through every part, and the writing loop runs on a model that has something to say. We removed the shortcut around the MLP, so that each block returned the MLP's result in place of adding it to the stream. Five checks passed. This one read:

```text
6. loss on one batch after 150 steps: 3.331; continues its first 8 tokens with the right 24: False
```

### Step 8: What six checks cannot see

Here is every bug we planted, and the checks that noticed.

| Planted bug | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| a bias left on | **fails** | | | | | |
| weights start ten times larger | | **fails** | | | **fails** | |
| no causal mask | | | **fails** | **fails** | | **fails** |
| cache never filled | | | | **fails** | | **fails** |
| cached mask off by one | | | | **fails** | | |
| cached positions start at 0 | | | | **fails** | | |
| only the queries are turned | | | | | **fails** | |
| nothing is turned | | | | | **fails** | |
| the MLP replaces the stream | | | | | | **fails** |
| the last norm is forgotten | | | | | | |

Six of the ten are caught by one check only. Drop that check and the bug goes into your training run.

The last row passes everything. Reading the scores without the final norm is a different design, and it is not broken wiring. These checks cannot tell you which of two working designs writes better stories. Only training both on real text can, and that is the next stage.

## What people get wrong

- **"The loss is falling, so the model is right."** The model without a mask had a falling loss, and so did the one without positions. A falling loss says the optimiser found something to exploit.
- **"The shapes match, so the wiring is right."** Every bug on this page has correct shapes. A wrong mask and a right mask are the same size.
- **"A cache trades a little accuracy for speed."** It is the same arithmetic in a different order, and check 4 holds it to a difference of 0.0000002. A cache that changes the answer is a bug.
- **"Sharing keys and values means fewer heads."** There are still 8 heads with 8 sets of queries. They read from 4 sets of keys and values, so two heads ask different questions of the same notes.
- **"I ran the checks when I wrote it."** They take four seconds. Run them after every change to the model, and before every long training run.

## Try it yourself

{% include viz.html type="model-checks" %}

Every number in it was printed by this page's program, with one line changed.

1. Leave **Plant a bug** on "No causal mask" and press **Run the checks**. Before each step, say whether the check will pass.
2. Choose **Cached positions start at zero**. Note how small the failing number is, and that the tokens came out the same.
3. Choose **No positions at all**, and then **Only the queries are turned**. Which half of check 5 catches which?
4. Choose **The MLP replaces the stream**. Five checks pass. What does the sixth do that the others do not?
5. Choose **The last norm is forgotten** and read the last caption.

## Build it by hand

The program is `model.py`, 230 lines: <a href="/assets/labs/llm/model.py" download>model.py</a>. It needs PyTorch and nothing from the earlier stages, so you can run it now. The other stages import it.

### Build 1: The size, and a norm

```python
import math
import sys
from dataclasses import dataclass

import torch
import torch.nn as nn
import torch.nn.functional as F


@dataclass
class Size:
    vocab: int = 4096        # tokens the tokenizer can produce
    dim: int = 256           # numbers in the residual stream
    depth: int = 6           # blocks
    heads: int = 8           # attention heads, each with its own queries
    kv_heads: int = 4        # sets of keys and values that the heads share
    context: int = 256       # longest sequence it is trained on


class RMSNorm(nn.Module):
    """Divide a vector by its root mean square, then let each number have its own learned scale."""
    def __init__(self, dim: int):
        super().__init__()
        self.scale = nn.Parameter(torch.ones(dim))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x * torch.rsqrt(x.float().pow(2).mean(-1, keepdim=True) + 1e-6).to(x.dtype) * self.scale
```

Everything about the model's shape is in `Size`, and a save point will store it next to the weights. `RMSNorm` divides each vector by its root mean square and multiplies by a learned scale. It computes in 32-bit numbers even when the rest of the model runs in 16-bit, because squaring small 16-bit numbers loses too much.

### Build 2: Turn a vector by its position

```python
def turn(x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor) -> torch.Tensor:
    """Rotary positions: pair number i with number i + half, and rotate each pair by its position's angle."""
    a, b = x.chunk(2, -1)
    return torch.cat([a * cos - b * sin, a * sin + b * cos], -1)
```

The vector is cut into two halves. Number `i` of the first half and number `i` of the second form a pair, an arrow on a plane, and each pair is turned by its own angle. `cos` and `sin` hold those angles for the positions in question, one row per position.

### Build 3: Attention, with shared keys and a cache

```python
class Attention(nn.Module):
    def __init__(self, s: Size):
        super().__init__()
        self.heads, self.kv_heads, self.each = s.heads, s.kv_heads, s.dim // s.heads
        self.query = nn.Linear(s.dim, s.dim, bias=False)
        self.key_value = nn.Linear(s.dim, 2 * s.kv_heads * self.each, bias=False)
        self.out = nn.Linear(s.dim, s.dim, bias=False)

    def forward(self, x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor, cache: dict | None = None) -> torch.Tensor:
        n, t, _ = x.shape
        q = self.query(x).view(n, t, self.heads, self.each).transpose(1, 2)
        k, v = self.key_value(x).view(n, t, 2, self.kv_heads, self.each).permute(2, 0, 3, 1, 4)
        q, k = turn(q, cos, sin), turn(k, cos, sin)
        mask = None
        if cache is not None:                              # generating: earlier keys and values are kept, not recomputed
            if "k" in cache:
                k, v = torch.cat([cache["k"], k], 2), torch.cat([cache["v"], v], 2)
            cache["k"], cache["v"] = k, v
            mask = torch.ones(t, k.shape[2], dtype=torch.bool, device=x.device).tril(k.shape[2] - t)
        share = self.heads // self.kv_heads                # each set of keys and values serves this many heads
        k, v = k.repeat_interleave(share, 1), v.repeat_interleave(share, 1)
        y = F.scaled_dot_product_attention(q, k, v, attn_mask=mask, is_causal=mask is None)
        return self.out(y.transpose(1, 2).reshape(n, t, -1))
```

One matrix makes keys and values for all 4 sets at once. Queries and keys are turned, and values are not: position decides who is listened to, and what is said stays as it is.

With a cache, the new keys and values are appended to the stored ones. PyTorch's `is_causal` lets query `i` see keys 0 to `i`, which is wrong once stored keys sit in front. So the mask is written out: row `i` of the new tokens may see everything stored and the new tokens up to itself. `repeat_interleave` then hands each set of keys and values to the two heads that share it.

### Build 4: A block

```python
class Block(nn.Module):
    def __init__(self, s: Size):
        super().__init__()
        hidden = 8 * round(s.dim * 8 / 3 / 8)              # SwiGLU has three matrices, so 8/3 keeps the cost of a 4x MLP
        self.norm1, self.norm2, self.attention = RMSNorm(s.dim), RMSNorm(s.dim), Attention(s)
        self.up, self.down = nn.Linear(s.dim, 2 * hidden, bias=False), nn.Linear(hidden, s.dim, bias=False)

    def forward(self, x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor, cache: dict | None = None) -> torch.Tensor:
        x = x + self.attention(self.norm1(x), cos, sin, cache)
        gate, value = self.up(self.norm2(x)).chunk(2, -1)
        return x + self.down(F.silu(gate) * value)
```

`up` makes two halves. One goes through SiLU and becomes a **gate**, a number near 0 to switch its partner off or a large one to let it through. This is SwiGLU. It has three matrices where the old MLP had two, so the middle is 8/3 of the width where it used to be 4 times: the same number of weights. Each sublayer reads a normalised copy of the stream and **adds** its result to the stream.

### Build 5: The model

```python
class TinyLLM(nn.Module):
    def __init__(self, s: Size):
        super().__init__()
        self.size = s
        self.embed = nn.Embedding(s.vocab, s.dim)
        self.blocks = nn.ModuleList(Block(s) for _ in range(s.depth))
        self.norm = RMSNorm(s.dim)
        each = s.dim // s.heads
        speeds = 1 / 10000 ** (torch.arange(0, each, 2) / each)      # one speed for each pair: fast first, slow last
        angles = torch.arange(4 * s.context)[:, None] * speeds
        self.register_buffer("cos", angles.cos(), persistent=False)
        self.register_buffer("sin", angles.sin(), persistent=False)
        for name, p in self.named_parameters():
            if p.ndim > 1:                                 # layers that write into the stream start small, so that
                last = name.endswith(("out.weight", "down.weight"))    # twelve of them together do not swamp it
                nn.init.normal_(p, std=0.02 / math.sqrt(2 * s.depth) if last else 0.02)

    def forward(self, tokens: torch.Tensor, prefix: torch.Tensor | None = None, cache: list | None = None,
                start: int = 0) -> torch.Tensor:
        """Scores for the next token at every position. `prefix` is vectors to put in front (a picture, later)."""
        x = self.embed(tokens)
        if prefix is not None:
            x = torch.cat([prefix.to(x.dtype), x], 1)
        if cache and "k" in cache[0]:
            start = cache[0]["k"].shape[2]                 # with a cache, the position is however much is stored
        cos, sin = self.cos[start:start + x.shape[1]], self.sin[start:start + x.shape[1]]
        for i, block in enumerate(self.blocks):
            x = block(x, cos, sin, None if cache is None else cache[i])
        return self.norm(x) @ self.embed.weight.T          # the table that reads tokens also scores them
```

The angles are computed once, for four times the training length, so that a picture can be put in front of the text later and the model can write past its training length. They are not saved with the weights, since they can always be computed again.

The last line is **weight tying**. The table that turns a token into a vector is used, turned round, to turn the final vector into a score for every token. `prefix` is for [Stage 8](/ai/capstone/eyes/): vectors that are not tokens, placed in front.

### Build 6: Writing

```python
    @torch.no_grad()
    def generate(self, prompts: list[list[int]], limit: int, stop: int, temperature: float = 0.8, top_p: float = 0.9,
                 prefix: torch.Tensor | None = None, seed: int | None = None):
        """Continue every prompt. Yields one list per step: the new token of each row, or None once it has stopped.

        All rows move through the positions together. A row that still has prompt left is fed its prompt;
        the others are fed what they just chose. So rows of different lengths share one cache, without padding.
        A row also stops at the end of the context: the model never trained on positions beyond it.
        """
        self.eval()
        device = self.embed.weight.device
        rng = torch.Generator().manual_seed(seed) if seed is not None else None
        cache, shortest = [{} for _ in self.blocks], min(len(p) for p in prompts)
        room = self.size.context - (0 if prefix is None else prefix.shape[1])    # positions the model was trained on
        tokens = torch.tensor([p[:shortest] for p in prompts], device=device)
        scores = self(tokens, prefix, cache)[:, -1]
        done = [False] * len(prompts)
        for step in range(shortest, max(len(p) for p in prompts) + limit):
            chosen = pick(scores.float().cpu(), temperature, top_p, rng).tolist()
            out = []
            for i, p in enumerate(prompts):
                if step < len(p):
                    chosen[i] = p[step]                    # still reading this row's prompt
                    out.append(None)
                elif done[i] or step >= min(len(p) + limit, room):
                    done[i] = True
                    out.append(None)
                else:
                    done[i] = chosen[i] == stop
                    out.append(chosen[i])
            if any(o is not None for o in out):
                yield out
            if all(done):
                return
            scores = self(torch.tensor(chosen, device=device)[:, None], cache=cache)[:, -1]


def pick(scores: torch.Tensor, temperature: float, top_p: float, rng: torch.Generator | None = None) -> torch.Tensor:
    """Sample one token for each row: temperature first, then keep the smallest set of tokens worth top_p."""
    if temperature == 0:
        return scores.argmax(-1)
    p = F.softmax(scores / temperature, -1)
    ranked, order = p.sort(-1, descending=True)
    ranked[ranked.cumsum(-1) - ranked > top_p] = 0         # drop a token if those before it already reach top_p
    return order.gather(-1, torch.multinomial(ranked, 1, generator=rng)).squeeze(-1)
```

`generate` continues several prompts at once, which the tests of later stages need. The prompts have different lengths, and padding the short ones would shift their positions. So all rows move through the positions together, and a row that still has prompt left is fed its prompt while the others are fed what they just chose.

`pick` applies [temperature and top-p](/ai/transformers/sampling/). Temperature 0 takes the most likely token and makes the checks repeatable.

### Build 7: Count the weights

```python
def count(model: nn.Module) -> dict[str, int]:
    """Weights by part. The embedding is counted once, although it is used at both ends."""
    block = model.blocks[0]
    parts = {"embedding": model.embed.weight.numel(),
             "attention": sum(p.numel() for p in block.attention.parameters()) * len(model.blocks),
             "mlp": (block.up.weight.numel() + block.down.weight.numel()) * len(model.blocks)}
    parts["norms"] = sum(p.numel() for p in model.parameters()) - sum(parts.values())
    return parts
```

### Build 8: The first three checks

```python
def checks() -> None:
    torch.manual_seed(0)
    s = Size(vocab=300, dim=64, depth=3, heads=4, kv_heads=2, context=32)
    model = TinyLLM(s).eval()
    x = torch.randint(0, s.vocab, (2, 32))

    parts = count(model)
    hidden = 8 * round(s.dim * 8 / 3 / 8)
    by_hand = (s.vocab * s.dim + s.depth * (2 * s.dim * s.dim + s.dim * 2 * s.kv_heads * (s.dim // s.heads))
               + s.depth * 3 * s.dim * hidden + (2 * s.depth + 1) * s.dim)
    print(f"1. weights: {sum(parts.values()):,} counted, {by_hand:,} by hand")
    assert sum(parts.values()) == by_hand

    loss = F.cross_entropy(model(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten()).item()
    print(f"2. loss before any training: {loss:.3f}, and a model that knows nothing should score ln({s.vocab}) = "
          f"{math.log(s.vocab):.3f}")
    assert abs(loss - math.log(s.vocab)) < 0.1

    changed = x.clone()
    changed[:, 20] = (changed[:, 20] + 1) % s.vocab
    before, after = model(x), model(changed)
    early, late = (before - after)[:, :20].abs().max().item(), (before - after)[:, 20:].abs().max().item()
    print(f"3. change token 20: scores before it move by {early:.1e}, scores from it on by {late:.2f}")
    assert early < 1e-5 < late
```

### Build 9: The cache and the positions

This build and the next go on inside `checks()`: type them four spaces in, below Build 8.

```python
cache, pieces = [{} for _ in model.blocks], []
for a, b in ((0, 5), (5, 6), (6, 20), (20, 32)):      # the same text in four pieces, with a cache
    pieces.append(model(x[:, a:b], cache=cache))
gap = (torch.cat(pieces, 1) - before).abs().max().item()
slow = x[:1, :8]
for _ in range(16):                                   # the slow way: read the whole text again for every new token
    slow = torch.cat([slow, model(slow)[:, -1:].argmax(-1)], 1)
fast = [o[0] for o in model.generate([x[0, :8].tolist()], 16, stop=-1, temperature=0)]
print(f"4. with a cache, scores differ by at most {gap:.1e}, and 16 generated tokens are the same as without: "
      f"{fast == slow[0, 8:].tolist()}")
assert gap < 1e-4 and fast == slow[0, 8:].tolist()

one = TinyLLM(Size(vocab=300, dim=64, depth=1, heads=4, kv_heads=2, context=32)).eval()
with torch.no_grad():
    for p in one.parameters():
        p *= 4                                         # a fresh model attends almost evenly: make it choosy
swapped = x.clone()
swapped[:, [3, 4]] = swapped[:, [4, 3]]               # one block without positions could not tell these apart
moved, order = (model(x, start=64) - before).abs().max().item(), (one(swapped) - one(x))[:, -1].abs().max().item()
print(f"5. the same text 64 places further along: scores move by {moved:.1e}. Two early tokens swapped, in a model "
      f"of one block: the last scores move by {order:.3f}")
assert moved < 1e-4 and order > 1e-3
```

### Build 10: Learn one batch

```python
model.train()
opt = torch.optim.AdamW(model.parameters(), lr=3e-3)
for step in range(150):                                # one batch, again and again: can it learn at all?
    loss = F.cross_entropy(model(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten())
    opt.zero_grad()
    loss.backward()
    opt.step()
prompt = x[0, :8].tolist()
said = [o[0] for o in model.generate([prompt], 24, stop=-1, temperature=0)]
print(f"6. loss on one batch after 150 steps: {loss.item():.3f}; continues its first 8 tokens with the right 24: "
      f"{said == x[0, 8:].tolist()}")
assert loss.item() < 0.1 and said == x[0, 8:].tolist()
```

### Check it

Run `python model.py`. It takes about four seconds and prints the six lines from the steps above. Then:

```text
$ python model.py count
embedding   1,048,576   20%
attention   1,179,648   22%
mlp         3,133,440   58%
norms           3,328    0%
total       5,364,992
```

This is the model that the next stage trains. More than half of it is MLP.

**Break it on purpose.** Each of these is one line. Predict the check that fails, then run it.

1. In `Attention.forward`, remove `is_causal=mask is None` from the call. Check 3 stops with "scores before it move by 3.0e-02".
2. In `TinyLLM.__init__`, replace the `std=` expression by `std=0.2`. Check 2 stops at 7.062.
3. In `Attention.forward`, turn only the queries: `q, k = turn(q, cos, sin), k`. Checks 1 to 4 pass, and check 5 reports that moving the text changed the scores by 6.3e-03.
4. In `TinyLLM.forward`, replace the line `start = cache[0]["k"].shape[2]` by `start = 0`. Check 4 stops at 3.1e-03.

Put each line back before the next.

### Take it further

1. Add a check of your own: with `prefix` set to random vectors, the scores of the text positions must not depend on tokens that come later. Stage 8 relies on it.
2. Give every head its own keys and values (`kv_heads=8`). How many weights does `count` report, and how large is the cache after 256 tokens?
3. Replace SwiGLU by a GELU layer four times the width. Confirm that the count barely changes. Keep the file: Stage 4 can train both.
4. Time `generate` at 200, 400 and 800 tokens with and without a cache. Without one the time per token grows with the length. With one it stays nearly flat.
5. Write a check that fails when the final norm is forgotten. It is harder than it sounds, and trying will show you what kind of thing a wiring check can see.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
model(tokens):
    x = embedding[tokens]
    for each block:
        q, k, v = queries(norm(x)), keys(norm(x)), values(norm(x))
        turn q and k by their positions
        x = x + write(attention(q, k, v, only looking back))
        gate, value = up(norm(x)) in two halves
        x = x + down(silu(gate) * value)
    return norm(x) · embedding, turned round

checks, all on a model small enough to count:
    1  weights built            = weights counted by hand
    2  loss before training     ≈ ln(vocabulary)
    3  change a token           → earlier scores move by exactly 0
    4  pieces through a cache   = one pass over everything
    5  move the text            → nothing changes
       swap two tokens          → something does
    6  one batch, 150 steps     → loss near 0, and it recites the batch
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Stage 3 of the capstone: the model. A decoder-only transformer with the parts a 2026 model uses, at laptop size.

    python model.py            six checks that catch the usual bugs (needs no data, takes seconds)
    python model.py count      the weights of the default size, part by part
"""
import math
import sys
from dataclasses import dataclass

import torch
import torch.nn as nn
import torch.nn.functional as F

DEVICE = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"


@dataclass
class Size:
    vocab: int = 4096        # tokens the tokenizer can produce
    dim: int = 256           # numbers in the residual stream
    depth: int = 6           # blocks
    heads: int = 8           # attention heads, each with its own queries
    kv_heads: int = 4        # sets of keys and values that the heads share
    context: int = 256       # longest sequence it is trained on


class RMSNorm(nn.Module):
    """Divide a vector by its root mean square, then let each number have its own learned scale."""
    def __init__(self, dim: int):
        super().__init__()
        self.scale = nn.Parameter(torch.ones(dim))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x * torch.rsqrt(x.float().pow(2).mean(-1, keepdim=True) + 1e-6).to(x.dtype) * self.scale


def turn(x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor) -> torch.Tensor:
    """Rotary positions: pair number i with number i + half, and rotate each pair by its position's angle."""
    a, b = x.chunk(2, -1)
    return torch.cat([a * cos - b * sin, a * sin + b * cos], -1)


class Attention(nn.Module):
    def __init__(self, s: Size):
        super().__init__()
        self.heads, self.kv_heads, self.each = s.heads, s.kv_heads, s.dim // s.heads
        self.query = nn.Linear(s.dim, s.dim, bias=False)
        self.key_value = nn.Linear(s.dim, 2 * s.kv_heads * self.each, bias=False)
        self.out = nn.Linear(s.dim, s.dim, bias=False)

    def forward(self, x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor, cache: dict | None = None) -> torch.Tensor:
        n, t, _ = x.shape
        q = self.query(x).view(n, t, self.heads, self.each).transpose(1, 2)
        k, v = self.key_value(x).view(n, t, 2, self.kv_heads, self.each).permute(2, 0, 3, 1, 4)
        q, k = turn(q, cos, sin), turn(k, cos, sin)
        mask = None
        if cache is not None:                              # generating: earlier keys and values are kept, not recomputed
            if "k" in cache:
                k, v = torch.cat([cache["k"], k], 2), torch.cat([cache["v"], v], 2)
            cache["k"], cache["v"] = k, v
            mask = torch.ones(t, k.shape[2], dtype=torch.bool, device=x.device).tril(k.shape[2] - t)
        share = self.heads // self.kv_heads                # each set of keys and values serves this many heads
        k, v = k.repeat_interleave(share, 1), v.repeat_interleave(share, 1)
        y = F.scaled_dot_product_attention(q, k, v, attn_mask=mask, is_causal=mask is None)
        return self.out(y.transpose(1, 2).reshape(n, t, -1))


class Block(nn.Module):
    def __init__(self, s: Size):
        super().__init__()
        hidden = 8 * round(s.dim * 8 / 3 / 8)              # SwiGLU has three matrices, so 8/3 keeps the cost of a 4x MLP
        self.norm1, self.norm2, self.attention = RMSNorm(s.dim), RMSNorm(s.dim), Attention(s)
        self.up, self.down = nn.Linear(s.dim, 2 * hidden, bias=False), nn.Linear(hidden, s.dim, bias=False)

    def forward(self, x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor, cache: dict | None = None) -> torch.Tensor:
        x = x + self.attention(self.norm1(x), cos, sin, cache)
        gate, value = self.up(self.norm2(x)).chunk(2, -1)
        return x + self.down(F.silu(gate) * value)


class TinyLLM(nn.Module):
    def __init__(self, s: Size):
        super().__init__()
        self.size = s
        self.embed = nn.Embedding(s.vocab, s.dim)
        self.blocks = nn.ModuleList(Block(s) for _ in range(s.depth))
        self.norm = RMSNorm(s.dim)
        each = s.dim // s.heads
        speeds = 1 / 10000 ** (torch.arange(0, each, 2) / each)      # one speed for each pair: fast first, slow last
        angles = torch.arange(4 * s.context)[:, None] * speeds
        self.register_buffer("cos", angles.cos(), persistent=False)
        self.register_buffer("sin", angles.sin(), persistent=False)
        for name, p in self.named_parameters():
            if p.ndim > 1:                                 # layers that write into the stream start small, so that
                last = name.endswith(("out.weight", "down.weight"))    # twelve of them together do not swamp it
                nn.init.normal_(p, std=0.02 / math.sqrt(2 * s.depth) if last else 0.02)

    def forward(self, tokens: torch.Tensor, prefix: torch.Tensor | None = None, cache: list | None = None,
                start: int = 0) -> torch.Tensor:
        """Scores for the next token at every position. `prefix` is vectors to put in front (a picture, later)."""
        x = self.embed(tokens)
        if prefix is not None:
            x = torch.cat([prefix.to(x.dtype), x], 1)
        if cache and "k" in cache[0]:
            start = cache[0]["k"].shape[2]                 # with a cache, the position is however much is stored
        cos, sin = self.cos[start:start + x.shape[1]], self.sin[start:start + x.shape[1]]
        for i, block in enumerate(self.blocks):
            x = block(x, cos, sin, None if cache is None else cache[i])
        return self.norm(x) @ self.embed.weight.T          # the table that reads tokens also scores them

    @torch.no_grad()
    def generate(self, prompts: list[list[int]], limit: int, stop: int, temperature: float = 0.8, top_p: float = 0.9,
                 prefix: torch.Tensor | None = None, seed: int | None = None):
        """Continue every prompt. Yields one list per step: the new token of each row, or None once it has stopped.

        All rows move through the positions together. A row that still has prompt left is fed its prompt;
        the others are fed what they just chose. So rows of different lengths share one cache, without padding.
        A row also stops at the end of the context: the model never trained on positions beyond it.
        """
        self.eval()
        device = self.embed.weight.device
        rng = torch.Generator().manual_seed(seed) if seed is not None else None
        cache, shortest = [{} for _ in self.blocks], min(len(p) for p in prompts)
        room = self.size.context - (0 if prefix is None else prefix.shape[1])    # positions the model was trained on
        tokens = torch.tensor([p[:shortest] for p in prompts], device=device)
        scores = self(tokens, prefix, cache)[:, -1]
        done = [False] * len(prompts)
        for step in range(shortest, max(len(p) for p in prompts) + limit):
            chosen = pick(scores.float().cpu(), temperature, top_p, rng).tolist()
            out = []
            for i, p in enumerate(prompts):
                if step < len(p):
                    chosen[i] = p[step]                    # still reading this row's prompt
                    out.append(None)
                elif done[i] or step >= min(len(p) + limit, room):
                    done[i] = True
                    out.append(None)
                else:
                    done[i] = chosen[i] == stop
                    out.append(chosen[i])
            if any(o is not None for o in out):
                yield out
            if all(done):
                return
            scores = self(torch.tensor(chosen, device=device)[:, None], cache=cache)[:, -1]


def pick(scores: torch.Tensor, temperature: float, top_p: float, rng: torch.Generator | None = None) -> torch.Tensor:
    """Sample one token for each row: temperature first, then keep the smallest set of tokens worth top_p."""
    if temperature == 0:
        return scores.argmax(-1)
    p = F.softmax(scores / temperature, -1)
    ranked, order = p.sort(-1, descending=True)
    ranked[ranked.cumsum(-1) - ranked > top_p] = 0         # drop a token if those before it already reach top_p
    return order.gather(-1, torch.multinomial(ranked, 1, generator=rng)).squeeze(-1)


def count(model: nn.Module) -> dict[str, int]:
    """Weights by part. The embedding is counted once, although it is used at both ends."""
    block = model.blocks[0]
    parts = {"embedding": model.embed.weight.numel(),
             "attention": sum(p.numel() for p in block.attention.parameters()) * len(model.blocks),
             "mlp": (block.up.weight.numel() + block.down.weight.numel()) * len(model.blocks)}
    parts["norms"] = sum(p.numel() for p in model.parameters()) - sum(parts.values())
    return parts


def checks() -> None:
    torch.manual_seed(0)
    s = Size(vocab=300, dim=64, depth=3, heads=4, kv_heads=2, context=32)
    model = TinyLLM(s).eval()
    x = torch.randint(0, s.vocab, (2, 32))

    parts = count(model)
    hidden = 8 * round(s.dim * 8 / 3 / 8)
    by_hand = (s.vocab * s.dim + s.depth * (2 * s.dim * s.dim + s.dim * 2 * s.kv_heads * (s.dim // s.heads))
               + s.depth * 3 * s.dim * hidden + (2 * s.depth + 1) * s.dim)
    print(f"1. weights: {sum(parts.values()):,} counted, {by_hand:,} by hand")
    assert sum(parts.values()) == by_hand

    loss = F.cross_entropy(model(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten()).item()
    print(f"2. loss before any training: {loss:.3f}, and a model that knows nothing should score ln({s.vocab}) = "
          f"{math.log(s.vocab):.3f}")
    assert abs(loss - math.log(s.vocab)) < 0.1

    changed = x.clone()
    changed[:, 20] = (changed[:, 20] + 1) % s.vocab
    before, after = model(x), model(changed)
    early, late = (before - after)[:, :20].abs().max().item(), (before - after)[:, 20:].abs().max().item()
    print(f"3. change token 20: scores before it move by {early:.1e}, scores from it on by {late:.2f}")
    assert early < 1e-5 < late

    cache, pieces = [{} for _ in model.blocks], []
    for a, b in ((0, 5), (5, 6), (6, 20), (20, 32)):      # the same text in four pieces, with a cache
        pieces.append(model(x[:, a:b], cache=cache))
    gap = (torch.cat(pieces, 1) - before).abs().max().item()
    slow = x[:1, :8]
    for _ in range(16):                                   # the slow way: read the whole text again for every new token
        slow = torch.cat([slow, model(slow)[:, -1:].argmax(-1)], 1)
    fast = [o[0] for o in model.generate([x[0, :8].tolist()], 16, stop=-1, temperature=0)]
    print(f"4. with a cache, scores differ by at most {gap:.1e}, and 16 generated tokens are the same as without: "
          f"{fast == slow[0, 8:].tolist()}")
    assert gap < 1e-4 and fast == slow[0, 8:].tolist()

    one = TinyLLM(Size(vocab=300, dim=64, depth=1, heads=4, kv_heads=2, context=32)).eval()
    with torch.no_grad():
        for p in one.parameters():
            p *= 4                                         # a fresh model attends almost evenly: make it choosy
    swapped = x.clone()
    swapped[:, [3, 4]] = swapped[:, [4, 3]]               # one block without positions could not tell these apart
    moved, order = (model(x, start=64) - before).abs().max().item(), (one(swapped) - one(x))[:, -1].abs().max().item()
    print(f"5. the same text 64 places further along: scores move by {moved:.1e}. Two early tokens swapped, in a model "
          f"of one block: the last scores move by {order:.3f}")
    assert moved < 1e-4 and order > 1e-3

    model.train()
    opt = torch.optim.AdamW(model.parameters(), lr=3e-3)
    for step in range(150):                                # one batch, again and again: can it learn at all?
        loss = F.cross_entropy(model(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten())
        opt.zero_grad()
        loss.backward()
        opt.step()
    prompt = x[0, :8].tolist()
    said = [o[0] for o in model.generate([prompt], 24, stop=-1, temperature=0)]
    print(f"6. loss on one batch after 150 steps: {loss.item():.3f}; continues its first 8 tokens with the right 24: "
          f"{said == x[0, 8:].tolist()}")
    assert loss.item() < 0.1 and said == x[0, 8:].tolist()


if __name__ == "__main__":
    if sys.argv[1:] == ["count"]:
        parts = count(TinyLLM(Size()))
        for name, n in parts.items():
            print(f"{name:10} {n:>10,}  {100 * n / sum(parts.values()):3.0f}%")
        print(f"{'total':10} {sum(parts.values()):>10,}")
    else:
        checks()
```

</div>
</div>

## Where it shows up

- **Open models of 2026.** RMSNorm before each sublayer, a gated MLP, rotary positions and no biases are the block of the Llama family and of most models built after it. Llama 3's smallest version has 32 heads that share 8 sets of keys and values, the same idea as the 8 and 4 here.
- **Every serving stack.** A KV cache is always on. When a provider bills "cached input tokens" at a lower price, it is selling you the reuse of these stored keys and values across requests.
- **Checks like these, in real projects.** The loss at the start, and learning one batch by heart, are the first things practitioners run on a new model. Comparing a fast path with a slow one is how inference engines are tested against the framework they copy.

## The papers

Each of these introduced one part of the block. The parts are explained on [The Transformer](/ai/transformers/transformer-architecture/), [Choosing the Layers](/ai/neural-networks/choosing-layers/) and [The Modern Stack](/ai/frontier/modern-transformer-stack/), and built here.

{% include paper.html id="su-2021" %}

{% include paper.html id="shazeer-2020" %}

{% include paper.html id="ainslie-2023" %}

{% include paper.html id="xiong-2020" %}

## Limits

- **The checks see wiring and not quality.** Ten bugs were planted and nine were caught. The tenth is a design choice, and so are the size of the model, the number of heads and the 8/3.
- **One seed, one size.** The numbers above come from one random start. Yours will match them if your PyTorch draws the same random numbers, and will be close if it does not.
- **Two machines.** Everything here ran on a server processor, and the six checks also pass on the graphics chip of an Apple M1 Max laptop, where the program runs unchanged. The program also picks an NVIDIA graphics card when it finds one, and we could not test that path.
- **No dropout, no long texts.** Both are decisions about training and are taken in the next stage. The model can be run past 256 tokens, up to 1,024. How well it writes there is another question.

## Check yourself

<details class="check">
<summary>Your new model's loss before training is 9.1, with a vocabulary of 4,096. What do you look at?</summary>
<p>An even bet costs ln(4,096) = 8.32, so the model starts out confidently wrong. Look at how the weights are initialised, above all the layers that write into the stream and the embedding. If the output layer has its own table, check its spread too.</p>
</details>

<details class="check">
<summary>Check 4 compares scores. Why is it not enough to compare the tokens that are generated?</summary>
<p>Three different cache bugs changed the scores by 0.38, 0.31 and 0.003 and still produced the same 16 tokens, because an untrained model's choice hangs mostly on its last token. The tokens agree by luck, and after training they would not.</p>
</details>

<details class="check">
<summary>A model without any positions passed check 6. How can it recite a text if it cannot tell the order of its tokens?</summary>
<p>The batch is random, so after 8 tokens the bag of tokens seen so far, a token seen twice counting twice, is different at every position, and a bag is enough to name the next token. Real language reuses the same words in different orders, and there the model would be badly held back. This is why check 5 exists.</p>
</details>

<details class="check">
<summary>You change the model to use 2 sets of keys and values instead of 4. Which checks would you expect to need editing, and which should pass untouched?</summary>
<p>None of them. The count by hand in check 1 is a formula in the fields of <code>Size</code>, <code>kv_heads</code> among them, and the checks build their own small model in any case. The other five test behaviour that must not depend on how many sets there are. All six pass as they stand.</p>
</details>

<details class="check">
<summary>Why are the values not turned by their position?</summary>
<p>Position should decide which tokens a head listens to, and that is settled by queries and keys. A value is what the token then contributes. If it were turned too, the same word would contribute something different at every place in the text, and the whole text moved 64 places along would no longer give the same scores.</p>
</details>
