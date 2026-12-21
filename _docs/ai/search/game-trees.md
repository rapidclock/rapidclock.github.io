---
title: "Game Trees: Minimax and Alpha-Beta"
description: "When someone is working against you, plan for their best reply. Minimax does that exactly, alpha-beta skips the branches that cannot matter, and the same skeleton, with learned judgement added, beat the world champion at Go."
level: Intermediate
time: 20 min
prereqs:
  - /algorithms/tree/traversals/
next:
  - /ai/frontier/reasoning-models/
papers:
  - shannon-1950
  - silver-2016
---

## The problem

In a path search the world sits still. In a game, every move you make is answered by an opponent who wants you to lose. The best move is not the one that could lead to the best outcome; it is the one whose *worst* outcome, after the opponent's best reply, is best.

## Building the idea

### Step 1: The game tree

The root is the current position. Its children are the positions after each of your moves, their children are the opponent's replies, and so on to positions where the game is over, which have a value: +1 you win, 0 draw, −1 you lose.

### Step 2: Minimax

Values flow up from the leaves. At your turn you take the **max** of the children, because you choose. At the opponent's turn take the **min**, because they choose. The value that arrives at the root is the result with best play on both sides. For tic-tac-toe it is 0: a draw.

### Step 3: It is too big

The full tic-tac-toe tree has 549,946 positions. Chess has roughly 10⁴⁰ legal positions. You cannot reach the leaves.

### Step 4: Alpha-beta pruning

While searching, remember the best value you are already guaranteed (**alpha**) and the best the opponent is already guaranteed (**beta**). Suppose you have found a move worth 0. You start examining a second move and see one opponent reply that makes it −1. Stop: whatever the other replies are, the opponent would pick something at most −1, and you already have 0. Skipping the rest changes nothing about the answer. On tic-tac-toe this cuts 549,946 positions to 18,297, a factor of 30. With good move ordering alpha-beta searches twice as deep as minimax in the same time.

### Step 5: Stop early and estimate

For chess, search to a fixed depth and score the leaf positions with an **evaluation function** (material, king safety and so on). Deep Blue beat Kasparov in 1997 with alpha-beta, a hand-tuned evaluation and special hardware.

### Step 6: When you cannot evaluate, sample

Go has too many moves and no good hand-written evaluation. **Monte Carlo tree search** (MCTS) estimates a position by playing many games from it and averaging the results, spending more playouts on the moves that look promising. AlphaGo (2016) replaced random playouts with two neural networks: one proposes likely moves, one estimates who is winning. Search supplies the foresight, learning supplies the judgement. That pairing is the bridge from this section to the rest of the track.

## The papers

{% include paper.html id="shannon-1950" %}

**The idea.** Before any computer could do it, Shannon laid out the whole design: a game tree, minimax, a depth limit, and an evaluation function. He also estimated the tree's size, which is why 10¹²⁰ is called the Shannon number.

**What to read.** Sections 3 and 4. It reads like a design document.

{% include paper.html id="silver-2016" %}

**The problem they had.** Go's branching factor (about 250) defeats alpha-beta, and nobody could write an evaluation function for it.

**The idea.** Train a policy network to suggest moves and a value network to judge positions, first from human games and then from self-play, and use both to steer Monte Carlo tree search.

**What to read.** The first three pages and figure 1.

**What it changed.** It showed that learned intuition plus search beats either alone. AlphaZero (2017) dropped the human games; the same recipe now appears in reasoning models ([Reasoning Models](/ai/frontier/reasoning-models/)).

## Try it yourself

TODO-TRY game-tree

<!--SPEC
Stage 720×400. A tree of depth 3 with branching factor 3 (27 leaves) with
editable leaf values; MAX levels drawn as upward triangles, MIN as downward.

- Fields: mode (Minimax, Alpha-beta), leaf values (text field or "Shuffle" with seeded RNG), move ordering (As given, Best first, Worst first).
- Frames: depth-first; the node being evaluated is amber; a returned value is written into the node and it turns teal; in alpha-beta mode each node shows its `[alpha, beta]` window and pruned subtrees turn `ghost` with a caption: "MIN already has −2 here, and MAX has 3 elsewhere, so the remaining children cannot change the result."
- Panels: leaves evaluated out of 27, root value.

Things to try: compare leaves evaluated for the three move orderings (best first prunes the most, worst first prunes nothing); edit one pruned leaf to an extreme value and confirm the root value does not change. SPEC-->

## Build it by hand

**What you will have at the end.** A perfect tic-tac-toe player in thirty lines, and a pruning rule that reaches the same answer while looking at a thirtieth of the positions.

### Build 1: The board and who has won

A game program needs to represent a position and to recognise the end of the game.

```python
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]

def winner(b: list[str]) -> str | None:
    for i, j, k in LINES:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None
```

The board is a list of nine characters. `LINES` lists the eight ways to get three in a row, so `winner` is a loop over them.

### Build 2: Assume the opponent plays well

To choose a move, imagine every reply, every reply to that, and so on to the end of the game. Score final positions: +1 if X wins, -1 if O wins, 0 for a draw. Then work backwards: X picks the move with the highest score, O picks the lowest. This is **minimax**.

```python
class Counter:
    nodes = 0

def minimax(b: list[str], player: str, alpha: int, beta: int, prune: bool) -> int:
    """Value of the position for X: +1 win, 0 draw, -1 loss, with best play."""
    Counter.nodes += 1
    w = winner(b)
    if w:
        return 1 if w == "X" else -1
    if " " not in b:
        return 0
    best = -2 if player == "X" else 2
    for i in range(9):
        if b[i] != " ":
            continue
        b[i] = player
        value = minimax(b, "O" if player == "X" else "X", alpha, beta, prune)
        b[i] = " "
        if player == "X":                    # X picks the highest value
            best = max(best, value)
            alpha = max(alpha, best)
        else:                                # O picks the lowest
            best = min(best, value)
            beta = min(beta, best)
        if prune and alpha >= beta:          # the opponent will never allow this line
            break
    return best
```

Ignore `alpha`, `beta` and `prune` on first reading. The function tries each empty square, calls itself for the other player, and undoes the move (`b[i] = " "`). X keeps the maximum of the values that come back, O the minimum. `Counter.nodes` counts how many positions were examined.

### Build 3: Stop exploring lines nobody will allow

Much of that tree is a waste. Suppose X has already found a move that guarantees a draw. While examining another move, X sees one reply by O that wins for O. X can stop looking at that move at once: O would choose that reply, or something even better for O. That is **alpha-beta pruning**. `alpha` is the best score X can already guarantee, `beta` the best O can guarantee, and when they cross the rest of the branch cannot matter.

```python
        if player == "X":                    # X picks the highest value
            best = max(best, value)
            alpha = max(alpha, best)
        else:                                # O picks the lowest
            best = min(best, value)
            beta = min(beta, best)
        if prune and alpha >= beta:          # the opponent will never allow this line
            break
```

These are the same lines as above, read again for the pruning. The result is identical to plain minimax; only the amount of work changes.

### Build 4: Count the saving

```python
def main() -> None:
    for name, prune in (("minimax", False), ("alpha-beta", True)):
        Counter.nodes = 0
        value = minimax([" "] * 9, "X", -2, 2, prune)
        print(f"{name:10s} value={value} positions={Counter.nodes}")
```

Both report that perfect play is a draw.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
minimax    value=0 positions=549946
alpha-beta value=0 positions=18297
```

The two values must be equal. Pruning is only an optimisation.

**Break it on purpose.** Change `if prune and alpha >= beta:` to `if prune and alpha > beta - 2:` and run it again. These lines change:

```text
alpha-beta value=1 positions=436
```

This prunes too eagerly: it cuts branches that could still change the answer. The count drops further, and the value is now wrong. A pruning condition that is too loose gives fast, confident, incorrect play.

### Take it further

- Make the program return the best move, not just the value, and play against it.
- Chess cannot be searched to the end. Add a depth limit and, at the limit, return an estimate of who is ahead (an **evaluation function**). That is Shannon's 1950 design.
- Try the centre square first. Alpha-beta prunes more when good moves are examined early; measure it.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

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

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Minimax and alpha-beta on tic-tac-toe, counting positions examined."""

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]

def winner(b: list[str]) -> str | None:
    for i, j, k in LINES:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None

class Counter:
    nodes = 0

def minimax(b: list[str], player: str, alpha: int, beta: int, prune: bool) -> int:
    """Value of the position for X: +1 win, 0 draw, -1 loss, with best play."""
    Counter.nodes += 1
    w = winner(b)
    if w:
        return 1 if w == "X" else -1
    if " " not in b:
        return 0
    best = -2 if player == "X" else 2
    for i in range(9):
        if b[i] != " ":
            continue
        b[i] = player
        value = minimax(b, "O" if player == "X" else "X", alpha, beta, prune)
        b[i] = " "
        if player == "X":                    # X picks the highest value
            best = max(best, value)
            alpha = max(alpha, best)
        else:                                # O picks the lowest
            best = min(best, value)
            beta = min(beta, best)
        if prune and alpha >= beta:          # the opponent will never allow this line
            break
    return best

def main() -> None:
    for name, prune in (("minimax", False), ("alpha-beta", True)):
        Counter.nodes = 0
        value = minimax([" "] * 9, "X", -2, 2, prune)
        print(f"{name:10s} value={value} positions={Counter.nodes}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
minimax    value=0 positions=549946
alpha-beta value=0 positions=18297
```

TODO-INCODE

<!--INCODE
`s3_minimax.py` solves tic-tac-toe from the empty board both ways: value 0,
549,946 positions against 18,297. One function; pruning is a flag and two
lines.
INCODE-->

## Where it shows up

- **Chess engines:** Stockfish is alpha-beta with a small neural network as its evaluation function.
- **Go, shogi, and beyond:** AlphaZero-style MCTS; the same search drove AlphaDev's discovery of faster sorting routines.
- **Reasoning in LLMs:** exploring several continuations and scoring them is tree search over text ([Reasoning Models](/ai/frontier/reasoning-models/)).
- **Security and robust planning:** "assume the worst-case adversary" is minimax thinking.

## Limits

- Assumes two players, perfect information, and strictly opposed goals. Poker (hidden cards) and negotiation (shared gains) need other methods.
- Depth-limited search has a horizon: a disaster one move past the depth limit is invisible.
- The opponent is assumed to play perfectly. Against a weak opponent, minimax can be too cautious.

## Check yourself

<details class="check">
<summary>Does alpha-beta ever return a different value from minimax?</summary>
<p>No. It skips only branches that provably cannot change the value at the root.</p>
</details>

<details class="check">
<summary>Why does trying the best move first help pruning?</summary>
<p>It sets a strong alpha or beta early, so more of the later branches fail the test immediately.</p>
</details>

<details class="check">
<summary>What did AlphaGo add that Deep Blue did not have?</summary>
<p>Learned evaluation and learned move suggestions, in place of hand-written rules and brute-force breadth.</p>
</details>
