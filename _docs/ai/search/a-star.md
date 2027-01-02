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

A game character has to cross a map. Dijkstra's algorithm will find the shortest route, and it will find it in a remarkably dim way.

Dijkstra explores outward from the start in every direction at once, like a puddle spreading. To reach a goal 11 steps to the east, it also examines everything within 11 steps to the west, north and south. On the small grid in this page's program, that is 78 cells examined to find an 11-step path.

You would not search like that. You would head towards the goal, and go around things that get in the way.

So the question is how to give an algorithm a sense of direction. And there is a catch that makes it interesting. The obvious way, always move to whichever cell is closest to the goal, walks straight into dead ends and returns bad routes. Can you have direction *and* keep the guarantee that the answer is the shortest?

## Building the idea

### Step 1: Problems as state spaces

First, widen the view. A **state** is a snapshot of the situation: the character's position, the arrangement of a sliding puzzle, a half-built schedule. **Actions** move from one state to another, each at some **cost**. Solving the problem means finding a cheap sequence of actions from the start state to a goal state.

Seen this way, route finding, puzzle solving and planning a robot's movements are one problem with different states. Usually the full graph of states is far too large to store. You generate a state's neighbours only when you reach it.

### Step 2: What Dijkstra orders by

Dijkstra keeps a **frontier**: states it has discovered but not yet explored. It always explores next the state with the smallest cost from the start, called `g`.

That is safe. It is also blind: `g` knows how far you have come and nothing about where you are going. A cell one step west of the start has `g = 1` and gets explored long before a cell five steps east, even though the goal is east.

### Step 3: Add a guess

Give the search one more piece of information: for any state, an *estimate* of the cost still to go. Call it `h`, the **heuristic**. On a grid, the city-block distance to the goal is a natural choice: count the steps across plus the steps up, ignoring walls.

Now order the frontier by

```text
f = g + h
```

cost so far plus estimated cost to go. In other words: *if I go through this state, how long do I expect the whole trip to be?*

Try it with the goal 11 steps east. The cell one step east of the start has `g = 1` and `h = 10`, so `f = 11`. The cell one step west has `g = 1` and `h = 12`, so `f = 13`. East is explored first, and west waits, perhaps for ever. The search has a direction.

This is **A\***, pronounced "A star".

### Step 4: The guess must never overestimate

Any old guess gives direction. One condition gives the guarantee: `h` must never be *more* than the true remaining cost. Such a heuristic is called **admissible**. It may be optimistic. It may not be pessimistic.

See what goes wrong otherwise. Two routes lead to the goal:

| Route | Start to midpoint | Midpoint to goal | True total |
| --- | --- | --- | --- |
| Through X | 4 | 4 | 8 |
| Through Y | 5 | 1 | **6** |

Suppose the heuristic is right about X (`h = 4`) but wildly pessimistic about Y: it says `h = 6` when the truth is 1. Then `f(X) = 8` and `f(Y) = 11`. A\* explores X, reaches the goal at a cost of 8, sees that nothing waiting looks better than 8, and stops. It returns the wrong route. Y's pessimistic estimate hid the best path.

With an admissible heuristic, `h(Y)` is at most 1, so `f(Y)` is at most 6, and Y is explored before A\* can settle for 8.

That is the whole argument. With an optimistic heuristic, `f` never overstates the true cost of going through a state. So when the goal comes off the frontier, every state still waiting has an `f` at least as large, and none of them could have led to anything cheaper.

One trap is left. Dijkstra's algorithm never looks at a finished state again, because its first visit is always the cheapest. With an estimate added, that is guaranteed only if the estimate is also **consistent**: one step may lower it by no more than the step costs. City-block distance is consistent. An honest estimate that jumps is not. Take the city-block distance in even columns and 0 in the odd ones. It never overestimates, and yet a search that never returns to a finished cell finds 13 steps on this page's map, where 11 are enough. So the program below does return to a cell when it finds a cheaper way to it.

City-block distance is admissible on a grid with walls: walls can only make the real route longer than the estimate, never shorter.

### Step 5: The dial between blind and greedy

The heuristic is a dial.

- With `h = 0` everywhere, `f = g` and A\* *is* Dijkstra.
- With a perfect `h`, A\* walks straight down the best path and explores nothing else.
- In between, a larger heuristic (still admissible) means fewer states explored.

On the program's map:

```text
Dijkstra path=11 expanded=78
A*       path=11 expanded=22
```

The same path length, with less than a third of the work.

You can also turn the dial too far on purpose. Multiply `h` by 3 and it overestimates. The search becomes greedy, rushes at the goal, explores fewer cells still, and may return a longer path. Games do this deliberately: a route that is 5% longer, found ten times faster, is a good trade when a hundred characters need routes this frame.

### Step 6: Where heuristics come from

How do you invent an estimate that is useful and never too high? There is a recipe: **relax the problem**. Remove one of its rules, and solve the easier version exactly. The easier problem can never cost more than the real one, so its answer is admissible by construction.

Ignore the walls on a grid, and the exact answer is the city-block distance. For the 15-puzzle, let tiles slide through one another, and the exact answer is the sum of each tile's distance from its home square.

Solve a simpler problem to guide the search of the real one. That pattern returns, in learned form, when a neural network's judgement of a position guides the search in AlphaGo ([Game Trees: Minimax and Alpha-Beta](/ai/search/game-trees/)).

## What people get wrong

- **"A\* finds a good path quickly, not the best one."** With an admissible heuristic it finds the best one, guaranteed. Speed comes from what it does not need to look at.
- **"A better heuristic is a more accurate one."** A better heuristic is a larger one that still never overestimates. An estimate that is accurate on average but sometimes too high breaks the guarantee.
- **"Head for the goal and you will get there fastest."** That is greedy search, ordering by `h` alone. It ignores the cost already paid, and it walks into dead ends.
- **"A\* is a different algorithm from Dijkstra."** It is Dijkstra with one term added to the priority. Set the heuristic to zero and they are identical.
- **"If the heuristic is wrong, A\* fails."** If it overestimates, A\* still returns a path, possibly not the shortest, and gives no warning.
- **"A\* is for maps."** It is for any problem you can phrase as states, actions and costs.

## Try it yourself

{% include viz.html type="grid-search" %}

Pick a map and an algorithm, press Run, then Play. Rose cells are the frontier, labelled with their priority; teal cells have been expanded. Click a cell to add or remove a wall.

1. On the open field, run Dijkstra, then A\*. Compare the number of cells each expands. The paths are the same length.
2. On the cul-de-sac, run greedy best-first. Watch it charge into the dead end because it only looks at the distance still to go. Its path of 31 steps leads in and out again. Then run A\*. It looks into the dead end as well, but its path stays outside and takes 21 steps.
3. Push the heuristic weight to 3 and find a map where the path gets longer (the cul-de-sac, from 21 steps to 23). That is the price of trusting the estimate too much.

## Build it by hand

**What you will have at the end.** A route finder on a grid that you can switch between Dijkstra's algorithm and A* with one flag, and a count that shows what the heuristic buys.

**Before you start.** Python's `heapq` module, which keeps a list arranged so the smallest item can always be removed cheaply (a **priority queue**).

### Build 1: The map

Search needs a world to search. A grid of characters is the simplest: `S` is the start, `G` the goal, `#` a wall.

```python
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
        if cost > g[cell]:                          # an old entry: a cheaper way was found in the meantime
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

Three things to see. `g` holds the cheapest known cost from the start to each cell, and an entry that costs more than that is out of date and gets skipped. Each frontier entry is ranked by `f = g + h`: what the route has cost so far plus the estimate of what remains. And the single line `h = manhattan(nxt, goal) if use_heuristic else 0` is the entire difference between the two algorithms: with `h = 0`, ranking by `f` is ranking by cost so far, which is Dijkstra. The extra `h` in the tuple breaks ties in favour of cells that are closer to the goal.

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
        if cost > g[cell]:                          # an old entry: a cheaper way was found in the meantime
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

Both searches find a path of 11 steps, so both are optimal. Dijkstra expands 78 cells to find it and A\* expands 22. The only difference in the code is one term in the priority: Dijkstra orders the frontier by `g`, the cost so far, and A\* by `g + h`. One more detail matters: when two entries tie on priority, the program prefers the one closer to the goal. On an open grid many cells tie, and without that tie-break A\* would explore all of the equally short paths instead of following one.

## Where it shows up

- **Games:** unit pathfinding in nearly every engine (Unity's and Unreal's navigation meshes run A\* over polygons).
- **Robotics:** motion planners such as those in ROS use A\* variants over grids and lattices.
- **Maps:** on a whole country, production routers do most of the work beforehand. With contraction hierarchies, the query is then Dijkstra's search from both ends at once, which only moves on to more important junctions and needs no estimate. ALT keeps A\* and takes its estimates from distances worked out beforehand.
- **Puzzles and planning:** classical AI planners search state spaces with automatically derived heuristics.
- **Speech and translation decoders** used A\*-style beam searches for years.

## The paper

{% include paper.html id="hart-1968" %}

## Limits

- Memory: A\* keeps every generated state. On big spaces it runs out of memory before time. IDA\* trades time for memory.
- Only as good as the heuristic. A weak one degrades to Dijkstra.
- Needs a known, static cost model. If the world changes while you travel, you want D\* Lite or replanning.
- If the heuristic overestimates, the answer may not be shortest, with no warning.

## Check yourself

<details class="check">
<summary>What does A* order its frontier by, and what does each part mean?</summary>
<p>By <code>f = g + h</code>. <code>g</code> is the known cost from the start to this state. <code>h</code> is the estimated cost from here to the goal. Their sum estimates the whole trip through this state.</p>
</details>

<details class="check">
<summary>Why must the heuristic never overestimate?</summary>
<p>An overestimate can make the best route look worse than it is, so A* may reach the goal by another route and stop before ever exploring the best one. If <code>h</code> is always optimistic, no waiting state can be hiding a cheaper path.</p>
</details>

<details class="check">
<summary>You have two admissible heuristics. Which do you use?</summary>
<p>The larger one. Both are safe, and the larger is closer to the truth, so fewer states look promising and fewer are explored. If neither is always larger, take the maximum of the two at each state: it is still admissible.</p>
</details>

<details class="check">
<summary>On a grid with walls, why is city-block distance admissible? Would it still be if diagonal moves were allowed at the same cost?</summary>
<p>It is the exact distance with the walls removed, and walls only lengthen routes. With cheap diagonal moves it would overestimate, since a diagonal step covers one across and one up for the price of one. It would no longer be admissible.</p>
</details>

<details class="check">
<summary>A* with the heuristic multiplied by 3 explored 19 cells and returned a path of 13, against 22 cells and a path of 11. What happened?</summary>
<p>The inflated estimate overestimates, so the search behaved greedily: less exploring, and a route two steps longer than the best. Speed was bought with the guarantee.</p>
</details>
