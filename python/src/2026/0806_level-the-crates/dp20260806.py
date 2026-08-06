"""Daily Prog puzzle 20260806: Level the Crates."""


def solve(piles: list[int]) -> int:
    """Solve puzzle.

    >>> solve([1, 2, 3, 4, 5])
    6
    >>> solve([4, 4, 4])
    0
    >>> solve([7, 0])
    7
    """
    lo, hi = min(piles), max(piles)
    while lo < hi - 1:
        lo_count = count_moves(piles, lo)
        hi_count = count_moves(piles, hi)
        midpoint = (lo + hi) // 2
        if lo_count > hi_count:
            lo = midpoint
        else:
            hi = midpoint
    return min(count_moves(piles, lo), count_moves(piles, hi))


def count_moves(piles: list[int], target: int) -> int:
    """Count moves to get to a target level.

    ## Examples

    >>> count_moves([1, 2, 3, 4, 5], target=1)
    10
    >>> count_moves([1, 2, 3, 4, 5], target=3)
    6
    """
    return sum(abs(level - target) for level in piles)
