"""Daily Prog puzzle 20260813: The Compositor's Tray."""

LETTERS = "abcdefghijklmnopqrstuvwxyz"


def solve(manuscript: str) -> str:
    """Solve puzzle.

    >>> solve("abc")
    'abc'
    >>> solve("aaa")
    'abc'
    >>> solve("aab")
    'abb'
    >>> solve("banana")
    'banboc'
    >>> solve("zz")
    'za'
    >>> solve("")
    ''
    >>> solve("q")
    'q'
    >>> solve("abcdefghijklmnopqrstuvwxyz")
    'abcdefghijklmnopqrstuvwxyz'
    >>> solve("zzz")
    'zab'
    >>> solve("aaaaaaaaaaaaaaaaaaaaaaaaaaa")
    'abcdefghijklmnopqrstuvwxyza'
    >>> solve("zyxzyxzyx")
    'zyxazybaz'
    >>> solve("thequickbrownfoxjumpsoverthelazydogandthendoesitallagainbecausethepressneverstopsthequickbrownfoxjumpsoverthelazydogandthendoesitallagainbecausethepressneverstopsthequickbrownfoxjumpsoverthelazydogandthendoesitallagainbecausethepressneverstops")
    'thequickbrownfpxjvmpsqvfsuiglazydrgboevjhpfsitjwcmndhekqcjdfwukxklqtmvwrnwouxytryzlprxleldvuxsgvykynszwxqwamrogazgxihthbnsuiytamcipqjjknveuflzbvdowtxxcdwyyzyeezuffpasaogmfzayxhbzlbovgczbagqcrmbajdknykhrdzleehpiostplqqagfhrcigjshwbijkbjakclkfxm'
    """
    mapper = dict(zip(LETTERS, LETTERS, strict=True))
    sheet = []
    for char in manuscript:
        sheet.append(mapper[char])
        mapper[char] = bump(mapper[char])
    return "".join(sheet)


def bump(char: str) -> str:
    """Bump one character.

    >>> bump("a")
    'b'
    >>> bump("z")
    'a'
    """
    idx = (LETTERS.index(char) + 1) % len(LETTERS)
    return LETTERS[idx]
