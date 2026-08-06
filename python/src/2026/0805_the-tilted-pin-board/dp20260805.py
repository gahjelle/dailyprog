"""Daily Prog puzzle 20260805: The Tilted Pin Board."""

from typing import Literal, TypedDict

type Direction = Literal["down", "right", "left"]


class Path(TypedDict):
    rows: list[int]
    cols: list[int]
    dirs: list[Direction]


def solve(n: int, startCol: int, pins: list[int]) -> Path:
    """Solve puzzle.

    >>> solve(4, 1, [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0])
    {'rows': [0, 1, 1, 2, 3], 'cols': [1, 1, 2, 2, 2], 'dirs': ['down', 'down', 'right', 'down', 'down']}
    >>> solve(3, 2, [0, 0, 0, 0, 0, 0, 0, 0, 0])
    {'rows': [0, 1, 2], 'cols': [2, 2, 2], 'dirs': ['down', 'down', 'down']}
    >>> solve(6, 3, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    {'rows': [0, 1, 1, 1, 2, 3, 4, 5], 'cols': [3, 3, 2, 1, 1, 1, 1, 1], 'dirs': ['down', 'down', 'left', 'left', 'down', 'down', 'down', 'down']}
    >>> solve(2, 1, [0, 0, 0, 1])
    {'rows': [0, 0, 1], 'cols': [1, 0, 0], 'dirs': ['down', 'left', 'down']}
    >>> solve(3, 1, [0, 0, 0, 1, 0, 1, 0, 1, 0])
    {'rows': [0, 1], 'cols': [1, 1], 'dirs': ['down', 'down']}
    >>> solve(2, 1, [0, 0, 1, 1])
    {'rows': [0, 0], 'cols': [1, 0], 'dirs': ['down', 'left']}
    >>> solve(3, 2, [0, 0, 0, 1, 1, 1, 0, 0, 0])
    {'rows': [0, 0, 0], 'cols': [2, 1, 0], 'dirs': ['down', 'left', 'left']}
    >>> solve(4, 0, [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0])
    {'rows': [0, 1, 2, 3], 'cols': [0, 0, 0, 0], 'dirs': ['down', 'down', 'down', 'down']}
    >>> solve(5, 3, [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0])
    {'rows': [0, 1, 1, 2, 3, 3, 4], 'cols': [3, 3, 2, 2, 2, 3, 3], 'dirs': ['down', 'down', 'left', 'down', 'down', 'right', 'down']}
    >>> solve(4, 1, [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0])
    {'rows': [0, 0, 1, 1, 2, 3], 'cols': [1, 2, 2, 3, 3, 3], 'dirs': ['down', 'right', 'down', 'right', 'down', 'down']}
    >>> solve(4, 1, [0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0])
    {'rows': [0, 1], 'cols': [1, 1], 'dirs': ['down', 'down']}
    """
    pins_pos = {divmod(pos, n) for pos, pin in enumerate(pins) if pin}
    row, col = 0, startCol
    dir: Direction = "down"
    rows, cols = [row], [col]
    dirs: list[Direction] = [dir]
    while True:
        if (row + 1, col) not in pins_pos:
            row, dir = row + 1, "down"
        else:
            if dir == "down":
                dir = "right"
            if dir == "right":
                if (row, col + 1) in pins_pos or col + 1 >= n:
                    dir = "left"
                else:
                    col = col + 1
            if dir == "left":
                if (row, col - 1) in pins_pos or col - 1 < 0:
                    break
                col = col - 1
        if row >= n:
            break
        rows.append(row)
        cols.append(col)
        dirs.append(dir)
    return {"rows": rows, "cols": cols, "dirs": dirs}
