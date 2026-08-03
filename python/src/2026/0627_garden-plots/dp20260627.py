"""Daily Prog puzzle 20260627: Garden Plots."""

import functools


def solve(profits: list[int]) -> int:
    """Solve puzzle.

    >>> solve([1, 2, 3])
    4
    >>> solve([10, 1, 1, 10])
    20
    >>> solve([5])
    5
    >>> solve([])
    0
    >>> solve([1, 100, 1, 100, 1, 100])
    300
    >>> solve([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1])
    50
    """
    return optimize(tuple(profits))


@functools.cache
def optimize(profits: tuple[int, ...]) -> int:
    """Optimize recursively."""
    if not profits:
        return 0
    return max(profits[0] + optimize(profits[2:]), optimize(profits[1:]))
