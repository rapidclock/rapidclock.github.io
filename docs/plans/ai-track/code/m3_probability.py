"""Probability for ML: distributions, conditioning, Bayes, expectation, sampling."""
import numpy as np


def bayes(prior: float, hit_rate: float, false_alarm: float) -> float:
    """P(condition | positive test)."""
    positive = hit_rate * prior + false_alarm * (1 - prior)
    return hit_rate * prior / positive


def main() -> None:
    # 1. A distribution: non-negative numbers that sum to 1.
    words = ["mat", "sofa", "moon", "dog"]
    p = np.array([0.6, 0.25, 0.05, 0.10])    # P(next word | "the cat sat on the")
    print("sums to", p.sum())

    # 2. Bayes: a 99%-accurate test for a 1-in-1000 condition.
    print(f"P(sick | positive) = {bayes(0.001, 0.99, 0.01):.3f}")   # 0.090

    # 3. Expectation: the long-run average. A fair die averages 3.5.
    faces = np.arange(1, 7)
    print("expected roll:", faces @ np.full(6, 1 / 6))

    # 4. Sampling: draw outcomes in proportion to their probability.
    rng = np.random.default_rng(0)
    draws = rng.choice(len(words), size=10_000, p=p)
    counts = np.bincount(draws, minlength=len(words)) / len(draws)
    for w, target, got in zip(words, p, counts):
        print(f"{w:5s} p={target:.2f} sampled={got:.2f}")

    # 5. Independent events multiply, so we add logs to avoid tiny numbers.
    sentence = np.array([0.2, 0.1, 0.6, 0.05])
    print(f"product={sentence.prod():.5f}  sum of logs={np.log(sentence).sum():.3f}")


if __name__ == "__main__":
    main()
