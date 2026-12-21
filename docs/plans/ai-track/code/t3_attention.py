"""Self-attention in a dozen lines: every word asks a question, every word answers."""
import numpy as np


def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def attention(Q: np.ndarray, K: np.ndarray, V: np.ndarray, causal: bool = False) -> tuple[np.ndarray, np.ndarray]:
    scores = Q @ K.T / np.sqrt(K.shape[-1])        # how well does each query match each key?
    if causal:                                     # hide the future: word i may only see 0..i
        scores = np.where(np.tri(len(Q), dtype=bool), scores, -np.inf)
    weights = softmax(scores)                      # each row sums to 1
    return weights @ V, weights                    # blend the values by those weights


def main() -> None:
    words = ["the", "bank", "of", "the", "river"]
    # Hand-made 4-number vectors: [is-place, money-ness, water-ness, is-filler]
    X = np.array([
        [0.0, 0.0, 0.0, 1.0],   # the
        [1.0, 0.5, 0.5, 0.0],   # bank: ambiguous between money and water
        [0.0, 0.0, 0.0, 1.0],   # of
        [0.0, 0.0, 0.0, 1.0],   # the
        [1.0, 0.0, 1.0, 0.0],   # river
    ])
    # Learned in a real model. Here: queries and keys look only at "place" and "water".
    W_q = W_k = np.diag([2.0, 0.0, 2.0, 0.0])
    W_v = np.eye(4)

    out, weights = attention(X @ W_q, X @ W_k, X @ W_v)
    print("who 'bank' attends to:")
    for word, w in zip(words, weights[1]):
        print(f"  {word:6s} {w:.2f}")
    print("bank before:", X[1].tolist())
    print("bank after: ", np.round(out[1], 2).tolist(), "<- more water than money now")

    _, causal_weights = attention(X @ W_q, X @ W_k, X @ W_v, causal=True)
    print("with the future hidden, 'bank' sees:", np.round(causal_weights[1], 2).tolist())


if __name__ == "__main__":
    main()
