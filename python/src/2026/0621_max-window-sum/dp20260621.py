"""Daily Prog puzzle 20260621: Max Window Sum."""


def solve(readings: list[int], k: int) -> int | None:
    """Solve puzzle.

    >>> solve([1, 2, 3, 4, 5], 2)
    9
    >>> solve([-1, -2, -3, -4], 2)
    -3
    >>> solve([5, 1, 9, 3], 1)
    9
    >>> solve([], 1)  # None
    >>> solve([1, 2, 3], 3)
    6
    >>> solve([1, 2], 5)  # None
    >>> solve([2, -1, 5, -3, 4], 3)
    6
    >>> solve([-5, 10, -3, 8, -1], 2)
    7
    >>> solve([0, 0, 0, 0], 2)
    0
    """
    if k > len(readings):
        return None
    return max(sum(readings[n : n + k]) for n in range(len(readings) - k + 1))
