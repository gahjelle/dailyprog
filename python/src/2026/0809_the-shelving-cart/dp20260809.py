"""Daily Prog puzzle 20260809: The Shelving Cart."""


def solve(borrowed: list[str], returned: list[str]) -> str:
    """Solve puzzle.

    >>> solve(["The Tin Compass", "Sea of Glass", "Night Orchard", "The Tin Compass", "Paper Harbor"], ["Night Orchard", "The Tin Compass", "The Tin Compass", "Sea of Glass"])
    'Paper Harbor'
    >>> solve(["Ivy Lane", "Cold Harvest", "The Glass Bell"], ["The Glass Bell", "Ivy Lane"])
    'Cold Harvest'
    >>> solve(["Atlas of Small Islands"], [])
    'Atlas of Small Islands'
    >>> solve(["Sea of Glass", "Sea of Glass"], ["Sea of Glass"])
    'Sea of Glass'
    >>> solve(["Ivy Lane", "Paper Harbor", "Ivy Lane", "Night Orchard"], ["Night Orchard", "Ivy Lane", "Paper Harbor"])
    'Ivy Lane'
    >>> solve(["Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season"], ["Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season", "Moth Season"])
    'Moth Season'
    >>> solve(["Cold Harvest", "The Glass Bell", "Night Orchard", "Sea of Glass", "Paper Harbor", "The Tin Compass"], ["Paper Harbor", "Sea of Glass", "Cold Harvest", "The Glass Bell", "Night Orchard"])
    'The Tin Compass'
    """
    for book in returned:
        idx = borrowed.index(book)
        borrowed = [*borrowed[:idx], *borrowed[idx + 1 :]]
    return borrowed[0]
