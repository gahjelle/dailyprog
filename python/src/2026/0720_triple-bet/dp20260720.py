"""Daily Prog puzzle 20260720: Triple Bet."""


def solve(returns: list[int]) -> int:
    """Solve puzzle.

    >>> solve([1, 2, 3, 4])
    24
    >>> solve([-1, 2, 3, 4])
    24
    >>> solve([-5, -4, -3])
    -60
    >>> solve([-100, -98, 1, 2, 3])
    29400
    >>> solve([1, 1, -1, -1, -1])
    1
    >>> solve([-5, -4, 0, 1, 2])
    40
    """
    a, b, *_, x, y, z = sorted(returns) * 2  # To ensure both heads and tails

    # Either (-a) x (-b) x (+z) or (+x) x (+y) x (+z)
    return max(a * b * z, x * y * z)
