"""Daily Prog puzzle 20260810: Down the Old Oak."""

from typing import TypedDict


class Solution(TypedDict):
    answer: int
    visited: list[int]


def solve(hollows: list[int], least: int) -> Solution:
    """Solve puzzle.

    >>> solve([4, 2, 5, 9, 1, 3, 6], 3)
    {'answer': 15, 'visited': [0, 2, 6]}
    >>> solve([5, 4, 4, 7, 2, 9, 9], 2)
    {'answer': 16, 'visited': [0, 1, 3]}
    >>> solve([6, 1, 2], 4)
    {'answer': 6, 'visited': [0]}
    >>> solve([3, 8, 2, 1, 9, 4, 4, 7, 2, 5, 12, 6, 1, 2, 2], 2)
    {'answer': 32, 'visited': [0, 1, 4, 10]}
    >>> solve([1, 5, 6, 2, 2, 4, 4], 4)
    {'answer': 11, 'visited': [0, 2, 5]}
    >>> solve([2, 9, 3], 5)
    {'answer': 11, 'visited': [0, 1]}
    >>> solve([10, 6, 7, 3, 1, 8, 2, 5, 5, 5, 5, 1, 1, 1, 1], 4)
    {'answer': 25, 'visited': [0, 2, 5]}
    >>> solve([7, 0, 0], 1)
    {'answer': 7, 'visited': [0]}
    """
    num_hollows, current = len(hollows), 0
    visited = [current]
    while True:
        left, right = 2 * current + 1, 2 * current + 2
        if right >= num_hollows:
            break
        current = left if hollows[left] >= hollows[right] else right
        if hollows[current] < least:
            break
        visited.append(current)
    return {"answer": sum(hollows[hollow] for hollow in visited), "visited": visited}
