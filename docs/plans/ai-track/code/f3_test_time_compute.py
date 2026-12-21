"""Thinking longer as a dial: sample several answers and take the majority."""
from math import comb


def majority_correct(p: float, n: int) -> float:
    """Chance that more than half of n independent attempts are right,
    when each attempt is right with probability p (n odd)."""
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1))


def main() -> None:
    print("attempts   p=0.60   p=0.75   p=0.45")
    for n in (1, 5, 15, 41):
        print(f"{n:8d}   {majority_correct(0.60, n):.3f}    {majority_correct(0.75, n):.3f}    {majority_correct(0.45, n):.3f}")
    print("Cost grows linearly with attempts. Accuracy climbs only if a single attempt beats a coin flip.")


if __name__ == "__main__":
    main()
