"""Daily Prog puzzle 20260628: Turtle Walk."""

from typing import Literal, TypedDict

type Command = Literal["forward", "left", "right"]
type Direction = Literal["up", "right", "down", "left"]


class Path(TypedDict):
    rows: list[int]
    cols: list[int]
    dirs: list[Direction]


def solve(n: int, commands: list[Command]) -> Path:
    """Solve puzzle.

    >>> solve(3, ["forward"])
    {'rows': [0, 0], 'cols': [0, 1], 'dirs': ['right', 'right']}
    >>> solve(3, ["right", "forward"])
    {'rows': [0, 0, 1], 'cols': [0, 0, 0], 'dirs': ['right', 'down', 'down']}
    >>> solve(4, ["forward", "right", "forward", "right", "forward", "right", "forward"])
    {'rows': [0, 0, 0, 1, 1, 1, 1, 0], 'cols': [0, 1, 1, 1, 1, 0, 0, 0], 'dirs': ['right', 'right', 'down', 'down', 'left', 'left', 'up', 'up']}
    >>> solve(2, ["forward", "left", "left", "forward"])
    {'rows': [0, 0, 0, 0, 0], 'cols': [0, 1, 1, 1, 0], 'dirs': ['right', 'right', 'up', 'left', 'left']}
    >>> solve(3, ["right", "forward", "forward", "left", "forward", "forward"])
    {'rows': [0, 0, 1, 2, 2, 2, 2], 'cols': [0, 0, 0, 0, 0, 1, 2], 'dirs': ['right', 'down', 'down', 'down', 'right', 'right', 'right']}
    >>> solve(2, [])
    {'rows': [0], 'cols': [0], 'dirs': ['right']}
    >>> solve(4, ["forward", "forward", "forward", "right", "forward", "forward", "right", "forward", "right", "forward"])
    {'rows': [0, 0, 0, 0, 0, 1, 2, 2, 2, 2, 1], 'cols': [0, 1, 2, 3, 3, 3, 3, 3, 2, 2, 2], 'dirs': ['right', 'right', 'right', 'right', 'down', 'down', 'down', 'left', 'left', 'up', 'up']}
    """
    row, col, dir = 0, 0, "right"
    rows: list[int] = [row]
    cols: list[int] = [col]
    dirs: list[Direction] = [dir]
    for command in commands:
        match (command, dir):
            case ("forward", "right"):
                col += 1
            case ("forward", "down"):
                row += 1
            case ("forward", "left"):
                col -= 1
            case ("forward", "up"):
                row -= 1
            case ("right", "right"):
                dir = "down"
            case ("right", "down"):
                dir = "left"
            case ("right", "left"):
                dir = "up"
            case ("right", "up"):
                dir = "right"
            case ("left", "right"):
                dir = "up"
            case ("left", "up"):
                dir = "left"
            case ("left", "left"):
                dir = "down"
            case ("left", "down"):
                dir = "right"
        rows.append(row)
        cols.append(col)
        dirs.append(dir)
    return {"rows": rows, "cols": cols, "dirs": dirs}
