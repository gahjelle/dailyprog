"""Daily Prog puzzle 20260807: The Listening Post."""

import functools


def solve(channels: list[int], powers: list[int]) -> int:
    """Solve puzzle.

    >>> solve([2, 5, 2, 6], [4, 7, 3, 5])
    14
    >>> solve([8, 9], [6, 10])
    10
    >>> solve([1, 2, 3, 4, 5], [3, 3, 3, 3, 3])
    9
    """
    offset = min(channels)
    channelpowers = [0] * (max(channels) - offset + 1)
    for channel, power in zip(channels, powers, strict=True):
        channelpowers[channel - offset] += power

    return optimize(tuple(channelpowers))


@functools.cache
def optimize(powers: tuple[int, ...]) -> int:
    """Optimize recursively.

    Reused from 2026-06-27 Garden Plots.
    """
    if not powers:
        return 0
    return max(powers[0] + optimize(powers[2:]), optimize(powers[1:]))
