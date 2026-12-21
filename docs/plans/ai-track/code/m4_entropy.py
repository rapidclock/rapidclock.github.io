"""Surprise, entropy, cross-entropy and KL: how wrong is a prediction?"""
import numpy as np


def surprise(p: float) -> float:
    """Bits of surprise when something with probability p happens."""
    return float(-np.log2(p))


def entropy(p: np.ndarray) -> float:
    """Average surprise if you know the true distribution."""
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def cross_entropy(p: np.ndarray, q: np.ndarray) -> float:
    """Average surprise if reality is p but you predicted q."""
    return float(-(p * np.log2(q)).sum())


def main() -> None:
    print(f"coin flip: {surprise(0.5):.2f} bits, 1-in-1000 event: {surprise(0.001):.2f} bits")

    weather = np.array([0.7, 0.2, 0.1])            # sun, cloud, rain: the truth
    good = np.array([0.6, 0.3, 0.1])               # a decent forecaster
    bad = np.array([0.1, 0.1, 0.8])                # a confident, wrong one
    print(f"entropy of the truth:      {entropy(weather):.3f} bits")
    print(f"cross-entropy, good model: {cross_entropy(weather, good):.3f} bits")
    print(f"cross-entropy, bad model:  {cross_entropy(weather, bad):.3f} bits")
    print(f"KL (extra bits), good:     {cross_entropy(weather, good) - entropy(weather):.3f}")

    # The loss used to train classifiers and LLMs: the truth is one-hot,
    # so cross-entropy collapses to "minus log of the probability of the right answer".
    predicted = np.array([0.6, 0.25, 0.05, 0.10])  # model's next-word guess
    right_answer = 0
    print(f"loss when right word had p=0.60: {-np.log(predicted[right_answer]):.3f} nats")
    print(f"loss when right word had p=0.05: {-np.log(predicted[2]):.3f} nats")


if __name__ == "__main__":
    main()
