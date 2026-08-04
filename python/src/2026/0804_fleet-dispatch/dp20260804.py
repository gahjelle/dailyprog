"""Daily Prog puzzle 20260804: Fleet Dispatch."""


def solve(deliveryTimes: list[int], numTrucks: int) -> int:
    """Solve puzzle.

    >>> solve([3, 2, 5], 2)
    7
    >>> solve([4, 4, 4], 3)
    4
    >>> solve([1, 2, 3, 4, 5], 5)
    5
    >>> solve([10], 1)
    10
    """
    times = [0] * numTrucks
    for time in deliveryTimes:
        current = min(times)
        idx = times.index(current)
        times[idx] += time
    return max(times)
