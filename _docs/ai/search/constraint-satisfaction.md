---
title: "Constraint Satisfaction"
description: "Timetables, Sudoku and register allocation are the same problem: give every variable a value without breaking any rule. Solve them by guessing in a smart order and ruling out dead ends before you reach them."
level: Intermediate
time: 20 min
prereqs:
  - /algorithms/graph/traversals-bfs-dfs/
next:
  - /ai/search/game-trees/
---

## The problem

Place 12 queens on a 12×12 chessboard so none attacks another. There are about 9 trillion ways to put one queen in each column. Plain trial and error, place, check, undo, tries 3,066 values before it finds an answer. With two small ideas the same search tries 120. The ideas apply to any problem you can state as "variables, allowed values, rules".

## Building the idea

### Step 1: The three ingredients

**Variables** (each region of a map; each column's queen), **domains** (the values each may take: three colours; rows 0 to 11), and **constraints** (neighbouring regions differ; no two queens share a row or diagonal). A solution assigns every variable a value from its domain with every constraint satisfied. Unlike path search, you do not care how you got there, only that the final assignment is legal.

### Step 2: Backtracking

Pick a variable, try a value, check it against what is already assigned, and move on. If a variable has no legal value, undo the last choice and try its next value. This is depth-first search over partial assignments.

### Step 3: Forward checking: look ahead one step

When you assign a value, immediately delete every value it rules out from the domains of unassigned variables. If any domain becomes empty, you know now that this branch is dead, without descending into it. On 12 queens this cuts 3,066 tries to 156.

### Step 4: Choose the most constrained variable first

Among unassigned variables, pick the one with the fewest values left (**minimum remaining values**, MRV). If something is going to fail, make it fail early, near the top of the tree where a failure prunes the most. This brings 156 down to 120. People do the same in Sudoku: fill the cell with one candidate first.

### Step 5: Propagate further

Forward checking only looks at the variable you just assigned. **Arc consistency** (the AC-3 algorithm) keeps going: if deleting a value from X leaves some value of Y with no partner, delete that too, and repeat until nothing changes. Easy Sudokus are solved by propagation alone with no guessing.

### Step 6: The general recipe

Search plus inference. Guess when you must, deduce when you can, and order your guesses so mistakes surface fast. Modern SAT and constraint solvers add one more thing: when a branch fails they record *why*, so the same mistake is never repeated elsewhere in the tree.

## Try it yourself

TODO-TRY csp

<!--SPEC
Stage 720×400, two scenarios.

- **Map colouring.** The seven-region map of Australia as a graph (nodes are regions, edges are borders). Under each node, three small colour chips show its remaining domain. Frames: choose a variable (amber outline), try a colour (node fills), strike chips in neighbours (chip fades, with forward checking on), detect an empty domain (`warn`), backtrack (colour removed).
- **Queens.** A 6×6 or 8×8 board; attacked squares shaded as queens are placed; with forward checking on, each column shows its count of free squares.
- Fields: scenario, strategy (Plain backtracking, + Forward checking, + MRV), size for queens. Panels: values tried, backtracks.

Things to try: map colouring with two colours only (watch it prove there is no solution); 8 queens under each strategy and compare "values tried"; start the map at Tasmania (no neighbours) and see that the order of easy variables does not matter. SPEC-->

## Build it by hand

**What you will have at the end.** One general solver, forty lines long, that colours a map and places twelve queens, with two switches that show how much smarter ordering and pruning help.

### Build 1: State the problem as variables, values and conflicts

Many puzzles and scheduling problems have the same form: a set of **variables**, a list of allowed values for each (its **domain**), and rules about which combinations clash (**constraints**). If you can state a problem this way, one solver handles it.

```python
from typing import Callable

Conflict = Callable[[str, int, str, int], bool]
```

A `Conflict` is any function that takes two variables with a value each and says whether they clash. The solver never needs to know what the problem is about.

### Build 2: Try a value, go deeper, undo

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

### Build 3: Use it twice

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

### Check it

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

### Take it further

- Write a function that checks a finished 12-queens answer independently of the solver.
- State Sudoku as variables, domains and a conflict function, and solve a puzzle with `solve`.
- Add **arc consistency**: after each assignment, keep pruning until no domain changes. It is the next step up from forward checking and what industrial solvers build on.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
solve(assignment, domains):
    if every variable is assigned: return assignment
    var = unassigned variable with the fewest values left        # MRV
    for each value in domains[var]:
        if value conflicts with assignment: continue
        assign var = value
        remove conflicting values from other domains             # forward checking
        if no domain is empty:
            result = solve(assignment, domains)
            if result is a solution: return result
        restore the removed values
        unassign var
    return failure
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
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
```

</div>
</div>

Output:

```text
WA=red NT=green SA=blue Q=red NSW=green V=red T=red
plain backtracking  tried  3066 values
+ forward checking  tried   156 values
+ MRV ordering      tried   120 values
```

TODO-INCODE

<!--INCODE
`s2_csp.py` is one generic solver, about 35 lines, used for both problems by
passing a different `conflict` function. Output: a legal colouring, then
3,066, 156 and 120 values tried for 12 queens under the three strategies.
INCODE-->

## Where it shows up

- **Scheduling and rostering:** airline crews, exam timetables, sports fixtures. Google's OR-Tools CP-SAT solver is the common open-source choice.
- **Compilers:** register allocation is graph colouring.
- **Package managers:** resolving dependency versions is constraint solving (pip's resolver backtracks; Cargo and others use SAT-style solvers).
- **Hardware and software verification:** SAT and SMT solvers such as Z3.
- **Configuration:** "which options can be ordered together" for cars and cloud instances.

## Limits

- The worst case is exponential. These problems are NP-complete in general; the techniques make typical instances fast, not all instances.
- Only hard yes-or-no rules. Preferences ("prefer mornings") need optimisation: integer programming or weighted constraints.
- Modelling is most of the work. The same problem stated two ways can differ by orders of magnitude in solving time.

## Check yourself

<details class="check">
<summary>Why choose the variable with the fewest remaining values instead of the most?</summary>
<p>It is the most likely to fail, and failing near the top of the tree discards the largest part of the search.</p>
</details>

<details class="check">
<summary>Forward checking deletes values from other variables' domains. Why must those deletions be undone on backtrack?</summary>
<p>They were consequences of a choice you are now retracting; with a different choice those values may be legal.</p>
</details>

<details class="check">
<summary>A Sudoku is solved without any guessing. Which technique did all the work?</summary>
<p>Constraint propagation: each placement removed candidates until every cell had one left.</p>
</details>
