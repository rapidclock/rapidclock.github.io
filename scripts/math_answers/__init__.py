"""The answers of the Mathematics track, computed a second time.

One file per stage (stage_01.py, ...). Each function checks one page:

    @page("/math/algebra-refresher/fractions-ratios-percentages/")
    def _(a):
        a("E1", F(3, 4) + F(5, 6) == F(19, 12))            # worked example 1
        a(1, F(2, 3) * F(9, 4) == F(3, 2), says="3/2")      # problem 1 of the page
        a.words(12)                                         # the answer is an argument

`a(id, condition, says=...)` fails when the condition is false, and when the
text in `says` is not in the solution of that problem on the page. So a
number that is changed on the page and not here, or here and not on the page,
stops the build. Every numbered problem of a page needs a line: a computed
one, or `a.words(n)` where there is nothing to compute.

scripts/check_math.py runs them all.
"""

from __future__ import annotations

import math
from fractions import Fraction as F  # noqa: F401  (used by the stage files)

PAGES: dict[str, object] = {}


def page(url: str):
    """Register the function that checks the page with this URL."""

    def register(fn):
        if url in PAGES:
            raise ValueError(f"two functions check {url}")
        PAGES[url] = fn
        return fn

    return register


def close(x, y, rel: float = 1e-9, abs_: float = 1e-12) -> bool:
    """Two numbers that agree up to rounding in the computer."""
    return math.isclose(float(x), float(y), rel_tol=rel, abs_tol=abs_)


def rounds_to(x, shown: str) -> bool:
    """`x` rounded to the number of decimals in `shown` is `shown`: rounds_to(2.71828, "2.72")."""
    text = shown.replace(",", "").replace("−", "-")
    decimals = len(text.split(".")[1]) if "." in text else 0
    return abs(float(x) - float(text)) <= 0.5 * 10 ** -decimals + 1e-12


def sig(x, digits: int) -> float:
    """`x` rounded to that many significant digits."""
    x = float(x)
    if x == 0:
        return 0.0
    return round(x, digits - 1 - math.floor(math.log10(abs(x))))


class Answers:
    """Collects the checks of one page."""

    def __init__(self) -> None:
        self.items: list[tuple[object, bool, tuple[str, ...]]] = []
        self.in_words: set[int] = set()

    def __call__(self, ident, condition, says=()) -> None:
        says = (says,) if isinstance(says, str) else tuple(says)
        self.items.append((ident, bool(condition), says))

    def words(self, *idents: int) -> None:
        self.in_words.update(idents)
