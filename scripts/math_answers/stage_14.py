"""Answer checks of Stage 14, Probability and statistics."""

from __future__ import annotations

import itertools
import math
import random

from . import F, close, page, rounds_to
from .stage_12 import _all
from .stage_13 import _left

S = "/math/probability-and-statistics/"


# ----- 14.1 outcomes, events and the rules of probability -----

PAIRS = list(itertools.product(range(1, 7), repeat=2))


def _part(event, space=PAIRS):
    """The share of equally likely outcomes that belong to the event."""
    return F(sum(bool(event(*o)) for o in space), len(space))


def _some(p, n):
    """At least one of n independent things, each with the chance p."""
    return 1 - (1 - p) ** n


@page(S + "outcomes-events-and-the-rules-of-probability/")
def _(a):
    a("problem", _all([(40 / 1000, "0.04"), (280 / 1000, "0.28"), (1200 / 1000, "1.20"), (14600 / 1000, "14.60")]), says="In a year it is 1,460 per cent.")
    a("step 1", _part(lambda i, j: i + j == 7) == F(1, 6) and sum("H" in c and "T" in c for c in itertools.product("HT", repeat=2)) == 2, says=r"P(\text{sum is 7}) = \frac{6}{36} = \frac16")
    a("step 2", close(0.55 + 0.30 + 0.10 + 0.05, 1) and close(0.30 + 0.10 + 0.05, 0.45), says="0.30 + 0.10 + 0.05 = 0.45")
    a("step 3", _part(lambda i, j: 6 in (i, j)) == F(11, 36) == 1 - F(25, 36), says='So "at least one six" is 1 − 25/36 = 11/36. ✓')
    bulbs = list(itertools.permutations([1] * 3 + [0] * 7, 2))
    a("step 4", _part(lambda x, y: x and y, bulbs) == F(1, 15) and [_part(lambda x, y, p=p: (x, y) == p, bulbs) * 90 for p in ((1, 1), (1, 0), (0, 1), (0, 0))] == [6, 21, 21, 42], says="So it is 6 of 90:")
    a("step 5", _all([(0.999**40, "0.9608"), (_some(0.001, 40), "0.0392"), (_some(0.001, 280), "0.244"), (_some(0.001, 1200), "0.699"), (1e7 * (1 - _some(0.001, 14600)), "5")]) and 25 < 1 / _some(0.001, 40) < 26, says="| 1,200, one month | 1.2 | 0.699 |")
    three = [set(random.Random(s).sample(range(30), 12)) for s in (1, 2, 3)]
    x, y, z = three
    a("proof three", len(x | y | z) == len(x) + len(y) + len(z) - len(x & y) - len(x & z) - len(y & z) + len(x & y & z), says="It is counted 3 − 3 + 1 = 1 time. ✓")
    first = lambda k: F(5, 6) ** (k - 1) * F(1, 6)
    a("proof endless", close(float(sum(first(k) for k in range(1, 200))), 1, rel=1e-12) and close(float(sum(first(k) for k in range(2, 200, 2))), 5 / 11, rel=1e-12), says=r"\frac{\tfrac56\cdot\tfrac16}{1 - \tfrac{25}{36}} = \frac{5}{11}")

    box = [1, 1] + [0] * 10
    spoilt = 1 - F(math.comb(10, 3), math.comb(12, 3))
    a("ex1", spoilt == F(5, 11) == 1 - F(10 * 9 * 8, 12 * 11 * 10) and _part(lambda p, q: q, list(itertools.permutations(box, 2))) == F(1, 6) and rounds_to(float(spoilt), "0.4545") and spoilt < F(1, 2), says="So the dough is spoilt with the chance 5/11 = 0.4545.")
    works = lambda power, pumps: power * _some(0.9, pumps)
    a("ex2 b", _all([(works(0.98, 2), "0.9702"), (100 * (1 - works(0.98, 2)), "3")]), says="0.98 · 0.99 = 0.9702")
    a("ex2 c", _all([(works(0.98, 3), "0.979"), (100 * (1 - works(0.98, 3)), "2.1"), (works(0.998, 2), "0.988"), (100 * (1 - works(0.998, 2)), "1.2")]), says="That leaves 1.2 per cent.")
    a("ex2 d", close(0.10 + 0.02, 0.12), says="So water comes on at least 88 of 100 days.")
    throws = list(itertools.product(range(1, 7), repeat=3))
    ways = lambda s: sum(sum(t) == s for t in throws)
    mixed = lambda s: sum(sum(t) == s for t in itertools.combinations_with_replacement(range(1, 7), 3))
    a("ex3", (ways(9), ways(10)) == (25, 27) and mixed(9) == mixed(10) == 6 and sum(mixed(s) for s in range(3, 19)) == 56 and 216 % 56 and _all([(25 / 216, "0.1157"), (27 / 216, "0.125")]), says="So P(9) = 25/216 = 0.1157 and P(10) = 27/216 = 0.125.")

    a("pitfall", _part(lambda i, j: (i == 6) != (j == 6)) == F(10, 36) and rounds_to(_some(0.001, 1000), "0.63"), says='"Exactly one six" with two dice is 10/36')
    wheel = [(n,) for n in range(1, 21)]
    a(1, [_part(f, wheel) for f in (lambda n: n % 3 == 0, lambda n: n % 3 == 0 or n % 5 == 0, lambda n: n % 3 and n % 5, lambda n: n % 5 == 0 and n % 3)] == [F(6, 20), F(9, 20), F(11, 20), F(3, 20)], says="(a) 0.3. (b) 0.45. (c) 0.55. (d) 0.15.")
    a(2, _all([(0.41 + 0.11, "0.52"), (1 - 0.59**3, "0.795"), (0.41**2 + 0.43**2 + 0.11**2 + 0.05**2, "0.368"), (0.59**8, "0.0147"), (0.59**9, "0.0087")]) and min(n for n in range(1, 30) if _some(0.41, n) >= 0.99) == 9, says="(a) 0.52. (b) 0.795. (c) 0.368. (d) 9.")
    tea = list(itertools.permutations([1] * 4 + [0] * 5, 2))
    a(3, _part(lambda x, y: x == y, tea) == F(4, 9) == _part(lambda x, y: y, tea) and _part(lambda x, y: x or y, tea) == F(13, 18), says="(b) 4/9. (c) 4/9. (d) 13/18.")
    die = [(n,) for n in range(1, 7)]
    a(4, close(0.7 + 0.6 - 1, 0.3) and _part(lambda n: n in (1, 2) or n in (1, 3) or n in (2, 3), die) == F(1, 2), says="True: (a), (c), (d). False: (b), (e), (f).")
    codes = list(itertools.product(range(10), repeat=4))
    a(5, [_part(f, codes) for f in (lambda *c: 7 in c, lambda *c: len(set(c)) == 4, lambda *c: all(p != q for p, q in zip(c, c[1:])), lambda *c: c == c[::-1])] == [F(3439, 10000), F(504, 1000), F(729, 1000), F(1, 100)], says="(a) 0.3439. (b) 0.504. (c) 0.729. (d) 0.01.")
    a(6, _all([(_some(1 / 6, 4), "0.5177"), (_some(1 / 36, 24), "0.4914"), (_some(1 / 36, 25), "0.5055"), (math.log(2) / math.log(36 / 35), "24.6"), (0.6931 * 36, "24.95"), (0.6931 * 6, "4.2")]) and _some(F(1, 6), 4) == F(671, 1296) and 1296 - 671 == 625, says="(a) 0.5177 and 0.4914. (b) The sums are equal, the chances are not. (c) 25.")
    a(7, close(2000 * 5e-6, 0.01) and _all([(1e6 * (1 - 0.99 ** (1 / 2000)), "5.025"), (0.9999**2000, "0.819"), (100 * _some(1e-4, 2000), "18")]), says="(a) At most 5 in a million. (b) 5.025 in a million, so hardly any waste. (c) No.")
    n = math.comb(49, 6)
    a(8, n == 13983816 and _all([(1e8 / n, "7.15"), (20e6 / n, "1.430"), (math.exp(-20e6 / n), "0.239"), (_some(1 / n, 20_000_000), "0.76")]) and 49 - 6 + 1 == 44, says="(a) 1 in 14 million. (b) 0.76. (c) No. (d) It makes a week without a winner more likely.")
    a(9, F(9, 16) + F(6, 16) + F(1, 16) == 1 and F(3, 4) ** 2 == F(9, 16) and 2 * F(1, 4) * F(3, 4) == F(6, 16) and F(3, 4) ** 3 == F(27, 64) and rounds_to(27 / 64, "0.42"), says="(a) ¼. (b) 7/16 and 3/8. (c) It is ¼ again every time. (d) ⅔.")
    miss = lambda k: F(math.comb(37, k), math.comb(40, k))
    a(10, miss(5) == F(39270, 59280) == F(35 * 34 * 33, 40 * 39 * 38) and rounds_to(float(miss(5)), "0.662") and min(k for k in range(1, 38) if miss(k) <= F(1, 10)) == 21 and 20 * 19 * 18 == 6840 and 19 * 18 * 17 == 5814 and miss(37) > 0, says="(a) 0.662. (b) 21. (c) 38.")
    free = lambda k: F(sum(all(p[i] != i for i in range(k)) for p in itertools.permutations(range(k))), math.factorial(k))
    a(11, all(free(k) == sum(F((-1) ** j, math.factorial(j)) for j in range(k + 1)) for k in range(2, 7)) and free(3) == F(1, 3) and free(4) == F(9, 24) and rounds_to(1 / math.e, "0.3679"), says="(a) ⅓. (b) (n − k)!/n!. (c) The start of the series of 1/e. (d) It goes to 0.368.")
    turn = lambda who, players: float(sum(first(k) for k in range(who, 400, players)))
    a(12, close(turn(1, 2), 6 / 11, rel=1e-9) and all(close(turn(w, 3), v / 91, rel=1e-9) for w, v in ((1, 36), (2, 30), (3, 25))) and _all([(36 / 91, "0.396"), (30 / 91, "0.330"), (25 / 91, "0.275")]), says="(a), (b) 6/11. (c) 36/91, 30/91, 25/91.")
    four = {"A": (4, 4, 4, 4, 0, 0), "B": (3,) * 6, "C": (6, 6, 2, 2, 2, 2), "D": (5, 5, 5, 1, 1, 1)}
    beats = lambda p, q: F(sum(u > v for u in four[p] for v in four[q]), 36)
    a(13, beats("A", "B") == beats("B", "C") == beats("C", "D") == beats("D", "A") == F(2, 3), says="(a), (b), (c) ⅔ each time, in a circle. (d) No.")

    cut = lambda text, w: {tuple(text.split()[i : i + w]) for i in range(len(text.split()) - w + 1)}
    one, two = "a rose is a rose is a rose", "a rose is a flower which is a rose"
    like = lambda w: F(len(cut(one, w) & cut(two, w)), len(cut(one, w) | cut(two, w)))
    a("paper count", [like(w) for w in (1, 2, 3)] == [F(3, 5), F(1, 2), F(3, 7)] and len(cut(two, 3)) == 7 and rounds_to(300 / 7, "42.86"), says="So r = 3/7 = 0.42857…")
    every = sorted(cut(one, 3) | cut(two, 3))
    top = lambda order, part: next(s for s in order if s in part)
    a("paper claim", _part(lambda *order: top(order, cut(one, 3)) == top(order, cut(two, 3)), list(itertools.permutations(every))) == F(3, 7), says="It is common to both texts with the chance 3/7.")
    tail = sum(math.comb(100, k) for k in range(91, 101))
    pairs = math.comb(30_000_000, 2)
    a("paper work", _all([(tail / 1e12, "2.11"), (math.comb(100, 91) / 1e12, "1.90"), (2**100 / 1e30, "1.268"), (tail / 2**100 * 1e18, "1.66"), (pairs / 1e14, "4.5"), (pairs * tail / 2**100 * 1e4, "7.5"), (sum(math.comb(50, k) for k in range(46, 51)) / 2**50 * 1e10, "2.23"), (4.5e14 * 2.23e-10 / 1e5, "1.0")]), says="*Less than one in a thousand, for all pairs together.*")
