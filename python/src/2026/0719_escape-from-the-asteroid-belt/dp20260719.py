"""Daily Prog puzzle 20260719: Escape from the Asteroid Belt."""


def solve(asteroids: list[int]) -> int:
    """Solve puzzle.

    >>> solve([0])
    0
    >>> solve([2, 1, 1, 1])
    2
    >>> solve([1, 2, 1, 1])
    2
    >>> solve([2, 3, 1, 1, 4])
    2
    >>> solve([3, 1, 4, 1, 1, 1])
    2
    >>> solve([4, 2, 1, 3, 1, 1, 1])
    2
    """
    if len(asteroids) <= 1:
        return 0
    max_steps = asteroids[0]
    return min(1 + solve(asteroids[1 + step :]) for step in range(max_steps))
