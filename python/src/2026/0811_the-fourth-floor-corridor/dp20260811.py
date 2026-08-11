"""Daily Prog puzzle 20260811: The Fourth-Floor Corridor."""


def solve(trolleys: list[int]) -> list[int]:
    """Solve puzzle.

    >>> solve([5, -2, 3])
    [7, 3]
    >>> solve([-4, 2, -6, 1])
    [-4, -8, 1]
    >>> solve([6, -6, 2])
    [2]
    >>> solve([1])
    [1]
    >>> solve([3, 1, 4])
    [3, 1, 4]
    >>> solve([-1, -2, 2, 1])
    [-1, -2, 2, 1]
    >>> solve([1, 2, -2, -1])
    []
    >>> solve([1, 2, -1, -2])
    [1, 5]
    >>> solve([1, 2, -1, -9])
    [-13]
    """
    while True:
        new_trolleys = merge_trolleys(trolleys)
        if new_trolleys == trolleys:
            return trolleys
        trolleys = new_trolleys


def merge_trolleys(trolleys: list[int]) -> list[int]:
    """Merge two trolleys."""
    for idx, (first, second) in enumerate(
        zip(trolleys[:-1], trolleys[1:], strict=True)
    ):
        if first > 0 and second < 0:
            if abs(first) == abs(second):
                return [*trolleys[:idx], *trolleys[idx + 2 :]]  # Parked
            new_load = (
                (first - second) if abs(first) > abs(second) else (second - first)
            )
            return [*trolleys[:idx], new_load, *trolleys[idx + 2 :]]
    return trolleys
