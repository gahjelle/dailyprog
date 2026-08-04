"""Daily Prog puzzle 20260803: Festival Banners."""

import math


def solve(baskets: list[int]) -> list[int]:
    """Solve puzzle.

    >>> solve([2, 3, 4])
    [12, 8, 6]
    >>> solve([1, 5])
    [5, 1]
    >>> solve([2, 3, 4, 5, 6, 7, 8, 9, 1, 2])
    [362880, 241920, 181440, 145152, 120960, 103680, 90720, 80640, 725760, 362880]
    >>> solve([7])
    [1]
    >>> solve([1, 0, 3])
    [0, 3, 0]
    >>> solve([4, 0, 0, 2])
    [0, 0, 0, 0]
    >>> solve([0, 0, 0])
    [0, 0, 0]
    """
    all = math.prod(baskets)
    if all:
        return [all // basket for basket in baskets]
    else:
        return [
            math.prod(baskets[:idx]) * math.prod(baskets[idx + 1 :])
            for idx in range(len(baskets))
        ]
