"""Gradient descent: walk downhill, and see what the step size does."""


def loss(w: float, b: float) -> float:
    return (w - 3) ** 2 + 2 * (b + 1) ** 2      # lowest at w=3, b=-1


def gradient(w: float, b: float) -> tuple[float, float]:
    return 2 * (w - 3), 4 * (b + 1)


def descend(lr: float, steps: int = 25) -> tuple[float, float, float]:
    w, b = 0.0, 0.0                              # start somewhere
    for _ in range(steps):
        gw, gb = gradient(w, b)                  # which way is uphill?
        w, b = w - lr * gw, b - lr * gb          # step the other way
    return w, b, loss(w, b)


def main() -> None:
    for lr in (0.01, 0.1, 0.4, 0.55):
        w, b, final = descend(lr)
        print(f"lr={lr:<5} w={w:9.3f} b={b:9.3f} loss={final:12.4f}")


if __name__ == "__main__":
    main()
