"""Why accuracy lies on rare events, and what to measure instead."""
import numpy as np


def report(name: str, truth: np.ndarray, flagged: np.ndarray) -> None:
    tp = int(np.sum(flagged & truth))             # fraud we caught
    fp = int(np.sum(flagged & ~truth))            # honest payments we blocked
    fn = int(np.sum(~flagged & truth))            # fraud we missed
    accuracy = np.mean(flagged == truth)
    precision = tp / (tp + fp) if tp + fp else 0.0   # of those flagged, how many were fraud?
    recall = tp / (tp + fn) if tp + fn else 0.0      # of the fraud, how much did we flag?
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    print(f"{name:22s} accuracy={accuracy:.3f} precision={precision:.2f} recall={recall:.2f} F1={f1:.2f}")


def main() -> None:
    rng = np.random.default_rng(0)
    n = 10_000
    truth = rng.random(n) < 0.01                  # 1% of payments are fraud
    # A model's fraud score: higher for fraud, with overlap.
    score = np.where(truth, rng.normal(0.7, 0.15, n), rng.normal(0.3, 0.15, n))

    report("flag nothing", truth, np.zeros(n, dtype=bool))
    for threshold in (0.5, 0.65, 0.8):
        report(f"flag if score > {threshold}", truth, score > threshold)


if __name__ == "__main__":
    main()
