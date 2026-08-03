"""Daily Prog puzzle 20260725: VIP Seats."""

import functools


def solve(donations: list[int], K: int, T: int) -> bool:
    """Solve puzzle.

    >>> solve([1, 2, 3, 4, 5, 6], 2, 5)
    True
    >>> solve([1, 2, 3, 4, 5, 6], 3, 10)
    True
    >>> solve([1, 2, 3], 2, 6)
    False
    >>> solve([5], 1, 5)
    True
    >>> solve([1, 2], 0, 0)
    True
    >>> solve([10, 20], 3, 30)
    False
    >>> solve([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], 15, 120)
    True
    >>> solve([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], 10, 300)
    False
    >>> solve([5, 5, 5, 5], 4, 20)
    True
    >>> solve([1, 2, 3], 0, 1)
    False
    """
    return memoized(tuple(donations), K, T)


@functools.cache
def memoized(donations, K, T):
    if T == 0 and K == 0:
        return True
    if K <= 0 or T <= 0 or not donations:
        return False

    include_last = memoized(donations[:-1], K - 1, T - donations[-1])
    exclude_last = memoized(donations[:-1], K, T)

    return include_last or exclude_last
