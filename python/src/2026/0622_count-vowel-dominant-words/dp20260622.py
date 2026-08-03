"""Daily Prog puzzle 20260622: Count Vowel-Dominant Words."""


def solve(words: list[str]) -> int:
    """Solve puzzle.

    >>> solve(["hello", "world", "aei", "bcdf"])
    1
    >>> solve(["AA", "bb"])
    1
    >>> solve(["xyz"])
    0
    >>> solve([])
    0
    >>> solve(["AEIOU", "BCDFG"])
    1
    >>> solve(["Cat", "Ate", "IOU"])
    2
    >>> solve(["123", "!@#"])
    0
    """
    vowels = "aeiou"
    consonants = "bcdfghjklmnpqrstvwxyz"
    return sum(count(word, vowels) > count(word, consonants) for word in words)


def count(word: str, letters: str) -> int:
    """Count how many of letters are in word."""
    return sum(char in letters for char in word.lower())
