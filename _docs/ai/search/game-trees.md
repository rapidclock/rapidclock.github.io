---
title: "Game Trees: Minimax and Alpha-Beta"
description: "When someone is working against you, plan for their best reply. Minimax does that exactly, alpha-beta skips the branches that cannot matter, and the same skeleton, with learned judgement added, beat the world champion at Go."
level: Intermediate
time: 20 min
prereqs:
  - /algorithms/tree/traversals/
next:
  - /ai/monte-carlo/monte-carlo-tree-search/
  - /ai/frontier/reasoning-models/
papers:
  - shannon-1950
  - silver-2016
---

## The problem

In path search the world sits still while you plan. In a game it does not. Every move you make is answered by someone who wants you to lose.

That changes what "best move" means. Suppose one move could lead to a brilliant win, if your opponent blunders, and to a loss if they reply sensibly. Another leads to a safe draw whatever they do. A planner that looks for the best *possible* outcome picks the first and loses to anyone competent.

The best move is the one whose *worst* outcome, after the opponent's best reply, is best. This page turns that sentence into an algorithm, makes it thirty times faster without changing its answer, and then follows it to the program that beat the world's best Go players.

## Building the idea

### Step 1: The game tree

Draw the game as a tree. The root is the position now. Its children are the positions after each of your possible moves. Their children are the positions after each of the opponent's replies. Keep going until the game is over.

Finished positions get a value from your point of view: +1 if you won, 0 for a draw, −1 if you lost. Everything above them is still unknown.

### Step 2: Minimax

Fill in the unknown values from the bottom up, with one rule for each player.

- Where it is **your** turn, the position is worth the **maximum** of its children. You will pick the best.
- Where it is the **opponent's** turn, the position is worth the **minimum** of its children. They will pick what is worst for you.

A small example. You have three moves, and the opponent has three replies to each. The numbers are what you end up with.

| Your move | After each reply | The opponent picks | Worth to you |
| --- | --- | --- | --- |
| A | 3, 12, 8 | 3 | **3** |
| B | 2, 4, 6 | 2 | 2 |
| C | 14, 5, 2 | 2 | 2 |

Move C contains the 14, the best outcome anywhere in the tree. It is still a bad move, because the opponent will not give you the 14. They will give you the 2. Move A is best: it guarantees 3.

This is **minimax**. Applied to the whole of tic-tac-toe, the value that reaches the root is 0: with best play on both sides, a draw.

### Step 3: It is too big

The full tic-tac-toe tree has 549,946 positions, which a laptop handles in a blink. (It counts a position again for every order of moves that leads to it. Only 5,478 are different, and game programs keep a **transposition table** of those they have already worked out.) Chess has more than 10⁴⁰ possible positions. You will never reach the leaves. Two different ideas attack the size, and real game programs use both.

### Step 4: Alpha-beta pruning

The first idea: most of the tree does not need to be looked at.

Go back to the table and evaluate it left to right. Move A is worth 3. Now start on move B. The first reply you examine gives 2.

Stop there. The opponent can hold you to 2 or less if you play B, and you already have a move worth 3. Whatever the other two replies are, 4 and 6, or 400 and 600, B is worse than A. They cannot change your decision, so do not compute them.

That is **alpha-beta pruning**. While searching, carry two numbers: the best result you are already sure of (**alpha**), and the best the opponent is already sure of (**beta**). Whenever a branch is shown to be worse than something already in hand, abandon it.

Two things to notice. First, the answer is *identical* to minimax, always. Only work is saved:

```text
minimax    value=0 positions=549946
alpha-beta value=0 positions=18297
```

Second, the order matters. Move C's replies were examined as 14, 5, 2, and nothing could be skipped until the 2 turned up last. Had the 2 come first, the other two would have been pruned. Examine the strongest moves first and alpha-beta cuts the most. With good ordering it can search about twice as deep as plain minimax in the same time, which in chess is the difference between a beginner and a master.

### Step 5: Stop early and estimate

The second idea: do not search to the end. Search to a fixed depth, say eight moves ahead, and then *estimate* how good each position there is, with an **evaluation function**. For chess: count the pieces each side has, weigh up king safety, control of the centre, and so on.

Minimax runs exactly as before, with estimates at the leaves in place of final results.

This is how Deep Blue beat the world chess champion in 1997: alpha-beta, an evaluation function tuned by hand over years, and custom hardware to search enormously fast.

### Step 6: When you cannot evaluate, sample

Go broke that recipe. A Go position has about 250 legal moves where chess has about 35, so even alpha-beta drowns. Worse, nobody could write an evaluation function. Strong players judge a Go position by feel and cannot put the rules into words.

**Monte Carlo tree search** estimates a position without one. Play the game out from that position many times, with quick, rough moves, and see what fraction you win. Spend more play-outs on the moves that are turning out well, and fewer on the ones that are not. [Monte Carlo Tree Search](/ai/monte-carlo/monte-carlo-tree-search/) builds it.

AlphaGo, in 2016, added two neural networks to the play-outs. One looks at a position and proposes the few moves worth considering. The other looks at a position and estimates who is winning. The tree search explores, guided by both.

*Search supplies foresight. Learning supplies judgement.* Neither is enough alone: search without judgement drowns in possibilities, and judgement without search makes tactical blunders. That pairing is the bridge from this section to everything that follows, and it returns in how today's reasoning models work ([Reasoning Models](/ai/frontier/reasoning-models/)).

## What people get wrong

- **"Pick the move that leads to the best outcome."** Pick the move with the best *guaranteed* outcome. The opponent chooses too.
- **"Alpha-beta is an approximation."** It returns exactly the minimax value. It only skips branches that provably cannot change the answer.
- **"Pruning saves a fixed fraction."** It depends entirely on the order moves are tried in. Best first prunes the most, worst first the least. In tic-tac-toe, best first leaves 2,312 positions to examine, and worst first 198,837.
- **"Deeper search is always stronger."** Only as good as the evaluation at the leaves, and a disaster one move beyond the depth limit is invisible.
- **"AlphaGo won by learning, not searching."** It used both. Its networks told the search where to look and how to judge what it found.
- **"Minimax plays the best move against anyone."** It plays the best move against a *perfect* opponent. Against a weak one, a riskier move might win more often.

## Try it yourself

{% include viz.html type="game-tree" %}

A game tree three moves deep: MAX (upward triangles) moves, MIN (downward) replies, MAX moves again, and the leaves score the final positions from MAX's point of view. Press Run, then Play.

1. Run minimax, then alpha-beta, and compare the leaves evaluated. Both give the same root value.
2. Try the three move orderings with alpha-beta. Best first prunes the most (11 of the 27 leaves are evaluated, against 20 as given). Worst first prunes nothing here.
3. Find a leaf that alpha-beta pruned, change it to 99 or -99 in the scores field, and run again. The root value does not change.

## Build it by hand

**What you will have at the end.** Thirty lines that work out how tic-tac-toe ends when both sides play perfectly, and a pruning rule that reaches the same answer while looking at a thirtieth of the positions.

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

- Make the program return the best move, not just the value, and play against it. Take a new move only if it is strictly better than the best so far. With pruning, a later move can come back with the same value although it is worse, because its search was cut off. (A player that also takes equal moves loses about one game in seven, even against random moves.)
- Chess cannot be searched to the end. Add a depth limit and, at the limit, return an estimate of who is ahead (an **evaluation function**). That is Shannon's 1950 design.
- Try the centre square first. Alpha-beta prunes more when good moves are examined early; measure it. (With the centre first and the rest in order, 12,123 positions.)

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

Both searches solve tic-tac-toe from the empty board and agree that it is a draw (value 0). Minimax visits 549,946 positions; alpha-beta visits 18,297, thirty times fewer, for the same answer. In the code, pruning is two extra parameters and two lines: keep `alpha` and `beta` up to date, and stop looping over moves once `alpha >= beta`.

## Where it shows up

- **Chess engines:** Stockfish is alpha-beta with a small neural network as its evaluation function.
- **Go, shogi, and beyond:** AlphaZero-style MCTS; the same search drove AlphaDev's discovery of faster sorting routines.
- **Reasoning in LLMs:** exploring several continuations and scoring them is tree search over text ([Reasoning Models](/ai/frontier/reasoning-models/)).
- **Security and robust planning:** "assume the worst-case adversary" is minimax thinking.

## The papers

{% include paper.html id="shannon-1950" %}

{% include paper.html id="silver-2016" %}

## Limits

- Assumes two players, perfect information, and strictly opposed goals. Poker (hidden cards) and negotiation (shared gains) need other methods.
- Depth-limited search has a horizon: a disaster one move past the depth limit is invisible.
- The opponent is assumed to play perfectly. Against a weak opponent, minimax can be too cautious.

## Check yourself

<details class="check">
<summary>You have two moves. After the first, the opponent's replies leave you 5 or 1. After the second, 3 or 2. Which do you play?</summary>
<p>The second. The first is worth 1, because the opponent will choose the 1. The second is worth 2. The 5 is an outcome you will not be allowed to reach.</p>
</details>

<details class="check">
<summary>Does alpha-beta ever return a different value from minimax?</summary>
<p>No. It skips only branches that cannot affect the result, so the value at the root is always the same.</p>
</details>

<details class="check">
<summary>Why does trying the best move first help pruning?</summary>
<p>It sets a high bar straight away. Every later move then needs only one reply that falls below the bar to be abandoned.</p>
</details>

<details class="check">
<summary>A chess program searching six moves deep happily wins a pawn, and loses its queen on move seven. What is this problem called, and why does it happen?</summary>
<p>The horizon effect. The search stops at a fixed depth and trusts the evaluation there, so anything that happens just beyond that depth does not exist for it.</p>
</details>

<details class="check">
<summary>What did AlphaGo add that Deep Blue did not have?</summary>
<p>Learned judgement. Deep Blue's evaluation was written by hand. AlphaGo's networks learned, from games, which moves to consider and how to assess a position, which made search workable in a game where nobody could write those rules down.</p>
</details>
