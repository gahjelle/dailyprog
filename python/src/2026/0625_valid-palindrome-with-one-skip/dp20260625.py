"""Daily Prog puzzle 20260625: Valid Palindrome with One Skip."""


def solve(code: str) -> bool:
    """Solve puzzle.

    >>> solve("aba")
    True
    >>> solve("abca")
    True
    >>> solve("")
    True
    >>> solve("a")
    True
    >>> solve("abc")
    False
    >>> solve("aguokepatgbnvfqmgmlcupuufxoohdfpgjdmysgvhmvffcnqxjjxqncffvmhvgsymdjgpfdhooxfuupuculmgmqfvnbgtapekouga")
    True
    """
    candidates = [code, *[code[:idx] + code[idx + 1 :] for idx in range(len(code))]]
    return any(word == word[::-1] for word in candidates)
