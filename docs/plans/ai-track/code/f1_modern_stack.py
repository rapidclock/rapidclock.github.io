"""Two upgrades every modern LLM has: rotary positions (RoPE) and the KV cache."""
import numpy as np


def rope(x: np.ndarray, position: int) -> np.ndarray:
    """Rotate each pair of numbers in x by an angle proportional to the position."""
    d = len(x)
    freq = 1 / 10000 ** (np.arange(0, d, 2) / d)
    angle = position * freq
    out = np.empty_like(x)
    out[0::2] = x[0::2] * np.cos(angle) - x[1::2] * np.sin(angle)
    out[1::2] = x[0::2] * np.sin(angle) + x[1::2] * np.cos(angle)
    return out


def attention_dot_products(n_tokens: int, cache: bool) -> int:
    """Query-key comparisons needed to generate n tokens one at a time."""
    total = 0
    for t in range(1, n_tokens + 1):
        # Without a cache the whole prefix is recomputed: t queries x t keys.
        # With one, old keys and values are stored: only the new query runs.
        total += t if cache else t * t
    return total


def main() -> None:
    rng = np.random.default_rng(0)
    q, k = rng.normal(0, 1, 8), rng.normal(0, 1, 8)

    # RoPE: the score depends only on how far apart two tokens are.
    near = rope(q, 5) @ rope(k, 3)
    far = rope(q, 105) @ rope(k, 103)
    other = rope(q, 5) @ rope(k, 1)
    print(f"positions (5, 3): {near:.4f}   (105, 103): {far:.4f}   same gap, same score: {bool(np.isclose(near, far))}")
    print(f"positions (5, 1): {other:.4f}   different gap, different score")

    for n in (100, 1000):
        slow, fast = attention_dot_products(n, False), attention_dot_products(n, True)
        print(f"generate {n:4d} tokens: {slow:,} comparisons without a cache, {fast:,} with ({slow / fast:.0f}x fewer)")


if __name__ == "__main__":
    main()
