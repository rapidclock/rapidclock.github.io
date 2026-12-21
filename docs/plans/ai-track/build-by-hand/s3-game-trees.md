# Build it by hand: S3. Game trees

Program: `code/s3_minimax.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A perfect tic-tac-toe player in thirty lines, and a pruning rule that reaches the same answer while looking at a thirtieth of the positions.

## Build 1: The board and who has won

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

## Build 2: Assume the opponent plays well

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

## Build 3: Stop exploring lines nobody will allow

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

## Build 4: Count the saving

```python
def main() -> None:
    for name, prune in (("minimax", False), ("alpha-beta", True)):
        Counter.nodes = 0
        value = minimax([" "] * 9, "X", -2, 2, prune)
        print(f"{name:10s} value={value} positions={Counter.nodes}")
```

Both report that perfect play is a draw.

## Check it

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

## Take it further

- Make the program return the best move, not just the value, and play against it.
- Chess cannot be searched to the end. Add a depth limit and, at the limit, return an estimate of who is ahead (an **evaluation function**). That is Shannon's 1950 design.
- Try the centre square first. Alpha-beta prunes more when good moves are examined early; measure it.
