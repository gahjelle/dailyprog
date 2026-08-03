"""Daily Prog puzzle 20260619: Second-highest Unique Bid."""


def solve(bids: list[int]) -> int | None:
    """Solve puzzle.

    >>> solve([2, 1, 3, 2])
    2
    >>> solve([5, 5, 5])  # None
    >>> solve([10, 7])
    7
    >>> solve([])  # None
    >>> solve([4, 4, 3, 3, 2])
    3
    >>> solve([1, 2, 3, 4, 5])
    4
    >>> solve([-1, -2, -2, -3])
    -2
    """
    unique = sorted(set(bids), reverse=True)
    return unique[1] if len(unique) > 1 else None
