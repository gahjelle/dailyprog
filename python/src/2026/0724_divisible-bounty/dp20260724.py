"""Daily Prog puzzle 20260724: Divisible Bounty."""

from collections.abc import Generator


def solve(pouches: list[int], k: int) -> int:
    """Solve puzzle.

    >>> solve([2, 3, 5, 1, 4], 5)
    5
    >>> solve([1, 2], 3)
    2
    >>> solve([5], 5)
    1
    >>> solve([], 5)
    0
    >>> solve([1, -4, 2, 1], 3)
    4
    >>> solve([1, -4, 7, -2], 5)
    2
    >>> solve([8, 9, 1, 7, 7, 3, 8, 4, 9, 5, 1, 4, 6, 6, 4, 6, 3, 4, 7, 5, 9, 3, 5, 3, 2, 9, 1, 5, 5, 8, 7, 1, 2, 6, 9, 7, 2, 2, 5, 4, 5, 7, 2, 9, 3, 1, 5, 7, 6, 9, 9, 2, 9, 1, 6, 3, 2, 1, 3, 2, 9, 6, 1, 8, 6, 3, 3, 6, 8, 1, 8, 1, 3, 7, 5, 7, 1, 5, 2, 4, 2, 7, 6, 2, 6, 4, 6, 4, 6, 6, 2, 6, 9, 8, 6, 9, 3, 5, 6, 4, 6, 7, 5, 7, 1, 5, 3, 8, 9, 5, 2, 9, 7, 1, 6, 1, 8, 7, 2, 7, 9, 1, 1, 7, 8, 9, 8, 2, 3, 7, 7, 7, 3, 5, 2, 9, 1, 1, 4, 7, 6, 9, 9, 3, 1, 1, 2, 7, 8, 6, 9, 1, 9, 5, 7, 3, 1, 8, 4, 2, 3, 1, 1, 8, 8, 5, 6, 5, 8, 5, 4, 3, 3, 9, 9, 6, 6, 9, 6, 6, 3, 5, 6, 5, 3, 2, 2, 6, 2, 1, 4, 5, 8, 9, 6, 7, 4, 6, 7, 5, 2, 1, 8, 6, 3, 6, 8, 6, 2, 9, 3, 6, 3, 6, 1, 4, 6, 4, 5, 2, 3, 8, 3, 5, 2, 7, 2, 3, 8, 2, 8, 3, 8, 4, 3, 8, 4, 3, 8, 7, 8, 2, 3, 7, 4, 5, 5, 2, 7, 9, 4, 2, 3, 9, 4, 1, 2, 4, 5, 8, 3, 8, 4, 7, 1, 9, 3, 9, 1, 8, 5, 3, 8, 4, 8, 6, 6, 9, 7, 7, 4, 6, 3, 4, 8, 2, 7, 1, 2, 6, 3, 1, 9, 7, 5, 8, 1, 7, 5, 8], 7)
    298
    """
    for start, end in intervals(len(pouches)):
        if sum(pouches[start:end]) % k == 0:
            return end - start
    return 0


def intervals(length: int) -> Generator[tuple[int, int]]:
    """List possible intervals, longest to shortest.

    >>> list(intervals(3))
    [(0, 3), (0, 2), (1, 3), (0, 1), (1, 2), (2, 3)]
    """
    for ln in range(length, 0, -1):
        for start in range(length - ln + 1):
            yield start, start + ln
