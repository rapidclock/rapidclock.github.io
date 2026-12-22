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
