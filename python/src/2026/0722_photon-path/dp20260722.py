"""Daily Prog puzzle 20260722: Photon Path."""

from typing import Literal, TypedDict

type Direction = Literal["right", "up", "left", "down"]


class Path(TypedDict):
    rows: list[int]
    cols: list[int]
    dirs: list[Direction]


def solve(
    n: int, startRow: int, startCol: int, startDir: Direction, grid: list[int]
) -> Path:
    """Solve puzzle.

    >>> solve(4, 0, 0, "right", [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    {'rows': [0, 0, 0, 0], 'cols': [0, 1, 2, 3], 'dirs': ['right', 'right', 'right', 'right']}
    >>> solve(4, 1, 1, "right", [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    {'rows': [1, 1, 0], 'cols': [1, 2, 2], 'dirs': ['right', 'up', 'up']}
    >>> solve(4, 0, 0, "right", [0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0])
    {'rows': [0, 0, 0, 1, 2, 2, 2], 'cols': [0, 1, 2, 2, 2, 1, 0], 'dirs': ['right', 'right', 'down', 'down', 'left', 'left', 'left']}
    >>> solve(3, 1, 1, "right", [0, 0, 0, 0, 1, 2, 0, 2, 1])
    {'rows': [1, 1, 2, 2, 1], 'cols': [1, 2, 2, 1, 1], 'dirs': ['right', 'down', 'left', 'up', 'right']}
    >>> solve(4, 0, 0, "up", [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    {'rows': [0], 'cols': [0], 'dirs': ['up']}
    >>> solve(4, 0, 0, "right", [0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    {'rows': [0, 0, 0, 0, 1, 2, 3], 'cols': [0, 1, 2, 3, 3, 3, 3], 'dirs': ['right', 'right', 'right', 'down', 'down', 'down', 'down']}
    """
    dir2delta = {"right": (0, 1), "left": (0, -1), "up": (-1, 0), "down": (1, 0)}
    mirrors = {(row, col): grid[row * n + col] for row in range(n) for col in range(n)}

    rows, cols, dirs = [], [], []
    seen = set()
    row, col, dir = startRow, startCol, startDir

    while True:
        rows, cols, dirs = rows + [row], cols + [col], dirs + [dir]
        if (row, col, dir) in seen:
            break
        seen.add((row, col, dir))
        drow, dcol = dir2delta[dir]
        row, col = row + drow, col + dcol
        if (row, col) not in mirrors:
            break
        match (mirrors[row, col], dir):
            case (0, _):
                pass
            case (1, "left"):  # /
                dir = "down"
            case (1, "right"):
                dir = "up"
            case (1, "up"):
                dir = "right"
            case (1, "down"):
                dir = "left"
            case (2, "left"):  # \
                dir = "up"
            case (2, "right"):
                dir = "down"
            case (2, "up"):
                dir = "left"
            case (2, "down"):
                dir = "right"

    return {"rows": rows, "cols": cols, "dirs": dirs}
