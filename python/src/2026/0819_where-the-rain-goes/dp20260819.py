"""Daily Prog puzzle 20260819: Where the Rain Goes."""

from typing import Literal, TypedDict, cast

type Direction = Literal["up", "right", "down", "left"]


class Path(TypedDict):
    rows: list[int]
    cols: list[int]
    dirs: list[Direction]


def solve(n: int, startRow: int, startCol: int, heights: list[int]) -> Path:
    """Solve puzzle.

    >>> solve(3, 0, 0, [8, 7, 6, 5, 4, 3, 2, 1, 0])
    {'rows': [0, 1, 2, 2, 2], 'cols': [0, 0, 0, 1, 2], 'dirs': ['up', 'down', 'down', 'right', 'right']}
    >>> solve(3, 1, 1, [6, 3, 2, 5, 5, 3, 4, 4, 4])
    {'rows': [1, 0, 0], 'cols': [1, 1, 2], 'dirs': ['up', 'up', 'right']}
    >>> solve(1, 0, 0, [4])
    {'rows': [0], 'cols': [0], 'dirs': ['up']}
    >>> solve(2, 0, 1, [1, 2, 0, 1])
    {'rows': [0, 1, 1], 'cols': [1, 1, 0], 'dirs': ['up', 'down', 'left']}
    """
    grid = {divmod(idx, n): height for idx, height in enumerate(heights)}
    row, col = startRow, startCol
    rows, cols, dirs = [row], [col], ["up"]
    while True:
        _, _, nrow, ncol, ndir = min(
            (grid.get((row + dr, col + dc), 99), order, row + dr, col + dc, d)
            for order, (dr, dc, d) in enumerate(
                [
                    (-1, 0, "up"),
                    (0, 1, "right"),
                    (1, 0, "down"),
                    (0, -1, "left"),
                ]
            )
        )
        if grid.get((nrow, ncol), 99) >= grid[row, col]:
            break
        rows.append(nrow)
        cols.append(ncol)
        dirs.append(ndir)
        row, col = nrow, ncol

    return {"rows": rows, "cols": cols, "dirs": cast(list[Direction], dirs)}
