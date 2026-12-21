"""From scores to a chosen token: temperature, top-k and top-p (nucleus) sampling."""
import numpy as np

VOCAB = ["mat", "sofa", "floor", "roof", "moon", "piano"]
LOGITS = np.array([4.0, 3.0, 2.5, 1.0, 0.0, -1.0])         # the model's raw scores for the next token


def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max())
    return e / e.sum()


def with_temperature(logits: np.ndarray, t: float) -> np.ndarray:
    return softmax(logits / t)                              # t < 1 sharpens, t > 1 flattens


def top_k(p: np.ndarray, k: int) -> np.ndarray:
    keep = np.argsort(-p)[:k]                               # the k most likely tokens
    out = np.zeros_like(p)
    out[keep] = p[keep]
    return out / out.sum()


def top_p(p: np.ndarray, threshold: float) -> np.ndarray:
    order = np.argsort(-p)
    cumulative = np.cumsum(p[order])
    cut = int(np.searchsorted(cumulative, threshold)) + 1   # smallest set that covers `threshold`
    out = np.zeros_like(p)
    out[order[:cut]] = p[order[:cut]]
    return out / out.sum()


def show(name: str, p: np.ndarray) -> None:
    print(f"{name:16s}", "  ".join(f"{w}={q:.2f}" for w, q in zip(VOCAB, p)))


def main() -> None:
    base = softmax(LOGITS)
    show("temperature 1.0", base)
    show("temperature 0.5", with_temperature(LOGITS, 0.5))
    show("temperature 2.0", with_temperature(LOGITS, 2.0))
    show("top-k, k=2", top_k(base, 2))
    show("top-p, p=0.9", top_p(base, 0.9))

    rng = np.random.default_rng(0)
    for name, p in (("greedy", None), ("t=1.0", base), ("t=2.0", with_temperature(LOGITS, 2.0))):
        picks = [VOCAB[int(np.argmax(LOGITS))] if p is None else VOCAB[rng.choice(len(VOCAB), p=p)] for _ in range(8)]
        print(f"8 draws, {name:7s}", " ".join(picks))


if __name__ == "__main__":
    main()
