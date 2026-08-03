"""Daily Prog puzzle 20260802: The Long Dry Stretch."""

from typing import TypedDict


class Solution(TypedDict):
    answer: int
    lo: list[int]
    hi: list[int]


def solve(heights: list[int]) -> Solution:
    """Solve puzzle.

    >>> solve([3, 0, 2, 0, 4])
    {'answer': 7, 'lo': [0, 1, 2, 3], 'hi': [4, 4, 4, 4]}
    >>> solve([2, 0, 2])
    {'answer': 2, 'lo': [0, 0], 'hi': [2, 1]}
    >>> solve([0, 0, 0, 0])
    {'answer': 0, 'lo': [0, 0, 0], 'hi': [3, 2, 1]}
    >>> solve([2, 0])
    {'answer': 0, 'lo': [0], 'hi': [1]}
    >>> solve([1, 2, 3, 4, 5, 6])
    {'answer': 0, 'lo': [0, 1, 2, 3, 4], 'hi': [5, 5, 5, 5, 5]}
    >>> solve([0, 3, 0, 1, 0, 4, 0, 2, 0, 1])
    {'answer': 11, 'lo': [0, 1, 1, 1, 1, 1, 2, 3, 4], 'hi': [9, 9, 8, 7, 6, 5, 5, 5, 5]}
    >>> solve([5, 0, 5])
    {'answer': 5, 'lo': [0, 0], 'hi': [2, 1]}
    """
    answer, lo, hi = 0, 0, len(heights) - 1
    los, his = [lo], [hi]
    max_left, max_right = heights[0], heights[-1]
    while True:
        left, right = heights[lo], heights[hi]
        if left < right:
            lo += 1
            if left < max_left:
                answer += max_left - left
            else:
                max_left = left
        else:
            hi -= 1
            if right < max_right:
                answer += max_right - right
            else:
                max_right = right
        if lo == hi:
            break
        los.append(lo)
        his.append(hi)
    return {"answer": answer, "lo": los, "hi": his}
