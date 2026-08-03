"""Daily Prog puzzle 20260801: The Overbooked Chef."""

from typing import Literal, TypedDict


class Schedule(TypedDict):
    answer: int
    order: list[int]
    status: list[Literal["keep", "drop"]]


def solve(starts: list[int], ends: list[int]) -> Schedule:
    """Solve puzzle.
    >>> solve([1, 2, 3], [3, 4, 5])
    {'answer': 1, 'order': [0, 1, 2], 'status': ['keep', 'drop', 'drop']}
    >>> solve([1, 3, 5], [2, 4, 6])
    {'answer': 3, 'order': [0, 1, 2], 'status': ['keep', 'keep', 'keep']}
    >>> solve([1, 2, 4, 6, 7], [3, 5, 5, 8, 9])
    {'answer': 3, 'order': [0, 1, 2, 3, 4], 'status': ['keep', 'drop', 'keep', 'keep', 'drop']}
    >>> solve([3, 2, 1], [5, 4, 3])
    {'answer': 1, 'order': [2, 1, 0], 'status': ['keep', 'drop', 'drop']}
    >>> solve([5], [10])
    {'answer': 1, 'order': [0], 'status': ['keep']}
    >>> solve([1, 3, 5], [3, 5, 7])
    {'answer': 2, 'order': [0, 1, 2], 'status': ['keep', 'drop', 'keep']}
    >>> solve([1, 1, 2], [5, 3, 4])
    {'answer': 1, 'order': [1, 0, 2], 'status': ['keep', 'drop', 'drop']}
    >>> solve([2, 2], [2, 3])
    {'answer': 1, 'order': [0, 1], 'status': ['keep', 'drop']}
    >>> solve([1, 1, 3, 5, 5, 8, 9, 12], [4, 2, 6, 7, 9, 10, 11, 13])
    {'answer': 4, 'order': [1, 0, 2, 3, 4, 5, 6, 7], 'status': ['keep', 'drop', 'keep', 'drop', 'drop', 'keep', 'drop', 'keep']}
    """
    tasks = sorted(
        (s, e, idx) for idx, (s, e) in enumerate(zip(starts, ends, strict=True))
    )
    current = -1
    status = []
    for start, end, idx in tasks:
        if start > current:
            status.append("keep")
            current = end
        else:
            status.append("drop")
    answer = sum(item == "keep" for item in status)
    order = [idx for _, _, idx in tasks]

    return {"answer": answer, "order": order, "status": status}
