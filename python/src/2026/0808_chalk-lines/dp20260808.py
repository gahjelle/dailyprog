"""Daily Prog puzzle 20260808: Chalk Lines."""


def solve(times: list[int], climbers: int) -> int:
    """Solve puzzle.

    >>> solve([7, 2, 5, 10, 8], 2)
    18
    >>> solve([3, 6, 2, 4], 4)
    6
    >>> solve([5, 5, 5, 5, 5, 5], 3)
    10
    >>> solve([4], 1)
    4
    >>> solve([2, 3, 1, 2], 1)
    8
    >>> solve([10, 2, 2, 2, 10], 2)
    14
    >>> solve([1, 8, 1, 1, 1, 1, 1, 1], 4)
    8
    >>> solve([1000, 1, 1000], 2)
    1001
    >>> solve([9, 1, 4], 3)
    9
    >>> solve([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200], 6)
    3403
    """
    lo, hi = max(times), sum(times)
    while lo < hi - 1:
        mid = (lo + hi) // 2
        if within_limit(times, climbers, mid):
            hi = mid
        else:
            lo = mid
    return lo if within_limit(times, climbers, lo) else hi


def within_limit(times: list[int], climbers: int, limit: int) -> bool:
    """Can the climbers finish within limit?

    ## Examples

    >>> within_limit([7, 2, 5, 10, 8], 2, 17)
    False
    >>> within_limit([7, 2, 5, 10, 8], 2, 18)
    True
    >>> within_limit([7, 2, 5, 10, 8], 2, 32)
    True
    """
    current, count = 0, 1
    for time in times:
        if current + time > limit:
            count += 1
            current = time
        else:
            current += time
    return count <= climbers
