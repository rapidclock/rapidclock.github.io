"""How much of a benchmark gap is luck? Put error bars on accuracy."""
import numpy as np


def interval(correct: np.ndarray, rng: np.random.Generator, draws: int = 5000) -> tuple[float, float]:
    """Bootstrap: re-draw the test set from itself many times and see how the score moves."""
    n = len(correct)
    scores = correct[rng.integers(0, n, (draws, n))].mean(axis=1)
    return float(np.percentile(scores, 2.5)), float(np.percentile(scores, 97.5))


def main() -> None:
    rng = np.random.default_rng(0)
    for n in (100, 1000, 10_000):
        # Two models whose true skill differs by 3 points: 72% vs 75%.
        a = rng.random(n) < 0.72
        b = rng.random(n) < 0.75
        lo_a, hi_a = interval(a, rng)
        lo_b, hi_b = interval(b, rng)
        overlap = "overlap" if lo_b <= hi_a and lo_a <= hi_b else "clearly apart"
        print(f"n={n:6d}  A={a.mean():.3f} [{lo_a:.3f}, {hi_a:.3f}]  B={b.mean():.3f} [{lo_b:.3f}, {hi_b:.3f}]  {overlap}")


if __name__ == "__main__":
    main()
