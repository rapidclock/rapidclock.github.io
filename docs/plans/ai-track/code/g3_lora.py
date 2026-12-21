"""LoRA: adapt a frozen weight matrix by training two thin matrices beside it."""
import numpy as np


def main() -> None:
    rng = np.random.default_rng(0)
    d, rank = 64, 2
    W = rng.normal(0, 1, (d, d)) / np.sqrt(d)            # pretrained weights: frozen
    shift = rng.normal(0, 1, (d, 2)) @ rng.normal(0, 1, (2, d)) / d
    W_target = W + shift                                 # the behaviour the new task needs

    X = rng.normal(0, 1, (512, d))
    Y = X @ W_target.T

    A = rng.normal(0, 0.01, (rank, d))                   # trainable, small random start
    B = np.zeros((d, rank))                              # trainable, starts at zero: no change at first
    before = np.mean((X @ W.T - Y) ** 2)
    for _ in range(2000):
        error = X @ (W + B @ A).T - Y                    # W is used but never updated
        grad_delta = 2 * error.T @ X / len(X)            # gradient for the full d x d update...
        grad_B, grad_A = grad_delta @ A.T, B.T @ grad_delta   # ...routed into the two thin matrices
        B -= 0.02 * grad_B
        A -= 0.02 * grad_A
    after = np.mean((X @ (W + B @ A).T - Y) ** 2)

    full, lora = d * d, rank * d * 2
    print(f"error before: {before:.4f}  after: {after:.6f}")
    print(f"trainable numbers: {lora} instead of {full} ({lora / full:.1%})")

    # Real scale: one 4096 x 4096 attention matrix, rank 8.
    print(f"at d=4096, rank 8: {2 * 8 * 4096:,} instead of {4096 * 4096:,} ({2 * 8 * 4096 / 4096 ** 2:.2%})")
    merged = W + B @ A                                   # after training, fold it in: zero extra cost
    print("merged matrix has the original shape:", merged.shape)


if __name__ == "__main__":
    main()
