"""A small constraint solver: backtracking, forward checking and MRV ordering."""
from typing import Callable

Conflict = Callable[[str, int, str, int], bool]


def solve(domains: dict[str, list[int]], conflict: Conflict,
          use_mrv: bool, forward_check: bool) -> tuple[dict[str, int], int]:
    """Returns (solution, number of values tried)."""
    domains = {v: list(d) for v, d in domains.items()}
    assign: dict[str, int] = {}
    tried = 0

    def backtrack() -> bool:
        nonlocal tried
        todo = [v for v in domains if v not in assign]
        if not todo:
            return True
        # MRV: branch on the variable with the fewest values left.
        var = min(todo, key=lambda v: len(domains[v])) if use_mrv else todo[0]
        for value in list(domains[var]):
            tried += 1
            if any(conflict(var, value, o, ov) for o, ov in assign.items()):
                continue                              # breaks a constraint
            assign[var] = value
            pruned: list[tuple[str, int]] = []
            dead_end = False
            if forward_check:                         # strike impossible values now
                for other in todo:
                    if other == var:
                        continue
                    for ov in list(domains[other]):
                        if conflict(var, value, other, ov):
                            domains[other].remove(ov)
                            pruned.append((other, ov))
                    dead_end = dead_end or not domains[other]
            if not dead_end and backtrack():
                return True
            for other, ov in pruned:                  # undo, then try the next value
                domains[other].append(ov)
            del assign[var]
        return False

    backtrack()
    return assign, tried


def main() -> None:
    # Problem 1: colour Australia so no two bordering regions match.
    borders = {("WA", "NT"), ("WA", "SA"), ("NT", "SA"), ("NT", "Q"), ("SA", "Q"),
               ("SA", "NSW"), ("SA", "V"), ("Q", "NSW"), ("NSW", "V")}
    regions = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]
    names = ["red", "green", "blue"]

    def map_conflict(a: str, x: int, b: str, y: int) -> bool:
        return x == y and ((a, b) in borders or (b, a) in borders)

    colouring, _ = solve({r: [0, 1, 2] for r in regions}, map_conflict, True, True)
    print(" ".join(f"{r}={names[c]}" for r, c in colouring.items()))

    # Problem 2: 12 queens, one per column, none attacking another.
    n = 12

    def queen_conflict(a: str, x: int, b: str, y: int) -> bool:
        return x == y or abs(x - y) == abs(int(a) - int(b))

    queens = {str(col): list(range(n)) for col in range(n)}
    for name, mrv, fc in (("plain backtracking", False, False),
                          ("+ forward checking", False, True),
                          ("+ MRV ordering", True, True)):
        _, tried = solve(queens, queen_conflict, mrv, fc)
        print(f"{name:19s} tried {tried:5d} values")


if __name__ == "__main__":
    main()
