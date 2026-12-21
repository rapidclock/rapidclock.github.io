"""Derivatives, gradients and the chain rule, checked by nudging inputs."""
import math


def slope(f, x: float, h: float = 1e-6) -> float:
    """Nudge x a little each way and see how much f moves."""
    return (f(x + h) - f(x - h)) / (2 * h)


def loss(w: float, b: float) -> float:
    """A bowl with its lowest point at w=3, b=-1."""
    return (w - 3) ** 2 + 2 * (b + 1) ** 2


def gradient(w: float, b: float) -> tuple[float, float]:
    """One slope per input: how the loss changes if only that input moves."""
    return 2 * (w - 3), 4 * (b + 1)


def main() -> None:
    # 1. A derivative is a slope. x**2 has slope 2x.
    print(f"slope of x^2 at 3: {slope(lambda x: x * x, 3.0):.3f}")   # 6.000

    # 2. A gradient is one slope per input. It points uphill.
    gw, gb = gradient(0.0, 0.0)
    print(f"gradient at (0, 0): ({gw:.1f}, {gb:.1f})")              # (-6.0, 4.0)
    nw = slope(lambda w: loss(w, 0.0), 0.0)
    nb = slope(lambda b: loss(0.0, b), 0.0)
    print(f"by nudging:         ({nw:.1f}, {nb:.1f})")

    # 3. Chain rule: slopes multiply through a pipeline y = g(f(x)).
    f = lambda x: 3 * x + 1          # slope 3
    g = lambda u: math.sin(u)        # slope cos(u)
    x = 0.5
    by_rule = math.cos(f(x)) * 3
    by_nudge = slope(lambda t: g(f(t)), x)
    print(f"chain rule: {by_rule:.4f}  nudge: {by_nudge:.4f}")


if __name__ == "__main__":
    main()
