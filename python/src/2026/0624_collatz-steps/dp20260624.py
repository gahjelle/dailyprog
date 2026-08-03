"""Daily Prog puzzle 20260624: Collatz Steps."""


def solve(n: int) -> int:
    """Solve puzzle.

    >>> solve(1)
    0
    >>> solve(6)
    8
    >>> solve(12)
    9
    >>> solve(2)
    1
    >>> solve(16)
    4
    >>> solve(3)
    7
    >>> solve(27)
    111
    """
    steps = 0
    while n > 1:
        n = (3 * n + 1) if n % 2 else n // 2
        steps += 1
    return steps
