# Build it by hand: S2. Constraint satisfaction

Program: `code/s2_csp.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** One general solver, forty lines long, that colours a map and places twelve queens, with two switches that show how much smarter ordering and pruning help.

## Build 1: State the problem as variables, values and conflicts

Many puzzles and scheduling problems have the same form: a set of **variables**, a list of allowed values for each (its **domain**), and rules about which combinations clash (**constraints**). If you can state a problem this way, one solver handles it.

```python
from typing import Callable

Conflict = Callable[[str, int, str, int], bool]
```

A `Conflict` is any function that takes two variables with a value each and says whether they clash. The solver never needs to know what the problem is about.

## Build 2: Try a value, go deeper, undo

The basic method is **backtracking**: give a variable a value; if nothing clashes, move to the next variable; if you get stuck, come back and try the next value.

```python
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
```

Read the middle first: for each candidate `value`, skip it if it conflicts with anything already assigned, otherwise assign it and call `backtrack()` again for the rest. If the recursive call fails, the last three lines undo the assignment before the loop tries the next value. Two refinements are wrapped around that skeleton. **Forward checking**: after assigning, immediately strike the values that are now impossible for the other variables; if any variable is left with none, give up on this branch now instead of discovering it many steps later. **MRV** (minimum remaining values): choose the variable with the fewest options left, because it is the most likely to fail and failing early is cheap.

## Build 3: Use it twice

The same function solves two unrelated problems. Only the conflict function changes.

```python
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
```

For the map, two regions clash if they share a border and a colour. For queens, there is one queen per column and its value is its row; two clash if they share a row or a diagonal. The loop at the end solves 12 queens three times with the refinements switched on one at a time.

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
WA=red NT=green SA=blue Q=red NSW=green V=red T=red
plain backtracking  tried  3066 values
+ forward checking  tried   156 values
+ MRV ordering      tried   120 values
```

Check the colouring by eye against the list of borders. Then compare the three counts.

**Break it on purpose.** Change `return x == y or abs(x - y) == abs(int(a) - int(b))` to `return x == y` and run it again. These lines change:

```text
plain backtracking  tried    78 values
+ forward checking  tried    12 values
+ MRV ordering      tried    12 values
```

With the diagonal rule removed the puzzle is much easier and the solver stops at the first arrangement with one queen per row. A wrong constraint does not crash; it quietly solves a different problem. Always verify a solution against the original rules.

## Take it further

- Write a function that checks a finished 12-queens answer independently of the solver.
- State Sudoku as variables, domains and a conflict function, and solve a puzzle with `solve`.
- Add **arc consistency**: after each assignment, keep pruning until no domain changes. It is the next step up from forward checking and what industrial solvers build on.
