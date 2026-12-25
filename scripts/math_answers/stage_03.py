"""Stage 3, Functions: the answers of every page, computed again."""

from __future__ import annotations

import math

from . import F, close, page, rounds_to, sig  # noqa: F401

S = "/math/functions/"

LEAFLET = {0: 0, 1: 5.6, 2: 8.0, 3: 8.4, 4: 7.7, 6: 5.5, 8: 3.6, 12: 1.4}


def is_function(pairs) -> bool:
    seen = {}
    for x, y in pairs:
        if x in seen and seen[x] != y:
            return False
        seen[x] = y
    return True


@page(S + "what-a-function-is/")
def what(a):
    a("leaflet", LEAFLET[3] == 8.4 and LEAFLET[6] == 5.5 and 24 not in LEAFLET and len(set(LEAFLET.values())) == 8)
    f = lambda x: x * x - 3 * x  # noqa: E731
    a("step3", f(4) == 4 and f(-2) == 10 and f(1) == -2 and all(f(k + 1) == k * k - k - 2 for k in range(-9, 10)) and any(f(k + 1) != f(k) + f(1) for k in range(-9, 10)))
    a("E1", all(f(2 * x) == 4 * x * x - 6 * x for x in range(-9, 10)) and all(F(f(x + h) - f(x), h) == 2 * x + h - 3 for x in range(-9, 10) for h in (1, 2, -3, F(1, 2))) and f(5) == 10 and f(4) == 4, says="2x + h - 3")
    c = lambda k: F(240, k) + 15  # noqa: E731
    a("E2", [c(k) for k in (1, 2, 3, 4, 5, 6, 8)] == [255, 135, 95, 75, 63, 55, 45] and rounds_to(c(7), "49.29") and rounds_to(240 / 35, "6.86") and 4 * 75 == 240 + 4 * 15, says=["49.29", "\\approx 6.86"])
    a("E3", close(5 * 4 / 2, 10) and close(5 * 0.1, 0.5) and close(5 * 0.01, 0.05), says="**Answer:** no")
    g = lambda t: 3 * t * t - 2 * t + 1  # noqa: E731
    a(1, g(0) == 1 and g(-1) == 6 and g(F(1, 2)) == F(3, 4) and all(g(2 * k) == 12 * k * k - 4 * k + 1 for k in range(-5, 6)) and all(g(k + h) == 3 * k * k + 6 * k * h + 3 * h * h - 2 * k - 2 * h + 1 for k in range(-5, 6) for h in range(-5, 6)) and g(2) == 9, says="12a^2 - 4a + 1")
    a(2, [is_function(t) for t in ([(1, 4), (2, 4), (3, 4)], [(1, 4), (1, 5), (2, 6)], [(-2, 4), (2, 4), (0, 0)], [(5, 1), (6, 2), (5, 1)])] == [True, False, True, True], says="(a), (c) and (d) are functions")

    def defined(fn, x):
        try:
            v = fn(x)
        except (ZeroDivisionError, ValueError):
            return False
        return not isinstance(v, complex)

    grid = [F(k, 4) for k in range(-40, 41)]
    root = lambda v: math.sqrt(v)  # noqa: E731  (raises ValueError below 0)
    a(
        3,
        all(defined(lambda x: 1 / (x - 4), x) == (x != 4) for x in grid)
        and all(defined(lambda x: root(2 * x + 6), x) == (x >= -3) for x in grid)
        and all(defined(lambda x: 1 / root(x), x) == (x > 0) for x in grid)
        and all(defined(lambda x: (x + 1) / (x * x - 9), x) == (x not in (3, -3)) for x in grid)
        and all(defined(lambda x: root(9 - x * x), x) == (-3 <= x <= 3) for x in grid),
        says="Domain $$[-3, 3]$$",
    )
    a(4, min(x * x + 3 for x in grid) == 3 and max(5 - abs(x) for x in grid) == 5 and (2 * 0 - 1, 2 * 4 - 1) == (-1, 7) and {2 * x - 1 for x in (0, 1, 2)} == {-1, 1, 3}, says="$$[3, \\infty)$$, $$(-\\infty, 5]$$, $$[-1, 7]$$ and $$\\{-1, 1, 3\\}$$")
    a.words(5, 13)
    a(6, all(3 * (p + q) == 3 * p + 3 * q for p in grid for q in grid) and (2 * 2 + 1, 2 + 2) == (5, 4) and (3 * 2 + 2, 5 + 5) == (8, 10) and F(1, 2) != 2, says="only (a)")
    C = lambda k: 35 + F(12, 100) * k  # noqa: E731
    a(7, C(100) == 47 and C(5000) == 635 and C(250) == 65 and rounds_to(365 / 0.12, "3041.7") and C(3000) == 395 and C(3100) == 407 and len(range(100, 5001, 100)) == 50, says="3,000 leaflets, for 395")
    a(8, rounds_to(0.3 / 1.3, "0.23") and rounds_to(2 + 2 * 0.3 / 1.3, "2.5") and rounds_to(0.3 / 1.4, "0.21") and rounds_to(8 + 2 * 0.3 / 1.4, "8.4") and 25 <= (2 * 0.3 / 1.4) * 60 <= 26, says="about $$t \\approx 2.5$$")
    a(9, close(1.75**2, 3.0625) and rounds_to(70 / 3.0625, "22.9") and rounds_to(1 / 3.0625, "0.3265") and rounds_to(25 * 3.0625, "76.6") and rounds_to(76.6 / 3.0625, "25.0"), says="About 76.6 kg")
    a(10, all(math.isclose(math.sqrt(float(x) ** 2), abs(x)) for x in grid) and all(F(x * x - 9, x - 3) == x + 3 for x in grid if x != 3), says="(a) and (d) are the same function")
    q = lambda x, h: (F(1) / (x + h) - F(1) / x) / h  # noqa: E731
    a(11, all(q(x, h) == F(-1) / (x * (x + h)) for x in (1, 2, 5, F(1, 2)) for h in (1, F(1, 10), 3)) and rounds_to(-1 / 4.2, "-0.238") and rounds_to(1 / 2.1, "0.47619") and rounds_to((1 / 2.1 - 0.5) / 0.1, "-0.2381"), says="About −0.238")
    h4 = lambda x: x * x - 4 * x  # noqa: E731
    a(12, all(h4(x + 2) == x * x - 4 for x in range(-9, 10)) and h4(2) == -4 and h4(3) == -3, says="f(x + 2) = x^2 - 4")
    a("paper", 0.5 * 4 + 4 == 6)
    inverse = [(c_, t) for t, c_ in LEAFLET.items()]
    a("code", is_function(LEAFLET.items()) and is_function(inverse) and not is_function([(5.6, 1), (5.5, 0.98), (5.5, 6)]) and sorted(round(240 / k + 15, 2) for k in range(1, 9)) == [45.0, 49.29, 55.0, 63.0, 75.0, 95.0, 135.0, 255.0], says="`([1, 2, 3, 4, 5, 6, 7, 8], [45.0, 49.29, 55.0, 63.0, 75.0, 95.0, 135.0, 255.0])`")
