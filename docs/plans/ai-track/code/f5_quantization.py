"""Quantization: store each weight in fewer bits and measure what it costs."""
import numpy as np


def quantize(w: np.ndarray, bits: int) -> np.ndarray:
    """Round each row to 2**bits evenly spaced levels, then map back to floats."""
    levels = 2 ** bits - 1
    lo, hi = w.min(axis=1, keepdims=True), w.max(axis=1, keepdims=True)
    scale = (hi - lo) / levels
    codes = np.round((w - lo) / scale)                       # small integers: this is what gets stored
    return codes * scale + lo


def main() -> None:
    rng = np.random.default_rng(0)
    W = rng.normal(0, 0.05, (256, 256)).astype(np.float32)
    x = rng.normal(0, 1, (1000, 256)).astype(np.float32)
    exact = x @ W.T

    print("bits  size vs float32  output error")
    for bits in (8, 4, 3, 2):
        approx = x @ quantize(W, bits).T
        error = np.linalg.norm(approx - exact) / np.linalg.norm(exact)
        print(f"{bits:4d}  {bits / 32:14.1%}  {error:11.2%}")

    for name, params_b in (("7B model", 7), ("70B model", 70)):
        print(f"{name}: {params_b * 4:.0f} GB at 32-bit, {params_b * 2:.0f} GB at 16-bit, {params_b * 0.5:.1f} GB at 4-bit")


if __name__ == "__main__":
    main()
