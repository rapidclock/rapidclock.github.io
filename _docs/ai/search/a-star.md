---
title: "A* Search"
description: "Many problems are a search for a path through a space of states. A\\* finds the cheapest path while looking at far fewer states than Dijkstra, by adding an honest guess of the distance still to go."
level: Intermediate
time: 20 min
prereqs:
  - /algorithms/graph/dijkstra/
next:
  - /ai/search/constraint-satisfaction/
  - /ai/search/game-trees/
papers:
  - hart-1968
---

## The problem

A game character must cross a map. Dijkstra's algorithm finds the shortest route, but it explores outward in every direction like a spreading puddle: to reach a goal 11 steps east it also examines everything 11 steps west. On the grid in the program that is 78 cells for an 11-step path. A person would walk towards the goal. How do you give an algorithm a sense of direction without giving up the guarantee that its answer is the shortest?

## Building the idea

### Step 1: Problems as state spaces

A **state** is a snapshot of the world (the character's position; the arrangement of a sliding puzzle; a partial schedule). **Actions** move between states at a **cost**. Solving the problem means finding a cheap path from the start state to a goal state. Route finding, puzzle solving and planning a robot's moves are the same problem with different states. The graph is usually far too big to store; you generate neighbours as you go.

### Step 2: What Dijkstra orders by

It always expands the state with the smallest cost so far, called `g`. That is safe and blind.

### Step 3: Add a guess

Let `h(state)` be an estimate of the cost from that state to the goal. On a grid, the straight-line or city-block distance is a natural guess. Now order the frontier by `f = g + h`: cost so far plus estimated cost to go, an estimate of the whole trip through this state. States that lead away from the goal get a large `h` and wait.

### Step 4: The guess must never overestimate

If `h` is always at most the true remaining cost, it is called **admissible**, and A\* still returns the shortest path. Reason: when the goal is finally taken off the frontier, every state still waiting has an `f` at least as large, and since `f` never overstates a route's true cost, no waiting state can lead to a cheaper route. City-block distance is admissible on a grid with walls, because walls only make the true distance longer.

### Step 5: The dial between blind and greedy

With `h = 0`, A\* is exactly Dijkstra. With a perfect `h`, it walks straight to the goal. A better (larger, still admissible) heuristic means fewer expansions. Multiply `h` by a weight above 1 and the search gets faster but may return a slightly longer path; games do this deliberately.

### Step 6: Where heuristics come from

Relax the problem: drop a rule and solve the easier version exactly. Ignoring walls gives city-block distance. For the 15-puzzle, letting tiles slide through each other gives "sum of each tile's distance from home". The pattern, solve a simpler problem to guide the real one, returns in learned form in AlphaGo.

## The paper

{% include paper.html id="hart-1968" %}

**The problem they had.** Shakey, the first general-purpose mobile robot, needed to plan routes around obstacles on 1960s hardware.

**The idea.** Combine Dijkstra's cost-so-far with a heuristic estimate, and prove that if the estimate never overshoots, the result is optimal and no algorithm using the same heuristic can expand fewer states.

**What to read.** Sections I and II. It is six pages and the proof is readable.

**What it changed.** It became the standard pathfinding algorithm in games, robotics and navigation, and the template for "informed search".

## Try it yourself

TODO-TRY grid-search

<!--SPEC
Stage 720×400. A 20×12 grid with a start (S), a goal (G) and walls.

- Fields: algorithm (BFS, Dijkstra, Greedy best-first, A\*), heuristic weight (`range` 0 to 3, step 0.5; 0 is Dijkstra, 1 is A\*), map preset (Open field, Wall with a gap, Cul-de-sac, Maze).
- Clicking a cell toggles a wall; "Move start" and "Move goal" actions.
- Frames: one per expansion. Frontier cells are amber with their `f` value, expanded cells teal, the cell being expanded outlined, the final path cobalt. Panels: cells expanded, path length.
- Pseudocode panel highlights the current line.

Things to try: run Dijkstra then A\* on "Open field" and compare the expanded counts; on "Cul-de-sac", watch Greedy charge into the dead end and return a longer path while A\* does not; push the weight to 3 and find a map where the path gets longer. SPEC-->

## Build it by hand

**What you will have at the end.** A route finder on a grid that you can switch between Dijkstra's algorithm and A* with one flag, and a count that shows what the heuristic buys.

**Before you start.** Python's `heapq` module, which keeps a list arranged so the smallest item can always be removed cheaply (a **priority queue**).

### Build 1: The map

Search needs a world to search. A grid of characters is the simplest: `S` is the start, `G` the goal, `#` a wall.

```python
GRID = [
    "............",
    "............",
    "..S...#.....",
    "......#.....",
    "......#..G..",
    "......#.....",
    "............",
    "............",
]

Cell = tuple[int, int]
```

A cell is a `(row, column)` pair. The wall forces any route from S to G to go round it.

### Build 2: Where am I, and where can I go?

Two helpers turn the picture into something a search can use: one finds a letter, the other lists the cells you can step to.

```python
def find(ch: str) -> Cell:
    for r, row in enumerate(GRID):
        if ch in row:
            return r, row.index(ch)
    raise ValueError(ch)

def neighbours(cell: Cell) -> list[Cell]:
    r, c = cell
    out = []
    for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if 0 <= nr < len(GRID) and 0 <= nc < len(GRID[0]) and GRID[nr][nc] != "#":
            out.append((nr, nc))
    return out
```

`neighbours` is the whole definition of the problem: up, down, left, right, staying on the grid and off the walls. Swap this function and the same search solves a different problem, such as road maps or puzzle moves.

### Build 3: An optimistic guess

Dijkstra's algorithm explores outward evenly in every direction, because it knows nothing about where the goal is. A* adds one piece of knowledge: a quick estimate of the distance still to go, called a **heuristic**.

```python
def manhattan(a: Cell, b: Cell) -> int:
    """Steps needed if there were no walls. Never an overestimate."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])
```

This counts the steps needed if there were no walls. It can be too low and is never too high. An estimate that never overestimates is called **admissible**, and that property is what guarantees A* still finds the shortest path.

### Build 4: The search loop

Keep a **frontier**: the cells you have reached and not yet explored. Always explore the most promising one next.

```python
def search(start: Cell, goal: Cell, use_heuristic: bool) -> tuple[int, int]:
    """Returns (path length, cells expanded). Without the heuristic this is Dijkstra."""
    g = {start: 0}                                  # cheapest known cost from start
    frontier = [(0, 0, 0, start)]                   # (f, h, g, cell): ties go to smaller h
    done: set[Cell] = set()
    while frontier:
        _, _, cost, cell = heapq.heappop(frontier)
        if cell in done:
            continue
        done.add(cell)
        if cell == goal:
            return cost, len(done)
        for nxt in neighbours(cell):
            new_cost = cost + 1
            if new_cost < g.get(nxt, 10**9):
                g[nxt] = new_cost
                h = manhattan(nxt, goal) if use_heuristic else 0
                heapq.heappush(frontier, (new_cost + h, h, new_cost, nxt))
    return -1, len(done)
```

Three things to see. `g` holds the cheapest known cost from the start to each cell. Each frontier entry is ranked by `f = g + h`: what the route has cost so far plus the estimate of what remains. And the single line `h = manhattan(nxt, goal) if use_heuristic else 0` is the entire difference between the two algorithms: with `h = 0`, ranking by `f` is ranking by cost so far, which is Dijkstra. The extra `h` in the tuple breaks ties in favour of cells that are closer to the goal.

### Build 5: Compare the two

```python
def main() -> None:
    start, goal = find("S"), find("G")
    for name, flag in (("Dijkstra", False), ("A*", True)):
        length, expanded = search(start, goal, flag)
        print(f"{name:8s} path={length} expanded={expanded}")
```

Both report the same path length. They differ in how much of the map they had to look at.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
Dijkstra path=11 expanded=78
A*       path=11 expanded=22
```

The two path lengths must be equal. If A* ever reports a longer path than Dijkstra, the heuristic is overestimating.

**Break it on purpose.** Change `return abs(a[0] - b[0]) + abs(a[1] - b[1])` to `return 3 * (abs(a[0] - b[0]) + abs(a[1] - b[1]))` and run it again. These lines change:

```text
A*       path=13 expanded=19
```

Tripling the estimate makes it overestimate. The search becomes greedy: it rushes at the goal, expands fewer cells, and returns a path that is longer than the shortest one. You have traded the guarantee for speed, which is sometimes worth doing on purpose (it is called weighted A*).

### Take it further

- Return the path itself, not just its length: record each cell's predecessor when you improve its cost, then walk backwards from the goal.
- Give some cells a higher cost (mud). What must be true of the heuristic now?
- Allow diagonal moves. Manhattan distance now overestimates; find a heuristic that does not.
- Replace the grid with a dictionary of cities and road lengths, using straight-line distance as the heuristic. That is how route planners began.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
a_star(start, goal, h):
    g[start] = 0
    frontier = priority queue ordered by g + h
    add start to frontier
    while frontier is not empty:
        state = remove the entry with the smallest g + h
        if state is the goal: return the path
        for each neighbour of state, reached at cost c:
            if g[state] + c < g[neighbour]:
                g[neighbour] = g[state] + c
                remember that neighbour was reached from state
                add neighbour to frontier with priority g[neighbour] + h(neighbour)
    return no path
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""A* on a grid, next to Dijkstra, counting how many cells each one expands."""
import heapq

GRID = [
    "............",
    "............",
    "..S...#.....",
    "......#.....",
    "......#..G..",
    "......#.....",
    "............",
    "............",
]

Cell = tuple[int, int]

def find(ch: str) -> Cell:
    for r, row in enumerate(GRID):
        if ch in row:
            return r, row.index(ch)
    raise ValueError(ch)

def neighbours(cell: Cell) -> list[Cell]:
    r, c = cell
    out = []
    for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if 0 <= nr < len(GRID) and 0 <= nc < len(GRID[0]) and GRID[nr][nc] != "#":
            out.append((nr, nc))
    return out

def manhattan(a: Cell, b: Cell) -> int:
    """Steps needed if there were no walls. Never an overestimate."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def search(start: Cell, goal: Cell, use_heuristic: bool) -> tuple[int, int]:
    """Returns (path length, cells expanded). Without the heuristic this is Dijkstra."""
    g = {start: 0}                                  # cheapest known cost from start
    frontier = [(0, 0, 0, start)]                   # (f, h, g, cell): ties go to smaller h
    done: set[Cell] = set()
    while frontier:
        _, _, cost, cell = heapq.heappop(frontier)
        if cell in done:
            continue
        done.add(cell)
        if cell == goal:
            return cost, len(done)
        for nxt in neighbours(cell):
            new_cost = cost + 1
            if new_cost < g.get(nxt, 10**9):
                g[nxt] = new_cost
                h = manhattan(nxt, goal) if use_heuristic else 0
                heapq.heappush(frontier, (new_cost + h, h, new_cost, nxt))
    return -1, len(done)

def main() -> None:
    start, goal = find("S"), find("G")
    for name, flag in (("Dijkstra", False), ("A*", True)):
        length, expanded = search(start, goal, flag)
        print(f"{name:8s} path={length} expanded={expanded}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
Dijkstra path=11 expanded=78
A*       path=11 expanded=22
```

TODO-INCODE

<!--INCODE
`s1_astar.py` runs both algorithms on one grid: same path length (11),
Dijkstra expands 78 cells, A\* expands 22. The only difference in the code is
one term in the priority. The tie-break (prefer the entry closer to the goal)
is worth a sentence: on open grids many cells tie on `f`.
INCODE-->

## Where it shows up

- **Games:** unit pathfinding in nearly every engine (Unity's and Unreal's navigation meshes run A\* over polygons).
- **Robotics:** motion planners such as those in ROS use A\* variants over grids and lattices.
- **Maps:** production routers add heavy preprocessing (contraction hierarchies), but the query is still a goal-directed shortest-path search.
- **Puzzles and planning:** classical AI planners search state spaces with automatically derived heuristics.
- **Speech and translation decoders** used A\*-style beam searches for years.

## Limits

- Memory: A\* keeps every generated state. On big spaces it runs out of memory before time. IDA\* trades time for memory.
- Only as good as the heuristic. A weak one degrades to Dijkstra.
- Needs a known, static cost model. If the world changes while you travel, you want D\* Lite or replanning.
- If the heuristic overestimates, the answer may not be shortest, with no warning.

## Check yourself

<details class="check">
<summary>What does A\</summary>
<p>become when the heuristic returns 0 for every state?* Dijkstra: the frontier is ordered by cost so far alone.</p>
</details>

<details class="check">
<summary>Why must the heuristic never overestimate?</summary>
<p>An overestimate can make the best route look expensive, so the search finishes with a worse route before ever trying it.</p>
</details>

<details class="check">
<summary>You have two admissible heuristics. Which do you use?</summary>
<p>The larger of the two at each state. It is still admissible and prunes more.</p>
</details>

<details class="check">
<summary>On an open grid, why does breaking ties toward smaller <code>h</code> help?</summary>
<p>Many cells share the same <code>f</code>. Preferring those nearer the goal follows one shortest path instead of expanding all of them.</p>
</details>
