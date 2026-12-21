# Build it by hand: S1. A* search

Program: `code/s1_astar.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A route finder on a grid that you can switch between Dijkstra's algorithm and A* with one flag, and a count that shows what the heuristic buys.

**Before you start.** Python's `heapq` module, which keeps a list arranged so the smallest item can always be removed cheaply (a **priority queue**).

## Build 1: The map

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

## Build 2: Where am I, and where can I go?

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

## Build 3: An optimistic guess

Dijkstra's algorithm explores outward evenly in every direction, because it knows nothing about where the goal is. A* adds one piece of knowledge: a quick estimate of the distance still to go, called a **heuristic**.

```python
def manhattan(a: Cell, b: Cell) -> int:
    """Steps needed if there were no walls. Never an overestimate."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])
```

This counts the steps needed if there were no walls. It can be too low and is never too high. An estimate that never overestimates is called **admissible**, and that property is what guarantees A* still finds the shortest path.

## Build 4: The search loop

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

## Build 5: Compare the two

```python
def main() -> None:
    start, goal = find("S"), find("G")
    for name, flag in (("Dijkstra", False), ("A*", True)):
        length, expanded = search(start, goal, flag)
        print(f"{name:8s} path={length} expanded={expanded}")
```

Both report the same path length. They differ in how much of the map they had to look at.

## Check it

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

## Take it further

- Return the path itself, not just its length: record each cell's predecessor when you improve its cost, then walk backwards from the goal.
- Give some cells a higher cost (mud). What must be true of the heuristic now?
- Allow diagonal moves. Manhattan distance now overestimates; find a heuristic that does not.
- Replace the grid with a dictionary of cities and road lengths, using straight-line distance as the heuristic. That is how route planners began.
