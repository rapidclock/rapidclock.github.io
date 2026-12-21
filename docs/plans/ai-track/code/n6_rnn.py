"""A recurrent network reads one step at a time, and why its memory fades."""
import numpy as np


def influence_of_first_step(xs: np.ndarray, Wx: np.ndarray, Wh: np.ndarray, keep: float) -> list[float]:
    """Run the network and track the size of d(h_t)/d(h_1).

    keep = 0 is a plain RNN: the memory is rewritten at every step.
    keep = 0.9 is the gated idea behind LSTM and GRU: carry 90% of the old
    memory forward untouched and blend in 10% new.
    """
    n = Wh.shape[0]
    h, jac, sizes = np.zeros(n), np.eye(n), []
    for t, x in enumerate(xs):
        candidate = np.tanh(Wx @ x + Wh @ h)          # same weights at every step
        step_jac = keep * np.eye(n) + (1 - keep) * np.diag(1 - candidate ** 2) @ Wh
        h = keep * h + (1 - keep) * candidate
        if t > 0:
            jac = step_jac @ jac                      # chain rule: one more factor per step
            sizes.append(float(np.linalg.norm(jac, 2)))
    return sizes


def main() -> None:
    rng = np.random.default_rng(0)
    hidden, steps = 16, 50
    xs = rng.normal(0, 1, (steps, 4))
    Wx = rng.normal(0, 0.5, (hidden, 4))
    Wh = np.linalg.qr(rng.normal(0, 1, (hidden, hidden)))[0]   # keeps vector lengths unchanged

    print("how much step 1 still matters at step:   10       25       50")
    for name, scale, keep in (("plain RNN, small weights", 0.5, 0.0),
                              ("plain RNN, careful weights", 1.0, 0.0),
                              ("gated: carry 90% forward", 1.0, 0.9)):
        s = influence_of_first_step(xs, Wx, scale * Wh, keep)
        print(f"{name:38s} {s[8]:.1e}  {s[23]:.1e}  {s[48]:.1e}")
    print(f"multiply by 0.9 fifty times: {0.9 ** 50:.4f}; by 1.1: {1.1 ** 50:.0f}")


if __name__ == "__main__":
    main()
