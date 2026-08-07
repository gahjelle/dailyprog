"""Daily Prog puzzle 20260729: Escape the Maze."""

import collections

type Coordinate = tuple[int, int]


def solve(
    grid: list[int], width: int, startR: int, startC: int, endR: int, endC: int
) -> int:
    """Solve puzzle.

    >>> solve([0, 0, 0, 0, 0, 1, 0, 0, 0, 0], 5, 0, 0, 0, 4)
    4
    >>> solve([0, 1, 0, 0, 0, 1, 0, 0, 0, 0], 5, 0, 0, 0, 4)
    -1
    >>> solve([0, 1, 0, 0], 2, 0, 0, 1, 0)
    1
    >>> solve([0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 5, 0, 0, 0, 0)
    0
    >>> solve([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 20, 0, 0, 19, 19)
    38
    >>> solve([0, 0, 0, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0], 5, 0, 0, 4, 4)
    12
    """
    maze = {divmod(idx, width) for idx, wall in enumerate(grid) if not wall}
    path = find_path(maze, start=(startR, startC), end=(endR, endC))
    return len(path) - 2 if path else -1


def find_path(
    maze: set[Coordinate], start: Coordinate, end: Coordinate
) -> list[Coordinate]:
    """Find the shortest path throught the maze."""
    queue = collections.deque([(start, [start])])
    seen = set()
    while queue:
        pos, path = queue.popleft()
        if pos == end:
            return [*path, pos]
        if pos in seen:
            continue
        seen.add(pos)

        row, col = pos
        for nrow, ncol in [
            (row + 1, col),
            (row, col + 1),
            (row - 1, col),
            (row, col - 1),
        ]:
            if (nrow, ncol) in maze - seen:
                queue.append(((nrow, ncol), [*path, (nrow, ncol)]))
    return []
