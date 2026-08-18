"""Daily Prog puzzle 20260727: The Tablet of Echoes."""


def solve(words: list[str]) -> bool:
    """Solve puzzle.

    >>> solve(["ab", "ba", "a"])
    True
    >>> solve(["aa", "bb", "cc"])
    False
    >>> solve(["ab", "ab", "a"])
    True
    >>> solve(["racecar"])
    True
    >>> solve([])
    True
    >>> solve(["abc"])
    False
    >>> solve(["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l"])
    False
    >>> solve(["ab", "ba", "cd", "dc", "e"])
    True
    """
    return check(words)


def check(words):
    if not words:
        return True
    if len(words) == 1:
        return words[0] == words[0][::-1]

    for head_idx, head in enumerate(words):
        first_letter = head[0]
        for tail_idx, tail in enumerate(words):
            last_letter = tail[-1]
            if tail_idx != head_idx and last_letter == first_letter:
                candidates = [
                    head[1:],
                    tail[:-1],
                    *[
                        word
                        for idx, word in enumerate(words)
                        if idx != head_idx and idx != tail_idx
                    ],
                ]
                if check([word for word in candidates if word]):
                    return True

    return False
