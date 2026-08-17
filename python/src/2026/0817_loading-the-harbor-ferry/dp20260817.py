"""Daily Prog puzzle 20260817: Loading the Harbor Ferry."""

from collections import Counter


def solve(weights: list[int], limit: int) -> int:
    """Solve puzzle.

    >>> solve([4, 4, 4, 4, 4, 4], 8)
    3
    >>> solve([1, 2, 3], 3)
    1
    >>> solve([2, 2, 9, 9], 4)
    1
    >>> solve([1, 2, 3, 4], 5)
    2
    >>> solve([1, 2, 3, 4], 10)
    2
    >>> solve([1, 2, 3, 4], 4)
    1
    """
    pairs, cars = 0, Counter(weight for weight in weights if weight < limit)
    while cars:
        biggest = max(cars)
        cars -= {biggest: 1}
        possible = {
            weight: count for weight, count in cars.items() if biggest + weight <= limit
        }
        best_pairing = max(possible, default=None)
        if best_pairing is not None:
            pairs += 1
            cars -= {best_pairing: 1}
    return pairs
