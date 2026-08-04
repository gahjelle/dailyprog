"""Daily Prog puzzle 20260730: The Overflowing Cistern."""

from typing import TypedDict


class Frames(TypedDict):
    n: int
    frames: list[int]


def solve(heights: list[int], caps: list[int], pours: list[int]) -> Frames:
    """Solve puzzle.

    >>> solve([0, 0, 0], [5, 3, 4], [4, 2, 1])
    {'n': 3, 'frames': [0, 0, 0, 4, 0, 0, 5, 1, 0, 5, 2, 0]}
    >>> solve([1, 2, 3, 4, 5], [5, 5, 5, 5, 5], [])
    {'n': 5, 'frames': [1, 2, 3, 4, 5]}
    >>> solve([0, 0, 0, 0, 0, 0], [2, 2, 2, 2, 2, 2], [3, 3, 3, 3, 3])
    {'n': 6, 'frames': [0, 0, 0, 0, 0, 0, 2, 1, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 2, 2, 2, 2, 1, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]}
    >>> solve([0, 0, 0, 0], [2, 2, 2, 9], [9])
    {'n': 4, 'frames': [0, 0, 0, 0, 2, 2, 2, 3]}
    >>> solve([1, 2, 3, 4], [10, 10, 10, 10], [])
    {'n': 4, 'frames': [1, 2, 3, 4]}
    >>> solve([0, 0, 0], [1, 1, 1], [5])
    {'n': 3, 'frames': [0, 0, 0, 1, 1, 1]}
    >>> solve([0, 0, 0], [1, 5, 5], [3])
    {'n': 3, 'frames': [0, 0, 0, 1, 2, 0]}
    >>> solve([5, 3, 4], [5, 3, 4], [2])
    {'n': 3, 'frames': [5, 3, 4, 5, 3, 4]}
    >>> solve([1, 0, 0, 0], [4, 3, 2, 1], [1, 1, 1, 1])
    {'n': 4, 'frames': [1, 0, 0, 0, 2, 0, 0, 0, 3, 0, 0, 0, 4, 0, 0, 0, 4, 1, 0, 0]}
    >>> solve([0, 0, 0, 0, 0, 0, 0, 0], [2, 2, 2, 2, 2, 2, 2, 2], [3, 3, 3, 3, 3, 3, 3, 3, 3, 3])
    {'n': 8, 'frames': [0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 2, 2, 2, 2, 1, 0, 0, 0, 2, 2, 2, 2, 2, 2, 0, 0, 2, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]}
    """
    n, frames = len(heights), [*heights]
    for pour in pours:
        heights = flow([heights[0] + pour, *heights[1:]], caps)
        frames += heights
    return {"n": n, "frames": frames}


def flow(heights: list[int], caps: list[int]) -> list[int]:
    """Flow water to the right.

    # Examples

    >>> flow([8, 2, 1], caps=[3, 3, 8])
    [3, 3, 5]
    """
    if not heights or heights[0] <= caps[0]:
        return heights
    if len(heights) == 1:
        return [caps[0]]

    spill = heights[0] - caps[0]
    return [heights[0] - spill, *flow([heights[1] + spill, *heights[2:]], caps[1:])]
