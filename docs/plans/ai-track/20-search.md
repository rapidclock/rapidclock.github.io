# Section 2: classical AI, search and constraints

Three pages, independent of the rest of the track. They build on the existing
Algorithms pages (Dijkstra, BFS and DFS, tree traversals) and link back to
them. Until the 1990s this *was* artificial intelligence, and the ideas are
still in production: route planners, schedulers, compilers, chess engines,
and the tree search inside modern reasoning models.

---

## S1. A\* search

| Field | Value |
| --- | --- |
| URL | `/ai/search/a-star/` |
| Level, time | Intermediate, 20 min |
| Builds on | `/algorithms/graph/dijkstra/` |
| Leads to | S2, S3 |
| Program | `code/s1_astar.py` |
| Visual | `grid-search` (tier 1) |
| Paper | `hart-1968` |
| Description | Many problems are a search for a path through a space of states. A\* finds the cheapest path while looking at far fewer states than Dijkstra, by adding an honest guess of the distance still to go. |

### The problem

A game character must cross a map. Dijkstra's algorithm finds the shortest
route, but it explores outward in every direction like a spreading puddle: to
reach a goal 11 steps east it also examines everything 11 steps west. On the
grid in the program that is 78 cells for an 11-step path. A person would walk
towards the goal. How do you give an algorithm a sense of direction without
giving up the guarantee that its answer is the shortest?

### Building the idea

**Step 1: problems as state spaces.** A **state** is a snapshot of the world
(the character's position; the arrangement of a sliding puzzle; a partial
schedule). **Actions** move between states at a **cost**. Solving the problem
means finding a cheap path from the start state to a goal state. Route
finding, puzzle solving and planning a robot's moves are the same problem with
different states. The graph is usually far too big to store; you generate
neighbours as you go.

**Step 2: what Dijkstra orders by.** It always expands the state with the
smallest cost so far, called `g`. That is safe and blind.

**Step 3: add a guess.** Let `h(state)` be an estimate of the cost from that
state to the goal. On a grid, the straight-line or city-block distance is a
natural guess. Now order the frontier by `f = g + h`: cost so far plus
estimated cost to go, an estimate of the whole trip through this state.
States that lead away from the goal get a large `h` and wait.

**Step 4: the guess must never overestimate.** If `h` is always at most the
true remaining cost, it is called **admissible**, and A\* still returns the
shortest path. Reason: when the goal is finally taken off the frontier, every
state still waiting has an `f` at least as large, and since `f` never
overstates a route's true cost, no waiting state can lead to a cheaper route.
City-block distance is admissible on a grid with walls, because walls only
make the true distance longer.

**Step 5: the dial between blind and greedy.** With `h = 0`, A\* is exactly
Dijkstra. With a perfect `h`, it walks straight to the goal. A better
(larger, still admissible) heuristic means fewer expansions. Multiply `h` by a
weight above 1 and the search gets faster but may return a slightly longer
path; games do this deliberately.

**Step 6: where heuristics come from.** Relax the problem: drop a rule and
solve the easier version exactly. Ignoring walls gives city-block distance.
For the 15-puzzle, letting tiles slide through each other gives "sum of each
tile's distance from home". The pattern, solve a simpler problem to guide the
real one, returns in learned form in AlphaGo.

### Pseudocode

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

### The paper

`hart-1968`, "A Formal Basis for the Heuristic Determination of Minimum Cost
Paths".

- **The problem they had.** Shakey, the first general-purpose mobile robot,
  needed to plan routes around obstacles on 1960s hardware.
- **The idea.** Combine Dijkstra's cost-so-far with a heuristic estimate, and
  prove that if the estimate never overshoots, the result is optimal and no
  algorithm using the same heuristic can expand fewer states.
- **What to read.** Sections I and II. It is six pages and the proof is
  readable.
- **What it changed.** It became the standard pathfinding algorithm in games,
  robotics and navigation, and the template for "informed search".

### Try it yourself: `grid-search`

Stage 720×400. A 20×12 grid with a start (S), a goal (G) and walls.

- Fields: algorithm (BFS, Dijkstra, Greedy best-first, A\*), heuristic weight
  (`range` 0 to 3, step 0.5; 0 is Dijkstra, 1 is A\*), map preset (Open field,
  Wall with a gap, Cul-de-sac, Maze).
- Clicking a cell toggles a wall; "Move start" and "Move goal" actions.
- Frames: one per expansion. Frontier cells are amber with their `f` value,
  expanded cells teal, the cell being expanded outlined, the final path
  cobalt. Panels: cells expanded, path length.
- Pseudocode panel highlights the current line.

Things to try: run Dijkstra then A\* on "Open field" and compare the expanded
counts; on "Cul-de-sac", watch Greedy charge into the dead end and return a
longer path while A\* does not; push the weight to 3 and find a map where the
path gets longer.

### Build it by hand

The full section is written out in
[build-by-hand/s1-a-star.md](build-by-hand/s1-a-star.md) and goes on the page
as it stands, between "Try it yourself" and "In code". Every code fragment in
it is cut from this page's program.

- **The reader ends with:** a route finder on a grid that you can switch
  between Dijkstra's algorithm and A* with one flag, and a count that shows
  what the heuristic buys.
- **Before starting:** Python's `heapq` module, which keeps a list arranged so
  the smallest item can always be removed cheaply (a **priority queue**).
- **The builds:**
  1. The map
  2. Where am I, and where can I go?
  3. An optimistic guess
  4. The search loop
  5. Compare the two
- **Check it:** the program's full output, then one deliberate bug
  (`return abs(a[0] - b[0]) + abs(a[1] - b[1])` becomes
  `return 3 * (abs(a[0] - b[0]) + abs(a[1] - b[1]))`) with the output it
  really produces.
- **Take it further:** 4 exercises.

### In code

`s1_astar.py` runs both algorithms on one grid: same path length (11),
Dijkstra expands 78 cells, A\* expands 22. The only difference in the code is
one term in the priority. The tie-break (prefer the entry closer to the goal)
is worth a sentence: on open grids many cells tie on `f`.

### Where it shows up

- **Games:** unit pathfinding in nearly every engine (Unity's and Unreal's
  navigation meshes run A\* over polygons).
- **Robotics:** motion planners such as those in ROS use A\* variants over
  grids and lattices.
- **Maps:** production routers add heavy preprocessing (contraction
  hierarchies), but the query is still a goal-directed shortest-path search.
- **Puzzles and planning:** classical AI planners search state spaces with
  automatically derived heuristics.
- **Speech and translation decoders** used A\*-style beam searches for years.

### Limits

- Memory: A\* keeps every generated state. On big spaces it runs out of memory
  before time. IDA\* trades time for memory.
- Only as good as the heuristic. A weak one degrades to Dijkstra.
- Needs a known, static cost model. If the world changes while you travel,
  you want D\* Lite or replanning.
- If the heuristic overestimates, the answer may not be shortest, with no
  warning.

### Check yourself

- *What does A\* become when the heuristic returns 0 for every state?*
  Dijkstra: the frontier is ordered by cost so far alone.
- *Why must the heuristic never overestimate?* An overestimate can make the
  best route look expensive, so the search finishes with a worse route before
  ever trying it.
- *You have two admissible heuristics. Which do you use?* The larger of the
  two at each state. It is still admissible and prunes more.
- *On an open grid, why does breaking ties toward smaller `h` help?* Many
  cells share the same `f`. Preferring those nearer the goal follows one
  shortest path instead of expanding all of them.

---

## S2. Constraint satisfaction

| Field | Value |
| --- | --- |
| URL | `/ai/search/constraint-satisfaction/` |
| Level, time | Intermediate, 20 min |
| Builds on | `/algorithms/graph/traversals-bfs-dfs/` |
| Leads to | S3 |
| Program | `code/s2_csp.py` |
| Visual | `csp` (tier 1) |
| Description | Timetables, Sudoku and register allocation are the same problem: give every variable a value without breaking any rule. Solve them by guessing in a smart order and ruling out dead ends before you reach them. |

### The problem

Place 12 queens on a 12×12 chessboard so none attacks another. There are
about 9 trillion ways to put one queen in each column. Plain trial and error,
place, check, undo, tries 3,066 values before it finds an answer. With two
small ideas the same search tries 120. The ideas apply to any problem you can
state as "variables, allowed values, rules".

### Building the idea

**Step 1: the three ingredients.** **Variables** (each region of a map; each
column's queen), **domains** (the values each may take: three colours; rows 0
to 11), and **constraints** (neighbouring regions differ; no two queens share
a row or diagonal). A solution assigns every variable a value from its domain
with every constraint satisfied. Unlike path search, you do not care how you
got there, only that the final assignment is legal.

**Step 2: backtracking.** Pick a variable, try a value, check it against what
is already assigned, and move on. If a variable has no legal value, undo the
last choice and try its next value. This is depth-first search over partial
assignments.

**Step 3: forward checking: look ahead one step.** When you assign a value,
immediately delete every value it rules out from the domains of unassigned
variables. If any domain becomes empty, you know now that this branch is dead,
without descending into it. On 12 queens this cuts 3,066 tries to 156.

**Step 4: choose the most constrained variable first.** Among unassigned
variables, pick the one with the fewest values left (**minimum remaining
values**, MRV). If something is going to fail, make it fail early, near the
top of the tree where a failure prunes the most. This brings 156 down to 120.
People do the same in Sudoku: fill the cell with one candidate first.

**Step 5: propagate further.** Forward checking only looks at the variable you
just assigned. **Arc consistency** (the AC-3 algorithm) keeps going: if
deleting a value from X leaves some value of Y with no partner, delete that
too, and repeat until nothing changes. Easy Sudokus are solved by propagation
alone with no guessing.

**Step 6: the general recipe.** Search plus inference. Guess when you must,
deduce when you can, and order your guesses so mistakes surface fast. Modern
SAT and constraint solvers add one more thing: when a branch fails they record
*why*, so the same mistake is never repeated elsewhere in the tree.

### Pseudocode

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

### Try it yourself: `csp`

Stage 720×400, two scenarios.

- **Map colouring.** The seven-region map of Australia as a graph (nodes are
  regions, edges are borders). Under each node, three small colour chips show
  its remaining domain. Frames: choose a variable (amber outline), try a
  colour (node fills), strike chips in neighbours (chip fades, with forward
  checking on), detect an empty domain (`warn`), backtrack (colour removed).
- **Queens.** A 6×6 or 8×8 board; attacked squares shaded as queens are
  placed; with forward checking on, each column shows its count of free
  squares.
- Fields: scenario, strategy (Plain backtracking, + Forward checking, + MRV),
  size for queens. Panels: values tried, backtracks.

Things to try: map colouring with two colours only (watch it prove there is
no solution); 8 queens under each strategy and compare "values tried"; start
the map at Tasmania (no neighbours) and see that the order of easy variables
does not matter.

### Build it by hand

The full section is written out in
[build-by-hand/s2-constraints.md](build-by-hand/s2-constraints.md) and goes on
the page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** one general solver, forty lines long, that colours
  a map and places twelve queens, with two switches that show how much smarter
  ordering and pruning help.
- **The builds:**
  1. State the problem as variables, values and conflicts
  2. Try a value, go deeper, undo
  3. Use it twice
- **Check it:** the program's full output, then one deliberate bug
  (`return x == y or abs(x - y) == abs(int(a) - int(b))` becomes
  `return x == y`) with the output it really produces.
- **Take it further:** 3 exercises.

### In code

`s2_csp.py` is one generic solver, about 35 lines, used for both problems by
passing a different `conflict` function. Output: a legal colouring, then
3,066, 156 and 120 values tried for 12 queens under the three strategies.

### Where it shows up

- **Scheduling and rostering:** airline crews, exam timetables, sports
  fixtures. Google's OR-Tools CP-SAT solver is the common open-source choice.
- **Compilers:** register allocation is graph colouring.
- **Package managers:** resolving dependency versions is constraint solving
  (pip's resolver backtracks; Cargo and others use SAT-style solvers).
- **Hardware and software verification:** SAT and SMT solvers such as Z3.
- **Configuration:** "which options can be ordered together" for cars and
  cloud instances.

### Limits

- The worst case is exponential. These problems are NP-complete in general;
  the techniques make typical instances fast, not all instances.
- Only hard yes-or-no rules. Preferences ("prefer mornings") need
  optimisation: integer programming or weighted constraints.
- Modelling is most of the work. The same problem stated two ways can differ
  by orders of magnitude in solving time.

### Check yourself

- *Why choose the variable with the fewest remaining values instead of the
  most?* It is the most likely to fail, and failing near the top of the tree
  discards the largest part of the search.
- *Forward checking deletes values from other variables' domains. Why must
  those deletions be undone on backtrack?* They were consequences of a choice
  you are now retracting; with a different choice those values may be legal.
- *A Sudoku is solved without any guessing. Which technique did all the work?*
  Constraint propagation: each placement removed candidates until every cell
  had one left.

---

## S3. Game trees: minimax and alpha-beta

| Field | Value |
| --- | --- |
| URL | `/ai/search/game-trees/` |
| Level, time | Intermediate, 20 min |
| Builds on | `/algorithms/tree/traversals/` |
| Leads to | (leaf; links forward to F3) |
| Program | `code/s3_minimax.py` |
| Visual | `game-tree` (tier 1) |
| Papers | `shannon-1950`, `silver-2016` |
| Description | When someone is working against you, plan for their best reply. Minimax does that exactly, alpha-beta skips the branches that cannot matter, and the same skeleton, with learned judgement added, beat the world champion at Go. |

### The problem

In a path search the world sits still. In a game, every move you make is
answered by an opponent who wants you to lose. The best move is not the one
that could lead to the best outcome; it is the one whose *worst* outcome,
after the opponent's best reply, is best.

### Building the idea

**Step 1: the game tree.** The root is the current position. Its children are
the positions after each of your moves, their children are the opponent's
replies, and so on to positions where the game is over, which have a value:
+1 you win, 0 draw, −1 you lose.

**Step 2: minimax.** Values flow up from the leaves. At your turn you take the
**max** of the children, because you choose. At the opponent's turn take the
**min**, because they choose. The value that arrives at the root is the
result with best play on both sides. For tic-tac-toe it is 0: a draw.

**Step 3: it is too big.** The full tic-tac-toe tree has 549,946 positions.
Chess has roughly 10⁴⁰ legal positions. You cannot reach the leaves.

**Step 4: alpha-beta pruning.** While searching, remember the best value you
are already guaranteed (**alpha**) and the best the opponent is already
guaranteed (**beta**). Suppose you have found a move worth 0. You start
examining a second move and see one opponent reply that makes it −1. Stop:
whatever the other replies are, the opponent would pick something at most −1,
and you already have 0. Skipping the rest changes nothing about the answer.
On tic-tac-toe this cuts 549,946 positions to 18,297, a factor of 30. With
good move ordering alpha-beta searches twice as deep as minimax in the same
time.

**Step 5: stop early and estimate.** For chess, search to a fixed depth and
score the leaf positions with an **evaluation function** (material, king
safety and so on). Deep Blue beat Kasparov in 1997 with alpha-beta, a
hand-tuned evaluation and special hardware.

**Step 6: when you cannot evaluate, sample.** Go has too many moves and no
good hand-written evaluation. **Monte Carlo tree search** (MCTS) estimates a
position by playing many games from it and averaging the results, spending
more playouts on the moves that look promising. AlphaGo (2016) replaced random
playouts with two neural networks: one proposes likely moves, one estimates
who is winning. Search supplies the foresight, learning supplies the
judgement. That pairing is the bridge from this section to the rest of the
track.

### Pseudocode

```text
minimax(position, player, alpha, beta):
    if the game is over: return its value
    if player is the maximiser:
        best = -infinity
        for each move:
            best = max(best, minimax(position after move, minimiser, alpha, beta))
            alpha = max(alpha, best)
            if alpha >= beta: stop looking at this position's moves
        return best
    else:
        the same with min, and beta = min(beta, best)
```

### The papers

`shannon-1950`, "Programming a Computer for Playing Chess".

- **The idea.** Before any computer could do it, Shannon laid out the whole
  design: a game tree, minimax, a depth limit, and an evaluation function. He
  also estimated the tree's size, which is why 10¹²⁰ is called the Shannon
  number.
- **What to read.** Sections 3 and 4. It reads like a design document.

`silver-2016`, "Mastering the game of Go with deep neural networks and tree
search".

- **The problem they had.** Go's branching factor (about 250) defeats
  alpha-beta, and nobody could write an evaluation function for it.
- **The idea.** Train a policy network to suggest moves and a value network to
  judge positions, first from human games and then from self-play, and use
  both to steer Monte Carlo tree search.
- **What to read.** The first three pages and figure 1.
- **What it changed.** It showed that learned intuition plus search beats
  either alone. AlphaZero (2017) dropped the human games; the same recipe now
  appears in reasoning models (page F3).

### Try it yourself: `game-tree`

Stage 720×400. A tree of depth 3 with branching factor 3 (27 leaves) with
editable leaf values; MAX levels drawn as upward triangles, MIN as downward.

- Fields: mode (Minimax, Alpha-beta), leaf values (text field or "Shuffle"
  with seeded RNG), move ordering (As given, Best first, Worst first).
- Frames: depth-first; the node being evaluated is amber; a returned value is
  written into the node and it turns teal; in alpha-beta mode each node shows
  its `[alpha, beta]` window and pruned subtrees turn `ghost` with a caption:
  "MIN already has −2 here, and MAX has 3 elsewhere, so the remaining children
  cannot change the result."
- Panels: leaves evaluated out of 27, root value.

Things to try: compare leaves evaluated for the three move orderings (best
first prunes the most, worst first prunes nothing); edit one pruned leaf to an
extreme value and confirm the root value does not change.

### Build it by hand

The full section is written out in
[build-by-hand/s3-game-trees.md](build-by-hand/s3-game-trees.md) and goes on
the page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** a perfect tic-tac-toe player in thirty lines, and
  a pruning rule that reaches the same answer while looking at a thirtieth of
  the positions.
- **The builds:**
  1. The board and who has won
  2. Assume the opponent plays well
  3. Stop exploring lines nobody will allow
  4. Count the saving
- **Check it:** the program's full output, then one deliberate bug
  (`if prune and alpha >= beta:` becomes `if prune and alpha > beta - 2:`)
  with the output it really produces.
- **Take it further:** 3 exercises.

### In code

`s3_minimax.py` solves tic-tac-toe from the empty board both ways: value 0,
549,946 positions against 18,297. One function; pruning is a flag and two
lines.

### Where it shows up

- **Chess engines:** Stockfish is alpha-beta with a small neural network as
  its evaluation function.
- **Go, shogi, and beyond:** AlphaZero-style MCTS; the same search drove
  AlphaDev's discovery of faster sorting routines.
- **Reasoning in LLMs:** exploring several continuations and scoring them is
  tree search over text (page F3).
- **Security and robust planning:** "assume the worst-case adversary" is
  minimax thinking.

### Limits

- Assumes two players, perfect information, and strictly opposed goals. Poker
  (hidden cards) and negotiation (shared gains) need other methods.
- Depth-limited search has a horizon: a disaster one move past the depth limit
  is invisible.
- The opponent is assumed to play perfectly. Against a weak opponent, minimax
  can be too cautious.

### Check yourself

- *Does alpha-beta ever return a different value from minimax?* No. It skips
  only branches that provably cannot change the value at the root.
- *Why does trying the best move first help pruning?* It sets a strong alpha
  or beta early, so more of the later branches fail the test immediately.
- *What did AlphaGo add that Deep Blue did not have?* Learned evaluation and
  learned move suggestions, in place of hand-written rules and brute-force
  breadth.
