"""Daily Prog puzzle 20260818: The Lakeside Roster."""


def solve(sightings: list[int], k: int) -> int:
    """Solve puzzle.

    >>> solve([3, 2, 4, 1, 5], 2)
    9
    >>> solve([7, 2, 8, 3], 4)
    8
    >>> solve([10, 20, 30, 40, 50, 60], 3)
    90
    >>> solve([1, 9, 2, 8], 2)
    10
    """
    lo, hi = max(sightings), sum(sightings)
    while lo < hi - 1:
        mid = (lo + hi) // 2
        if within_limit(sightings, k, mid):
            hi = mid
        else:
            lo = mid
    return lo if within_limit(sightings, k, lo) else hi


def within_limit(sightings: list[int], k: int, limit: int) -> bool:
    """Can the k rangers watch all blinds?

    ## Examples

    >>> within_limit([7, 2, 5, 10, 8], 2, 17)
    False
    >>> within_limit([7, 2, 5, 10, 8], 2, 18)
    True
    >>> within_limit([7, 2, 5, 10, 8], 2, 32)
    True
    """
    current, count = 0, 1
    for blind in sightings:
        if current + blind > limit:
            count += 1
            current = blind
        else:
            current += blind
    return count <= k
