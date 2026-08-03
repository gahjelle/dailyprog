"""Daily Prog puzzle 20260620: Best Single Trade."""

from collections.abc import Generator


def solve(prices: list[int]) -> int:
    """Solve puzzle.

    >>> solve([7, 1, 5, 3, 6, 4])
    5
    >>> solve([7, 6, 4, 3, 1])
    0
    >>> solve([1, 5])
    4
    >>> solve([])
    0
    >>> solve([3])
    0
    >>> solve([4, 4, 4])
    0
    >>> solve([2, 4, 1, 7])
    6
    >>> solve([3, 8, 1, 4])
    5
    """
    return max(
        max(
            (prices[end] - prices[start] for start, end in intervals(len(prices) - 1)),
            default=0,  # No trades available
        ),
        0,  # Don't buy if all trades are losing
    )


def intervals(length: int) -> Generator[tuple[int, int]]:
    """List possible intervals, longest to shortest.

    >>> list(intervals(3))
    [(0, 3), (0, 2), (1, 3), (0, 1), (1, 2), (2, 3)]
    """
    for ln in range(length, 0, -1):
        for start in range(length - ln + 1):
            yield start, start + ln
