"""Daily Prog puzzle 20260815: The Shock Wave."""

import functools


def solve(ore: list[int]) -> int:
    """Solve puzzle.

    >>> solve([5, 1, 1, 5])
    10
    >>> solve([2, 7, 3])
    7
    >>> solve([9])
    9
    """
    return optimize(tuple(ore))


@functools.cache
def optimize(ore: tuple[int, ...]) -> int:
    """Choose the best next step."""
    if not ore:
        return 0
    return max(ore[0] + optimize(ore[2:]), optimize(ore[1:]))
