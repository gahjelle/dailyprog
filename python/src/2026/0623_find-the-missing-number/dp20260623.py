"""Daily Prog puzzle 20260623: Find the Missing Number."""


def solve(nums: list[int]) -> int:
    """Solve puzzle.

    >>> solve([3, 0, 1])
    2
    >>> solve([0, 1])
    2
    >>> solve([9, 6, 4, 2, 3, 5, 7, 0, 1])
    8
    >>> solve([0])
    1
    >>> solve([1])
    0
    >>> solve([1, 2, 3, 4, 5])
    0
    >>> solve([0, 1, 2, 3, 5, 6, 7, 8, 9])
    4
    """
    end = max(nums)
    missing = set(range(end + 1)) - set(nums)
    return missing.pop() if missing else end + 1
