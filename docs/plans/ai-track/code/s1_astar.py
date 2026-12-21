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
