"""Daily Prog puzzle 20260726: Boat Parade Spots."""

import functools

type Interval = tuple[int, int]


def solve(intervals: list[list[int]]) -> int:
    """Solve puzzle.

    >>> solve([[1, 3], [3, 5]])
    2
    >>> solve([[1, 3], [2, 4]])
    1
    >>> solve([])
    0
    >>> solve([[1, 10], [2, 3], [4, 5], [6, 7]])
    3
    >>> solve([[1, 5], [2, 3], [4, 6]])
    2
    >>> solve([[1, 100], [2, 3], [4, 5], [6, 7], [8, 9]])
    4
    """
    slots = sorted((start, end) for start, end in intervals)
    start = min((start for start, _ in slots), default=0)
    return num_boats(tuple(slots), start)


@functools.cache
def num_boats(intervals: tuple[Interval, ...], start: int) -> int:
    """Find number of boat slots starting at start."""
    if not intervals or start > max(slots[0] for slots in intervals):
        return 0

    (curr_start, curr_end) = intervals[0]
    if curr_start < start:
        return num_boats(intervals[1:], start)
    return max(1 + num_boats(intervals[1:], curr_end), num_boats(intervals[1:], start))
