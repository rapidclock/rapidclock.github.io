"""Stage 0 of the capstone: what can this machine train in the time you have?

    python budget.py                       count the weights by hand, and time one small model (seconds)
    python budget.py measure --hours 2     time every size on this machine and say what two hours buy
    python budget.py measure --half        the same with 16-bit arithmetic
"""
import argparse
import sys
import time

import torch

from model import DEVICE, Size, TinyLLM

SIZES = {                                  # name: width, blocks, heads, sets of keys and values
    "xs": (128, 4, 4, 2),
    "s": (192, 6, 6, 3),
    "m": (256, 6, 8, 4),
    "l": (384, 8, 8, 4),
}
STORIES = 70_000_000                       # tokens in the slice of the corpus that the capstone trains on


def size_of(name: str, vocab: int = 4096, context: int = 256) -> Size:
    dim, depth, heads, kv_heads = SIZES[name]
    return Size(vocab=vocab, dim=dim, depth=depth, heads=heads, kv_heads=kv_heads, context=context)


def weights(s: Size) -> dict[str, int]:
    """Count the weights with a pencil. No model is built."""
    each = s.dim // s.heads                               # numbers per attention head
    hidden = 8 * round(s.dim * 8 / 3 / 8)                 # the middle of the MLP: 8/3 of the width, rounded to a multiple of 8
    parts = {
        "embedding": s.vocab * s.dim,                     # one row per token. The output layer reuses it, so it counts once
        "attention": s.depth * (s.dim * s.dim             # queries
                                + s.dim * 2 * s.kv_heads * each   # keys and values, shared between heads
                                + s.dim * s.dim),         # the layer that writes the result back
        "mlp": s.depth * (s.dim * 2 * hidden + hidden * s.dim),   # up to two halves (one is the gate), and back down
        "norms": (2 * s.depth + 1) * s.dim,               # two per block and one at the end
    }
    parts["total"] = sum(parts.values())
    return parts


def peak() -> str:
    """The most memory this program has held so far. Sizes are timed from small to large, so it belongs to the last one."""
    if DEVICE == "cuda":
        return f"{torch.cuda.max_memory_allocated() / 1e9:.1f} GB"
    if DEVICE == "mps":                                   # what the Apple chip's driver holds for us now: it keeps what it had
        return f"{torch.mps.driver_allocated_memory() / 1e9:.1f} GB"
    try:
        import resource
    except ImportError:                                   # Windows has no such counter
        return "?"
    most = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return f"{most / (1e9 if sys.platform == 'darwin' else 1e6):.1f} GB"   # macOS counts bytes, Linux kilobytes


def sync() -> None:
    """Wait for a graphics chip. Its work is queued, so a clock read without this times only the queueing."""
    if DEVICE == "cuda":
        torch.cuda.synchronize()
    elif DEVICE == "mps":
        torch.mps.synchronize()


def speed(s: Size, batch: int = 32, half: bool = False, steps: int = 3) -> float:
    """Tokens per second of real training steps on random tokens: forward, backward, update."""
    torch.manual_seed(0)
    model = TinyLLM(s).to(DEVICE)
    opt = torch.optim.AdamW(model.parameters(), 1e-3)
    took = []
    for _ in range(steps + 1):
        x = torch.randint(0, s.vocab, (batch, s.context + 1), device=DEVICE)
        sync()
        start = time.perf_counter()
        with torch.autocast(DEVICE, torch.bfloat16, enabled=half):
            scores = model(x[:, :-1])
            loss = torch.nn.functional.cross_entropy(scores.float().flatten(0, 1), x[:, 1:].flatten())
        loss.backward()
        opt.step()
        opt.zero_grad(set_to_none=True)
        sync()
        took.append(time.perf_counter() - start)
    return batch * s.context / sorted(took[1:])[len(took[1:]) // 2]      # the first step warms up and is left out


def plan(per_second: float, hours: float, corpus: int = STORIES) -> dict[str, float]:
    seen = per_second * hours * 3600
    return {"tokens seen": seen, "passes": seen / corpus}


def table(names: list[str], hours: float, batch: int, half: bool, steps: int) -> None:
    print(f"on {DEVICE}, {torch.get_num_threads()} threads, batch {batch}, {'16' if half else '32'}-bit:")
    print(f"  {'size':5}{'width':>6}{'blocks':>7}{'weights':>12}{'memory':>9}{'tokens/s':>10}{f'in {hours:g} h':>12}"
          f"{'passes':>8}{'per weight':>12}")
    for name in names:
        s = size_of(name)
        w = weights(s)["total"]
        per_second = speed(s, batch, half, steps)
        p = plan(per_second, hours)
        print(f"  {name:5}{s.dim:>6}{s.depth:>7}{w:>12,}{peak():>9}{per_second:>10,.0f}"
              f"{p['tokens seen'] / 1e6:>10.0f} M{p['passes']:>8.2f}{p['tokens seen'] / w:>12.0f}")


def rehearse() -> None:
    for name in SIZES:
        s = size_of(name)
        built = sum(p.numel() for p in TinyLLM(s).parameters())
        by_hand = weights(s)
        print(f"{name:3} by hand {by_hand['total']:>10,}   built {built:>10,}   "
              + "  ".join(f"{k} {100 * v / by_hand['total']:.0f}%" for k, v in by_hand.items() if k != "total"))
        assert built == by_hand["total"]
    wide = size_of("m", vocab=50_257)
    print(f"the same m with GPT-2's vocabulary of 50,257: {weights(wide)['total']:,} weights, "
          f"{100 * weights(wide)['embedding'] / weights(wide)['total']:.0f}% of them in the embedding")
    table(["xs"], hours=1, batch=8, half=False, steps=2)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "measure"])
    p.add_argument("--hours", type=float, default=1.0)
    p.add_argument("--batch", type=int, default=32)
    p.add_argument("--half", action="store_true", help="16-bit arithmetic: faster on recent NVIDIA cards and server CPUs, "
                   "slower on the Apple M1")
    p.add_argument("--sizes", default="xs,s,m,l")
    a = p.parse_args()
    if a.command == "rehearse":
        return rehearse()
    table(a.sizes.split(","), a.hours, a.batch, a.half, steps=5)


if __name__ == "__main__":
    main()
