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

Place 12 queens on a 12 × 12 chessboard so that no two attack each other.

Put one queen in each column and there are 12¹² ways to choose their rows: about 9 trillion. Checking them all is out of the question.

Ordinary trial and error does much better. Place a queen, check it against the ones already down, move to the next column, and step back whenever you get stuck. That finds an answer after trying 3,066 placements.

Add two small ideas and the same search tries 120.

Those two ideas are the subject of this page. Neither has anything to do with chess. They apply to any problem you can state as "these things need values, and here are the rules": a timetable, a Sudoku, a seating plan, which versions of forty software packages can be installed together.

## Building the idea

### Step 1: The three ingredients

A **constraint satisfaction problem** has three parts.

- **Variables**: the things that need a value. Each region of a map. Each column's queen.
- **Domains**: the values each variable may take. Three colours. Rows 0 to 11.
- **Constraints**: the rules. Neighbouring regions must differ. No two queens share a row or a diagonal.

A solution gives every variable a value from its domain with every rule satisfied.

The page's running example is colouring a map of Australia with three colours so that no two regions sharing a border match. Seven regions: Western Australia (WA), Northern Territory (NT), South Australia (SA), Queensland (Q), New South Wales (NSW), Victoria (V) and Tasmania (T). SA is the awkward one. It borders five of the others.

Notice the difference from path search. There, the route mattered. Here only the final assignment matters, and you are free to fill in the variables in any order you like. That freedom is what the two ideas exploit.

### Step 2: Backtracking

The baseline. Pick a variable. Try a value. If it breaks no rule against the variables already assigned, move on to the next variable. If a variable has no value that works, go back to the previous choice, undo it, and try its next value.

This is depth-first search over partial assignments. It is correct, and it has one bad habit: it discovers that a choice was hopeless only when it finally arrives at the variable that cannot be filled, possibly many levels later, after exploring everything in between.

### Step 3: Forward checking: look ahead one step

Give every variable a list of the values still open to it. Each time you assign one, immediately cross that choice's consequences off the lists of the others.

Colour WA red. Cross red off NT and SA, its neighbours. Now colour Q green, a region not touching WA. Cross green off NT, SA and NSW.

| Region | Values left |
| --- | --- |
| WA | red (assigned) |
| Q | green (assigned) |
| NT | blue |
| SA | blue |
| NSW | red, blue |

Colour NT blue, its only option, and cross blue off its neighbour SA. SA's list is now *empty*. Stop. This branch is dead, and you know it now, three assignments in, without colouring anything else.

Plain backtracking would have carried on, assigning NSW and V, and only failed on reaching SA. An empty list is a dead end seen in advance. On 12 queens this one idea cuts 3,066 tries to 156.

### Step 4: Choose the most constrained variable first

Look at that table again. NT and SA each had one value left. NSW had two. Which should be assigned next?

The one with the fewest options. This rule is called **minimum remaining values**, or MRV. A variable with one option is not a choice at all, so make it and collect its consequences. And if some variable is going to prove impossible, you want to find out as near the top of the search as you can, where one failure wipes out the largest number of doomed continuations.

Sudoku players do this without being told: fill in the cell that can only be a 7 before guessing at a cell that could be four things.

On 12 queens, MRV takes 156 tries down to 120.

### Step 5: Propagate further

Forward checking only crosses values off the neighbours of the variable just assigned. It does not follow the consequences onwards.

Go back to the table. NT and SA are neighbours, and each has *only* blue left. They cannot both be blue. The branch was already dead at that point, before NT was assigned, and forward checking did not notice, because neither had just been assigned.

**Arc consistency** keeps going. Whenever a value is crossed off one list, ask whether that leaves a value in a neighbouring list with no possible partner. If so, cross that off too, and repeat until nothing changes. The standard algorithm for this is called AC-3.

It costs more per step and catches dead ends sooner. The easiest Sudokus fall to this propagation alone, with no guessing at all. Of the 50 in Peter Norvig's collection of easy ones, 12 do.

### Step 6: The general recipe

Step back and the pattern is simple.

- **Guess** when you must.
- **Deduce** everything that follows from each guess.
- **Order** your guesses so that mistakes show up early.

Search plus inference. Modern solvers for these problems add one more thing: when a branch fails, they work out *why* and record it as a new rule, so that the same mistake is never made again in another part of the search. With that, they routinely handle problems with millions of variables.

## What people get wrong

- **"These are puzzle techniques."** Airline rosters, compiler register allocation and package installers run on them every day.
- **"A faster computer is the answer to a big search."** 9 trillion against 120. Ordering and pruning change the *size* of the problem, which no hardware does.
- **"Start with the easiest variable."** Start with the hardest: the one with the fewest options. You want failures early.
- **"Forward checking finds every dead end early."** It looks one step ahead. Two neighbours each left with the same single value will get past it.
- **"If the solver returns an answer, the problem is solved."** It solved the constraints you wrote. Leave one out and you get a confident answer to a different problem, as the experiment below shows.
- **"These methods are always fast."** In the worst case the work still grows exponentially. They make typical problems easy, not all problems.

## Try it yourself

{% include viz.html type="csp" %}

The map of Australia is drawn as a graph: each region is a node and each border an edge. The chips under a region are the colours on its list. Only forward checking shortens the lists. Press Run, then Play.

1. Colour the map with two colours only and watch the search prove that it cannot be done.
2. Place 8 queens with each strategy and compare the "values tried" panel.
3. Start the map at Tasmania, which has no neighbours. Does it change the amount of work? Try three colours and two. (With three, no. With two, forward checking needs 10 values instead of 4, because it repeats the proof for each colour of Tasmania.)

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

One generic solver, about forty lines, solves both problems: only the `conflict` function changes. Map colouring finds a legal colouring at once. Twelve queens show what the two improvements buy: 3,066 values tried with plain backtracking, 156 with forward checking, and 120 when the solver also picks the most constrained column first. On this board forward checking does most of the work, because it notices a dead end one step after causing it, not several levels later. On larger boards the order counts for more: with 20 queens, forward checking alone tries 138,534 values, and with MRV it is 113. A try also costs more than before, because forward checking looks through all open columns. Counted in calls of `conflict`, 12 queens go from 11,755 to 3,548 and then to 2,864.

## Where it shows up

- **Scheduling and rostering:** airline crews, exam timetables, sports fixtures. Google's OR-Tools CP-SAT solver is the common open-source choice.
- **Compilers:** register allocation is graph colouring.
- **Package managers:** resolving dependency versions is constraint solving (the resolvers of pip and Cargo backtrack; mamba and the package managers of Fedora and openSUSE use libsolv, a SAT-style solver).
- **Hardware and software verification:** SAT and SMT solvers such as Z3.
- **Configuration:** "which options can be ordered together" for cars and cloud instances.

## Limits

- The worst case is exponential. These problems are NP-complete in general; the techniques make typical instances fast, not all instances.
- Only hard yes-or-no rules. Preferences ("prefer mornings") need optimisation: integer programming or weighted constraints.
- Modelling is most of the work. The same problem stated two ways can differ by orders of magnitude in solving time.

## Check yourself

<details class="check">
<summary>Why choose the variable with the fewest remaining values instead of the most?</summary>
<p>It is the one most likely to run out of options. If the branch is doomed you find out sooner and prune more. And a variable with one value left is not a real choice, so assigning it costs nothing and spreads its consequences.</p>
</details>

<details class="check">
<summary>Forward checking deletes values from other variables' lists. Why must those deletions be undone on backtrack?</summary>
<p>They were consequences of the assignment being undone. Once that assignment is withdrawn, those values are possible again, and leaving them deleted would hide real solutions.</p>
</details>

<details class="check">
<summary>WA is red and Q is green. NT and SA are neighbours and each has only blue left. Does forward checking report a dead end? Does arc consistency?</summary>
<p>Forward checking does not, until one of them is actually assigned. Arc consistency does at once: with NT forced to blue, SA has no value left.</p>
</details>

<details class="check">
<summary>A Sudoku is solved without any guessing. Which technique did all the work?</summary>
<p>Propagation: repeatedly crossing off values that the rules exclude, until every cell has one left.</p>
</details>

<details class="check">
<summary>Tasmania borders no other region. When should it be coloured, and does it matter?</summary>
<p>Last. No constraint mentions it, so any colour works, and it never causes or prevents a dead end. But a search that starts with it and fails further down comes back to it, tries its next colour and repeats the whole failure. With two colours, the proof that there is no solution then takes 10 values instead of 4. Parts of a problem that share no constraint are best solved one after the other.</p>
</details>
