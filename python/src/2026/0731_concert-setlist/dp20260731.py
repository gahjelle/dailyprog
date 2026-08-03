"""Daily Prog puzzle 20260731: Concert Setlist."""

from typing import TypedDict


class Search(TypedDict):
    answer: int
    lo: list[int]
    hi: list[int]


def solve(durations: list[int], target: int) -> Search:
    """Solve puzzle.

    >>> solve([3, 5, 7, 9], 12)
    {'answer': 0, 'lo': [0], 'hi': [3]}
    >>> solve([1, 2, 3, 4, 5, 6], 10)
    {'answer': 3, 'lo': [0, 1, 2, 3], 'hi': [5, 5, 5, 5]}
    >>> solve([1, 2, 3], 6)
    {'answer': -1, 'lo': [0, 1], 'hi': [2, 2]}
    >>> solve([5, 10], 15)
    {'answer': 0, 'lo': [0], 'hi': [1]}
    >>> solve([2, 4, 6], 5)
    {'answer': -1, 'lo': [0, 0], 'hi': [2, 1]}
    >>> solve([1, 3, 5, 7, 9, 11], 12)
    {'answer': 0, 'lo': [0], 'hi': [5]}
    >>> solve([1, 2, 3, 4, 5], 7)
    {'answer': 1, 'lo': [0, 1], 'hi': [4, 4]}
    """
    los, his = [], []
    lo, hi = 0, len(durations) - 1
    while lo < hi:
        los.append(lo)
        his.append(hi)
        if durations[lo] + durations[hi] < target:
            lo += 1
        elif durations[lo] + durations[hi] > target:
            hi -= 1
        else:
            return {"answer": lo, "lo": los, "hi": his}
    return {"answer": -1, "lo": los, "hi": his}
