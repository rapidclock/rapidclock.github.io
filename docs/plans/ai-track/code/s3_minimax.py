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
