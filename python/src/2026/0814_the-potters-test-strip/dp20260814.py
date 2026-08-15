"""Daily Prog puzzle 20260814: The Potter's Test Strip."""

import contextlib
from typing import TypedDict


class Solution(TypedDict):
    lo: int
    hi: int


def solve(glazes: list[int]) -> Solution:
    """Solve puzzle.

    >>> solve([0, 1, 2, 3, 0, 1, 2, 3])
    {'lo': 0, 'hi': 4}
    >>> solve([1, 0, 2, 1, 3, 0])
    {'lo': 1, 'hi': 5}
    >>> solve([2, 2])
    {'lo': 0, 'hi': 1}
    >>> solve([0, 1, 0, 2, 0])
    {'lo': 0, 'hi': 2}
    >>> solve([2, 0, 1, 0, 2, 1, 2])
    {'lo': 0, 'hi': 4}
    >>> solve([1, 1, 1, 1, 1])
    {'lo': 0, 'hi': 1}
    >>> solve([2, 1, 2, 1, 2])
    {'lo': 0, 'hi': 2}
    """
    lo, hi, longest = -1, -1, -1
    for idx, start in enumerate(glazes[:-1]):
        with contextlib.suppress(ValueError):
            length = glazes[idx + 1 :].index(start)
            if length > longest:
                lo, hi, longest = idx, idx + length + 1, length
    return {"lo": lo, "hi": hi}
