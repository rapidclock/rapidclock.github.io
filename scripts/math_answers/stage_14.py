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


# ----- 14.2 conditional probability and Bayes' rule -----


def _after(prior, *ratios):
    """The probability after independent news, by odds."""
    odds = prior / (1 - prior)
    for r in ratios:
        odds *= r
    return odds / (1 + odds)


def _bayes(*causes):
    """Each cause is (prior, likelihood). The posteriors, in the same order."""
    whole = sum(p * q for p, q in causes)
    return [p * q / whole for p, q in causes]


@page(S + "conditional-probability-and-bayes-rule/")
def _(a):
    a("problem", rounds_to(90 / 189, "0.476") and close(_after(0.01, 90), 90 / 189), says=r"\frac{90}{189} = 0.476")
    a("step 2", _all([(99 / 189, "0.524")] + [(100 * _after(b, 90), s) for b, s in ((0.001, "8"), (0.01, "48"), (0.1, "91"), (0.3, "97"))]), says="| 0.1 | 8 per cent |")
    a("step 3", _all([(0.01 * 0.9 + 0.99 * 0.01, "0.0189"), (0.009 / 0.0189, "0.476")]), says="0.009 + 0.99 · 0.01 = 0.0189 below")
    a("step 4", _all([(0.10 / 0.99, "0.101"), (99 * 0.99 / 0.10 / 10, "98")]), says="It turns 1 : 99 into about 1 : 980.")
    a("step 5", _all([(100 * _after(0.01, 90, 90), "98.8"), ((0.01 * 0.81 + 0.99 * 1e-4) / 0.0189, "0.434"), (0.0189, "0.019")]), says="(0.434 instead of 0.019)")

    keys = _bayes((0.60, 0.2), (0.30, 1), (0.10, 1))
    then = _bayes((0.60, 0.2), (0.30, 0.1), (0.10, 1))
    a("ex1", _all([(keys[0], "0.23"), (keys[1], "0.58"), (keys[2], "0.19"), (then[0], "0.48"), (then[1], "0.12"), (then[2], "0.40")]), says="So the car has 0.48, the jacket 0.12, the office 0.40.")
    coin = lambda n: _bayes((F(1, 10), 1), (F(9, 10), F(1, 2) ** n))[0]
    a("ex2", [coin(1), coin(3), coin(5)] == [F(2, 11), F(8, 17), F(32, 41)] and coin(3) < F(1, 2) < coin(4) and _all([(2 / 11, "0.18"), (8 / 17, "0.47"), (32 / 41, "0.78")]), says="So from the fourth head on it is more likely than not.")
    third = F(1, 3)
    show = [(prize, box) for prize in (1, 2, 3) for box in (2, 3) for _ in range(1 if prize == 1 else 2) if box != prize]
    a("ex3", _bayes((third, F(1, 2)), (third, 1), (third, 0)) == [F(1, 3), F(2, 3), 0] and _part(lambda prize, box: prize == 2, [o for o in show if o[1] == 3]) == F(2, 3) and _bayes((third, 1), (third, 1), (third, 0))[1] == F(1, 2), says="that is ⅓ for box 1 and ⅔ for box 2")

    table = {"bus": (18, 42), "car": (21, 79), "bicycle": (6, 34)}
    late, total = sum(v[0] for v in table.values()), sum(sum(v) for v in table.values())
    a(1, (late, total) == (45, 200) and F(18, 60) == F(3, 10) and F(18, 45) == F(2, 5) and F(18, 200) == F(9, 100) and F(21, 100) != F(45, 200) and close(0.40 * 0.225, 0.09), says="(a) 0.30. (b) 0.40. (c) 0.09. (d) Not exactly.")
    given = lambda event, news: _part(event, [o for o in PAIRS if news(*o)])
    both = lambda i, j: i == j == 6
    a(2, [_part(both), given(both, lambda i, j: i == 6), given(both, lambda i, j: 6 in (i, j)), given(both, lambda i, j: i + j >= 10)] == [F(1, 36), F(1, 6), F(1, 11), F(1, 6)], says="(a) 1/36. (b) 1/6. (c) 1/11. (d) 1/6.")
    wet, dry = _bayes((0.3, 0.4), (0.7, 0.1)), _bayes((0.3, 0.6), (0.7, 0.9))
    a(3, _all([(0.3 * 0.4 + 0.7 * 0.1, "0.19"), (wet[0], "0.632"), (dry[0], "0.222")]) and close(0.19 * wet[0] + 0.81 * dry[0], 0.3), says="(a) 0.19. (b) 0.632. (c) 0.222.")
    odds = lambda q: F(q) / (1 - F(q))
    a(4, [odds("0.2"), odds("0.5"), odds("0.75"), odds("0.001")] == [F(1, 4), 1, 3, F(1, 999)] and rounds_to(40 / 41, "0.976") and close(_after(1 / 201, 50), 0.2) and F(500, 2500) == F(1, 5) and close(5 * 0.2, 1), says="(a) 1 : 4, 1 : 1, 3 : 1, 1 : 999. (b) 0.6, 0.1, 0.976. (c) 0.2. (d) 10,000. (e) The old odds.")
    even, six = (lambda i, j: i % 2 == 0), (lambda i, j: j == 6)
    a(5, _part(lambda i, j: even(i, j) and not six(i, j)) == F(15, 36) == F(1, 2) * F(5, 6) and all(given(even, n) >= _part(lambda i, j, n=n: even(i, j) and n(i, j)) for n in (six, both)), says="True: (a), (b), (d), (f). False: (c), (e).")
    a(6, rounds_to(_after(1 / 5e6, 1e6), "0.167") and _all([(5 / 200, "0.025"), (40 / 41, "0.976"), (_after(1 / 5e6, 1e6, 200), "0.976")]), says="(a) It is the chance of a match for an innocent person. (b) 1/6. (c) 40 : 1.")
    alarm = lambda wanted, others, wrong: (0.8 * wanted, others * wrong)
    parts = [alarm(2, 299998, 1e-3), alarm(2, 299998, 1e-4), alarm(1, 49, 1e-3)]
    a(7, rounds_to(sum(parts[0]), "302") and _all([(g / (g + b), s) for (g, b), s in zip(parts, ("0.0053", "0.051", "0.94"))]) and rounds_to(sum(parts[0]) / 16, "19") and rounds_to(299998 / 1600, "187.5"), says="(a) About 302, of which 1.6 are right. (b) 0.5 per cent. (c) 5 per cent. (d) 94 per cent.")
    small, large = {"A": (81, 87), "B": (234, 270)}, {"A": (192, 263), "B": (55, 80)}
    rate = lambda group: [100 * group[k][0] / group[k][1] for k in "AB"]
    whole = [100 * (small[k][0] + large[k][0]) / (small[k][1] + large[k][1]) for k in "AB"]
    a(8, _all([(v, s) for v, s in zip(rate(small) + rate(large) + whole, ("93", "87", "73", "69", "78", "83"))]) and _all([(0.2486 * 0.931, "0.2314"), (0.7514 * 0.730, "0.5485"), (87 / 350, "0.2486"), (263 / 350, "0.7514")]), says="(a) A for both. (b) B. (c) A got the hard cases. (d) A.")
    places = [(food, view) for food in (0, 1) for view in (0, 1) for _ in range(25)]
    seen = [o for o in places if any(o)]
    a(9, len(seen) == 75 and _part(lambda f, v: f, [o for o in seen if o[1]]) == F(1, 2) and _part(lambda f, v: f, [o for o in seen if not o[1]]) == 1 and _part(lambda f, v: f, [o for o in places if o[1]]) == F(1, 2), says="(a) ½. (b) All. (c) The selection made the rule.")
    a(10, close(1 - 0.95 * 0.9 * 0.95, 0.18775) and close(0.05 + 0.095 + 0.95 * 0.9 * 0.05, 0.18775) and rounds_to(0.095 / 0.18775, "0.506"), says="(a) 0.188. (b) 0.51. (c) Ask before you complain.")
    coins = list(itertools.product("HT", repeat=2))
    three = [lambda b, r: b == "H", lambda b, r: r == "H", lambda b, r: b == r]
    a(11, all(_part(lambda *o, x=x, y=y: x(*o) and y(*o), coins) == F(1, 4) for x, y in itertools.combinations(three, 2)) and _part(lambda *o: all(e(*o) for e in three), coins) == F(1, 4) != F(1, 8), says="(b) ¼ against ⅛. (c) The product rule for every group. (d) No.")
    ban = lambda r: 10 * math.log10(r)
    mean = 0.55 * ban(1.1) + 0.45 * ban(0.9)
    a(12, _all([(ban(2), "3.0"), (ban(90), "19.5"), (ban(0.5), "-3.0"), (ban(1.1), "0.41393"), (ban(0.9), "-0.45757"), (0.55 * 0.41393 - 0.45 * 0.45757, "0.02175"), (mean, "0.0218"), (20 / mean / 10, "92"), (0.005 * 4.343, "0.0217")]), says="(a) 3.0, 10, 19.5, −3.0. (b) 0.414 and −0.458. (c) 0.0218. (d) About 920.")
    r = 19 / 18
    win = lambda n, m: (1 - r**n) / (1 - r ** (n + m))

    def ruin(n, m, p):
        w = [0.0] * (n + m) + [1.0]
        for _ in range(4000):
            for k in range(1, n + m):
                w[k] = p * w[k + 1] + (1 - p) * w[k - 1]
        return w[n]

    a(13, close(ruin(3, 2, 0.5), 3 / 5, rel=1e-9) and close(ruin(10, 10, 18 / 37), win(10, 10), rel=1e-9) and _all([(win(10, 10), "0.368"), (win(100, 100), "0.0045"), (r**10, "1.717"), (r**100, "222.9")]) and rounds_to(100 * (0.5 - 18 / 37), "1.4"), says="(b) a/(a + b). (c) $$(1 - r^a)/(1 - r^{a+b})$$ with r = q/p. (d) 0.368 and 0.0045.")

    mail = 4 * (0.30 / 0.03) * (0.20 / 0.02) * (0.99 / 0.88)
    a("paper work", close(mail, 450) and rounds_to(450 / 451, "0.9978") and close(0.999 / 0.001, 999) and close(4 * 10 * 1.125, 45), says="So 450 : 1, and 450/451 = 0.9978.")

    def lines(shown):
        """All ways to fill the four fields with 251 letters so that the percentages come out."""
        return [(x, y, u, v) for y in range(1, 40) for u in range(0, 40) for v in range(1, 200) if (x := 251 - y - u - v) > 0 and [f"{100 * q:.1f}" for q in (x / (x + u), x / (x + y), v / (v + y), v / (v + u))] == shown]

    a("paper count", lines(["97.1", "94.3", "87.7", "93.4"]) == [(165, 10, 5, 71)] and lines(["97.6", "94.3", "87.8", "94.7"]) == [(165, 10, 4, 72)] and (172, 3, 0, 76) in lines(["100.0", "98.3", "96.2", "100.0"]), says="*165, 10, 5 and 71.*")
    a("paper steps", _all([(0.057 / 0.943, "0.0604"), (0.029 / 0.971, "0.0299"), (0.123 / 0.877, "0.1403"), (0.0604 / 0.1403, "0.4305"), (1 + 0.0604 + 0.0299 + 0.4305, "1.5208"), (251 / 1.5208, "165.0"), (165.04 * 0.0604, "10.0"), (165.04 * 0.0299, "4.9"), (165.04 * 0.4305, "71.0")]), says="So a = 251/1.5208 = 165.0")
    a("paper base", 36 + 9 + 3 + 174 == 222 and _all([(36 / 45, "0.80"), (3 / 177, "0.0169"), (0.8 / (3 / 177), "47"), (100 * 175 / 251, "70"), (100 * 45 / 222, "20"), (5 / 76, "0.0658"), (0.943 / 0.0658, "14.3"), (14.33 * 45 / 177, "3.6"), (100 * _after(45 / 222, (165 / 175) / (5 / 76)), "78"), (100 * _after(175 / 251, (165 / 175) / (5 / 76)), "97")]), says="odds of 3.6 : 1, a precision of 78 per cent")


# ----- 14.3 random variables and their distributions -----


def _some_of(n, p, top=None):
    """The weights of the binomial distribution, from 0 to n (or to top)."""
    return [math.comb(n, k) * p**k * (1 - p) ** (n - k) for k in range((n if top is None else top) + 1)]


def _events(mean, top):
    """The weights of the Poisson distribution, from 0 to top."""
    return [mean**k / math.factorial(k) * math.exp(-mean) for k in range(top + 1)]


@page(S + "random-variables-and-their-distributions/")
def _(a):
    bus = _some_of(10, 0.8)
    a("problem", close(sum(k * w for k, w in enumerate(bus)), 8) and rounds_to(30 * (bus[9] + bus[10]), "11"), says="On 11 of 30 days there was somebody at the door")
    a("step 2", _all([(0.2 * 0.8**9, "0.02684"), (bus[9], "0.2684"), (bus[10], "0.1074"), (bus[9] + bus[10], "0.3758"), (0.8**9, "0.134"), (30 * 0.8**9, "4"), (0.8**8, "0.168"), (bus[8], "0.30")]) and max(bus) == bus[8], says="= 0.2684 + 0.1074 = 0.3758")
    first = lambda k, p: (1 - p) ** (k - 1) * p
    a("step 3", _all([(first(1, 0.2), "0.2"), (first(2, 0.2), "0.16"), (first(3, 0.2), "0.128")]) and close(sum(first(k, 0.2) for k in range(8, 400)), 0.8**7), says="The weights are 0.2, 0.16, 0.128 and so on.")
    a("step 4", _all([((1 - 3 / 1440) ** 1440, "0.0496"), (math.exp(-3), "0.0498"), (_events(3, 7)[7], "0.0216"), (365 * _events(3, 7)[7], "8")]) and 3 / 24 == 1 / 8, says="= 0.0216, about eight days a year")
    a("step 5", rounds_to(0.8**5, "0.328"), says="0.8^5 = 0.328")
    a("proof limit", all(abs(x - y) < 0.0004 for x, y in zip(_some_of(5000, 3 / 5000, 8), _events(3, 8))) and close(sum(_events(3, 60)), 1), says=r"\tfrac{\lambda^k}{k!}e^{-\lambda}")
    a("proof ratio", all(close(bus[k + 1] / bus[k], (10 - k) / (k + 1) * 4, rel=1e-9) for k in range(10)) and all(close(_events(2.5, 9)[k + 1] / _events(2.5, 9)[k], 2.5 / (k + 1), rel=1e-9) for k in range(9)), says=r"\frac{P(X=k+1)}{P(X=k)} = \frac{\lambda}{k+1}")
    a("proof sum", all(close(sum(_events(3, 9)[k] * _events(2, 9)[n - k] for k in range(n + 1)), _events(5, 9)[n], rel=1e-9) for n in range(10)), says=r"\frac{(\lambda+\mu)^n}{n!}")

    parts = _events(2, 7)
    upto = list(itertools.accumulate(parts))
    a("ex1", _all([(w, s) for w, s in zip(parts, ("0.1353", "0.2707", "0.2707", "0.1804", "0.0902", "0.0361"))] + [(w, s) for w, s in zip(upto, ("0.1353", "0.4060", "0.6767", "0.8571", "0.9473", "0.9834"))] + [(100 * parts[5], "3.6"), (100 * parts[6], "1.2")]) and upto[4] < 0.95 < upto[5] and 0.32 < 1 - upto[2] < 0.34, says="Four parts are just not enough. Five parts last in 98 of 100 months.")
    ten = _some_of(10, 0.15)
    a("ex2", _all([(ten[0], "0.197"), (1 - ten[0], "0.803"), (0.15**2 * 0.85**8, "0.00613"), (ten[2], "0.276"), (first(5, 0.15), "0.078"), (math.log(0.05) / math.log(0.85), "18.4"), (1 - 0.85**5, "0.556")]), says="So 19 people.")
    calm, wild = _events(2, 8), _events(12, 8)
    bad = 0.9 * (1 - sum(calm)) + 0.1 * (1 - sum(wild))
    plan = 1 - sum(_events(3, 8))
    mix = [0.9 * x + 0.1 * y for x, y in zip(calm, wild)]
    a("ex3", _all([(plan, "0.0038"), (8760 * plan, "33"), (1 - sum(calm), "0.00024"), (1 - sum(wild), "0.845"), (bad, "0.0847"), (8760 * bad, "742"), (bad / plan, "22"), (100 * math.exp(-3), "5.0"), (100 * mix[0], "12")]) and close(0.9 * 2 + 0.1 * 12, 3) and all(0.4 < x / y < 2.5 for x, y in zip(mix[:5], _events(3, 4))), says="That is 742 hours a year.")

    gap = lambda d: _part(lambda i, j: abs(i - j) == d) * 36
    a(1, [gap(d) for d in range(6)] == [6, 10, 8, 6, 4, 2] and _part(lambda i, j: abs(i - j) >= 3) == F(1, 3) and _part(lambda i, j: abs(i - j) <= 1) == F(4, 9), says="(a) 6, 10, 8, 6, 4, 2 of 36. (b) 1. (c) ⅓. (d) No, 4/9.")
    quiz = [math.comb(6, k) * 3 ** (6 - k) for k in range(7)]
    a(2, quiz == [729, 1458, 1215, 540, 135, 18, 1] and sum(quiz) == 4096 and _all([(1215 / 4096, "0.297"), (1 - 729 / 4096, "0.822"), (154 / 4096, "0.0376"), (300 * 154 / 4096, "11")]), says="(a) 0.297. (b) 0.822. (c) 0.038. (d) About 11.")
    a(3, close(first(3, 0.6), 0.096) and close(0.4**3, 0.064) and close(0.4**2, 0.16) and rounds_to(0.4**5, "0.01") and close(sum(first(k, 0.6) for k in (1, 2, 3)), 0.936), says="(a) 0.096. (b) 0.064. (c) 0.16. (d) That five failures are news about p.")
    page_of = _events(1.5, 3)
    a(4, _all([(page_of[0], "0.2231"), (page_of[1], "0.3347"), (page_of[2], "0.2510"), (1 - sum(page_of[:3]), "0.191"), (page_of[0] ** 4, "0.00248"), (math.exp(-6), "0.00248"), (200 * page_of[0], "45")]), says="(a) 0.223. (b) 0.251 and 0.191. (c) 0.0025. (d) 45.")
    a(5, close(sum(math.comb(4, k) * math.comb(28, 5 - k) for k in range(5)) / math.comb(32, 5), 1) and close(7 * 0.3, 2.1) and 60 / 10 == 6 and 200 * 0.1 == 20, says="(a) and (h) binomial, (b) geometric, (c) Poisson, (f) Bernoulli, (d), (e), (g) none.")
    kicks = _events(0.61, 4)
    a(6, 65 + 44 + 9 + 4 == 122 and 109 + 65 + 22 + 3 + 1 == 200 and _all([(w, s) for w, s in zip(kicks, ("0.5434", "0.3314", "0.1011", "0.0206", "0.0031"))] + [(200 * w, s) for w, s in zip(kicks, ("108.7", "66.3", "20.2", "4.1", "0.6"))]), says="(a) 122 and 0.61. (c) 108.7, 66.3, 20.2, 4.1, 0.6. (d) One such year is what chance would do anyway.")
    one, half = _events(1, 6), _events(0.5, 1)
    exact = _some_of(1000, 0.001, 6)
    a(7, _all([(one[0], "0.368"), (1 - 2 * one[0], "0.264"), (1 - sum(one[:5]), "0.00366"), (1000 * (1 - sum(one[:5])), "3.7"), (1000 * (1 - sum(one)), "0.08"), (half[0], "0.607"), (half[1], "0.303"), (1 - sum(half), "0.090"), (2000 * half[1], "607"), (2000 * (1 - sum(half)), "180"), (1000 - 2000 * half[1], "393")]) and all(abs(x - y) < 0.0003 for x, y in zip(exact, one)), says="(b) 0.368 and 0.368. (c) 0.264. (d) 3.7 and 0.08. (e) 0.607 and 0.090.")
    a(8, _all([(0.99**300, "0.049"), (0.05 ** (1 / 300), "0.99006"), (1 - 0.05 ** (1 / 300), "0.0099"), (math.log(20), "2.996")]), says="(a) 0.049. (b) 0.0099. (c) Because ln 20 is nearly 3. (d) Up to 10,000 people could be hit.")
    keys, rare = _some_of(6, 0.1), _events(0.6, 2)
    a(9, _all([(keys[0], "0.5314"), (keys[1], "0.3543"), (keys[2], "0.0984"), (1 - sum(keys[:3]), "0.0159"), (0.98415**52, "0.436"), (1 - 0.98415**52, "0.56"), (sum(rare), "0.9769"), (1 - sum(rare), "0.0231")]) and close(sum(keys[:3]), 0.98415, rel=1e-9), says="(b) 0.016. (c) 0.56. (d) 0.023, because the Poisson distribution has no end.")
    many = 1 - sum(one[:5])
    a(10, _all([(many, "0.0037"), (10000 * many, "36.6"), (36.6 / math.log(10), "15.9")]) and 1e-17 < (1 - many) ** 10000 < 2e-16, says="(a) 0.0037. (b) About 37. (c) Practically 0. (d) A reason that does not come from the same count.")
    third = lambda n: math.comb(n - 1, 2) * 0.2**3 * 0.8 ** (n - 3)
    blood = _some_of(10, 0.2)
    a(11, _all([(third(10), "0.0604"), (blood[0], "0.1074"), (blood[1], "0.2684"), (blood[2], "0.3020"), (sum(blood[:3]), "0.6778"), (1 - sum(blood[:3]), "0.322")]) and close(sum(third(n) for n in range(3, 11)), 1 - sum(blood[:3]), rel=1e-9), says="(b) 0.060. (c) 0.32.")
    guests = _events(10, 90)
    both = lambda k, m: guests[k + m] * math.comb(k + m, k) * 0.3**k * 0.7**m
    a(12, all(close(both(k, m), _events(3, k)[k] * _events(7, m)[m], rel=1e-9) for k in range(6) for m in range(12)), says="(b) λp = 3. (d) Nothing. (e) Binomial, and no.")
    a(13, close(0.8**5, 0.32768) and close(0.64 * 0.512, 0.32768) and 0.999 > 0.84, says="(b) Only the geometric ones. (c) No. (d) People have a memory. Look at the ratio of neighbours.")

    def race(q, z, exact):
        ratio = q / (1 - q)
        weight = (lambda k: math.comb(k + z - 1, k) * (1 - q) ** z * q**k) if exact else (lambda k: _events(z * ratio, k)[k])
        return 1 - sum(weight(k) * (1 - ratio ** (z - k)) for k in range(z + 1))

    a("paper work", close((1 - 9.0**60) / (1 - 9.0**63), (1 / 9) ** 3, rel=1e-9), says=r"r^{-z} = \left(\frac qp\right)^z")
    a("paper count", _all([(math.exp(-2 / 9), "0.80074"), (2 / 9 * math.exp(-2 / 9), "0.17794"), (80 / 81, "0.98765"), (0.80074 * 0.98765, "0.79085"), (0.17794 * 0.88889, "0.15817"), (race(0.1, 2, False), "0.0509779")]) and close(race(0.1, 2, True), 0.056, rel=1e-9) and close(0.81 * 80 / 81, 0.8), says="1 - 0.8 - 0.144 = 0.056")
    low = lambda q, exact, z: race(q, z, exact) < 0.001 <= race(q, z - 1, exact)
    a("paper table", all(low(q, False, x) and low(q, True, y) for q, x, y in ((0.1, 5, 6), (0.2, 11, 13), (0.3, 24, 32), (0.4, 89, 133))) and _all([(100 * race(0.1, 5, False), "0.09"), (100 * race(0.1, 5, True), "0.18"), (100 * race(0.3, 24, True), "0.4")]), says="| 0.30 | 24 | 32 |")


# ----- 14.4 expectation -----


def _mean(pairs):
    """The expected value of a list of (value, probability); the weights must add up to 1."""
    pairs = list(pairs)
    assert abs(sum(float(w) for _, w in pairs) - 1) < 1e-9
    return sum(v * w for v, w in pairs)


def _harmonic(n):
    return sum(F(1, k) for k in range(1, n + 1))


@page(S + "expectation/")
def _(a):
    a("problem", 600 * F(3, 20) == 90 and F(1, 8) * 240 == 30 and 1000 * 90 == 90000 and 125 * 240 == 30000, says="For each customer the shop pays 30.")
    wheel = _mean([(0, F(10, 20)), (2, F(5, 20)), (5, F(4, 20)), (20, F(1, 20))])
    a("step 1", wheel == F(5, 2) and F(500 * 0 + 250 * 2 + 200 * 5 + 50 * 20, 1000) == wheel and 10 * 2.5 + 5 * 0.5 == 4 * 2.5 + 1 * 17.5, says=r"20\cdot\tfrac{1}{20} = 2.50")

    def bus(n, come=0.8, taxi=70):
        return _mean((20 * n - taxi * max(0, k - 8), w) for k, w in enumerate(_some_of(n, come)))

    a("step 2", _all([(bus(8), "160.0"), (bus(9), "170.6"), (bus(10), "166.2"), (bus(11), "148.2"), (180 - bus(9), "9.4"), (200 - bus(10), "33.8"), (220 - bus(11), "71.8")]) and all(bus(9) > bus(n) for n in (8, 10, 11, 12, 13)) and rounds_to(70 * (0.2684 + 2 * 0.1074), "33.8"), says="*Nine tickets are best.*")
    a("step 2 visual", max(range(8, 19), key=lambda n: bus(n, taxi=30)) == 11 and max(range(8, 19), key=lambda n: bus(n, taxi=200)) == 8 and max(range(8, 19), key=lambda n: bus(n, come=0.95)) == 8, says="Then make the taxi cheaper, 30")
    dice = _mean((i + j, F(1, 36)) for i, j in PAIRS)
    a("step 3", dice == 7 == _mean((2 * i, F(1, 6)) for i in range(1, 7)) == _mean((i + (7 - i), F(1, 6)) for i in range(1, 7)), says="Glue them so that they always add up to 7, and it is again 7.")
    own = lambda n: _mean((sum(x == i for i, x in enumerate(o)), F(1, math.factorial(n))) for o in itertools.permutations(range(n)))
    a("step 4", [own(n) for n in range(1, 7)] == [1] * 6 and close(_mean(enumerate(_some_of(13, 0.3))), 13 * 0.3), says="n tries, each with p, so E(X) = np.")
    a("step 5", close(sum(k * 0.2 * 0.8 ** (k - 1) for k in range(1, 400)), 5) and rounds_to(0.8**5, "0.33") and rounds_to(6 * _harmonic(6), "14.7"), says="14.7 throws")
    a("proof tail", close(sum(0.8**k for k in range(400)), 5) and close(sum(k * w for k, w in enumerate((0.36, 0.26, 0.18, 0.12, 0.08), 1)), 1 + 0.64 + 0.38 + 0.2 + 0.08), says=r"= \tfrac1p")
    a("proof product", _mean((i * i, F(1, 6)) for i in range(1, 7)) == F(91, 6) and rounds_to(91 / 6, "15.2") and 3.5 * 3.5 == 12.25 and _mean((i * j, F(1, 36)) for i, j in PAIRS) == F(49, 4), says="E(X · X) = 91/6 = 15.2")
    a("proof poisson", all(close(sum(k * w for k, w in enumerate(_events(m, 80))), m) for m in (0.5, 3, 12)), says=r"\lambda\sum\tfrac{\lambda^{k-1}}{(k-1)!}")

    parts = {"pump": (F(1, 2), 60), "thermostat": (F(3, 10), 15), "valve": (F(1, 5), 5)}

    def search(order):
        left, total = F(1), F(0)
        for name in order:
            total += left * parts[name][1]
            left -= parts[name][0]
        return total

    times = {o: search(o) for o in itertools.permutations(parts)}
    a("ex1", times[("pump", "thermostat", "valve")] == F(137, 2) and times[("valve", "thermostat", "pump")] == 47 == min(times.values()) and sorted(float(t) for t in times.values()) == [47, 48.5, 57.5, 58, 67, 68.5], says="67, 58, 48.5 and 57.5 minutes")
    pair = F(16, 20) * F(15, 19)
    few = F(10, 20) * F(9, 19)
    a("ex2", _all([(pair, "0.632"), (10 * pair, "6.32"), (20 * pair, "12.63"), (16 - 20 * pair, "3.37"), (few, "0.237"), (10 * few, "2.37")]) and pair == F(math.comb(18, 4), math.comb(20, 4)), says="So 6.32 pairs.")
    lose = (19 / 37) ** 10
    staked = _mean([(2**k - 1, (19 / 37) ** (k - 1) * 18 / 37) for k in range(1, 11)] + [(1023, lose)])
    a("ex3", sum(2**k for k in range(10)) == 1023 and _all([(lose, "0.0013"), (lose, "0.001275"), (1023 * 0.001275, "1.3043"), (0.9987 - 1.3043, "-0.31"), (1 - lose - 1023 * lose, "-0.306"), (staked, "11.31"), (11.31 / 37, "0.306")]) and close(staked / 37, 1023 * lose - (1 - lose)), says="11.31/37 = 0.306")

    a(1, _mean([(100, F(1, 200)), (20, F(5, 200)), (5, F(20, 200)), (0, F(174, 200))]) == F(3, 2) and 200 + 5 * 20 + 20 * 5 == 400 and 400 - 300 == 100, says="(a) 1.50. (b) 200. (c) 3.00, no. (d) You lose 100.")
    high, low = _mean((max(o), F(1, 36)) for o in PAIRS), _mean((min(o), F(1, 36)) for o in PAIRS)
    three = _mean((min(o), F(1, 216)) for o in itertools.product(range(1, 7), repeat=3))
    a(2, 10 * 3.5 == 35 and 2 * 3.5 + 3 == 10 and high == F(161, 36) and low == F(91, 36) and three == F(441, 216) and _all([(high, "4.47"), (low, "2.53"), (three, "2.04")]), says="(a) 35. (b) 10. (c) 4.47. (d) 2.53. (e) 2.04.")
    a(3, (60 + 30) / 2 == 45 and rounds_to(60 / 45, "1.33") and _mean([(1, 0.5), (2, 0.5)]) == 1.5, says="(a) 45. (c) 1.5 hours. (d) On half of the days.")
    a(4, 1 / 0.25 == 4 and 0.75 / 0.25 == 3 and 4 * 4 == 16 and close(20 * 0.25 - 20 * 0.1, 3) and 0.25 * 0.75 == 0.1875 and rounds_to(0.25 * 0.75**2, "0.1406"), says="(a) 4. (b) 3. (c) 16. (d) 4. (e) 3.")
    a(5, _mean([(1000, F(1, 100)), (0, F(99, 100))]) == 10 and high - low == F(70, 36) == F(1 * 10 + 2 * 8 + 3 * 6 + 4 * 4 + 5 * 2, 36), says="True: (b), (e). False: (a), (c), (d), (f).")
    ask = {3: F(10, 100), 4: F(20, 100), 5: F(30, 100), 6: F(25, 100), 7: F(15, 100)}
    gain = lambda n, late=0: _mean((4 * min(n, d) + late * max(0, n - d) - F(3, 2) * n, w) for d, w in ask.items())
    a(6, _mean(ask.items()) == F(515, 100) and max(range(1, 9), key=gain) == 6 and gain(5) == F(109, 10) and gain(6) == 11 and max(range(1, 9), key=lambda n: gain(n, 1)) == 6 and 0.15 < 1 / 6 and F(3, 2) / 4 == F(3, 8), says="(a) 5.15. (b) Yes, by 0.10. (c) 6. (d) P(demand ≥ this number) > cost/price. (e) Still 6.")
    a(7, _all([(20 / 0.9, "22.2"), (0.9**20, "0.12158"), (1 / 0.12158, "8.2"), (20 / 0.12158, "164.5"), (20 / 0.9**20, "164.5"), (100 / 0.9, "111"), (0.9**100, "0.0000266"), (0.9**-100, "37649"), (100 * 0.9**-100 / 1e6, "3.8")]), says="(a) 22.2. (b) 164.5. (c) 111 against 3.8 million. (d) Save often.")
    pairs = lambda n: F(n * (n - 1), 2)
    a(8, pairs(28) == 378 and rounds_to(378 / 365, "1.04") and pairs(27) == 351 < 365 and pairs(23) == 253 and rounds_to(253 / 365, "0.693") and rounds_to(math.exp(-0.693), "0.50") and 1 - math.perm(365, 23) / 365**23 > 0.5, says="(a) 1.04. (b) 28. (d) More.")
    half = 20 * sum(F(1, k) for k in range(11, 21))
    a(9, _all([(_harmonic(20), "3.5977"), (20 * _harmonic(20), "72"), (half, "13.4"), (20 * _harmonic(10), "59"), (0.95**20, "0.358"), (20 * (1 - 0.95**20), "12.8")]), says="(a) 72. (b) 13.4. (c) In turn. (d) 12.8.")
    lift = lambda n: 8 * (1 - (7 / 8) ** n)
    a(10, _all([((7 / 8) ** 10, "0.263"), (lift(10), "5.9"), ((7 / 8) ** 5, "0.5129"), (lift(5), "3.9"), ((7 / 8) ** 20, "0.0692"), (lift(20), "7.4")]) and lift(1) == 1, says="(a) 5.9. (b) 3.9 and 7.4. (d) Fewer.")

    def wait(pattern):
        """The average number of throws until the pattern comes, by the tails."""
        alive, total = {"": F(1)}, F(0)
        for _ in range(300):
            total += sum(alive.values())
            later = {}
            for past, w in alive.items():
                for side in "HT":
                    now = (past + side)[-2:]
                    if now != pattern:
                        later[now] = later.get(now, 0) + w / 2
            alive = later
        return total

    a(11, close(wait("HT"), 4) and close(wait("HH"), 6) and 100 / 4 == 25 and F(1, 4) + F(1, 8) == F(3, 8), says="(a) 4. (b) 6. (c) What a failure leaves behind is different. (d) 25 each.")
    bank = lambda top: sum(F(min(2**k, top), 2**k) for k in range(1, 80)) + F(top, 2**79)
    a(12, bank(1024) == 11 and bank(2**30) == 31 and bank(4) == 3 and sum(F(1, 2**k) for k in range(7, 60)) + F(1, 2**59) == F(1, 64), says="(a) Endless. (b) No, 1/64. (c) 11. (d) 31.")
    stand = {0: F(1)}
    seen = []
    for n in range(1, 13):
        later = {}
        for c, w in stand.items():
            up = F(1, 2**c)
            later[c + 1] = later.get(c + 1, 0) + w * up
            later[c] = later.get(c, 0) + w * (1 - up)
        stand = {c: w for c, w in later.items() if w}
        seen.append(dict(stand))
    a(13, seen[2] == {1: F(1, 4), 2: F(5, 8), 3: F(1, 8)} and all(_mean((2**c, w) for c, w in s.items()) == n + 1 for n, s in enumerate(seen, 1)) and rounds_to(math.log2(1e6), "20"), says="(a) 1, then 1, 2 or 3 with ¼, ⅝, ⅛. (b) By 1. (d) About 20, and up to $$2^{255}$$. (e) How much it scatters.")

    climb = lambda p, k: k / p
    a("paper work", close(sum(0.5**k for k in range(80)), 2) and rounds_to(1 / 0.75, "1.33") and all(close(climb(p, k), 1 + p * climb(p, k - 1) + (1 - p) * climb(p, k)) for p in (0.5, 0.25) for k in range(1, 9)), says=r"C(k) = \frac1p + C(k-1) = \frac kp")
    highest = lambda n, p: sum(1 - (1 - p**k) ** n for k in range(200))
    a("paper highest", all(highest(n, p) <= math.log(n) / math.log(1 / p) + 1 / (1 - p) for n in (1, 2, 3, 10, 77, 1000, 65536) for p in (0.5, 0.25, 0.9)), says="Together that is L.")
    bound = lambda n, p: math.log(n) / math.log(1 / p) / p + 1 / (1 - p)
    a("paper bound", close(bound(65536, 0.5), 34) and rounds_to(bound(65536, 0.25), "33.3") and 4**8 == 65536 == 2**16, says="For p = ¼ it is L = 8, and at most 33.3 hops.")
    passed = lambda m, p: sum((1 - p) * p**k * (1 - p ** (k + 1)) ** m for k in range(100))
    far = lambda n, p: sum(passed(m, p) for m in range(n)) + highest(n, p) - 1
    some = lambda n, p: sum((n - 1 - m) * passed(m, p) for m in range(n - 1)) / n + highest(n, p) - 1
    a("paper gap", _all([(bound(1000, 0.5) - far(1000, 0.5), "1.3"), (bound(1000, 0.25) - far(1000, 0.25), "1.7"), (bound(1000, 0.5) - some(1000, 0.5), "2.8"), (bound(1000, 0.25) - some(1000, 0.25), "3.8")]), says="the difference is 2.8 and 3.8")

    def path(heights):
        """Hops from the start to the place in front of the goal, walked backwards."""
        top, steps = 1, 0
        for h in reversed(heights):
            if h >= top:
                steps, top = steps + 1 + h - top, h
        return steps

    small = lambda n, p: sum(math.prod((1 - p) * p ** (h - 1) for h in o) * path(o) for o in itertools.product(range(1, 15), repeat=n))
    a("paper figure", path([1, 2, 1, 3, 1, 1, 2, 1, 1, 2]) == 5 and close(small(3, 0.25), far(3, 0.25), rel=1e-6), says="After five hops it stands right in front of the goal.")


# ----- 14.5 variance and covariance -----


def _var(pairs):
    """The variance of a list of (value, probability)."""
    pairs = list(pairs)
    return _mean((v * v, w) for v, w in pairs) - _mean(pairs) ** 2


def _cov(table):
    """The covariance of a list of (x, y, probability)."""
    table = list(table)
    return _mean((x * y, w) for x, y, w in table) - _mean((x, w) for x, _, w in table) * _mean((y, w) for _, y, w in table)


@page(S + "variance-and-covariance/")
def _(a):
    root = math.sqrt
    sure = math.erf(1 / (root(500) * 0.02) / root(2))
    a("problem", 500 * 0.02 == 10 and 500 * 2 == 1000 and 0.95 < sure < 0.99 and rounds_to(root(500) * 0.02, "0.45") and rounds_to(root(500), "22.4"), says="In nineteen of them there are exactly 500 screws")
    third = F(1, 3)
    good, bad = [(490, third), (500, third), (510, third)], [(440, third), (500, third), (560, third)]
    a("step 1", _all([(_var(good), "66.7"), (_var(bad), "2400"), (root(_var(good)), "8.2"), (root(_var(bad)), "49"), (20 / 3, "6.7"), (120 / 3, "40")]), says="8.2 grams and 49 grams")
    die = [(k, F(1, 6)) for k in range(1, 7)]
    a("step 2", _var(die) == F(35, 12) and rounds_to(35 / 12, "2.92") and rounds_to(root(35 / 12), "1.71") and _var((3 * v + 5, w) for v, w in die) == 9 * _var(die), says="91/6 − 12.25 = 2.92")
    a("step 3", _var((i + j, F(1, 36)) for i, j in PAIRS) == F(35, 6) and _var((2 * v, w) for v, w in die) == F(35, 3) and _var((v + 7 - v, w) for v, w in die) == 0 and _all([(35 / 6, "5.83"), (35 / 3, "11.67")]), says="The variance is 4 · 2.917 = 11.67.")
    a("step 4", all(close(_var(enumerate(_some_of(n, p))), n * p * (1 - p)) for n, p in ((100, 0.5), (13, 0.2))) and root(25) == 5, says="with a standard deviation of √25 = 5")
    common = lambda n, r: root((1 - r) / n + r)
    a("step 5", _all([(0.02 / root(10), "0.00632"), (500 * 0.00632, "3.2")]) and 0.99 / 1e6 + 0.01 >= 1 / 100 and common(25, 0) == 0.2 and common(100, 0) == 0.1, says="500 · 0.00632 = 3.2 grams")
    table = [[1, 0.3, 0.3], [0.3, 1, 0.3], [0.3, 0.3, 1]]
    a("step 5 formula", close(sum(map(sum, table)) / 9, (1 - 0.3) / 3 + 0.3), says=r"\sigma^2\Bigl(\frac{1-\rho}{n} + \rho\Bigr)")
    square = [(x, x * x, third) for x in (-1, 0, 1)]
    a("proof other way", _cov(square) == 0 and _var((x + y, w) for x, y, w in square) == F(8, 9), says="The covariance is 0, although Y is *completely* fixed by X.")
    a("proof sides", [root(9 + 16 + 24 * r) for r in (1, 0, -1)] == [7, 5, 1], says="At a right angle it is 5.")

    off = lambda m: 0.5 * 0.02 * root(500 + 250000 / m)
    a("ex1", close(off(125), 0.5) and off(124) > 0.5 and _all([(off(10), "1.6"), (off(50), "0.74"), (off(500), "0.32"), (0.01 * root(500), "0.22"), (root(9 + 0.25), "3.04")]) and close(1 / 0.0004, 2500), says=r"m \ge 125")
    mix = lambda w, r: 36 * w * w + 9 * (1 - w) ** 2 + 36 * r * w * (1 - w)
    best = lambda r: min((mix(k / 7000, r), k / 7000) for k in range(7001))
    a("ex2", close(best(-0.5)[1], 2 / 7) and _all([(best(-0.5)[0], "3.86"), (root(best(-0.5)[0]), "1.96"), (2 / 7, "0.29"), (9 - 36**2 / 252, "3.86")]) and best(0.5)[1] == 0 and all(close(mix(w, -0.5), 63 * w * w - 36 * w + 9) and close(mix(w, 0.5), 27 * w * w + 9) for w in (0, 0.3, 1)) and best(0.49)[1] > 0 and best(0.51)[1] == 0, says="Then V = 9 − 36²/252 = 3.86, and σ = 1.96.")
    a("ex3", _all([(root(72), "8.5"), (root(72 / 10), "2.7"), (0.99 * 36, "35.64"), (72 - 71.28, "0.72"), (root(0.72), "0.85"), (root(0.072), "0.27")]) and 1.7 < 0.5 / 0.27 < 2, says="the variance of the difference is 72 − 71.28 = 0.72")

    train = [(28, F(1, 4)), (30, F(1, 2)), (32, F(1, 4))]
    car = [(20, F(6, 10)), (45, F(4, 10))]
    a(1, _mean(train) == _mean(car) == 30 and _var(train) == 2 and _var(car) == 150 and _all([(root(2), "1.4"), (root(150), "12.2")]), says="(a) 30 and 30. (b), (c) 2 and 150. (d) The train.")
    a(2, close(20 * 1.8 + 32, 68) and close(3 * 1.8, 5.4) and close(5.4**2, 29.16) and 20**2 + 3**2 == 409 and 3 / root(4) == 1.5 and rounds_to(root(18), "4.24"), says="(a) 68, 5.4, 29.16. (b) 409. (c) 1.5. (d) 4.24. (e) 12 against 6.")
    cafe = [(1, 0, F(3, 10)), (1, 1, F(2, 10)), (2, 0, F(1, 10)), (2, 1, F(4, 10))]
    a(3, _mean((x, w) for x, _, w in cafe) == F(3, 2) and _mean((y, w) for _, y, w in cafe) == F(6, 10) and _cov(cafe) == F(1, 10) and rounds_to(0.1 / root(0.06), "0.41") and _var((x + y, w) for x, y, w in cafe) == F(69, 100) and _var((3 * x + 4 * y, w) for x, y, w in cafe) == F(849, 100) and _all([(root(8.49), "2.91"), (root(6.09), "2.47")]), says="(a) 1.5, 0.6, 1.0. (b) 0.1 and 0.41. (c) 0.69. (e) 2.91.")
    a(4, _all([(root(1000 / 12), "9.1"), (root(1 / 12), "0.29")]) and 120000 / 12 == 100**2 and close(sum(((k + 0.5) / 1000 - 0.5) ** 2 for k in range(1000)) / 1000, 1 / 12, rel=1e-5), says="(a) 1/12. (b) 9.1 cents. (c) 120,000. (d) About 5 dollars too much.")
    a(5, _var((x, w) for x, _, w in square) == F(2, 3) and _var((y, w) for _, y, w in square) == F(2, 9) and F(8, 9) == F(2, 3) + F(2, 9), says="True: (b), (e). False: (a), (c), (d), (f).")
    pair = lambda w: 9 * w * w + 36 * (1 - w) ** 2
    a(6, _all([(root(pair(0.5)), "3.35"), (0.8 * 1842 + 0.2 * 1848, "1843.2"), (pair(0.8), "7.2"), (root(pair(0.8)), "2.68"), (root(7.2 + 16), "4.82"), (root(45), "6.7")]) and min((pair(k / 1000), k) for k in range(1001))[1] == 800 and F(1, 9) + F(1, 36) == F(5, 36), says="(a) 3.35. (b) w = 0.8, 1,843.2 ± 2.68. (d) 4.82. (e) No.")
    a(7, _all([(100 * root(0.25 / 1000), "1.6"), (100 * root(0.25 * 2.8 / 1000), "2.6"), (1000 / 2.8, "357"), (100 * root(0.25 / 250), "3.2")]) and close((4 + 12 * 0.6) / 4, 2.8) and 357 - 250 == 107, says="(a) 1.6 points. (b) 2.8 times. (c) 2.6 points. (d) 357. (e) 3.2 points.")
    gaps = [(2, F(1, 2)), (18, F(1, 2))]
    a(8, _mean((t * t, w) for t, w in gaps) / (2 * _mean(gaps)) == F(82, 10) and _var(gaps) == 64 and close(5 * (1 + 64 / 100), 8.2) and (10 * 10 + 90 * 90) / 100 == 82, says="(a) 0.9. (b) 8.2 minutes. (d) 5. (e) 50 and 82.")
    storm = 5000 * root(10000 * (1 + 9999 * 0.01))
    a(9, root(10000) * 5000 == 500000 and _all([(1 + 99.99, "101"), (storm / 1e6, "5.0"), (10000 / 101, "99"), (5000 * common(10000, 0.01), "502")]) and storm / 500000 > 10, says="(a) 1 million ± 500,000. (b) 100 ± 50. (c) 5.0 million. (d) 99. (e) Spread over regions.")
    skill = lambda n: 64 / (64 + 36 / n)
    a(10, root(100) == 10 and _all([(skill(2), "0.78"), (64 / 9, "7.11"), (36 / 7.11, "5.06"), (skill(6), "0.914"), (skill(5), "0.899")]) and skill(5) < 0.9 < skill(6), says="(a) 10. (b) 0.64. (c) 0.78. (d) 6.")

    def small(n, b):
        """Average and variance of the estimate of a counter with the base b after n events."""
        stand = {0: 1.0}
        for _ in range(n):
            later = {}
            for c, w in stand.items():
                later[c + 1] = later.get(c + 1, 0) + w * b**-c
                later[c] = later.get(c, 0) + w * (1 - b**-c)
            stand = later
        guess = [((b**c - 1) / (b - 1), w) for c, w in stand.items()]
        return _mean(guess), _var(guess)

    a(11, all(close(small(n, 2)[0], n) and close(small(n, 2)[1], n * (n - 1) / 2, rel=1e-6, abs_=1e-9) for n in (1, 2, 3, 40)) and close(small(60, 1.02)[0], 60) and close(small(60, 1.02)[1], 0.02 * 60 * 59 / 2, rel=1e-6) and _all([(root(499500), "707"), (math.log(20001) / math.log(1.02), "500")]) and close(root(0.02 / 2), 0.1) and 2**9 > 501 and 49 < 0.707**2 * 100 < 50, says="(a) By 3Y. (c) 71 per cent. (d) 50. (e) b = 1.02, up to about 500.")
    half = _mean((F((i - j) ** 2, 2), F(1, 36)) for i, j in PAIRS)
    three = lambda o: sum((x - F(sum(o), 3)) ** 2 for x in o)
    a(12, half == F(35, 12) == F(105, 36) and _mean((three(o), F(1, 216)) for o in itertools.product(range(1, 7), repeat=3)) == 2 * F(35, 12) and 0.10 < 1 - root(0.8) < 0.11 and 0.004 < 1 - root(0.99) < 0.006, says="(a) σ². (c) (n − 1)σ², so divide by n − 1. (e) For small n.")
    fixed = lambda n: [(sum(x == i for i, x in enumerate(o)), F(1, math.factorial(n))) for o in itertools.permutations(range(n))]
    a(13, all(_mean(fixed(n)) == 1 == _var(fixed(n)) for n in (2, 3, 5, 6)) and all(F(1, n * (n - 1)) - F(1, n * n) == F(1, n * n * (n - 1)) for n in (2, 5, 9)) and close(_var(enumerate(_events(1, 60))), 1) and 3 + 6 * F(-1, 2) == 0, says="(a) 1/n − 1/n². (b) 1/(n(n − 1)), covariance 1/(n²(n − 1)). (c) 1. (d) Poisson with λ = 1. (e) −1/(n − 1).")

    a("paper factor", all(rounds_to(root(2 / (9 * d)), s) for d, s in ((64, "0.059"), (128, "0.042"), (256, "0.029"), (512, "0.021"))) and rounds_to(2 / 576, "0.003472"), says="0.059, the value in the paper")
    a("paper left", 2**11 == 2048 and 2**15 == 32768 and 16500 < 5.9 * 4.2**2 * 2.9**2 * 2.1**4 < 17500, says="5.9 · 4.2² · 2.9² · 2.1⁴ = 17,000")
    toy = [(w, x, F(1, 6)) for w in (-1, 1) for x in (0, 1, 3)]
    a("paper product", _var((w * x, q) for w, x, q in toy) == 1 * F(10, 3) and _var((x, F(1, 3)) for x in (0, 1, 3)) != F(10, 3), says="Var(wx) = Var(w) · E(x²)")


# ----- 14.6 continuous distributions -----


def _area(fn, a, b, n=20000):
    """The integral by the middle rule."""
    h = (b - a) / n
    return h * sum(fn(a + (i + 0.5) * h) for i in range(n))


def _fade(t):
    return math.exp(-t)


@page(S + "continuous-distributions/")
def _(a):
    root, ln = math.sqrt, math.log
    a("problem", rounds_to(_fade(2 / 3), "0.51") and rounds_to(30 * ln(2), "21"), says="*About every second time you can eat your soup in peace.*")
    a("step 2", 2 * 0.5 == 1 and close(_area(lambda x: 10, 0, 0.1), 1), says="then f = 10 per metre")
    a("step 3", _all([(5 / root(12), "1.44"), (5 / root(12) / 10, "0.14")]) and close(_area(lambda x: (x - 6) ** 2 / 12, 0, 12), 12, rel=1e-6), says="σ = 5/√12 = 1.44, and the mean of a hundred has 1.44/√100 = 0.14")
    lam = 1 / 30
    dens = lambda t: lam * _fade(lam * t)
    mean = _area(lambda t: t * dens(t), 0, 1500)
    square = _area(lambda t: t * t * dens(t), 0, 1500)
    a("step 4", close(mean, 30, rel=1e-5) and close(square, 1800, rel=1e-5) and close(root(square - mean**2), 30, rel=1e-4) and close(_fade(lam * 60) / _fade(lam * 40), _fade(lam * 20)), says="No. It is as at the beginning.")
    a("step 5", _all([(2 * _left(1) - 1, "0.68"), (2 * _left(2) - 1, "0.95"), (2 * _left(3) - 1, "0.997"), (2 * _left(1.96) - 1, "0.950"), (1 - _fade(2), "0.86")]), says="86 per cent lie within one σ")
    a("visual", close((_fade(40 / 30) - _fade(2)) / _fade(40 / 30), 1 - _fade(2 / 3)) and close(_fade(40 / 30) - _fade(2), 0.128, abs_=1e-3), says="Then from 40 to 60.")
    a("proof scale", close(_area(lambda y: 1 / (2 * root(y)), 0.04, 0.49), 0.7 - 0.2, rel=1e-4), says=r"\frac{f_X(x)}{g'(x)}")

    ratio = _area(lambda u: min(u, 1 - u) / max(u, 1 - u), 0, 1)
    a("ex1", close(ratio, 2 * ln(2) - 1, rel=1e-5) and rounds_to(2 * (ln(2) - 0.5), "0.386") and close(_area(lambda r: 2 / (1 + r) ** 2, 0, 1), 1) and F(2, 3) / F(4, 3) == F(1, 2) and close(_area(lambda u: min(u, 1 - u), 0, 1), 0.25, rel=1e-6), says=r"\tfrac12\bigr) = 0.386")
    a("ex2", _all([(1 - _fade(0.25), "0.22"), (4 * ln(20), "12.0"), (4 * ln(2), "2.8"), (_fade(2.5), "0.08"), (1 - _fade(1 / 8), "0.12")]) and F(1, 4) + F(1, 6) == F(5, 12), says="So 12/5 = 2.4 minutes on the average.")
    small, large = 0.8 * _fade(4), 0.2 * _fade(0.5)
    part = large / (small + large)
    a("ex3", _all([(0.8 * 0.5 + 0.2 * 4, "1.2"), (_fade(4), "0.0183"), (_fade(0.5), "0.6065"), (small, "0.0147"), (large, "0.1213"), (small + large, "0.1360"), (part, "0.892"), (0.892 * 4 + 0.108 * 0.5, "3.6")]), says="0.1213/0.1360 = 0.892")

    van = lambda t: (6 - t) / 18
    a(1, close(_area(van, 0, 6), 1) and close(_area(van, 0, 2), 5 / 9) and rounds_to(5 / 9, "0.56") and close(_area(lambda t: t * van(t), 0, 6), 2, rel=1e-6) and close(_area(van, 0, 6 - root(18)), 0.5) and rounds_to(6 - root(18), "1.76"), says="(a) 1/18. (b) 0.56. (c) 1 − (6 − t)²/36. (d) 2 hours and 1.76 hours.")
    a(2, _all([(12 / root(12), "3.46")]) and F(4, 12) == F(1, 3) and close(_area(lambda t: (t - 8) / 4, 8, 12), 2), says="(a) ⅓. (b) 6 and 3.46. (c) 2. (e) 1/(12 − t).")
    a(3, _all([(_fade(1), "0.368"), (1 - _fade(0.2), "0.181"), (_fade(1) - _fade(2), "0.233"), (5 * ln(2), "3.47"), (1 - sum(_events(1, 2)), "0.080")]), says="(a) 0.37. (b) 0.18. (c) 0.23. (d) 3.5 hours. (e) 0.08.")
    a(4, _all([(_left(-5 / 3), "0.048"), (_left(-2.326), "0.010"), (1 - _left(1.282), "0.100"), (500 + 2.326 * 3, "507.0"), (505 - 1.96 * 3, "499.1"), (505 + 1.96 * 3, "510.9"), (505 + 1.282 * 3, "508.8"), (2 * 2.326, "4.65")]), says="(a) 4.8 per cent. (b) 507.0. (c) 499.1 to 510.9. (d) 508.8. (e) 4,650 litres.")
    a(5, rounds_to(1 - _fade(1), "0.632") and _area(lambda x: 2, 0, 0.5) > 0.999, says="True: (a), (d), (e). False: (b), (c), (f).")
    alive = lambda t: _fade((t / 4) ** 2)
    a(6, _all([(alive(1), "0.94"), (alive(3), "0.57"), (alive(4) / alive(3), "0.65"), (_area(alive, 0, 60), "3.54"), (2 * root(math.pi), "3.54"), (4 * root(ln(2)), "3.33")]) and close((alive(2) - alive(2.0001)) / 0.0001 / alive(2), 2 / 8, rel=1e-3), says="(a) 0.94, 0.57. (b) 0.65. (c) h = t/8. (d) It can be. With an exponential lifetime never. (e) 3.54 years.")
    a(7, _all([(_fade(1), "0.37"), (1000 * _harmonic(10), "2929")]) and 100000 / 2000 == 50, says="(a) 100 hours. (b) 0.37. (c) 2,929 hours. (d) Every 50 hours.")
    first = [math.log10(1 + 1 / d) for d in range(1, 10)]
    town = [int(str(3.7 * 10 ** (k / 100000))[0]) for k in range(100000)]
    a(8, _all([(first[0], "0.301"), (first[8], "0.046")]) and close(sum(first), 1) and all(abs(town.count(d) / 100000 - first[d - 1]) < 1e-4 for d in range(1, 10)), says="(a) log₁₀ x and 1/(x ln 10). (b) 0.30, 0.046, log₁₀(1 + 1/d). (c) No.")
    rings = [-30 * ln(1 - u) for u in (0.30, 0.72, 0.05)]
    a(9, _all(list(zip(rings, ("10.7", "38.2", "1.5"))) + [(sum(rings[:2]), "48.9"), (sum(rings), "50.4"), (6 - 6 * root(0.5), "1.76")]), says="(a) −30 ln(1 − U) minutes. (b) 10.7, 38.2, 1.5. (c) About 22:10, 22:48, 22:50. (d) No. (e) 6 − 6√(1 − U).")
    a(10, _all([(1 - _fade(0.25), "0.22"), (_fade(0.25), "0.7788"), (2000 * _fade(0.25), "1558"), (2000 * (1 - _fade(2.5)), "1836"), (2000 * (1 - _fade(0.25)), "442")]) and close(_area(lambda x: max(0, x - 500) * _fade(x / 2000) / 2000, 0, 60000, 60000), 2000 * _fade(0.25), rel=1e-4), says="(a) 0.22. (b) 2,000. (c) 1,558. (d) 1,836. (e) No, 442.")
    a(11, close(0.3 ** (1 / 2) * 0.3 ** (1 / 2), 0.3) and close(_fade(1.7 * 0.6) * _fade(1.7 * 0.9), _fade(1.7 * 1.5)), says="(a) $$G(1)^{m/n}$$. (c) It is the only one.")
    coast = lambda x: 0.5 + math.atan(x) / math.pi
    a(12, close(coast(1) - coast(-1), 0.5) and rounds_to(coast(10) - coast(-10), "0.937") and rounds_to(math.atan(10), "1.4711") and close((coast(2.001) - coast(2)) / 0.001, 1 / (math.pi * 5), rel=1e-3), says="(a) 1/(π(1 + x²)). (b) 0.5 and 0.94. (c) It is infinite. (e) The median.")
    third = lambda t: t * t * _fade(t) / 2
    a(13, _all([(_fade(3) * 8.5, "0.42"), (_fade(3), "0.0498")]) and close(_area(third, 3, 60), sum(_events(3, 2)), rel=1e-5) and close(_area(lambda t: t * third(t), 0, 60), 3, rel=1e-5) and close(_area(lambda t: (t - 3) ** 2 * third(t), 0, 60), 3, rel=1e-5), says="(a) At most two customers in the time t. (b) λ³t²$$e^{-\\lambda t}$$/2. (c) 3/λ, 3/λ². (d) 0.42.")

    a("paper rate", _all([(8760 / 1e6, "0.0088"), (1e6 / 8760, "114"), (_fade(5 * 0.0088), "0.957"), (_fade(5 * 0.0301), "0.860")]) and 365 / 301 < 1.25, says="So one million hours mean 8,760/1,000,000 = 0.88 per cent a year.")
    gap = lambda t: _fade(0.049 * t**0.71)
    a("paper gaps", _all([(1 - _fade(1 / 96), "0.010"), (1 - _fade(10 / 96), "0.099"), (1 - gap(1), "0.048"), (10**0.71, "5.13"), (1 - gap(10), "0.222"), ((1 - gap(1)) / (1 - _fade(1 / 96)), "4.6"), ((1 - gap(10)) / (1 - _fade(10 / 96)), "2.2"), (0.049 * 0.71, "0.035")]), says="4.6 times and 2.2 times as much as in (c)")
    long = _area(gap, 0, 6000, 60000)
    a("paper average", _all([(long, "87"), (long / 24, "3.6"), (60 * 0.049 * math.gamma(1 + 1 / 0.71), "4")]), says="Then the average is 87 hours, 3.6 days, and it fits.")


# ----- 14.7 several random variables -----


@page(S + "several-random-variables/")
def _(a):
    root, ln = math.sqrt, math.log
    a("radios", _all([(_fade(1.5), "0.22"), ((1 - _fade(1.5)) ** 2, "0.604"), (1 - 2.5 * _fade(1.5), "0.442"), (1 - (1 - _fade(1.5)) ** 2, "0.40"), (2.5 * _fade(1.5), "0.56")]) and close(_area(lambda x: 0.1 * _fade(x / 10) * (1 - _fade((15 - x) / 10)), 0, 15), 1 - 2.5 * _fade(1.5), rel=1e-6), says="So the link holds with 0.22 for one radio, 0.40 for two that are both on, and 0.56 for one with a spare in the bag.")
    a("visual", 1.5 * _fade(0.5) > 0.9 > 1.6 * _fade(0.6) and 1 - (1 - _fade(0.3)) ** 2 > 0.9 > 1 - (1 - _fade(0.4)) ** 2, says="which trip length gives 90 per cent safety with the spare?")
    a("dice", [sum(1 for i, j in PAIRS if i + j == s) for s in range(2, 13)] == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1], says="1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1")
    a("hundred", rounds_to(1 - 0.99**100, "0.63"), says="= 63 per cent of the cases")
    a("poisson sum", all(close(sum(_events(2, k)[i] * _events(3, k)[k - i] for i in range(k + 1)), _events(5, k)[k]) for k in range(9)), says="*The sum has a Poisson distribution again*")

    a("ex1", close(_area(lambda y: 8 + y, 0, 10), 130) and F(130, 200) == F(13, 20) and close(_area(lambda y: (8 + y) ** 2 / 2, 0, 10) / 130, 5320 / 780, rel=1e-6) and rounds_to(5320 / 780, "6.8") and rounds_to(_area(lambda y: y * (8 + y), 0, 10) / 130, "5.6"), says="So the chance is 130/200 = 0.65.")
    a("ex2", close(_area(lambda t: 3 * t**3, 0, 1), 0.75, rel=1e-6) and close(_area(lambda t: (1 - t) ** 3, 0, 1), 0.25, rel=1e-6) and F(11, 12) * 60 == 55 and close(30 / 3, 10), says="11/12 of an hour are 55 minutes, so n = 11.")
    a("ex3", _all([(root(10), "3.16"), (50 + 1.2816 * root(10), "54"), (10 * 6.2816, "63"), (0.9**10, "0.35"), (_left(1.2816), "0.90")]) and 4 < 13 / root(10) < 4.2, says=r"50 + 1.28\cdot3.16 = 54\text{ days}")

    table = {(1, 0): F(3, 10), (1, 1): F(1, 10), (2, 0): F(2, 10), (2, 1): F(4, 10)}
    rows = {x: sum(w for (i, _), w in table.items() if i == x) for x in (1, 2)}
    a(1, sum(table.values()) == 1 and rows == {1: F(2, 5), 2: F(3, 5)} and rows[1] * F(1, 2) != table[1, 0] and table[1, 1] / rows[1] == F(1, 4) and table[2, 1] / rows[2] == F(2, 3) and rows[1] * F(1, 4) + rows[2] * F(2, 3) == F(1, 2) and table[1, 1] + table[2, 0] == F(3, 10), says="(a) 0.4, 0.6 and 0.5, 0.5. (b) No. (c) ¼, ⅔, 0.5. (d) 0.3, 0.3, 0.4.")
    small = [(i, j) for i in range(1, 5) for j in range(1, 7)]
    a(2, [sum(1 for i, j in small if i + j == s) for s in range(2, 11)] == [1, 2, 3, 4, 4, 4, 3, 2, 1] and sum(1 for i, j in small if i > j) == 6 and sum(1 for i, j in small if max(i, j) == 4) == 7, says="(a) 1, 2, 3, 4, 4, 4, 3, 2, 1 of 24. (b) ¼. (c) 7/24.")
    a(3, close(_area(lambda x: x * (1 - x) + (1 - x) ** 2 / 2, 0, 1), 1 / 3, rel=1e-6) and close(_area(lambda y: 2 * y * y, 0, 1), 2 / 3, rel=1e-6) and close(_area(lambda y: y * (1 + y) / 1.5, 0, 1), 5 / 9, rel=1e-6), says="(b) x + ½. (c) No. (d) ⅓. (e) ⅔ and 5/9.")
    a(4, _all([(_fade(2.5), "0.082"), (_events(5, 4)[4], "0.175"), (_events(3, 4)[4] * _events(2, 0)[0] / _events(5, 4)[4], "0.13"), (625 / 24, "26.04")]), says="(a) 0.082. (b) 0.175. (c) 0.13. (d) 0.6.")
    a(5, _all([(10 * ln(2), "6.9"), (20 * ln(2), "13.9"), (_fade(1.68) * 2.68, "0.50")]), says="True: (c), (d). False: (a), (b), (e).")
    shuttle = lambda t: max(0, min(t, 20, 40) - max(0, t - 10)) / 200
    a(6, close(_area(shuttle, 0, 30), 1, rel=1e-5) and close(shuttle(15), 1 / 20) and close(_area(shuttle, 25, 30), 0.0625, rel=1e-5) and close(_area(shuttle, 28, 30), 0.01, rel=1e-5) and rounds_to(root(500 / 12), "6.5"), says="(a) From 40 to 50, 1/20. (b) 0.0625. (c) 58 minutes. (d) 45 and 6.5. (e) 2 minutes less.")
    play = root(0.02**2 + 0.015**2)
    a(7, close(play, 0.025) and _all([(_left(-2), "0.023"), (_left(-1.6), "0.055"), (_left(-3.09), "0.001"), (3.09 * play, "0.077"), (root(0.000325), "0.018"), (_left(-0.05 / root(0.000325)), "0.003")]) and close(0.0004 + 0.000225 - 0.02 * 0.015, 0.000325), says="(a) 0.023. (b) 0.055. (c) 0.077 mm. (d) Good, 0.003.")
    rare = 1 - 0.9**0.01
    a(8, _all([(1 - 0.99**30, "0.26"), (1 - 0.99**100, "0.63"), (0.9**0.01, "0.99895"), (rare, "0.00105"), (-ln(rare) / 2, "3.4"), (ln(10) / 2, "1.15")]) and 940 < 1 / rare < 955, says="(a) 0.26. (b) 0.63. (c) Once in 950 years. (d) 8.4 m, 1.15 m each time.")
    a(9, 25 * 40 + 144 * 1640 == 237160 and 237160 - 480**2 == 6760 and _all([(root(6760), "82"), (5760 / 6760, "0.85"), (root(1000), "32"), (root(5760), "76")]), says="(a) 12n, 480. (b) 6,760, σ = 82. (c) 85 per cent. (d) Orders in advance.")
    cov = _area(lambda x: x * (1 - x) ** 2, 0, 1) - 1 / 9
    var = _area(lambda x: 2 * x * x * (1 - x), 0, 1) - 1 / 9
    a(10, close(cov, -1 / 36, rel=1e-5) and close(var, 1 / 18, rel=1e-5) and close(cov / var, -0.5, rel=1e-5), says="(a) 2. (b) (1 − x)/2. (c) Only in the offers. (d) −½.")
    a(11, close(_area(lambda x: _fade(x) * _fade(3 * x), 0, 20), 0.25, rel=1e-5) and close(_area(lambda x: _fade(4 * x), 2, 20), 0.25 * _fade(8), rel=1e-4), says="(a) ¼ here. (b) $$\\tfrac14e^{-4t}$$. (c) No, still ¼. (d) Smallest exponential number wins.")
    a(12, _all([(1 - (22.5 / 24) ** 2, "0.121"), (45 * (1 - (22.5 / 24) ** 2), "5.4")]) and rounds_to(45 * 0.121, "5.4") and close(3 / 24, 0.125), says="(b) 0.121. (c) 5.4. (d) No, queues are normal.")
    r, s = 0.3, 1.7
    a(13, close(s * (1 - r) + r * s, s), says="(a) s. (b) $$\\lambda^2se^{-\\lambda s}$$. (c) Yes, evenly spread. (d) Anywhere in the hour.")

    a("paper chances", _all([(1 - 0.99**100, "0.634"), (1 - 0.9999**2000, "0.181"), (1 - 0.999**2000, "0.865"), (0.5**0.01, "0.9931"), (0.99**0.01, "0.9999"), (1 - 0.9999**100, "0.01"), (root(0.001), "0.032")]) and rounds_to(1 / (1 - 0.5**0.01), "145"), says="One in 145 is slower than 40 ms.")
    both = lambda t: 10 ** (-1 - (t - 38) / 29)
    a("paper pair", 38 < 38.5 < 39 and both(38) * both(37) > 0.01 > both(39) * both(38) and both(53) * both(52) < 0.0011 and both(52) * both(51) > 0.001, says="near 53 ms. It is 61.")
    a("paper shared", rounds_to(1 - (1 - 0.1 * 0.01 - 0.9 * 0.0001) ** 100, "0.10"), says="Then (c) gives not one per cent but about ten.")


# ----- 14.8 the normal distribution in one and many dimensions -----


def _far(x, y, rho):
    """The squared distance of (x, y) in a standard bell with the correlation rho."""
    return (x * x - 2 * rho * x * y + y * y) / (1 - rho * rho)


@page(S + "the-normal-distribution-in-one-and-many-dimensions/")
def _(a):
    root, ln = math.sqrt, math.log
    low, high = (173.95 - 175.5) / 6.2, (177.95 - 175.5) / 6.2
    a("one ruler", close(low, -0.25) and rounds_to(high, "0.395") and _all([(_left(low), "0.4013"), (_left(high), "0.6536"), (_left(high) - _left(low), "0.2523"), (4063 * 0.2523, "1025"), (175.5 + 1.645 * 6.2, "185.7")]), says="So the share is 0.2523, and of 4,063 men that is 1,025.")
    a("table", _all([(_left(0.5), "0.691"), (_left(1), "0.841"), (_left(1.28), "0.900"), (_left(1.645), "0.950"), (_left(1.96), "0.975"), (_left(2.33), "0.990"), (_left(3.09), "0.999")]), says="| 1.28 | 0.900 | 3.09 | 0.999 |")
    counted = [1055, 1023, 1253, 1105, 1093, 1113, 1713, 990, 1114, 1008]
    left = [4063 * math.prod(c / 4063 for c in counted[:k]) for k in range(1, 11)]
    a("average man", rounds_to(left[5], "1.6") and rounds_to(left[9], "0.01"), says="After six measures there would be 1.6 men left. In truth there were 12.")
    a("ellipse", _all([(1 - _fade(0.5), "0.39"), (1 - _fade(2), "0.86")]), says="Inside d = 1 lie only 39 per cent, not 68, and inside d = 2 lie 86 per cent, not 95.")
    a("recipe", close(0.6**2 + (1 - 0.6**2), 1), says="Check it: Var(Y) = ρ² + (1 − ρ²) = 1, and Cov(X, Y) = ρ.")

    a("ex1", (10 * 5 + 6 * 5, 6 * 5 + 10 * 5) == (80, 80) and close(50 / 16, 3.125) and close(50 / 4, 12.5) and rounds_to((12.5 - 3.125) / 2, "4.69") and 108 < math.exp(4.6875) < 109.5 and (250 - 300 + 250) / 64 == 3.125 and (250 + 300 + 250) / 64 == 12.5 and rounds_to(root(50), "7.07"), says="for (5, 5): (250 − 300 + 250)/64 = 3.125.")
    a("ex2", _all([(_left(-1.5), "0.0668"), (_left(1 / 6), "0.566"), (_left(11 / 6), "0.967"), (_left(1 / 6) - _left(-1.5), "0.50"), (_left(11 / 6) - _left(1 / 6), "0.40"), (62 + 0.842 * 6, "67.1"), (6 / root(10), "1.90"), (_left(-1.05), "0.147"), (_left(-1 / 3), "0.37"), (6 * root(2), "8.49"), (2 * (1 - _left(1.18)), "0.24"), (53 + 2.05 * 6, "65.3"), (_left(-2.05), "0.02")]), says="S: 6.7 per cent. M: 0.566 − 0.067 = 50 per cent. L: 0.967 − 0.566 = 40 per cent. XL: 3.3 per cent.")
    d = _far(-1.8, 1.2, 0.8)
    a("ex3", close(d, 22.6) and close((1.2 + 1.44) / 0.6, 4.4) and close(1.8**2 + 4.4**2, 22.6) and rounds_to(_fade(d / 2), "0.000012") and 80000 < 1 / _fade(d / 2) < 81500 and rounds_to(_far(1.8, 1.7, 0.8), "3.4") and rounds_to(_fade(1.7139), "0.18") and _all([(_left(-1.8), "0.04"), (1 - _left(1.2), "0.12")]), says="one trip in 80,000")

    a(1, _all([(_left(-1), "0.16"), (2 * _left(1) - 1, "0.68"), (_left(-2), "0.023"), (260 - 1.28 * 40, "209")]), says="(a) 0.16. (b) 0.68. (c) 0.023. (d) 209 minutes.")
    eight = 15 * root(8)
    a(2, _all([(eight, "42.4"), (1 - _left(76 / eight), "0.037"), (624 + 3.09 * eight, "755"), (9.5 / 15, "0.63")]), says="(a) 0.037. (b) 755 kg. (c) Nothing.")
    a(3, 4 * 4 - 9 == 7 and 1 + 7 == 4 + 4 and 1 * 1 - 2 * 2 < 0 and 4 * 9 - 36 == 0 and 4 + 4 - 6 == 2 * 1 and 4 + 4 + 6 == 2 * 7, says="(a) Yes, ρ = 0. (b) Yes, ρ = −¾. (c) No. (d) Yes, ρ = 1, a line.")
    a(4, F(3, 6) == F(1, 2) and 20 + F(3, 4) * 4 == 23 and 9 - F(9, 4) == F(27, 4) and 10 + F(3, 9) * 6 == 12 and 4 - F(9, 9) == 3 and rounds_to(root(6.75), "2.6") and rounds_to(root(3), "1.7"), says="(a) ½. (b) $$\\mathcal N(23, 6.75)$$. (c) $$\\mathcal N(12, 3)$$. (d) 1σ each.")
    a(5, rounds_to(1 - _fade(0.5), "0.393"), says="True: (b), (d). False: (a), (c), (e).")
    a(6, 1600 + 900 - 960 == 1540 and _all([(root(1540), "39.2"), (_left(-80 / root(1540)), "0.021"), (_left(-1.6), "0.055"), (root(3460), "58.8"), (_left(-80 / root(3460)), "0.087"), (30 * root(0.84), "27.5"), (_left(-24 / 27.5), "0.19")]), says="(a) 0.021. (b) 0.055 and 0.087. (c) 104, 0.19.")
    a(7, _all([(20 + 9 / 13 * 6, "24.2"), (9 - 81 / 13, "2.77"), (root(9 - 81 / 13), "1.7"), (314 / 13, "24.2")]), says="(a) (9, 9; 9, 13). (b) 24.2 °C, σ = 1.7. (c) The factor goes to 1 or to 0.")
    a(8, _all([(_fade(2), "0.135"), (root(2 * ln(100)), "3.03"), ((2 * _left(2) - 1) ** 2, "0.91"), (1 - _fade(0.125), "0.12"), (_fade(0.75**2 / 2) - _fade(1.25**2 / 2), "0.30")]), says="(a) 0.135. (b) 0.30 mm. (c) 0.91. (d) In the ring, 0.30 against 0.12.")
    a(9, _all([(_left(-1.65 / 6.2), "0.395"), (_left(2.35 / 6.2), "0.648"), (4063 * 0.253, "1028"), (_left(-1.65 / 7.3), "0.411"), (_left(2.35 / 7.3), "0.626"), (4063 * 0.215, "874"), (_left(-2.65 / 7.3), "0.358"), (4063 * 0.268, "1089"), (_left(3.35 / 7.3), "0.677"), (4063 * 0.266, "1081"), (root(4063 * 0.1875), "28")]) and rounds_to((1093 - 874) / 28, "8"), says="(a) 1,028 and 874. (b) The trunk. (c) 161.95 in place of 162.95, or 167.95 in place of 166.95.")
    mix = (49 + 6.5**2) / 2 + 6.5**2
    a(10, _all([((1 - _left(1)) / 2 + (1 - _left(20 / 6.5)) / 2, "0.080"), (mix, "87.9"), (root(mix), "9.4"), (1 - _left(13.5 / root(mix)), "0.075"), ((1 - _left(17 / 7)) / 2 + (1 - _left(30 / 6.5)) / 2, "0.004"), (1 - _left(23.5 / root(mix)), "0.006")]), says="(a) 0.080. (b) 171.5 and 87.9. (c) 0.075. (d) Yes with a joint bell; the covariance.")
    risk = lambda w: 16 * w * w + 9 * (1 - w) ** 2 - 9.6 * w * (1 - w)
    a(11, close(risk(0.3), 34.6 * 0.09 - 27.6 * 0.3 + 9) and rounds_to(27.6 / 69.2, "0.40") and rounds_to(risk(27.6 / 69.2), "3.5") and rounds_to(root(3.496), "1.9") and rounds_to(13.8 / 34.6, "0.40"), says="(b) w = 0.40, variance 3.5. (c) Against 9.")
    a(12, 32 * 32 * 3 == 3072 and _all([(root(6144), "78"), (root(3072), "55.4"), (78.4 / (2 * 55.4), "0.71")]), says="(a) 3,072 and 6,144. (b) 55.4 ± 0.7. (c) 78, about 90 degrees. (d) Grey, never.")
    walk, back = [[1, 1, 1], [1, 2, 2], [1, 2, 3]], [[2, -1, 0], [-1, 2, -1], [0, -1, 1]]
    a(13, [[sum(walk[i][k] * back[k][j] for k in range(3)) for j in range(3)] for i in range(3)] == [[1, 0, 0], [0, 1, 0], [0, 0, 1]] and close(0.3**2 + 1.7**2, 2 * 0.7**2 + 2), says="(a) (1, 1, 1; 1, 2, 2; 1, 2, 3). (c) Independent, given $$X_2$$. (d) $$\\mathcal N(1,\\tfrac12)$$.")

    beta = [1e-4 + (0.02 - 1e-4) * i / 999 for i in range(1000)]
    kept, value = [], 1
    for b in beta:
        value *= 1 - b
        kept.append(value)
    a("paper schedule", close(sum(beta), 10.05) and rounds_to(kept[-1], "0.00004") and rounds_to(root(kept[-1]), "0.006") and kept[259] < 0.5 < kept[258], says="After 260 steps it is half and half.")
    a("paper slice", _all([(root(0.5) * 0.2 / 0.6, "0.236"), (root(0.8) * 0.5 / 0.6, "0.745"), (0.5 - 0.8 * 0.25 / 0.6, "0.167"), (root(0.5), "0.707"), (root(0.4), "0.632"), (root(0.8) * 0.5, "0.447")]) and close(root(0.5) - root(0.8) * 0.5 / 0.6 * root(0.4), root(0.5) * 0.2 / 0.6), says=r"&= 0.236\,x_0+0.745\,x_t")
    ratio = lambda t: (1 - kept[t - 2]) / (1 - kept[t - 1])
    a("paper scatter", _all([(ratio(2), "0.45"), (ratio(10), "0.85")]) and all(ratio(t) > 0.98 for t in range(100, 1001)), says="it is 0.45 for t = 2, 0.85 for t = 10, and from t = 100 on more than 0.98")
    weight = lambda t: beta[t - 1] / (2 * (1 - beta[t - 1]) * (1 - kept[t - 1]))
    a("paper weight", _all([(weight(1), "0.5"), (weight(500), "0.0055")]) and 88 < weight(1) / weight(500) < 92, says="That is 0.5 at t = 1 and 0.0055 at t = 500, ninety times less.")


# ----- 14.9 tail bounds -----


def _rare_bound(mean, d):
    """Chernoff's promise for a sum of rare switches to reach (1 + d) times its mean."""
    return math.exp(-mean * ((1 + d) * math.log(1 + d) - d))


def _tail_of(n, p, first):
    return sum(math.comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(first, n + 1))


@page(S + "tail-bounds/")
def _(a):
    root, ln, fact = math.sqrt, math.log, math.factorial
    e = math.e
    a("markov", 67 * 120 == 8040 > 8000 >= 66 * 120 and close(8000 / 0.01, 800000), says="67 · 120 = 8,040 litres")
    total = 25 * root(200)
    a("chebyshev", _all([(total, "354"), (8000 + 10 * total, "11536")]), says="8,000 + 10 · 353.6 = 11,536 litres")
    one = 120 * root(100 * ln(100))
    a("hoeffding", rounds_to(one, "2575") and close(2 * one**2 / (200 * 120**2), ln(100)) and 75 < 800000 / (8000 + one) < 76, says=r"120\,\sqrt{100\ln100} = 2{,}575")
    year = 120 * root(100 * ln(36500))
    a("year", 8000 * 36500 == 292000000 and _all([(8000 + root(36500) * total, "75546"), (8000 + year, "11889"), (ln(100), "4.6"), (ln(36500), "10.5"), (100 * (year - one) / (8000 + one), "12")]), says="| Hoeffding | 10,575 | 11,889 |")
    a("bell", _all([(8000 + 2.33 * total, "8824")]), says="8,000 + 2.33 · 354 = 8,824 litres")
    a("cosh", all((math.exp(s) + math.exp(-s)) / 2 <= math.exp(s * s / 2) for s in (0.1, 0.5, 1, 2, 5)) and all(fact(2 * k) >= 2**k * fact(k) for k in range(12)), says=r"$$E(e^{sX})\le e^{s^2/2}$$")
    chord = lambda u, h: -u * h + ln(1 - u + u * math.exp(h))
    a("lemma", all(chord(u, h) <= h * h / 8 + 1e-12 for u in (0.02, 0.2, 0.5, 0.9) for h in (-6, -1, 0.3, 2, 7)), says="L(h) is at most ½ · ¼ · h² = h²/8")

    ask = ln(40) / 0.0032
    a("ex1", close(1 / (4 * 0.0016 * 0.05), 3125) and _all([(ln(40), "3.689"), (ask, "1153"), (ln(800) / 0.0032, "2089")]) and close(20 / (4 * 0.0016 * 0.05), 62500), says=r"\frac{\ln 800}{0.0032} = 2{,}089")
    a("ex2", close(60 / 150, 0.4) and close(90 / 12, 7.5) and _all([(1 / 7.5**2, "0.018"), (2 * 90**2 / (300 * 9), "6"), (_fade(6), "0.0025"), (300 / 7.5**2, "5.3"), (300 * 0.0025, "0.75"), (root(300 * 9 * ln(30000) / 2), "118")]), says="A box for 60 + 118 = 178 books.")
    wide = 500 * 1.5**2 * (1 + 499 * 0.2)
    a("ex3", _all([(9 * root(250 * ln(1000)), "374"), (wide, "113400"), (root(wide), "337"), (1.5 * root(500), "34"), (400 / root(wide), "1.19"), (1 / 1.19**2, "0.71")]) and close(500 * 1.5**2, 1125) and close(1.5 * 500, 750) and 500 * 4 == 2000, says="Chebyshev allows a chance of 1/1.19² = 0.71")

    a(1, close(12 / 60, 0.2) and close(0.3 * 45, 13.5) and rounds_to(7 / 55, "0.127") and close(24 / 40, 0.6), says="(a) 0.2. (b) No. (c) 0.127. (d) Nothing.")
    a(2, 1 - F(1, 4) == F(3, 4) and 1 - F(1, 9) == F(8, 9) and 45 + 30 == 75 and rounds_to(45 + 2.33 * 3, "52"), says="(a) ¾. (b) 8/9. (c) 75 minutes. (d) 52 minutes.")
    a(3, 2 * 100**2 / (400 * 25) == 2 and _all([(_fade(2), "0.135"), (50 * (1.6 * ln(1.6) - 0.6), "7.6"), (_rare_bound(50, 0.6), "0.0005"), (_fade(2 * 900 / 5000), "0.70")]) and close(900 / 1e6, 0.0009), says="Hoeffding for (e): 2 · 30²/5,000 = 0.36, so at most 0.70.")
    a(4, _all([(_tail_of(100, 0.5, 60), "0.028"), (_tail_of(100, 0.5, 75), "0.00000028"), (_fade(2), "0.135"), (_fade(12.5), "0.0000037"), (0.125 / 0.02844, "4.4"), (_fade(2) / 0.02844, "4.8"), (_fade(12.5) / _tail_of(100, 0.5, 75), "13")]) and 69000 < 0.02 / _tail_of(100, 0.5, 75) < 72000, says="(a) 0.125 and 0.135. (b) 0.02 and 0.0000037. (c) 4.4 and 4.8, 70,000 and 13.")
    a(5, _all([(2 * math.log2(1000), "19.9"), (2 * math.log2(1e6), "39.9")]) and 2**-20 <= 1e-6 < 2**-19, says="(a) At most 1/n = 0.001. (b) Nothing. (c) 20 times. (d) 40 times.")
    a(6, close(2 * 60**2 / 1000, 7.2) and _all([(_fade(7.2), "0.00075"), (1.6 * ln(1.6) - 0.6, "0.152"), (_rare_bound(100, 0.6), "0.00000025"), (_rare_bound(100, 0.4), "0.0008"), (1.4 * ln(1.4) - 0.4, "0.0711")]) and _rare_bound(100, 0.4) < 0.001, says="(a) 0.00075. (b) 0.00000025. (c) 140. (d) Gone.")
    a(7, close(0.05 / 10, 0.005) and rounds_to(root(ln(400) / ln(40)), "1.27") and close(0.05 * (F(1, 2) + F(1, 6) + F(1, 12)), 0.0375) and close(sum(0.05 / (k * (k + 1)) for k in range(1, 5000)), 0.05, rel=3e-4), says="(a) At most 0.5. (b) Overlap, never below 0.05. (c) 0.005. (d) 1.27. (e) 0.05/(k(k + 1)).")
    a(8, close(15 / 4, 3.75) and _all([(2 * 4.25**2 / 15, "2.41"), (_fade(2 * 4.25**2 / 15), "0.09"), (_tail_of(15, 0.25, 8), "0.017"), (8 * ln(1e6), "110.5"), (8 * 13.82, "110.6")]) and _fade(111 / 8) < 1e-6 < _fade(110 / 8), says="(c) 0.09. (d) 111.")
    a(9, _all([(root(ln(40) / 20000), "0.0136"), (ln(40000), "10.60"), (root(ln(40000) / 20000), "0.023"), (ln(4e7), "17.5"), (root(ln(4e7) / 20000), "0.030"), (root(10.6 / 3.69), "1.7")]), says="(a) 1.4 points. (c) 2.3 points, at most 10.3 per cent. (d) 3.0 points.")
    a(10, _all([(root(10000 * ln(1000) / 2), "186"), (1.25 * ln(1.25) - 0.25, "0.0289"), (1.28 * ln(1.28) - 0.28, "0.0360"), (3.09 * root(196), "43")]) and 386 * 150 == 57900 and 256 * 150 == 38400 and 243 * 150 == 36450 and _rare_bound(200, 0.28) < 0.001 < _rare_bound(200, 0.25), says="(a) 57,900. (b) 38,400. (c) 36,500. (d) Nothing.")
    a(11, all(close((1 + 1 / k**2) / (k + 1 / k) ** 2, 1 / (1 + k * k)) and all((1 + x * x) / (k + x) ** 2 >= 1 / (1 + k * k) - 1e-12 for x in (0.1, 0.5, 1, 2, 5)) for k in (0.5, 1, 2, 3)), says="(b) 1/(1 + k²). (c) ½.")
    a(12, fact(7) == 5040 < 36500 < fact(8) == 40320 and fact(11) == 39916800 < 10**8 < fact(12) == 479001600 and rounds_to(365 / fact(8), "0.009") and all(math.comb(365, k) / 365**k <= 1 / fact(k) for k in range(1, 12)), says="(b) 8. (c) 12.")
    a(13, _all([(ln(1.2), "0.1823"), (ln(1e10), "23.03"), (23.03 / 0.00885, "2602")]) and all(close(-x / 2 + ln(1 + x) / 2, -(1 + x) * x / (2 * (1 + x)) - ln(1 - x / (1 + x)) / 2) for x in (0.1, 0.2, 1)) and math.comb(10000, 2) == 49995000, says="(d) About 2,600. (e) The length of the vectors.")

    first, second = [0] * 3, [0] * 3
    for amount, i, j in ((9, 1, 2), (4, 2, 3), (2, 1, 3), (1, 3, 1)):
        first[i - 1] += amount
        second[j - 1] += amount
    a("paper table", first == [11, 4, 1] and second == [1, 9, 6] and min(first[0], second[1]) == 9 and min(first[0], second[2]) == 6 and min(first[1], second[2]) == 4 and min(first[2], second[0]) == 1, says="the first row holds 11, 4, 1, and the second row 1, 9, 6")
    a("paper size", math.ceil(e / 0.001) == 2719 and math.ceil(ln(1000)) == 7 and 2719 * 7 == 19033 and _all([(2 / ln(2), "2.885"), (4 / ln(4), "2.885"), (100 * (2.885 / e - 1), "6")]), says="w = 2,719 and d = 7, since ln 1,000 = 6.9. That makes 19,033 counters.")
    a("paper median", 1 / (3 * e) < 1 / 8 and close(2 * (3 / 8) ** 2, 0.28125) and rounds_to(_fade(0.28125 * 7), "0.14") and math.ceil(ln(1000) / 0.28125) == 25, says="To promise 0.001 you would need 25 rows.")


# ----- 14.10 the law of large numbers and the central limit theorem -----


def _above(z):
    return 1 - _left(z)


def _waits_above(n, z):
    """Chance that n waiting times with mean 1 add up to more than n + z sqrt(n)."""
    x = n + z * math.sqrt(n)
    return sum(math.exp(k * math.log(x) - x - math.lgamma(k + 1)) for k in range(n))


@page(S + "the-law-of-large-numbers-and-the-central-limit-theorem/")
def _(a):
    root, ln, pi = math.sqrt, math.log, math.pi
    a("coin table", close(root(100) / 2, 5) and close(root(10**4) / 2, 50) and close(root(10**6) / 2, 500), says="| 10,000 | 50 | 0.005 |")
    a("schools", close(100 / root(25), 20) and close(100 / root(400), 5) and rounds_to(100 * _above(2), "2.3"), says="A large school needs 8σ.")
    wins = 1 - _tail_of(100, 0.6, 56)
    s = root(24)
    a("wins", _all([(s, "4.90"), (4.5 / 4.90, "0.918"), (_left(-4.5 / 4.90), "0.179"), (wins, "0.179"), (_left(-5 / s), "0.154")]), says=r"\Phi(-0.918)=0.179")
    a("waits", _all([(_waits_above(5, 2), "0.041"), (_waits_above(30, 2), "0.032"), (_waits_above(100, 2), "0.028"), (_above(2), "0.023")]), says="0.041 for a sum of 5, 0.032 for 30 and 0.028 for 100")
    a("strong law", all(close(sum(2 * math.exp(-2 * n * d * d) for n in range(m + 1, m + 40000)), 2 * math.exp(-2 * (m + 1) * d * d) / (1 - math.exp(-2 * d * d)), rel=1e-6) for m, d in ((10, 0.1), (100, 0.05))), says="As m grows, this goes to 0.")
    low, high = 0.0, 100.0
    for _ in range(60):
        z = (low + high) / 2
        low, high = (z, high) if _waits_above(400, z) > 0.01 else (low, z)
    a("ex1", rounds_to(200 + 10 * low, "224") and rounds_to(200 + 23.3, "223") and close(200 + 10 * root(1 / 0.01), 300), says="200 + 2.33 · 10 = 223 hours")
    sd = root(240 * 0.35 * 0.65)
    a("ex2", close(240 * 0.35, 84) and _all([(sd, "7.39"), (11.5 / sd, "1.56"), (_above(1.56), "0.06"), (84 + 2.33 * sd, "101.2"), (root(480 * 0.2275), "10.45"), (168 + 2.33 * root(480 * 0.2275), "192.3")]), says="and that gives 192 beds")
    logs = _area(lambda u: ln(u), 0.4, 1) / 0.6
    spread = _area(lambda u: ln(u) ** 2, 0.4, 1) / 0.6 - logs**2
    square = _area(lambda u: u * u, 0.4, 1) / 0.6
    ten = root(10 * spread)
    a("ex3", _all([(logs, "-0.389"), (spread, "0.0671"), (ten, "0.82"), (0.7**10, "0.028"), (root(square**10 - 0.7**20), "0.025"), (math.exp(-5.50), "0.004"), (math.exp(-3.89), "0.020"), (math.exp(-2.28), "0.10"), (_left((ln(0.7**10) - 10 * logs) / ten), "0.65")]), says="65 of 100 pieces are smaller than that")

    a(1, close(0.2 / root(25), 0.04) and close((0.2 / 0.01) ** 2, 400) and close((0.2 / 0.05) ** 2, 16) and 400 - 100 == 300 and 25 * 16 == 400, says="(a) 0.04. (b) 400. (c) 300. (d) 16.")
    a(2, close(root(10**4) / 2, 50) and rounds_to(2 * _left(2) - 1, "0.95") and 10 + 9990 / 2 == 5005, says="(a) 0.95. (b) 5,005, off by 0.0005. (c) True for shares, false for numbers.")
    a(3, (5 / 6) ** 50 < 0.0002 and 1.1 * 0.9 != 1, says="(b) No. This is not a sum. It is nearly always 6.")
    dice = [1.0]
    for _ in range(100):
        new = [0.0] * (len(dice) + 6)
        for i, p in enumerate(dice):
            for k in range(1, 7):
                new[i + k] += p / 6
        dice = new
    sd = root(100 * 35 / 12)
    a(4, _all([(sd, "17.08"), (10.5 / sd, "0.615"), (2 * _left(10.5 / sd) - 1, "0.461"), (10 / 17.08, "0.585"), (_left(0.585), "0.7207"), (2 * 0.7207 - 1, "0.441"), (sum(dice[340:361]), "0.4608")]), says="(a) 350 and 17.1. (b) 0.461. (c) 0.441.")
    a(5, _all([(0.5 / root(15), "0.129"), (0.5 / root(45), "0.075"), (_above(2 / root(3.75)), "0.151"), (_above(5 / root(11.25)), "0.068"), (365 * 0.151, "55"), (365 * 0.068, "25")]) and close(_tail_of(15, 0.5, 10), 0.151, abs_=0.001) and close(_tail_of(45, 0.5, 28), 0.068, abs_=0.001), says="(a) The small one. (b) 0.129 and 0.075. (c) 0.151 and 0.068. (d) 55 and 25.")
    a(6, close(128 / 400, 0.32) and close(0.32 * 10, 3.2) and close(20 / 1.6, 12.5) and rounds_to(200000 / 128, "1563") and math.ceil((4 * 0.16 / 0.05) ** 2) == 164 and rounds_to(0.05 / 0.016, "3.1"), says="(a) 0.32 and 32 grains. (b) 3.2 grains. (c) Passed, 12.5σ. (d) About 1,560 coins. (e) 164.")
    a(7, rounds_to(root(0.02 * 0.98 / 1000), "0.0044") and close(400 * 0.98 / 0.02, 19600) and rounds_to(0.999 / 0.001 / 0.07**2 / 1000, "204") and rounds_to(7 * root(2), "10") and close(19600 * 0.02, 392) and 240 < 1e8 / 408000 < 250, says="(a) ±0.0044. (b) 19,600. (c) 100 million. (d) About 400,000.")
    a(8, 5000 * 0.75 == 3750 and _all([(0.05 * root(5000), "3.5"), (root(3.5**2 + 25**2), "25.2"), (25 / 3750 * 100, "0.7")]) and close(5000 * 5 / root(5000), 5 * root(5000)), says="(a) 3,750 ± 3.5 m. (b) 0.5 cm. (c) 25 m. (d) The common one, 5,000 steps.")
    r = 0.8
    real = sum(r ** abs(i - j) for i in range(90) for j in range(90)) / 90
    a(9, close(1 + 2 * r / (1 - r), 9) and close((1 + r) / (1 - r), 9) and close(real, 9, rel=0.06) and _all([(4 / root(90), "0.42"), (12 / root(90), "1.26"), (2 / 0.4216, "4.7"), (2 / 1.265, "1.6"), (1 / (2 * _above(2 / 1.265)), "9")]), says="(a) 0.42. (b) 9. (c) 1.26, ten days. (d) 4.7σ against 1.6σ.")
    fact = math.factorial
    under = sum((-1) ** k * math.comb(12, k) * (8 - k) ** 12 for k in range(9)) / fact(12)
    a(10, close((4096 - 12) / fact(12), sum((-1) ** k * math.comb(12, k) * (2 - k) ** 12 for k in range(3)) / fact(12)) and fact(12) == 479001600 and _all([(1 - under, "0.0223"), (4084 / fact(12), "0.0000085"), (_above(4), "0.0000317"), (3.17 / 0.85, "3.7")]), says="(b) Yes. (c) 0.0000085. (d) 6. (e) Not for the far ends.")
    a(11, all(close(_area(lambda z, t=t: math.cos(t * z) * math.exp(-z * z / 2) / root(2 * pi), -9, 9), math.exp(-t * t / 2), rel=1e-5) for t in (0.5, 1, 2)) and _all([(math.cos(0.5) ** 4, "0.593"), (math.exp(-0.5), "0.607")]) and close(math.cos(1 / 100) ** 10000, math.exp(-0.5), rel=1e-4), says="(a) cos t. (c) $$e^{-t^2/2}$$. (e) The sum of coins becomes a bell.")
    both = lambda s, x: (1 + x * x) * (1 + (s - x) ** 2)
    a(12, all(close(s * (s * s + 4) / both(s, x), (2 * x + s) / (1 + x * x) + (3 * s - 2 * x) / (1 + (s - x) ** 2)) for s in (0.5, 1, 3) for x in (-2.3, 0.4, 5)) and all(close(_area(lambda x, s=s: 1 / both(s, x), -200, 200, 80000), 2 * pi / (s * s + 4), rel=1e-4) for s in (0, 1, 3)), says="(d) 2/(π(s² + 4)) and 1/(π(1 + u²)). (e) Always the same distribution.")
    a(13, _all([(1 / root(50 * pi), "0.07979"), (math.exp(-2), "0.13534"), (0.07979 * 0.13534, "0.01080"), (math.comb(100, 60) / 2**100, "0.01084"), (math.comb(100, 50) / 2**100, "0.07959"), (100 / 400, "0.25")]) and all(sum(2 * i - 1 for i in range(1, k + 1)) == k * k for k in range(1, 30)), says="(c) $$\\frac1{\\sqrt{\\pi m}}e^{-k^2/m}$$. (d) 0.01080 against 0.01084.")

    turn = lambda c: (root(1 - c * c) + (pi - math.acos(c)) * c) / pi
    looks, c = [], 0.0
    for _ in range(21):
        c = turn(c)
        looks.append(c)
    a("paper e", _all([(looks[0], "0.318"), (looks[1], "0.49"), (looks[4], "0.74"), (looks[19], "0.95")]), says="after five layers it is 0.74, and after twenty 0.95")
    a("paper loudness", close(4 * (1.5 - 0.25), 5) and rounds_to(root(5 / 100), "0.22") and 2**-10 == 1 / 1024, says="For 100 units that is still 0.22.")
    a("paper table", _all([(root(0.977 * 0.023 / 10000), "0.0015"), (0.0015 * root(2), "0.0021"), (0.0028 / 0.0021, "1.3")]), says="it has an error of √(p(1 − p)/10,000)")


# ----- 14.11 estimating parameters -----


def _log_share(p, k, n):
    return k * math.log(p) + (n - k) * math.log(1 - p)


def _top(fn, a, b, n=20000):
    """The place of the largest value of fn on a fine grid."""
    return max((a + (b - a) * i / n for i in range(1, n)), key=fn)


@page(S + "estimating-parameters/")
def _(a):
    root, ln, exp, pi = math.sqrt, math.log, math.exp, math.pi
    seen = [47, 113, 158, 202, 259, 287, 331, 388]
    a("three recipes", rounds_to(sum(seen) / 8, "223.1") and rounds_to(2 * sum(seen) / 8 - 1, "445") and (388 - 8) / 8 == 47.5 and 388 + 47.5 == 435.5 == 388 * 9 / 8 - 1, says="So 388 + 47.5 = 435.5.")
    def spread(n, N=431):
        s = root(n * (N - n) * (N + 1) / ((n + 1) ** 2 * (n + 2)))
        return s, 2 * root((N + 1) * (N - n) / (12 * n)), s * (n + 1) / n
    s = spread(8)
    a("table", 8 * 432 / 9 == 384 and _all([(s[0], "42"), (root(47**2 + s[0] ** 2), "63"), (s[1], "87"), (s[2], "48"), (spread(32)[1], "42"), (spread(32)[2], "13")]) and 47**2 + 42**2 == 3973 and rounds_to(root(3973), "63"), says="| one more gap | 431 | 48 | 48 |")
    a("seeds", _all([(1e6 * 0.2**7 * 0.8**13, "0.7"), (1e6 * 0.35**7 * 0.65**13, "2.4"), (1e6 * 0.5**20, "1.0"), (root(0.35 * 0.65 / 20), "0.11"), (root(0.35 * 0.65 / 200), "0.034")]) and close(_top(lambda p: _log_share(p, 7, 20), 0, 1), 0.35, abs_=1e-4), says="for p = 0.35 it is 0.0000024")
    a("taxi likelihood", all(math.comb(N, 8) < math.comb(N + 1, 8) for N in range(388, 600)), says="The best world is N = 388.")
    rests = [8, 11, 9, 14, 13]
    a("bell", all(sum((x - 11) ** 2 for x in rests) <= sum((x - m) ** 2 for x in rests) for m in (10, 10.9, 11.1, 12)), says="least squares is maximum likelihood")
    a("score", all(close(p * (1 / p) + (1 - p) * (-1 / (1 - p)), 0, abs_=1e-12) and close(p / p**2 + (1 - p) / (1 - p) ** 2, 1 / (p * (1 - p))) for p in (0.1, 0.35, 0.7)), says="I = 1/p + 1/(1 − p) = 1/(p(1 − p))")

    a("ex1", _all([(-ln(0.4) / 10, "0.092"), (root(0.6 * 0.4 / 10), "0.155"), (1 / (10 * 0.4), "0.25"), (0.25 * 0.155, "0.039")]) and close(_top(lambda l: 6 * ln(1 - exp(-10 * l)) - 40 * l, 0.001, 0.4), 0.0916, abs_=1e-4) and rounds_to(1 - exp(-_top(lambda x: -(exp(x) - 1) / x**2, 0.5, 3)), "0.80"), says="So the error is 0.25 · 0.155 = 0.039")
    a("ex2", close(248 / 400, 0.62) and close(2 * 0.62 - 1, 0.24) and _all([(root(0.62 * 0.38 / 400), "0.024"), (2 * root(0.62 * 0.38 / 400), "0.049"), (root(0.24 * 0.76 / 400), "0.021"), (4 * 0.62 * 0.38 / (0.24 * 0.76), "5"), (root(4 * 0.62 * 0.38 / (0.24 * 0.76)), "2.3"), (0.24 / 0.62, "0.39")]), says="By Bayes: 0.24 · 1/0.62 = 0.39.")
    rate = _top(lambda l: 60 * ln(l) - 40 * l - 40 * ln(1 - exp(-l)), 0.2, 3)
    many = lambda N, l, k: N * exp(-l) * l**k / math.factorial(k)
    all_of = 40 / (1 - exp(-rate))
    a("ex3", 26 + 9 + 4 + 1 == 40 and 26 + 18 + 12 + 4 == 60 and _all([(rate, "0.874"), (exp(-0.874), "0.417"), (all_of, "69"), (exp(-1.5), "0.22"), (40 / 0.78, "51"), (many(51, 1.5, 1), "17"), (many(51, 1.5, 2), "13"), (many(51, 1.5, 0), "11"), (0.8 / (1 - exp(-0.8)), "1.453"), (0.9 / (1 - exp(-0.9)), "1.517"), (0.87 / (1 - exp(-0.87)), "1.497"), (0.874 / (1 - exp(-0.874)), "1.500")]) and [round(many(all_of, rate, k)) for k in range(5)] == [29, 25, 11, 3, 1], says="should give 25, 11, 3 and 1 animals")

    a(1, close(3 / 40, 0.075) and _all([((0.1 / 0.075) ** 3, "2.370"), ((0.9 / 0.925) ** 37, "0.363"), (2.370 * 0.363, "0.86"), (1 / 0.86, "1.16"), ((0.2 / 0.075) ** 3, "18.96"), ((0.8 / 0.925) ** 37, "0.00465"), (18.96 * 0.00465, "0.088"), (1 / 0.088, "11"), (root(0.075 * 0.925 / 40), "0.042")]), says="(a) 0.075. (b) 1.16 times. (c) 11 times. (d) 0.1 is possible, 0.2 hardly.")
    a(2, 12 + 19 + 44 + 50 + 230 == 355 and 2 * 71 - 1 == 141 < 230 and 230 + 225 / 5 == 275 == 230 * 6 / 5 - 1, says="(a) 141. (b) It is less than 230. (c) 275. (d) They are no longer allowed.")
    calls = [2, 0, 1, 4, 3, 1, 0, 2, 5, 2]
    a(3, sum(calls) == 20 and len(calls) == 10 and rounds_to(root(1 / 5), "0.45") and rounds_to(52 * exp(-2), "7") and close(_top(lambda l: 20 * ln(l) - 10 * l, 0.5, 5), 2, abs_=1e-3), says="(a) 20 ln λ − 10λ. (b) 2. (c) 0.45. (d) 7.")
    a(4, 36 / 9 == 4 and 25 + 1 == 26 and rounds_to(root(12), "3.5") and close(1 + 12 / 4, 4) and rounds_to(-root(12) / 2, "-1.73"), says="(a) 36, 4, 1, 0. (b) 36, 4, 26, 100. (c) Between 46.5 and 53.5.")
    off = lambda c: 8 / c**2 + (4 / c - 1) ** 2
    a(5, sum((x - 11) ** 2 for x in rests) == 26 and sum(rests) == 55 and 26 / 5 == 5.2 and 26 / 4 == 6.5 and _all([(off(4), "0.50"), (off(5), "0.36"), (off(6), "0.333")]) and close(48 / 6**3, 8 / 36), says="(a) 5.2. (b) 6.5. (c) 0.50, 0.36 and 0.33 times σ⁴. (d) n + 1.")
    sizes = [1.2, 0.5, 2.1, 1.6, 0.9]
    total = sum(r * r for r in sizes)
    a(6, close(total, 9.47) and close(sum(sizes), 6.3) and _all([(root(0.947), "0.97"), (1 - exp(-9 / 1.894), "0.991"), (root(2 * ln(1000)), "3.717"), (0.973 * 3.717, "3.6"), (1.26 * 3.717, "4.7"), (1.26 / 0.973, "1.3"), ((1.26 / 0.973) ** 2, "1.7")]) and close(_top(lambda q: -10 * ln(q) - total / (2 * q * q), 0.3, 3), root(0.947), abs_=1e-3), says="(a) 0.97 m. (b) 0.991. (c) 3.6 m. (d) 4.7 m.")
    p, q = 0.5425, root(0.213)
    a(7, 298 + 489 + 213 == 1000 and close((2 * 298 + 489) / 2000, p) and _all([(1000 * p * p, "294"), (2000 * p * (1 - p), "496"), (1000 * (1 - p) ** 2, "209"), (root(p * (1 - p) / 2000), "0.0111"), (1 - q, "0.5385"), (root(0.787 / 4000), "0.0140"), ((0.0140 / 0.0111) ** 2, "1.6"), (root(0.213 * 0.787 / 1000), "0.01295")]), says="(a) 0.5425. (b) 294, 496, 209. (c) 0.011. (d) 0.5385. (e) 1,600.")
    waits = [14, 31, 52, 8, 45, 27, 39, 20, 48]
    a(8, sum(waits) == 284 and max(waits) == 52 and _all([(520 / 9, "57.8"), (2 * 284 / 9, "63.1"), (57.8 / root(99), "5.8"), (57.8 / root(27), "11.1")]) and 9 * 11 == 3 * 33, says="(a) 52 s. (b) 57.8 s. (c) 63.1 s. (d) 5.8 s and 11.1 s. (e) 33.")
    a(9, 30 + 24 - 20 == 34 and 30 * 24 / 20 == 36 and rounds_to(20 / 24, "0.83") and close(36 * (1 - 20 / 24) * (1 - 20 / 30), 2), says="(a) 34. (b) 0.83. (c) 36. (d) 2. (e) Larger.")
    fires = [1.2, 1.5, 1.1, 3.0, 1.8, 7.4, 2.2, 1.3, 1.6, 22]
    logs = sum(ln(x) for x in fires)
    a(10, _all([(logs, "8.98"), (10 / logs, "1.11"), (1.11 / root(10), "0.35"), (100**-1.11, "0.006"), (100**-0.76, "0.03"), (100**-1.47, "0.001"), (100**-0.76 / 100**-1.47, "26"), (1.11 / 0.11, "10")]), says="(b) 1.11. (c) ±0.35. (d) 0.006, from 0.001 to 0.03. (e) 10 ha, but nearly undetermined.")
    e1, e2 = lambda p: p * (1 - p) / 10, lambda p: (10 * p * (1 - p) + (1 - 2 * p) ** 2) / 144
    a(11, _all([(1 / 12, "0.083"), (e1(0.5), "0.025"), (e2(0.5), "0.017"), (e1(0.05), "0.0048"), (e2(0.05), "0.0089"), (10 / 84, "0.119"), (0.5 - root(0.25 - 10 / 84), "0.14"), (0.5 + root(0.25 - 10 / 84), "0.86")]), says="(a) 0 and 0.083. (c) 0.025 against 0.017, and 0.0048 against 0.0089. (d) Between 0.14 and 0.86.")
    a(12, rounds_to(100 * pi / 2, "157") and all(close(sum(exp(-l) * l**k / math.factorial(k) * (k / l - 1) ** 2 for k in range(80)), 1 / l) for l in (0.5, 2, 7)), says="(a) 1/λ, yes. (b) 1/σ², 157. (c) Because of giants. (d) The derivative goes past a moving end.")
    pairs = [(10.1, 10.5), (7.2, 6.8), (12.0, 12.6), (9.3, 9.1)]
    gaps = sum((x - y) ** 2 for x, y in pairs)
    a(13, close(gaps, 0.72) and close(gaps / 16, 0.045) and close(gaps / 8, 0.09) and rounds_to(root(0.045), "0.21") and close(root(0.09), 0.3), says="(b) Σ(x − y)²/(4k). (c) σ²/2. (d) 0.21, and 0.30 is right. (e) Too many unknowns.")

    best = (15 + root(53809)) / 394
    step = lambda v: (125 * v / (2 + v) + 34) / (125 * v / (2 + v) + 72)
    path = [0.5]
    for _ in range(6):
        path.append(step(path[-1]))
    bend = 125 / (2 + best) ** 2 + 38 / (1 - best) ** 2 + 34 / best**2
    hidden = 125 * best / (2 + best)
    whole = (hidden + 34) / best**2 + 38 / (1 - best) ** 2
    a("paper", 125 + 18 + 20 + 34 == 197 and close(197 * best**2 - 15 * best - 68, 0, abs_=1e-9) and _all([(path[1], "0.608"), (path[2], "0.624"), (path[3], "0.6265"), (path[4], "0.6268"), (bend, "377.5"), (1 / root(bend), "0.051"), (whole, "435.3"), (1 - bend / whole, "0.133"), (hidden, "30"), (125 - hidden, "95"), (1.5 * exp(-rate), "0.63")]), says="So s = 1/√377.5 = 0.051.")
    a("paper factor", close((step(best + 1e-5) - step(best - 1e-5)) / 2e-5, 0.132778, abs_=2e-6), says="shrinks each time by nearly the same factor, 0.1328")
    a("paper same place", all(close(v * (1 - v) * (2 + v) * (125 / (2 + v) - 38 / (1 - v) + 34 / v), -197 * v * v + 15 * v + 68) for v in (0.2, 0.5, 0.9)), says="You get −197π² + 15π + 68 = 0")


# ----- 14.12 confidence intervals and error bars -----


def _hits(k, t):
    """Share of the t distribution with k degrees of freedom between -t and t."""
    c = math.gamma((k + 1) / 2) / math.gamma(k / 2) / math.sqrt(k * math.pi)
    return 2 * _area(lambda x: c * (1 + x * x / k) ** (-(k + 1) / 2), 0, t)


def _line(values):
    """Mean, s and standard error of a list."""
    m = sum(values) / len(values)
    s = math.sqrt(sum((v - m) ** 2 for v in values) / (len(values) - 1))
    return m, s, s / math.sqrt(len(values))


@page(S + "confidence-intervals-and-error-bars/")
def _(a):
    root, ln, exp, pi = math.sqrt, math.log, math.exp, math.pi
    m, s, se = _line([6.2, 9.8, 7.4, 8.9, 10.2])
    a("water", _all([(m, "8.5"), (4 * s * s, "11.24"), (s, "1.68"), (se, "0.75"), (1.96 * se, "1.47"), (2.78 * 0.75, "2.08"), (8.5 - 1.47, "7.03"), (8.5 + 1.47, "9.97"), (8.5 - 2.08, "6.4"), (8.5 + 2.08, "10.6"), (2.09 * 1.68 / root(20), "0.79")]) and close((10.2 - 6.2) / 2, 2), says="So the interval goes from 6.4 to 10.6")
    a("table of factors", all(close(_hits(k, t), 0.95, abs_=0.0006) for k, t in ((1, 12.71), (2, 4.30), (4, 2.78), (7, 2.36), (3, 3.18), (8, 2.31), (9, 2.26), (19, 2.09), (29, 2.05))), says="| 3 | 4.30 | 81 % |")
    a("with 1.96", _all([(100 * _hits(n - 1, 1.96), w) for n, w in ((2, "70"), (3, "81"), (5, "88"), (10, "92"), (30, "94"))]), says="only 88 of 100 intervals catch the truth, not 95")
    a("circle and sphere", _all([(1 / math.tan(math.radians(4.5)), "12.71"), (math.degrees(math.acos(0.95)), "18.2"), (root(2) / math.tan(math.acos(0.95)), "4.30"), (1 / root(8), "0.35")]), says="The factor is √2 · cot 18.2° = 4.30.")
    a("nine of ten", _all([(1.96 * root(0.09 / 10), "0.19"), (11 / 14, "0.79"), (1.96 * root(11 * 3 / 14**3), "0.21"), (11 / 14 - 1.96 * root(11 * 3 / 14**3), "0.57")]), says="Then 11/14 = 0.79 ± 0.21, so 0.57 to 1.00.")

    m, s, se = _line([12, 35, -8, 21, 40, 5, 28, 19])
    a("ex1", _all([(m, "19"), (7 * s * s, "1756"), (s, "15.8"), (se, "5.6"), (2.36 * 5.6, "13.2"), (root(2 * 45**2 / 8), "22.5"), (2.14 * 22.5, "48")]), says="So 19 ± 13 minutes, from 6 to 32.")
    a("ex2", _all([(root(0.09 / 600), "0.0122"), (1.96 * root(0.09 / 600), "0.024"), (root(0.09 / 10), "0.095"), (1.96 * root(0.09 / 10), "0.186"), (root(0.786 * 0.214 / 14), "0.110"), (0.786 - 0.215, "0.57"), (0.786 + 0.215, "1.00"), (0.09 * 196**2, "3457")]), says="So from 0.57 to 1.00.")
    fresh, plain = _line([52, 47, 57]), _line([48, 43, 50])
    a("ex3", fresh[0] == 52 and plain[0] == 47 and close(2 * fresh[1] ** 2, 50) and close(2 * plain[1] ** 2, 26) and _all([(root(76 / 4), "4.36"), (4.36 * root(2 / 3), "3.56"), (2.78 * 3.56, "9.9"), (9 / root(120), "0.8"), (1.96 * root(2) * 9 / root(120), "2.3"), (8 / root(40), "1.3"), (4.36 * root(2 / 12), "1.8")]), says="So 5 ± 9.9 cm, from −5 to 15.")

    a(1, 12 / root(36) == 2 and rounds_to(71 - 3.92, "67") and rounds_to(71 + 3.92, "75") and 71 - 24 == 47 and 71 + 24 == 95 and 36 * 4 == 144, says="(a) 2. (b) 67 to 75. (c) 47 to 95. (d) 144. (e) No.")
    a(2, _all([(2 * _left(1.96 / root(2)) - 1, "0.83"), (0.8 / 1.96, "0.41"), (19 - 1.96 * 4.1, "11"), (19 + 1.96 * 4.1, "27"), ((18.2 + 19.8) / 2, "19.0")]), says="True: (b), (c), (f). False: (a), (d), (e).")
    m, s, se = _line([20.1, 19.7, 20.6, 20.4])
    a(3, _all([(m, "20.2"), (3 * s * s, "0.46"), (s, "0.39"), (se, "0.196"), (3.18 * se, "0.62"), (1.96 * se, "0.38"), (3.18 / 1.96, "1.6"), (20.2 * 0.01, "0.2"), (100 * _hits(3, 1.96), "86")]), says="(a) 20.2, 0.39 and 0.196. (b) 19.6 to 20.8 m. (c) ±0.38, about 86 per cent. (d) Nothing.")
    a(4, _all([(1.96 * root(2), "2.77"), (3 - 2.77, "0.2"), (3 + 2.77, "5.8"), (2 * 1.96, "3.92"), (2.77 / 3.92, "0.707")]), says='(a) Yes. (b) 0.2 to 5.8, no. (c) 3.92 and 2.77. (d) Only "no overlap" decides.')
    a(5, root(36) == 6 and root(25) == 5 and _all([(root(61), "7.8"), (1.96 * 7.8, "15.3"), (11 - 15.3, "-4"), (11 + 15.3, "26"), (1.96 * 7.8 / 11, "1.39"), (1.39**2, "1.93"), (100 * 11 / 36, "31"), (36 * 1.932, "70"), (25 * 1.932, "48"), (1.96 * root(117.9), "21.3")]), says="(a) 6 and 5. (b) 11 ± 7.8. (c) −4 to 26. (d) About twice as large.")
    a(6, _all([(1.96 * root(0.33 * 0.67 / 1000), "0.029"), (0.64 - 0.0004, "0.64"), (root(0.64 / 1000), "0.0253"), (1.96 * 0.0253, "0.050"), (78.4**2, "6147"), (1.96 * 0.8 / 0.02, "78.4")]), says="(a) 1.96 standard errors. (b) 0.64. (c) −3 to 7 points. (d) 6,147.")
    flats = [480, 520, 560, 610, 640, 700, 750, 890, 2100]
    m, s, se = _line(flats)
    a(7, sum(flats) == 7250 and _all([(m, "806"), (s, "501"), (se, "167"), (2.31 * 167, "386"), (806 - 386, "420"), (806 + 386, "1192"), (10 / 512, "0.0195"), (1 - 20 / 512, "0.961"), (1 - 2 / 512, "0.996")]), says="(a) 806, 420 to 1,192. (b) 0.0195. (c) 0.96. (d) 520 to 890, no bell.")
    se = root(0.03 * 0.97 / 400 + 0.06 * 0.94 / 400)
    a(8, _all([(se, "0.0146"), (1.96 * se, "0.0287"), (3 - 100 * 1.96 * se, "0.13"), (3 + 100 * 1.96 * se, "5.87"), (root(1 / 12 + 1 / 24), "0.354"), (1.96 * 0.3536, "0.693"), (ln(0.5), "-0.693"), (exp(-1.386), "0.25"), (1 / 0.03, "33"), (1 / 0.0587, "17"), (1 / 0.0013, "769")]) and exp(ln(0.5) + 1.96 * root(1 / 12 + 1 / 24 - 2 / 400)) < 1, says="(a) 0.13 to 5.87 points. (c) 0.25 to 1.0. (d) 33, between 17 and 770. (e) Both.")
    a(9, _all([(0.15 / root(10), "0.047"), (2.26 * 0.15 / root(10), "0.107"), (50.32 - 0.107, "50.21"), (50.32 + 0.107, "50.43"), (68.4 - 0.32, "68.08"), (root(0.15**2 + 0.047**2), "0.157"), (1.96 * 0.157, "0.31"), (root(0.15**2 / 100 + 0.15**2 / 10), "0.050"), (0.32 * 68 / 50, "0.44")]), says="(a) 50.21 to 50.43 kg. (b) Shows 0.32 kg too much. (c) 68.08 ± 0.31 kg. (d) SE 0.050 kg.")
    squares = lambda x, k: x ** (k / 2 - 1) * exp(-x / 2) / (2 ** (k / 2) * math.gamma(k / 2))  # noqa: E731
    a(10, _all([(1 / root(8), "0.35"), (0.5 / 0.1**2 + 1, "51"), (11.24 / 11.14, "1.009"), (11.24 / 0.484, "23.2"), (root(1.009), "1.0"), (root(23.2), "4.8"), (ln(1.5 / 0.8), "0.63"), (root(2 / 8), "0.50"), (0.63 / 0.5, "1.3")]) and close(_area(lambda x: squares(x, 4), 0.484, 11.14), 0.95, abs_=0.001), says="(b) 0.35, and n = 51. (c) 1.0 to 4.8. (d) No.")
    pairs = [(x, y) for x in (7, 9) for y in (7, 9)]
    a(11, sum((x + y) / 2 == 8 if x != y else x - 1 == 8 for x, y in pairs) / 4 == 0.75, says="(a) 0.75. (b) Certain. (c) ½. (d) It is about the recipe.")
    zeros = [(21.84 + k * root(21.84**2 - 4 * 13.84 * 8.1)) / (2 * 13.84) for k in (-1, 1)]
    a(12, _all([(zeros[0], "0.60"), (zeros[1], "0.98"), (1.96**2, "3.84"), (21.84**2, "476.99"), (4 * 13.84 * 8.1, "448.42"), (root(476.99 - 448.42), "5.35"), (1.96 * root(0.024), "0.304"), (sum(zeros) / 2 * 13.84, "10.92")]) and close((9 + 1.92) / 13.84, sum(zeros) / 2, rel=1e-3), says="(c) (k + 2)/(n + 4), nearly. (d) 0.60 to 0.98. (e) No.")
    a(13, _all([(1 / math.tan(math.radians(45)), "1.00"), (12.71 * 0.1, "1.3"), (8.2 - 1.271, "6.9"), (8.2 + 1.271, "9.5"), (1 - 2 / 8, "0.75")]) and close(_hits(1, 1), 0.5, abs_=1e-4) and close(_line([8.1, 8.3])[2], 0.1), says="(a) ½. (b) 45°. (c) 12.71. (d) 6.9 to 9.5. (e) ¾, no bell.")

    share = lambda p, n: 100 * root(p * (1 - p) / n)  # noqa: E731
    a("paper a", _all([(share(0.655, 5000), "0.67"), (share(0.63, 5000), "0.68"), (share(0.836, 164), "2.89"), (share(0.867, 164), "2.65"), (share(0.753, 2500), "0.86"), (share(0.78, 2500), "0.83"), (share(0.836, 164), "2.9"), (share(0.867, 164), "2.7")]), says="MATH 0.67 and 0.68 points, HumanEval 2.89 and 2.65, MGSM 0.86 and 0.83.")
    a("paper b", _all([(1.96 * root(0.67**2 + 0.68**2), "1.9"), (root(2.89**2 + 2.65**2), "3.92"), (1.96 * 3.92, "7.7"), (root(0.86**2 + 0.83**2), "1.195"), (1.96 * 1.195, "2.3")]), says="so −2.7 ± 2.3")
    a("paper c", _all([(1.88**2, "3.53"), (2.53 / 9, "0.28"), (2500 / 3.53, "708"), (10 / 3.53, "2.8")]), says="And 2,500/3.53 = 708.")
    a("paper d", _all([(1.96 * root(0.49), "1.4"), (2 * 0.37 * 1.6 * 1.5, "1.78"), (root(2.56 + 2.25 - 1.78), "1.74"), (1.96 * 1.74, "3.4")]), says="so −2.7 ± 3.4")
    a("paper e", _all([(2.8**2, "7.84"), (1 / 9 / 0.03**2, "123.5"), (7.84 * 123.5, "968"), (2.8016**2 / 9 / 0.03**2, "969")]), says="= 968.")
    a("read closely", _all([(83.6 - 87.7, "-4.1"), (83.6 - 86.7, "-3.1"), (root(3.2**2 + 3**2 - 2 * 0.64 * 3.2 * 3), "2.6")]), says="one gets 2.6 for the difference")


# ----- 14.13 hypothesis tests and p-values -----


def _both(z):
    """Share of a bell beyond z on both sides."""
    return 2 * (1 - _left(abs(z)))


def _right_ones(power, R, u=0.0, level=0.05):
    """Ioannidis' PPV: share of true findings."""
    yes, no = (power + u * (1 - power)) * R, level + u * (1 - level)
    return yes / (yes + no)


@page(S + "hypothesis-tests-and-p-values/")
def _(a):
    root, ln, exp, pi = math.sqrt, math.log, math.exp, math.pi
    half = lambda n, k: F(sum(math.comb(n, i) for i in range(k, n + 1)), 2**n)  # noqa: E731
    a("glasses", half(10, 8) == F(56, 1024) and half(10, 9) == F(11, 1024) and _all([(float(half(10, 8)), "0.055"), (11 / 1024, "0.011"), (1024 / 56, "18"), (100 * math.comb(1000, 500) / 2**1000, "2.5"), (1 / (1 - _left(5)) / 1e6, "3.5")]), says="So we ask for a result that is *at least as good*")
    a("ideas", _all([(45 / 125, "0.36"), (45 / 65, "0.69"), (900 * 0.05, "45")]) and half(8, 8) == F(1, 256), says="With small studies, which find only 20 of the 100 good ones, it is 45 of 65.")
    a("z table", _all([(_both(1), "0.32"), (_both(1.5), "0.13"), (_both(2), "0.046"), (_both(2.5), "0.012"), (_both(3), "0.0027"), (_both(4), "0.00006"), (1 / _both(1), "3"), (1 / _both(1.5), "7"), (1 / _both(2), "22"), (1 / _both(2.5), "81"), (1 / _both(3), "370"), (1 / _both(4) / 1000, "16")]), says="| 2.5 | 0.012 | 81 |")
    a("overlooked", _all([(float(_some_of(10, 0.75)[9] + _some_of(10, 0.75)[10]), "0.244"), (float(half(30, 20)), "0.049"), (sum(_some_of(30, 0.75)[20:]), "0.89"), (1 - 0.95**20, "0.64"), (1.96**2 + 2 * 1.96 * 0.84 + 0.84**2, "7.84"), (_left(0.84), "0.80")]) and half(30, 19) > F(1, 20), says="at least 20 right, for then p = 0.049")
    power = lambda d, n: _left(d * root(n) - 1.96) + _left(-1.96 - d * root(n))  # noqa: E731
    a("try it", rounds_to(power(0.2, 25), "0.17") and 45 / (45 + 100 * power(0.2, 25)) > 0.7 and rounds_to(power(0.2, 200), "0.81"), says="The test finds it in about one of six cases.")

    m, s, se = _line([6.4, 5.9, 6.6, 5.8, 6.9, 6.1, 6.3, 5.6])
    a("ex1", _all([(m, "6.2"), (7 * s * s, "1.32"), (s, "0.434"), (0.434 / root(8), "0.153"), (0.6 / 0.153, "3.9"), (1 - _hits(7, 0.6 / se), "0.006"), (6.2 - 2.36 * 0.153, "5.8"), (6.2 + 2.36 * 0.153, "6.6"), (100 * (6.2 - 2.36 * 0.153) / 5.6 - 100, "4"), (100 * (6.2 + 2.36 * 0.153) / 5.6 - 100, "17")]), says="So 3.9 is far outside")
    groups = [sum(g) for g in itertools.combinations([15, 17, 12, 18, 11, 13, 10, 14], 4)]
    a("ex2", len(groups) == 70 and sum(g >= 62 for g in groups) == 4 == sum(g <= 48 for g in groups) and _all([(4 / 70, "0.057"), (8 / 70, "0.11"), (1 / 20, "0.05")]) and math.comb(6, 3) == 20, says="All others are below 62. So 4 ways.")
    a("ex3", _all([(_both(2.2), "0.028"), (_both(1.4), "0.16"), (0.8 / 1.41, "0.57"), (_both(0.8 / root(2)), "0.57"), (1.8 / 0.707, "2.55"), (_both(2.55), "0.011")]), says="So z = 2.55 and p = 0.011.")

    a(1, _all([(0.1085 / 0.0397, "2.7"), (_both(2.733), "0.0063"), (0.1 / _both(2.733), "16"), (_both(0.75), "0.45"), (_both(1.7), "0.089"), (_both(1.7) / 2, "0.045"), (1.96 * root(10), "6.2")]), says="(a) 2.7, about once in 160. (b) Nothing. (c) 3. (d) 0.045 and 0.089. (e) 6.2.")
    a(2, _all([(_both(2.17), "0.03"), (_left(0.21), "0.58")]), says="True: (b) and (f). False: (a), (c), (d), (e).")
    a(3, _all([(1 / 70, "0.014"), (17 / 70, "0.24"), (1 / 256, "0.004")]) and [math.comb(4, k) ** 2 for k in range(5)] == [1, 16, 36, 16, 1], says="(a) 0.014. (b) 0.24. (d) 0.004. (e) None.")
    a(4, _all([(45 / 200, "0.225"), (root(0.225 * 0.775 * 2 / 100), "0.059"), (0.03 / 0.059, "0.51"), (_both(0.51), "0.6"), (2 * 0.225 * 0.775, "0.349"), (7.84 * 0.349 / 0.03**2 / 10, "304"), (root(0.349 / 3040), "0.0107"), (0.03 / 0.0107, "2.8")]), says="(a) 0.225 for both. (b) 0.059, z = 0.51, p about 0.6. (c) About 3,040. (d) No.")
    a(5, _all([(1.96 * 2, "3.92"), (_left(0.54), "0.71"), (7.84 * 4, "31.4"), (7.84 * 16, "125.4"), (3.65**2, "13.3"), (3.65**2 * 4, "53.3"), (54 / 32, "1.7"), (_both(2.81), "0.005")]), says="(a) 3.92. (b) In 71 of 100 cases. (c) 32. (d) 126. (e) 54.")
    a(6, 190 * 0.05 == 9.5 and _all([(5 / 14.5, "0.34"), (9.5 * 0.05, "0.475"), (47.5 / 2.975, "16"), (190 * 0.005, "0.95"), (95 / 9.95, "10"), ((3.86 / 1.64) ** 2, "5.5"), (_left(1.64), "0.95"), (_left(2.58), "0.995"), (_left(1.28), "0.90"), (root(2 / pi), "0.80"), (100 * 2.44 / 1.64 - 100, "49")]), says="(a) 14.5, of which 5. (b) 16 per cent. (c) 10 per cent, 5.5 times. (d) Winners were lucky.")
    a(7, _all([(1 - 0.98**12, "0.22"), (0.05 / 12, "0.0042"), (12 * 0.02, "0.24")]), says="(a) 0.22. (b) 0.0042. (c) One test, on Gemini. (d) Yes.")
    lift = [30, 18, 17, 15, 20]
    chi = sum((x - 20) ** 2 for x in lift) / 20
    a(8, sum(lift) == 100 and close(chi, 6.9) and _all([(exp(-3.45), "0.0317"), (0.0317 * 4.45, "0.14"), (_both(2.5), "0.012"), (5 * 0.012, "0.06"), (1 / exp(math.lgamma(101) - 5 * math.lgamma(21) - 100 * ln(5)) / 1000, "7")]), says="(a) 6.9. (c) 0.14. (d) 2.5 and 0.012. (e) It depends on what came first. (f) Probably invented.")
    one, two = _line([22, 25, 21, 24, 23]), _line([26, 24, 29, 25, 26])
    a(9, one[0] == 23 and two[0] == 26 and close(4 * one[1] ** 2, 10) and close(4 * two[1] ** 2, 14) and _all([(root(6 / 5), "1.10"), (3 / 1.10, "2.7"), (2.31 * 1.10, "2.5"), (100 * _hits(8, 2.31), "95.0"), (1 - _hits(8, 3 / root(1.2)), "0.026")]), says="(a) 23, 26, 3. (b) 3 and 1.10. (c) 2.7, significant. (d) 0.5 to 5.5 minutes. (e) Nothing was drawn by lot.")
    se = root(0.88 * 0.12 / 100 + 0.09 / 100)
    a(10, _all([(se, "0.044"), (0.02 / se, "0.45"), (_both(0.02 / se), "0.65"), (-2 - 196 * se, "-10.7"), (-2 + 196 * se, "6.7"), (7.84 * 0.18 / 0.0025, "564.5"), (root(0.18 / 565), "0.0178"), (2.8 * 0.0178, "0.050")]), says="(a) −2, 0.044, 0.65. (b) −10.7 to 6.7. (c) Above −5. (d) 565.")
    quiet = [0.01, 0.02, 0.02, 0.05, 0.10, 0.80]
    swarm = [0.05, 0.02, 0.20, 0.10, 0.30, 0.33]
    lists = [c for k in range(1, 7) for c in itertools.combinations(range(6), k)]
    best = lambda budget: max((round(sum(swarm[i] for i in c), 9), c) for c in lists if sum(quiet[i] for i in c) <= budget + 1e-9)  # noqa: E731
    a(11, close(sum(quiet), 1) and close(sum(swarm), 1) and best(0.03) == (0.25, (0, 2)) and best(0.13) == (0.55, (0, 2, 4)) and _all([(0.33 / 0.8, "0.41"), (100 * 0.00125 / 0.0311, "4"), (0.995 * 0.03, "0.0299"), (0.25 / 0.03, "8.3")]), says="(a) 3 and 1, a quarter. (b) 7 per cent. (c) 55 per cent. (d) 4.")
    a(12, half(12, 9) == F(299, 4096) and _all([(299 / 4096, "0.073"), (67 / 2048, "0.033")]) and math.comb(12, 3) == 220 and math.comb(11, 2) == 55, says="(a) 0.073. (b) 0.033. (d) The same likelihood, up to a constant.")
    c, d = 0.08 * 0.06, 0.08 * 0.06 * 0.7
    a(13, _all([(c, "0.0048"), (ln(c), "-5.34"), (0.0048 * 6.34, "0.030"), (ln(0.0087), "-4.74"), (0.0087 * 5.74, "0.050"), (d, "0.00336"), (ln(d), "-5.70"), (5.70**2 / 2, "16.2"), (0.00336 * 22.9, "0.077")]), says="(b) 0.030. (c) 0.0087 · 5.74 = 0.050. (d) 0.077.")

    a("paper a", _all([(_right_ones(0.8, 0.1), "0.62")]) and close(0.05 / 0.8, 1 / 16) and close(0.05 / 0.2, 1 / 4), says="0.08/(0.08 + 0.05) = 0.62")
    table = ((0.8, 1, 0.1, "0.85"), (0.95, 2, 0.3, "0.85"), (0.8, 1 / 3, 0.4, "0.41"), (0.2, 0.2, 0.2, "0.23"), (0.2, 0.2, 0.8, "0.17"), (0.8, 0.1, 0.3, "0.20"), (0.2, 0.1, 0.3, "0.12"), (0.2, 0.001, 0.8, "0.0010"), (0.2, 0.001, 0.2, "0.0015"))
    a("paper c", _all([(_right_ones(p, R, u), w) for p, R, u, w in table] + [(0.086 / 0.421, "0.20")]), says="So 0.086/0.421 = 0.20. ✓")
    a("paper d", _all([(_right_ones(0.6, 1e-4), "0.0012"), (_right_ones(0.6, 1e-4, 0, 5e-7), "0.99"), ((5.28 / 2.21) ** 2, "5.7"), (_left(0.25), "0.60"), (_both(5.03) * 1e7, "5")]), says="(5.28/2.21)² = 5.7")
    a("paper e", _all([(1 - 0.4**10, "0.9999"), (1 - 0.95**10, "0.40"), (1e-4 * 0.9999 / (1e-4 * 0.9999 + 1 - 0.95**10), "0.00025")]), says="= 0.00025.")
    a("barely", _all([(exp(-0.03125), "0.97"), (exp(-1.9208), "0.146"), (0.97 / 0.292, "3.3"), (100 * _right_ones(0.8, 1), "94")]), says="0.97/0.29 = 3.3")


# ----- 14.14 regression -----


def _fit(xs, ys):
    """Least squares: a, b, the rests, s, SE(b), R squared, Sxx."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    a = my - b * mx
    rests = [y - a - b * x for x, y in zip(xs, ys)]
    ssr = sum(r * r for r in rests)
    s = math.sqrt(ssr / (n - 2)) if n > 2 else 0.0
    return a, b, rests, s, s / math.sqrt(sxx), 1 - ssr / sum((y - my) ** 2 for y in ys), sxx


@page(S + "regression/")
def _(a):
    root, ln, exp = math.sqrt, math.log, math.exp
    before = _fit([0, 2, 4, 6, 8], [12.0, 10.5, 8.2, 6.1, 5.2])
    after = _fit([-4, -2, 0, 2, 4], [10.7, 8.9, 7.8, 6.9, 5.7])
    a("two lines", close(before[0], 12) and close(before[1], -0.9) and close(after[0], 8) and close(after[1], -0.6) and _all([(100 * (1 - 8.0 / 8.4), "5"), (12 / 0.9, "13.3"), (8 / 0.6, "13.3"), (12 - 2.7, "9.3"), (8 - 1.8, "6.2")]), says="At 3 °C that is 9.3 against 6.2.")
    a("errors", all(close(u, v, abs_=1e-9) for u, v in zip(before[2], (0, 0.3, -0.2, -0.5, 0.4))) and _all([(sum(r * r for r in before[2]), "0.54"), (before[3], "0.42"), (before[4], "0.067"), (3.18 * before[4], "0.21"), (after[4], "0.045"), (root(0.067**2 + 0.045**2), "0.081"), (2.45 * 0.081, "0.20"), (100 * _hits(3, 3.18), "95"), (100 * _hits(6, 2.45), "95")]), says="So 0.30 ± 0.20.")
    a("R squared", _all([(before[5], "0.98"), (0.54 / (1 - before[5]), "32.94")]), says="The squares of the distances from the mean add up to 32.94.")
    a("bands", _all([(0.42 * root(0.3), "0.23"), (0.42 * root(1.3), "0.48"), (3.18 * before[3] * root(0.3), "0.7"), (3.18 * before[3] * root(1.3), "1.5"), (12 - 18, "-6")]), says="the mean is 10.2 ± 0.7, and a single week is 10.2 ± 1.5")

    deep = _fit([1, 2, 3, 4, 5], [13.1, 16.0, 19.4, 22.1, 25.4])
    a("ex1", _all([(deep[0], "9.99"), (deep[1], "3.07"), (0.174**2 * 3, "0.091"), (deep[3], "0.174"), (deep[4], "0.055"), (3.18 * 0.055, "0.17"), (9.99 + 8 * 3.07, "34.55"), (0.174 * root(3.7), "0.335"), (3.18 * 0.335, "1.1"), ((60 - 9.99) / 3.07, "16.3"), (0.174 * root(1.2 + 13.3**2 / 10), "0.76"), (3.18 * 0.76, "2.4"), (100 * 2.4 / 3.07, "78")]) and [round(r, 2) for r in deep[2]] == [0.04, -0.13, 0.2, -0.17, 0.06], says="So 34.6 ± 1.1 °C.")
    price = [16.0, 12.9, 10.0, 8.3, 6.5]
    car, logs = _fit([1, 2, 3, 4, 5], price), _fit([1, 2, 3, 4, 5], [ln(p) for p in price])
    a("ex2", _all([(car[0], "17.82"), (car[1], "-2.36"), (car[0] + 8 * car[1], "-1.06"), (car[5], "0.98"), (logs[1], "-0.224"), (logs[0], "2.997"), (exp(-0.224), "0.80"), (exp(1.203), "3.3")]) and [round(r, 2) for r in car[2]] == [0.54, -0.2, -0.74, -0.08, 0.48] and max(abs(r) for r in logs[2]) < 0.03, says="so 3.3 thousand.")
    # A Poisson count with a gamma(4, 1) danger: next year's mean is 2 + k/2 exactly.
    a("ex3", 2 + 11 / 2 == 7.5 == 4 + 0.5 * 7 and close(1 - 7.5 / 11, 1 / 3, abs_=0.02), says="$$4.0+0.5\\cdot(11.0-4.0)=7.5$$")

    soap = _fit([1, 2, 3, 4], [91, 84, 74, 67])
    a(1, _all([(soap[0], "99.5"), (soap[1], "-8.2"), (soap[3], "0.95"), (soap[4], "0.42"), (99.5 / 8.2, "12.1")]) and close(sum(r * x for r, x in zip(soap[2], (1, 2, 3, 4))), 0, abs_=1e-9), says="(a) 99.5 − 8.2x. (b) s = 0.95, SE = 0.42. (c) 99.5 g. (d) After 12.1 weeks, but the line will not hold so long.")
    bend = _fit([-1, 0, 1], [1, 0, 1])
    a(2, bend[1] == 0 and close(bend[5], 0, abs_=1e-12) and close(_fit([1, 3], [2, 7])[5], 1), says="(a) false, (b) false, (c) true, (d) true, (e) true, (f) false.")
    a(3, _all([(0.70 / 0.14, "5"), (2 * 0.14, "0.28"), (25 / 83, "0.30"), (98 + 35, "133"), (0.7 * 40, "28"), (15 * root(1 / 60 + 50**2 / (15 / 0.14) ** 2), "7.3")]), says="(a) 0.70 ± 0.28 mmHg a year. (b) Nothing by itself. (c) The slope is sure, a guess for one person is not. (d) 133 ± 30. (e) No.")
    spread = lambda xs: sum((x - sum(xs) / len(xs)) ** 2 for x in xs)  # noqa: E731
    a(4, spread([0, 2, 4, 6, 8, 10]) == 70 and spread([0, 0, 0, 10, 10, 10]) == 150 and spread([0, 0, 5, 5, 10, 10]) == 100 and _all([(root(70 / 150), "0.68"), (root(70 / 100), "0.84"), (150 / 70, "2.1")]), says="(a) 70. (b) 150, factor 0.68. (c) Any sign of a bend. (d) 100, factor 0.84.")
    a(5, _all([(0.8 * 4 / 5, "0.64"), (20 + 6.4, "26.4"), (0.8 * 5 / 4, "1.0"), (30 + 6.4, "36.4"), (0.64, "0.64")]), says="(a) 20 + 0.64 · (d − 30), 26.4 m. (b) 30 + 1.0 · (h − 20), 36.4 cm. (c) Each line goes back towards the mean of what it predicts. (d) R² = 0.64.")
    x1 = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
    four = [
        (x1, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
        (x1, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
        (x1, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
        ([8] * 7 + [19] + [8] * 3, [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
    ]
    fits = [_fit(*pair) for pair in four]
    third = [(x, y) for x, y in zip(*four[2]) if x != 13]
    clean = _fit([x for x, _ in third], [y for _, y in third])
    a(6, all(rounds_to(f[0], "3.0") and rounds_to(f[1], "0.50") and rounds_to(f[5], "0.67") for f in fits) and _all([(fits[2][2][2], "3.24"), (clean[0], "4.0"), (clean[1], "0.345"), (12.74 - 8.5, "4.2")]) and max(abs(r) for r in clean[2]) < 0.01, says="(a) The first. (b) Bend the model; look into the point; measure at more places. (c) 3.24; one point makes a third of the slope. (d) It does not exist.")
    age, shoe, points = [6, 6, 8, 8, 10, 10], [29, 31, 32, 34, 35, 37], [41, 39, 61, 59, 81, 79]
    a(7, rounds_to(_fit(shoe, points)[1], "5.6") and all(_fit(shoe[i : i + 2], points[i : i + 2])[1] == -1 for i in (0, 2, 4)) and all(1 - s + 11.5 * g == p for g, s, p in zip(age, shoe, points)) and _fit(shoe, points)[6] == 42, says="(a) 5.6. (b) −1 each time. (c) Yes. (d) 5.6 for guessing from a found shoe, the other for comparing children of the same age.")
    a(8, 50 + 0.4 * 20 == 58 and 50 - 0.4 * 20 == 42 and 58 + 2 - 70 == -10 and 42 - 2 - 30 == 10, says="(a) 58 and 42. (b) 60 and 40: praise seems to harm and shouting to help. (c) By lot, against landings without a word.")
    a(9, _all([(5.4 / 12, "0.45"), (5.4 / 10.5, "0.51"), (0.45 * 12 / 9, "0.6"), (0.514 * 10.5 / 9, "0.6")]), says="(a) 0.45. (b) That too little water arrives. (c) 0.51. (d) 0.45. (e) No wrong slope, only more scatter.")
    a(10, _all([(1 / 30 + 16 / 400, "0.0733"), (5 * root(0.0733), "1.35"), (5 * root(1.0733), "5.18"), (28 + 1.70 * 5.18, "36.8"), (1.35**2 + 25, "26.8"), (5.18**2, "26.8")]) and rounds_to((1 - _hits(28, 1.70)) / 2, "0.05"), says="(a) 28 minutes, 1.35. (b) 5.18. (c) 37 minutes. (d) Far customers need more room than that.")
    a(11, _all([(2.31**2 / (2.31**2 + 8), "0.40"), (root(2.31**2 / (2.31**2 + 8)), "0.63"), (3.84 / (3.84 + 998), "0.0038"), (root(0.0038), "0.062"), (3 * 0.984 / 0.016, "184.5"), (root(184.5), "13.6"), (0.9 / 0.067, "13.4"), (1 - _hits(8, 2.31), "0.05")]), says="(a) As shown. (b) 0.63. (c) 0.062. (d) About 5.")
    a(12, 5 / 20 == 0.25 and close(1 - 0.6 * 20 / 15, 0.2) and all(close(1 - (1 - F(k, 20)) * F(20, 20 - k), 0) for k in range(1, 19)), says="(a) k of n − 1 directions. (b) 0.25; R² = 1. (c) 0.20. (d) Try it on data that were held back.")
    coins, secs = [10, 50, 200], [1.0, 3.5, 12.6]
    free = _fit(coins, secs)
    a(13, _all([(2705 / 42600, "0.0635"), (17.1 / 260, "0.0658"), (sum(y / x for x, y in zip(coins, secs)) / 3, "0.0777"), (free[0], "0.42"), (free[1], "0.061")]) and sum(x * y for x, y in zip(coins, secs)) == 2705 and max(abs(r) for r in free[2]) < 0.035, says="(a) Σxy/Σx² = 0.0635. (b) 0.0658. (c) 0.0777. (d) The line does not go through the origin: 0.42 seconds are needed to start.")

    row = dict(zip([65.2, 66.2, 67.2, 68.2, 69.2, 70.2, 71.2, 72.2, 73.2, 74.2], [1, 3, 4, 3, 5, 10, 4, 9, 2, 2]))
    col = {65.5: 2, 67.5: 11, 68.5: 18, 69.5: 20, 70.5: 7, 71.5: 4, 72.5: 2}
    middle = lambda d: sum(x * k for x, k in d.items()) / sum(d.values())  # noqa: E731
    a("paper row and column", sum(row.values()) == 43 and sum(col.values()) == 64 and _all([(middle(row), "70.11"), (1.86 / 3.25, "0.57"), (middle(col), "69.08"), (0.83 / 2.95, "0.28"), (root(2 / 9), "0.47")]), says="The mean is 69.5 − 27/64 = 69.08.")
    a("paper parts", _all([(1.7 / root(2), "1.20"), (2 / 3 * 1.2, "0.80"), (0.8**2 + 1.5**2, "2.89"), (1.7**2, "2.89"), (0.64 / 2.89, "0.22")]), says="As squares 0.64 + 2.25 = 2.89, and 1.7² = 2.89.")
    couples = [[12, 20, 18], [25, 51, 28], [9, 28, 14]]
    rows, cols = [sum(r) for r in couples], [sum(c) for c in zip(*couples)]
    a("paper couples", sum(rows) == 205 and 12 + 14 == 26 and 9 + 18 == 27 and _all([((rows[0] * cols[0] + rows[2] * cols[2]) / 205, "26"), ((rows[2] * cols[0] + rows[0] * cols[2]) / 205, "26")]), says="By pure chance one expects 26 couples of each kind.")
    a("code", _all([(4.84 / (1 - 2 / 9), "6.2"), (root(4.84 / (1 - 2 / 9)), "2.5")]), says="so V = 4.84/(1 − 2/9) = 6.2 and σ = 2.5")


# ----- 14.15 Bayesian inference -----


def _beyond(x, a, b):
    """P(p > x) for Beta(a, b) with whole a and b: at most a - 1 hits in a + b - 1 tries."""
    return sum(_some_of(a + b - 1, x)[:a])


def _in_a_row(a, b, m):
    """Chance of m hits in a row, starting from Beta(a, b)."""
    out = F(1)
    for i in range(m):
        out *= F(a + i, a + b + i)
    return out


def _mixed(*sources):
    """Mean and sigma from independent bells (mean, sigma)."""
    weight = sum(1 / s**2 for _, s in sources)
    return sum(m / s**2 for m, s in sources) / weight, 1 / math.sqrt(weight)


@page(S + "bayesian-inference/")
def _(a):
    root, ln, exp, fact = math.sqrt, math.log, math.exp, math.factorial
    worlds = [p / 10 for p in range(5, 11)]
    like = [p**5 for p in worlds]
    a("six worlds", _all([(sum(like), "2.195"), *((v, s) for v, s in zip(like, ("0.031", "0.078", "0.168", "0.328", "0.590", "1.000"))), *((v / sum(like), s) for v, s in zip(like, ("0.014", "0.035", "0.077", "0.149", "0.269", "0.456"))), (sum(p * v for p, v in zip(worlds, like)) / sum(like), "0.90")]), says="| 0.9 | 0.590 | 0.269 |")
    a("means", _all([(6 / 7, "0.857"), (181 / 202, "0.896"), (13 / 15, "0.867"), (188 / 210, "0.895"), (root(0.16 / 11), "0.12")]), says="The Harbour: 181/202 = 0.896.")
    a("which is better", _all([(float(_in_a_row(181, 21, 6)), "0.522"), (1 - float(_in_a_row(181, 21, 6)), "0.48"), (0.05 ** (1 / 6), "0.61"), (_beyond(0.851, 181, 21), "0.97"), (1 - _beyond(0.934, 181, 21), "0.97")]), says="So the Lantern is better with 48 per cent.")
    a("try it", _all([(6 / 7, "0.86"), (25 / 45, "0.56"), (200 / 240, "0.83")]), says="The mean falls from 0.86 to 0.56.")
    a("lake", _all([(_mixed((20, 3), (26, 2))[0], "24.2"), (_mixed((20, 3), (26, 2))[1], "1.7")]) and F(1, 9) + F(1, 4) == F(13, 36), says="(4 · 20 + 9 · 26)/13 = 24.2 °C")
    area = lambda n, k: _area(lambda p: p**k * (1 - p) ** (n - k), 0, 1, 4000)  # noqa: E731
    a("area", all(close(area(n, k), fact(k) * fact(n - k) / fact(n + 1), rel=1e-6) for n, k in ((5, 5), (7, 5), (10, 3))) and close(_beyond(0.8, 6, 1), 1 - 0.8**6), says="so 1 − 0.8⁶ = 0.74")

    a("ex1", _all([(5 / 60, "0.083"), (4 / 22, "0.18"), (_beyond(0.1, 5, 55), "0.285"), (_beyond(0.1, 4, 18), "0.848"), (_beyond(0.009, 2, 38), "0.95"), (1 - _beyond(0.116, 2, 38), "0.95")]) and [round(v, 3) for v in _some_of(59, 0.1)[:5]] == [0.002, 0.013, 0.042, 0.089, 0.139], says="0.109 + 0.255 + 0.284 + 0.200 = 0.848")
    one, two = _mixed((1840, 30), (1900, 20)), _mixed((1840, 30), (1900, 20), (1870, 10))
    a("ex2", _all([(one[0], "1881.5"), (one[1], "17"), (two[0], "1873"), (two[1], "8.6"), (_mixed((1840, 30), (2100, 20))[0], "2020"), (root(1300), "36"), (260 / 36, "7")]), says="So (13 · 1,881.5 + 36 · 1,870)/49 = 1,873 m")
    a("ex3", _all([(1 / 502, "0.002"), (0.99**500, "0.007"), (0.9999**500, "0.95"), ((1 - 1 / 5e6) ** 500, "1.00"), (exp(-3), "0.05")]), says="since 0.99⁵⁰⁰ = 0.007")

    a(1, _all([(8 / 12, "0.67"), (71 / 102, "0.70"), (_beyond(0.5, 1, 4), "0.06"), (_beyond(0.5, 8, 4), "0.89")]) and close(_beyond(0.5, 1, 4), 1 / 16), says="(a) Beta(1, 4), 0, 0.2. (b) Beta(8, 4), 0.7, 0.67. (c) Beta(71, 31), 0.7, 0.70. (d) 0.06 and 0.89.")
    a(2, 0.8 < 13 / 15 < 1, says="(a) true, (b) true, (c) false, (d) false, (e) false, (f) false.")
    prior, seen = [0.5, 0.3, 0.2], []
    for k in (5, 7):
        prior = [w * exp(-m) * m**k / fact(k) for w, m in zip(prior, (3, 6, 9))]
        seen.append(sum(prior))
        prior = [w / seen[-1] for w in prior]
        seen.append(prior)
    a(3, _all([(seen[0], "0.1107"), *zip(seen[1], ("0.46", "0.44", "0.11")), *zip(seen[3], ("0.12", "0.73", "0.16"))]), says='(a) 0.46, 0.44, 0.11. (b) 0.12, 0.73, 0.16. (c) "Three", with great certainty.')
    a(4, _all([(560 / 1100, "0.509"), (61 / 102, "0.598"), (1100 / 2000, "0.55"), (601 / 1002, "0.600")]), says="(a) 0.509 and 0.598. (b) 0.55 and 0.600. (c) A strong belief in fair coins. Not for a drawing pin.")
    a(5, _in_a_row(5, 1, 2) == F(5, 7) and _in_a_row(5, 1, 100) == F(5, 105) and _all([(5 / 6, "0.83"), (5 / 7, "0.714"), (25 / 36, "0.694"), (5 / 105, "0.048"), (0.833**100 * 1e8, "1")]), says="(a) 0.83. (b) 0.714; a good day is news. (c) 0.048 against 0.00000001. (d) Six happy guests in a row.")
    a(6, _in_a_row(3, 2, 4) == F(3, 14) and _all([(1 - 3 / 14, "0.786")]), says="(a) 0.786. (b) 0.5. (c) Hardly any evidence; the prior forgets that medicines resemble each other.")
    takers = [(1, 1), (9, 10), (170, 200), (45, 60)]
    a(7, _all([((22.5 + g) / (30 + n), s) for (g, n), s in zip(takers, ("0.758", "0.788", "0.837", "0.75"))] + [(100 * 30 / (30 + n), s) for (_, n), s in zip(takers[:3], ("97", "75", "13"))]), says="(a) 0.837, 0.788, 0.758, 0.75: Cleo, Bo, Ade, Dani. (b) 97, 75, 13 per cent of the distance. (c) The same way back.")
    after = lambda k: _area(lambda v: v ** (4 + k) * exp(-2 * v), 0, 60) / _area(lambda v: v ** (3 + k) * exp(-2 * v), 0, 60)  # noqa: E731
    a(8, close(after(11), 7.5, rel=1e-6) and close(after(0), 2, rel=1e-6), says="(a) As shown. (b) 2 + k/2. (c) 7.5 and 2.")
    a(9, _all([(45 / 1024, "0.044"), (_beyond(0.5, 9, 3), "0.967"), (2 * 0.967 / 11, "0.176"), (0.176 / 0.044, "4"), (100 * 4 / 13, "31"), (45 * 0.8**8 * 0.2**2, "0.302"), (0.302 / 0.044, "6.9")]), says="(a) 0.044. (b) 0.176. (c) 4, so 4 : 9 or 31 per cent. (d) The evidence is much weaker than 0.055 sounds.")
    a(10, _all([(388 * 20 ** (1 / 7), "595"), (388 * 2 ** (1 / 7), "428")]), says="(a) As shown. (b) 595. (c) 388 and 428. (d) No posterior without a real prior.")
    a(11, _all([(root(0.09 / 200), "0.0212"), (0.9 - 1.96 * 0.0212, "0.858"), (0.9 + 1.96 * 0.0212, "0.942"), (root(0.896 * 0.104 / 203), "0.0214")]) and close(_beyond(0.8505, 181, 21), 0.975, abs_=0.001) and close(_beyond(0.9342, 181, 21), 0.025, abs_=0.001), says='(a) −n/(q(1 − q)). (b) √(q(1 − q)/n). (c) 0.858 to 0.942, as the net. (d) It says "certainly 1", which is nonsense.')
    # Draw the share from the flat prior, then five guests: the 95 per cent range x > 0.05^(1/(k+1)) is exact on the average.
    rng = random.Random(1415)
    caught = 0
    for _ in range(20000):
        p = rng.random()
        k = sum(rng.random() < p for _ in range(5))
        caught += _beyond(p, k + 1, 6 - k) < 0.95
    a(12, close(caught / 20000, 0.95, abs_=0.006), says="(a) Group the houses by their data. (b) No, only on the average over the prior. (c) The promise is lost.")
    a(13, close(2.1 + 7.8 + 18.9, 28.8) and _all([(28.8 / 14, "2.06"), (28.8 / 15, "1.92"), (14 * 2.057 / 15, "1.92")]), says="(a) As shown. (b) Σxy/(Σx² + λ), 1.92 in place of 2.06. (c) Least squares, and 0. (d) That large weights are unlikely.")

    third = _area(lambda x: 3 * (1 - x) ** 2 * x**3, 0, 1, 4000)
    second = _area(lambda x: x**2 * (1 - (1 - x) ** 3), 0, 1, 4000)
    first = _area(lambda x: 2 * x * x * (1 - (1 - x) ** 3), 0, 1, 4000)
    a("three arms", _all([(third, "0.05"), (second, "0.317"), (first, "0.633")]) and close(first + second + third, 1, rel=1e-6), says="First arm: the rest, 0.633.")
    gap = lambda p, q: p * ln(p / q) + (1 - p) * ln((1 - p) / (1 - q))  # noqa: E731
    a("lower bound", _all([(gap(0.4, 0.5), "0.0201"), (0.1 / gap(0.4, 0.5), "4.97"), (0.9 / gap(0.4, 0.5), "44.7"), (ln(10000), "9.21"), (44.7 * 9.21, "412"), (455 / 412, "1.10"), (0.18 / gap(0.48, 0.5) * ln(10), "518"), (0.20 / gap(0.48, 0.5) * ln(10), "575")]), says="So the bound rises by 412.")
    var = lambda x, y: x * y / ((x + y) ** 2 * (x + y + 1))  # noqa: E731
    a("reshaping", _all([(var(5, 5), "0.0227"), (var(10, 10), "0.0119"), (var(10, 10) / var(5, 5), "0.52"), (var(100, 100) / var(50, 50), "0.50")]), says="Beta(5, 5) has 0.0227 and Beta(10, 10) has 0.0119")


# ----- 14.16 information -----


def _surprises(p, q=None):
    """Mean surprise in bits for the book q in the world p; without q the entropy."""
    return sum(-float(x) * math.log2(y) for x, y in zip(p, q or p) if x > 0)


def _apart(p, q):
    """Divergence D(p, q) in bits: the true list comes first."""
    return _surprises(p, q) - _surprises(p)


def _knots(chances, ways=2):
    """Lengths and mean of the best code by tying together the smallest ones."""
    chances = [F(c) for c in chances]
    lengths, pile, knots = [0] * len(chances), [(c, [i]) for i, c in enumerate(chances)], []
    while len(pile) > 1:
        first = (len(pile) - 2) % (ways - 1) + 2 if not knots else ways
        pile.sort(key=lambda x: x[0])
        low, pile = pile[:first], pile[first:]
        for _, names in low:
            for i in names:
                lengths[i] += 1
        knots.append(sum(c for c, _ in low))
        pile.append((knots[-1], [i for _, names in low for i in names]))
    return lengths, sum(c * n for c, n in zip(chances, lengths)), knots


def _shuffled(groups, hits, least=0.0):
    """Mean information of a column with these group sizes when the hits are shuffled, and the share with at least `least`."""
    n, total, reach, ways = sum(groups), 0.0, 0, 0
    for split in itertools.product(*(range(g + 1) for g in groups)):
        if sum(split) == hits:
            w = math.prod(math.comb(g, k) for g, k in zip(groups, split))
            i = _surprises([hits / n, 1 - hits / n]) - sum(g / n * _surprises([k / g, 1 - k / g]) for g, k in zip(groups, split))
            total, ways, reach = total + w * i, ways + w, reach + w * (i >= least - 1e-9)
    return total / ways, reach / ways


@page(S + "information-entropy-cross-entropy-and-divergence/")
def _(a):
    log2, ln = math.log2, math.log
    H, D = _surprises, _apart
    south, north = [F(1, 2), F(1, 4), F(1, 8), F(1, 8)], [F(1, 8), F(1, 2), F(1, 4), F(1, 8)]
    a("south side", H(south) == 1.75 and _knots(south)[1] == F(7, 4) and _all([(365 * 1.75, "639"), (2**1.75, "3.4")]), says="signs, and a year 639.")
    a("two results", _all([(H([p, 1 - p]), s) for p, s in ((0.5, "1"), (0.3, "0.881"), (0.1, "0.469"), (0.01, "0.081"))] + [(log2(1 / 0.9), "0.152"), (log2(6), "2.58"), (log2(1000), "10")]), says="| 0.3 | 0.881 |")
    valley = [F(70, 100), F(15, 100), F(10, 100), F(5, 100)]
    days = {n: float(_knots([math.prod(x) for x in itertools.product(valley, repeat=n)])[1]) / n for n in (1, 2, 3, 4)}
    a("valley", _all([(H(valley), "1.319"), (days[1], "1.45"), (days[2], "1.329"), (days[3], "1.337"), (days[4], "1.324"), *zip([log2(1 / x) for x in valley], ("0.51", "2.74", "3.32", "4.32"))]) and all(H(valley) <= v < H(valley) + 1 / n for n, v in days.items()), says="With four days in one word it is 1.324.")
    a("the wrong book", H(north, south) == 2.25 and H(north) == 1.75 and D(north, south) == 0.5 and D(south, north) == 0.625, says="1/8 + 1 + 3/4 + 3/8 = 2.25 signs")
    world = [0.2, 0.5, 0.3]
    a("try it", _all([(D(world, [0.6, 0.3, 0.1]), "0.53"), (D(world, [0.69, 0.30, 0.01]), "1.5")]), says="the divergence rises from 0.53 to about 1.5 bits")
    coin = D([0.55, 0.45], [0.5, 0.5])
    a("evidence", _all([(coin, "0.0072"), (coin * 10 * math.log10(2), "0.0218"), (log2(20) / coin, "598"), (D([0.4, 0.6], [0.5, 0.5]) * ln(2), "0.0201"), (1 / ln(2), "1.443")]) and 2**5 == 32, says="D = 0.55 log₂ 1.1 + 0.45 log₂ 0.9 = 0.0072 bits")
    glass = [F(3, 8), F(1, 8), F(1, 8), F(3, 8)]
    a("barometer", _all([(H([0.75, 0.25]), "0.811"), (1 - H([0.75, 0.25]), "0.189"), (D(glass, [F(1, 4)] * 4), "0.189"), (H(glass), "1.811"), (1.75 - 0.2, "1.55")]), says="*So the barometer has answered 0.189 bits of the question.*")
    rng = random.Random(1416)
    ok = True
    for _ in range(300):
        p, q = ([rng.random() ** 3 + 1e-9 for _ in range(5)] for _ in range(2))
        p, q = [x / sum(p) for x in p], [x / sum(q) for x in q]
        ok &= D(p, q) >= 0 and H(p) - 1e-9 <= float(_knots(p)[1]) < H(p) + 1 and sum(2.0 ** -math.ceil(log2(1 / x)) for x in p) <= 1
    a("limits", ok, says="so the mean is below H + 1")

    sea, storm = [F(k, 100) for k in (45, 25, 15, 10, 5)], [F(k, 100) for k in (5, 10, 25, 35, 25)]
    code = _knots(sea)
    a("ex1", code[0] == [1, 2, 3, 4, 4] and code[1] == 2 and _all([(H(sea), "1.977"), (H(storm), "2.08")]) and sum(c * n for c, n in zip(storm, code[0])) == F(34, 10) and close(D(storm, [2.0**-n for n in code[0]]), 1.32, abs_=0.003), says="0.45 · 1 + 0.25 · 2 + 0.15 · 3 + 0.10 · 4 + 0.05 · 4 = 2.00 signs")
    left = 0.3 * H([0.2, 0.8]) + 0.7 * H([34 / 70, 36 / 70])
    share = H([0.4, 0.6]) - left
    a("ex2", _all([(H([0.4, 0.6]), "0.971"), (H([0.2, 0.8]), "0.722"), (H([34 / 70, 36 / 70]), "0.999"), (left, "0.916"), (share, "0.055"), (D([0.24, 0.06, 0.36, 0.34], [0.18, 0.12, 0.42, 0.28]), "0.055"), (1 / (200 * ln(2)), "0.007"), (200 * share * ln(2), "7.6"), (math.sqrt(7.6), "2.8")]) and close(_both(math.sqrt(200 * share * ln(2))), 1 / 170, rel=0.01), says="0.2166 + 0.6993 = 0.916")
    a("ex3", _all([(1 - H([1 / 6, 5 / 6]), "0.350"), (1 - H([1 / 3, 2 / 3]), "0.082"), (_shuffled([6, 6], 6)[0], "0.069"), (_shuffled([3] * 4, 6)[0], "0.249"), (_shuffled([6, 6], 6, 1 - H([1 / 6, 5 / 6]))[1], "0.08"), (_shuffled([1] * 12, 6)[0], "1.000")]) and _shuffled([3] * 4, 6, 1 - H([1 / 3, 2 / 3]))[1] == 1, says="For the colour it is 0.249.")

    a(1, _all([(log2(6), "2.585"), (H([0.5, 0.25, 0.25]), "1.5"), (log2(10), "3.322"), (H([0.1, 0.9]), "0.469"), (3 * log2(6), "7.755"), (H([0.1, 0.9]) * ln(2), "0.325")]) and close(log2(216), 3 * log2(6)), says="(a) 2.585 and 2.585. (b) 1.5. (c) 0.152, 3.322, 0.469. (d) 7.755. (e) 0.325.")
    square = {(x, x * x): F(1, 3) for x in (-1, 0, 1)}
    a(2, _all([(-0.37 * log2(0.37), "0.53"), (0.01 * log2(100), "0.066")]) and H([1, 0, 0, 0], south) == 1 and sum(x * y * p for (x, y), p in square.items()) == 0 and H([F(1, 3), F(2, 3)]) > 0.9, says="(a) true, (b) false, (c) false, (d) true, (e) true, (f) false.")
    budget = lambda lengths: sum(F(1, 2**n) for n in lengths)  # noqa: E731
    free = lambda words: not any(u != v and v.startswith(u) for u in words for v in words)  # noqa: E731
    seven = ["00", "01", "100", "101", "110", "1110", "1111"]
    a(3, budget((1, 2, 3, 4)) == F(15, 16) and budget((2, 2, 2, 2, 3)) == F(9, 8) and budget(map(len, seven)) == 1 and free(seven) and free(["0", "10", "110", "111"]) and not free(["1", "10", "100", "1000"]), says="(a) 15/16, readable, 111 is enough. (b) 9/8, impossible. (c) 15/16, readable with a delay, and one sign can be saved. (d) Possible, budget 1.")
    fair, bent = [0.5, 0.5], [0.9, 0.1]
    a(4, _all([(H(fair, bent), "1.737"), (D(fair, bent), "0.737"), (D(bent, fair), "0.531")]) and D([1, 0], fair) == 1, says="(a) 1.737 and 0.737. (b) 1 and 0.531. (c) Evidence for each throw. (d) ∞ and 1.")
    snacks = [F(k, 10) for k in (4, 2, 2, 1, 1)]
    spread = lambda lengths: sum(p * (n - F(22, 10)) ** 2 for p, n in zip(snacks, lengths))  # noqa: E731
    a(5, all(sum(p * n for p, n in zip(snacks, x)) == F(22, 10) and budget(x) == 1 for x in ((2, 2, 2, 3, 3), (1, 2, 3, 4, 4))) and _knots(snacks)[1] == F(22, 10) and spread((2, 2, 2, 3, 3)) == F(16, 100) and spread((1, 2, 3, 4, 4)) == F(136, 100) and rounds_to(H(snacks), "2.122"), says="(a) As shown. (b) 2.2 and 2.2 against 2.122. (c) The first, its variance is 0.16 and not 1.36.")

    weigh = lambda k, n: H([F(2 * k, 2 * n), F(2 * k, 2 * n), F(2 * n - 4 * k, 2 * n)])  # noqa: E731
    a(6, _all([(log2(24), "4.585"), (log2(3), "1.585"), (weigh(6, 12), "1"), (weigh(4, 12), "1.585"), (weigh(3, 12), "1.5")]) and max(range(1, 7), key=lambda k: weigh(k, 12)) == 4 and all(max(2 * k, 26 - 4 * k) > 9 for k in range(1, 7)), says="(a) 24 cases, 4.585 bits, at least 3. (b) 1, 1.585 and 1.5 bits. (c) In one of the outcomes at least 10 cases are left, and two weighings separate only 9. (d) One with answers that are equally likely.")
    says_ = lambda skill, claim: H([skill, 1 - skill], [claim, 1 - claim])  # noqa: E731
    a(7, _all([(says_(0.8, 0.8), "0.722"), (says_(0.9, 0.9), "0.469"), (says_(0.9, 0.99) - says_(0.9, 0.9), "0.208"), (says_(0.9, 0.8) - says_(0.9, 0.9), "0.053"), (says_(0.9, 0.99), "0.677"), (says_(0.9, 0.8), "0.522")]) and min(range(1, 100), key=lambda c: says_(0.9, c / 100)) == 90, says="(a) 0.722 and ∞. (b) 0.9; 0.469. (c) 0.208 and 0.053. (d) Whether the stated certainty is true.")
    a(8, all(sum(2**k for k in range(n)) == 2**n - 1 and sum(2**k for k in range(n - 9)) < 2**n / 512 for n in (12, 20, 40)), says="(a) $$2^n$$ and $$2^n-1$$, so the promise is false. (b) Fewer than 1/512. (c) Real files are a small, uneven part. (d) Nothing more is saved.")
    safe = 0.1 * log2(10) + 0.05 * log2(20) + 0.35 * log2(366 / 0.35) + 0.5 * log2(20000)
    a(9, _all([(safe, "11.2"), (log2(10000), "13.3"), (log2(366 / 0.35), "10.03"), (log2(20000), "14.29"), (0.15 + 3 * 0.35 / 366, "0.153"), (500 / 2350, "0.2"), (0.1 * 3.32 + 0.05 * 4.32 + 0.35 * 10.03 + 0.5 * 14.29, "11.2")]) and close(2**11.2, 2350, rel=0.002), says="(a) 11.2 against 13.3. (b) About 2,350; 0.2 per cent. (c) 15 per cent. (d) The surprise of the top code, 3.3 bits; forbid it or give out random codes.")
    worse, same = D([0.02, 0.98], [0.01, 0.99]), D([0.01, 0.99], [0.02, 0.98])
    a(10, _all([(worse, "0.00565"), (same, "0.0045"), (coin * ln(2), "0.00501"), (2 * ln(20), "6.0"), (0.125 / ln(2), "0.18"), (log2(20) / (0.125 / ln(2)), "24")]) and close(log2(20) / worse, 765, abs_=1) and close(log2(20) / same, 960, abs_=3), says="(a) 0.00565 bits, about 765. (b) 0.0045 bits, about 960. (c) 0.005 against 0.00501; the same law with 1/d². (d) Measure instead of counting.")

    wide = math.sqrt(2 * math.pi * math.e)
    bell = lambda x, m, s: exp_(-((x - m) ** 2) / (2 * s * s)) / (s * math.sqrt(2 * math.pi))  # noqa: E731
    exp_ = math.exp
    gap = lambda m, s, n, t: _area(lambda x: bell(x, m, s) * ln(bell(x, m, s) / bell(x, n, t)), m - 9 * s, m + 9 * s, 4000)  # noqa: E731
    a(11, _all([(wide, "4.133"), (log2(7 * wide), "4.85"), (log2(0.07 * wide), "−1.79"), (gap(0, 1, 0, 2), "0.318"), (gap(0, 2, 0, 1), "0.807")]) and close(gap(1, 2, 4, 2), 9 / 8, rel=1e-5), says="(a) 4.85 and −1.79 bits; h depends on the unit. (b) As shown; nothing. (c) Least squares. (d) 0.318 and 0.807, too narrow is worse.")
    ten, sixteen = math.comb(100, 10), sum(math.comb(100, k) for k in range(17))
    a(12, _all([(0.9**100, "0.0000266"), (100 * log2(1 / 0.9), "15.2"), (90 * log2(1 / 0.9) + 10 * log2(10), "46.9"), (ten / 1e13, "1.73"), (ten * 0.9**90 * 0.1**10, "0.13"), (sixteen / 1e18, "1.65"), (log2(sixteen), "60.5"), (sum(_some_of(100, 0.1)[:17]), "0.979"), (0.979 * 62 + 0.021 * 101, "62.8")]), says="(a) All sunny, 0.0000266, 15.2 bits. (b) 46.9 bits, the same. (c) 0.13. (d) 61 signs, 62.8 with the sign in front. (e) The scatter; the share of it goes to 0.")
    p, q, r = [0.5, 0.3, 0.2], [0.25, 0.25, 0.5], [0.7, 0.2, 0.1]
    grow = lambda b: sum(x * log2(y / z) for x, y, z in zip(p, b, q))  # noqa: E731
    a(13, _all([(D(p, q), "0.3145"), (2 ** (10 * D(p, q)), "8.8"), (D(p, r), "0.133"), (grow(r), "0.182"), (log2(1 / 0.9), "0.152"), (grow(p) - log2(1 / 0.9), "0.16"), (grow(r) - log2(1 / 0.9), "0.03")]) and all(grow([i / 20, j / 20, (20 - i - j) / 20]) <= grow(p) + 1e-12 for i in range(1, 19) for j in range(1, 20 - i)), says="(a) $$b_i/q_i$$; no. (b) b = p. (c) 0.3145 bits, about 8.8 dollars. (d) Yes, 0.182 bits. (e) 0.152 bits less each evening.")

    paper = [F(k, 100) for k in (20, 18, 10, 10, 10, 6, 6, 4, 4, 4, 4, 3, 1)]
    lengths = [2, 3, 3, 3, 3, 4, 5, 5, 5, 5, 5, 6, 6]
    words = "10 000 011 110 111 0101 00100 00101 01000 01001 00110 001110 001111".split()
    knots = [F(k, 100) for k in (4, 8, 8, 10, 14, 18, 20, 24, 36, 40, 60, 100)]
    a("Huffman, two signs", list(map(len, words)) == lengths and free(words) and budget(lengths) == 1 and sum(p * n for p, n in zip(paper, lengths)) == sum(knots) == _knots(paper)[1] == F(342, 100) and _knots(paper)[2] == knots and _all([(H(paper), "3.355"), (3.42 - H(paper), "0.065")]) and all(0.5 < float(p) * 2**n < 2 for p, n in zip(paper, lengths)), says="+ 0.40 + 0.60 + 1.00 = 3.42")
    a("rule (e)", "00111" not in words and not any("00111".startswith(w) for w in words) and sum(w.startswith("00111") for w in words) == 2, says="*His own code breaks his rule.*")
    eight = [F(k, 100) for k in (22, 20, 18, 15, 10, 8, 5, 2)]
    a("Huffman, four signs", _knots(eight, 4)[1] == F(147, 100) and _knots(eight, 4)[0] == [1, 1, 1, 2, 2, 2, 3, 3] and F(25, 100) + F(75, 100) + 1 == 2 and rounds_to(H(eight) / 2, "1.377"), says="0.60 · 1 + 0.33 · 2 + 0.07 · 3 = 1.47")


# ----- Stage 14 mixed practice -----


@page(S + "mixed-practice/")
def _(a):
    root, ln, exp = math.sqrt, math.log, math.exp
    H, bin_ = _surprises, _some_of

    # 1 eight quick questions
    a(1, _all([(exp(-0.5), "0.61"), ((399 / 400) ** 200, "0.6062"), (0.98**50, "0.36")]) and F(5 * 12, 30) == 2 and close(0.7 + 0.6 - 1, 0.3) and root(9 + 16) == 5 and 100 * (0.5 / 0.25) ** 2 == 400 and F(20, 100) == F(1, 5), says="(a) 0.61. (b) 50; 0.36. (c) No; 2. (d) 0.3. (e) 5. (f) 400. (g) 1/5. (h) No.")
    # 2 the suitcase
    silent = lambda t: 0.05 + 0.95 * (1 - t / 20)  # noqa: E731
    a(2, _all([(0.05 / silent(t), s) for t, s in ((10, "0.095"), (15, "0.17"), (19, "0.51"))] + [(0.0475 / silent(t), s) for t, s in ((0, "0.05"), (10, "0.09"), (15, "0.17"), (19, "0.49"))] + [(0.05 / (0.05 + 0.95 * 0.03), "0.64")]) and close(0.0475 / silent(19), 0.95 * (1 / 20) / silent(19)), says='(a) 0.095, 0.17, 0.51. (b) 0.05, 0.09, 0.17, 0.49. (c) "Later" disappears. (d) 0.64.')
    # 3 fire engines: the window, and the exact share lost with two engines
    more = lambda m, k: 1 - sum(_events(m, k - 1))  # noqa: E731
    lost = lambda m: (m * m / 2) / (1 + m + m * m / 2)  # noqa: E731
    a(3, _all([(more(0.1, 1), "0.095"), (438 * more(0.1, 2), "2"), (438 * lost(0.1), "1.98"), (438 * more(0.1, 3), "0.07"), (438 * more(0.05, 2), "0.5"), (12 * lost(4), "7.4")]) and close(lost(4), 8 / 13) and 12 * lost(4) > 3 * 438 * lost(0.1), says="(a) 0.095. (b) About 2. (c) 0.07 and 0.5 a year. (d) About 7, more than three years of (b).")
    # 4 parking
    fines = bin_(220, 0.04)
    a(4, _all([(220 * 0.04 * 40, "352"), (220 * 2.5, "550"), (40 * root(220 * 0.04 * 0.96), "116"), (sum(fines[14:]), "0.06"), ((13.5 - 8.8) / 2.907, "1.62"), (_above(1.62), "0.05"), (198 / 116.3, "1.70"), (2.5 / 40, "0.0625"), (2.5 / 0.04, "62.5")]) and 13 * 40 < 550 < 14 * 40, says="(a) 352 and 550 euros. (b) 116 euros. (c) About 0.06. (d) 0.0625, or 62.50 euros. (e) That a control does not remember.")
    # 5 the shelf
    a(5, _all([(4800 / 5000, "0.96"), ((60 / 200) ** 2, "0.09"), (exp(-2 * 200**2 / (400 * 225)), "0.41"), (_above(200 / 60), "0.0004")]) and 36 / 1740 < exp(-1740 / 450) and 36 / 1750 > exp(-1750 / 450), says="(a) 0.96 and 0.09. (b) 0.41; it does not know σ. (c) 0.0004. (d) About 1,750. (e) Boxes that hang together.")
    # 6 the baby
    pairs = lambda var: math.ceil((1.96 / 0.1) ** 2 * var)  # noqa: E731
    a(6, _all([(root(0.08), "0.28"), (0.01 * 6.7, "0.07"), (root(0.08 - 2 * 0.8 * 0.04), "0.126"), (root(2 * 0.08), "0.40"), (root(2 * 0.016), "0.18"), (71.6 - 64.9, "6.7")]) and pairs(0.08) == 31 and pairs(0.016) == 7, says="(a) 6.7 ± 0.28 kg. (b) The first disappears, the second is 0.07 kg. (c) 31. (d) 7. (e) No, the error is 0.18 kg at best.")
    # 7 the playlist, also by shuffling
    rng = random.Random(1417)
    songs, runs, none, three = [i // 20 for i in range(300)], 0, 0, 0
    for _ in range(4000):
        play = rng.sample(songs, 60)
        same = [x == y for x, y in zip(play, play[1:])]
        runs, none, three = runs + sum(same), none + (sum(same) == 0), three + any(x and y for x, y in zip(same, same[1:]))
    a(7, _all([(59 * 19 / 299, "3.7"), (exp(-3.75), "0.02"), (1 - exp(-58 * 19 / 299 * 18 / 298), "0.20"), (math.prod(1 - i / 300 for i in range(60)), "0.002")]) and close(runs / 4000, 3.75, abs_=0.12) and close(none / 4000, 0.022, abs_=0.008) and close(three / 4000, 0.20, abs_=0.03), says="(a) 3.7 times. (b) 0.02. (c) 0.2. (d) 0.002. (e) Variety, not chance.")
    # 8 the turtles
    years = [52, 31, 44, 25, 58, 36, 47, 27]
    spread = root(sum((y - 40) ** 2 for y in years) / 7)
    a(8, sum(years) == 320 and sum((y - 40) ** 2 for y in years) == 1024 and _all([(root(40), "6.3"), (sum(_events(40, 28)), "0.03"), (spread, "12.1"), (-12 / spread, "−1.0"), (-14 / root(spread**2 / 3 + spread**2 / 8), "−1.7"), (root(1024 / 7 - 40), "10")]), says="(a) 6.3; 3 in 100. (b) They scatter by 12.1. (c) Ordinary, z = −1.0. (d) z = −1.7, a serious hint.")
    # 9 the clocks
    good = 0.9 / 0.95
    a(9, close(0.81 + 0.18 / 2, 0.9) and _all([(sum(bin_(3, 0.9)[2:]), "0.972"), (sum(bin_(5, 0.9)[3:]), "0.991"), (0.95 * sum(bin_(3, good)[2:]), "0.942"), (1000 * (1 - 0.95 * sum(bin_(3, good)[2:])), "58")]) and sorted((0, 1, 60))[1] == 1, says="(a) 0.90, no better, but one notices it. (b) 0.972 and 0.991. (c) The middle one, 12:01. (d) 0.942, and never above 0.95.")
    # 10 the auction
    top = lambda n: _area(lambda z: z * n * (1 - _above(z)) ** (n - 1) * exp(-z * z / 2) / root(2 * math.pi), -8, 8, 4000)  # noqa: E731
    a(10, _all([(top(2) * 200, "113"), (200 / root(math.pi), "113"), (1.42 * 200, "284"), (top(8), "1.42"), (top(20), "1.87"), (1 - 0.5**8, "0.996"), (1000 - 1.42 * 200, "716"), (1000 - 1.87 * 200, "626"), (top(12), "1.63")]), says="(a) 113 euros. (b) 284 euros; 99.6 per cent. (c) Winning selects the errors. (d) 716 and 626 euros. (e) The best setting, the published study.")

    # 11 the theatre, every case for small n
    def seats(free, k, n):
        """From guest k on: the chance that the last one sits right, and the mean number in wrong seats."""
        if k > n:
            return F(0), F(0)
        choice = [k] if k > 1 and k in free else sorted(free)
        lucky = wrong = F(0)
        for s in choice:
            later = seats(free - {s}, k + 1, n)
            lucky += (later[0] if k < n else F(s == n)) / len(choice)
            wrong += (later[1] + (s != k)) / len(choice)
        return lucky, wrong

    sums = lambda n: sum(F(1, k) for k in range(1, n))  # noqa: E731
    a(11, all(seats(frozenset(range(1, n + 1)), 1, n) == (F(1, 2), sums(n)) for n in (2, 3, 4, 5, 6)) and _all([(float(sums(100)), "5.2"), (ln(9999) + 0.5772, "9.8")]) and sums(3) == F(3, 2), says="(a) 1/2, 1/2. (b) 1/2; first and last seat are equally attractive. (c) 5.2. (d) 9.8.")
    # 12 the two vets
    table = [0.84, 0.06, 0.06, 0.04]
    told = H([0.9, 0.1]) - 0.9 * H([168 / 180, 12 / 180]) - 0.1 * H([0.6, 0.4])
    a(12, _all([(176 / 200, "0.88"), (0.81 + 0.01, "0.82"), (0.06 / 0.18, "0.333"), (8 / 20, "0.4"), (told, "0.054"), (H([0.9, 0.1]), "0.469"), (_apart(table, [0.81, 0.09, 0.09, 0.01]), "0.054"), (180 / 200, "0.90")]), says="(a) 88 and 82 per cent. (b) 1/3. (c) 40 per cent. (d) 0.054 of 0.469 bits. (e) 90 per cent, with no knowledge at all.")

    # 13 the mushroom
    supper = lambda odds: (odds - 2000) / (odds + 1)  # noqa: E731
    a(13, _all([(supper(199), "−9"), (2000 / 2001, "0.9995"), (199 * 49 / (199 * 49 + 1), "0.9999"), (supper(199 * 49), "0.79"), (199 * 1.96, "390"), (supper(390), "−4.1"), (2000 / 199, "10")]) and supper(2000) == 0, says="(a) No, −9; at least 0.9995. (b) 0.9999, +0.79. (c) 390 : 1, −4.1, no. (d) A ratio of 10, from a different kind of feature.")
    # 14 the glacier
    ice = [3, 12, 27, 34, 49, 55]
    start, slope, rests, s, se, r2, sxx = _fit(range(6), ice)
    steps = [y - x for x, y in zip(ice, ice[1:])]
    mean, scatter, error = _line(steps)
    a(14, close(start, 3) and close(slope, 10.8) and sxx == 17.5 and _all([(s, "2.39"), (se, "0.57"), (r2, "0.989"), (117 / 10.8, "10.8"), (117 / 9.2, "12.7"), (117 / 12.4, "9.4"), (s * root(1 + 1 / 6 + 8.5**2 / 17.5), "5.5"), (2.776 * s * root(1 + 1 / 6 + 8.5**2 / 17.5), "15"), (mean, "10.4"), (scatter, "4.3"), (error, "1.9"), (2.776 * error, "5.4")]) and [round(x, 1) for x in rests] == [0.0, -1.8, 2.4, -1.4, 2.8, -2.0] and error > 3 * se, says="(a) 10.8 ± 0.57. (b) Year 11. (c) It does not speak about the future. (d) ± 1.9; the errors add up from year to year. (e) Rather the second.")
    # 15 the classes
    rooms = [15] * 6 + [35] * 4
    pupils = [x for x in rooms for _ in range(x)]
    a(15, sum(rooms) == 230 and _all([(sum(rooms) / 10, "23"), (sum(pupils) / 230, "27.2"), (23 + 96 / 23, "27.2"), (140 / 230, "0.61")]) and sum(F(1, x) for x in pupils) / 230 == F(1, 23), says="(a) 23 and 27.2, over classes and over pupils. (b) E(X²)/E(X). (c) 61 per cent. (d) One divided by the mean of 1/x. (e) Full trains have more witnesses.")
    # 16 three windows
    done = lambda m: more(m, 3)  # noqa: E731
    a(16, _all([(root(75), "8.7"), (done(4), "0.76"), (1 - _above(5 / root(75)), "0.72"), (1 - done(6), "0.062"), (1 - done(6.3), "0.050"), (6.3 * 5, "31.5"), (1 - _above(5 / root(3)), "0.998")]) and close(_area(lambda t: t * t / 250 * exp(-t / 5), 0, 20), done(4), rel=1e-5), says="(a) 15 and 8.7 minutes. (b) 0.76. (c) 0.72; too few and too lopsided. (d) About 32 minutes. (e) 0.998.")
    # 17 the disks
    dead = 1 - 0.97**10
    a(17, _all([(0.03**3 * 1e6, "27"), (0.002 + 0.998 * 0.03**3, "0.0020"), ((0.002 * 0.03 + 0.998 * 0.03**3) * 1e6, "87"), (dead**3, "0.018"), ((0.002 + 0.03**3) / 0.03**3, "75")]) and close(dead**3 / 0.03**3, 670, rel=0.01), says="(a) 0.000027. (b) 0.0020. (c) 0.000087. (d) 0.018. (e) A mistake that is copied faithfully.")
    # 18 the chain
    weak = _above(3.125)
    a(18, _all([(weak, "0.00089"), (1 - (1 - weak) ** 150, "0.125"), (1 - (1 - weak) ** 1500, "0.74"), (1 - 0.5 ** (1 / 150), "0.0046"), (12 - 2.6 * 0.8, "9.9"), (_above(2.604), "0.0046"), (_above(1.875), "0.0304"), (1 - (1 - 0.0304) ** 150, "0.99")]), says="(a) 0.00089; 0.125. (b) 9.9 kN. (c) 0.74. (d) The tail has never been seen. (e) 9.5 is safe, but 99 of 100 chains fail the test.")
    # 19 the straw: three experiments with the radius 1
    turn = lambda: 2 * math.pi * rng.random()  # noqa: E731
    long_ = root(3)
    ends = sum(2 * abs(math.sin((turn() - turn()) / 2)) > long_ for _ in range(20000)) / 20000
    away = sum(2 * root(1 - rng.random() ** 2) > long_ for _ in range(20000)) / 20000
    spot = sum(2 * root(1 - rng.random()) > long_ for _ in range(20000)) / 20000
    a(19, close(ends, 1 / 3, abs_=0.015) and close(away, 0.5, abs_=0.015) and close(spot, 0.25, abs_=0.015), says="(a) 1/3. (b) 1/2. (c) 1/4. (d) All, for three experiments. (e) 1/2.")
    # 20 the message
    step = lambda q: F(2, 10) + F(5, 10) * q + F(3, 10) * q * q  # noqa: E731
    q, seen = F(0), []
    for _ in range(10):
        q = step(q)
        seen.append(float(q))
    a(20, step(F(2, 3)) == F(2, 3) and step(F(1)) == 1 and _all([(1.1**10, "2.6"), (seen[0], "0.2"), (seen[1], "0.312"), (seen[2], "0.385"), ((2 / 3) ** 5, "0.13"), (seen[9], "0.58"), (1.1**10 / (1 - seen[9]), "6")]) and close(1.1 * 10 / 11, 1), says="(a) 1.1; 2.6. (b) 2/3. (c) 0.2, 0.312, 0.385. (d) 0.13. (e) At most 1 on the average, one forward in eleven less.")
    # 21 the pharmacies
    a(21, _all([(40 + 1.96 * 8, "55.7"), (80 + 1.96 * 8 * root(2), "102.2"), (80 + 1.96 * root(204.8), "108.05"), (80 + 1.96 * 16, "111.4"), (2 * 0.025 * 0.975, "0.049"), (1.96 * 8 / 10, "1.6")]), says="(a) 56, together 112. (b) 103. (c) 109; nothing is saved. (d) 0.049. (e) Dependence in bad weeks, the way, and the fire.")
    # 22 the cows
    a(22, _all([(sum(bin_(36, 0.5)[26:]), "0.006"), (_above(2.5), "0.006"), (3 * root(5), "6.7"), (_above(7.5 / (3 * root(5))), "0.13"), (36 / 5, "7.2"), (0.5**4, "0.0625")]) and 1 + 8 * 0.5 == 5, says="(a) 0.006. (b) 6.7; 0.13. (c) Four herds, four cows. (d) One number for each herd, many herds. (e) Sun, wind, slope.")
    # 23 the table
    gap = root(0.36 / 5 + 0.25 / 5)
    a(23, _all([(1.1 / gap, "3.1"), (1.1 / root(0.61), "1.4"), (100 * root(0.82 * 0.18 / 1000), "1.2"), (5.5 / (root(69) / 2), "1.3"), (1.63 * 0.5, "0.8")]) and close(_hits(8, 2.306), 0.95, abs_=0.001), says="(a) t = 3.1, yes. (b) t = 1.4, no. (c) 1.2 points. (d) z = 1.3, not shown. (e) About 0.8 of it may come from choosing.")
    # 24 the road
    days = ((10, 0.06), (30, 0.01), (60, 0.001))
    a(24, _all([(0.03 / 2, "0.015"), (2 * sum(n * p for n, p in days), "1.92"), (0.3 + 2 * sum(n * p for n, p in days[1:]), "1.02"), (0.94**10, "0.54"), (0.9 * 0.01 * 2e6, "18000"), (0.9 * 0.001 * 2e6, "1800"), (0.006 * 2e6 + 8000, "20000"), (2e6 / 3e4, "67")]), says="(a) 0.015. (b) 1.92, 3 and 1.02 million. (c) That is the price of the rule. (d) 0.54; no. (e) On the days with 0.01 and 0.06, not with 0.001.")


# ----- Stage 14 paper lab -----


@page(S + "paper-lab/")
def _(a):
    exp, ln, root, log2 = math.exp, math.log, math.sqrt, math.log2
    H = _surprises
    h = lambda p: H([p, 1 - p])  # noqa: E731
    C = math.comb
    bin_ = lambda n, p: [C(n, k) * p**k * (1 - p) ** (n - k) for k in range(n + 1)]  # noqa: E731
    rng = random.Random(1948)

    # ----- Shannon -----
    # 1 the language with three letters
    share = [F(9, 27), F(16, 27), F(2, 27)]
    step = [[0, F(4, 5), F(1, 5)], [F(1, 2), F(1, 2), 0], [F(1, 2), F(2, 5), F(1, 10)]]
    text = "ABBABABABABABABBBABBBBBABABABABABBBACACABBABBBBABBABACBBBABA"
    each = [H([float(p) for p in row if p]) for row in step]
    a(1, [sum(share[i] * step[i][j] for i in range(3)) for j in range(3)] == share and (text.count("A"), text.count("B"), text.count("C"), len(text)) == (22, 35, 3, 60) and "AA" not in text and "BC" not in text and _all([(each[0], "0.722"), (each[1], "1"), (each[2], "1.361"), (sum(float(s) * e for s, e in zip(share, each)), "0.934"), (H([float(s) for s in share]), "1.254"), (log2(3), "1.585"), (1.254 - 0.934, "0.32"), (60 * 16 / 27, "35.6"), (0.934 / 1.585, "0.59")]), says="(a) Yes. (b) 22, 35, 3; neither. (c) 0.722, 1, 1.361; mean 0.934. (d) 1.254 and 1.585; the memory saves 0.32 bits.")
    # 2 the strange book
    book = "EXEYYYYYYY"
    met = [next(book[(s + k + 1) % 10] for k in range(10) if book[(s + k) % 10] == "E") for s in range(10)]
    a(2, met.count("X") == 8 and met.count("Y") == 2 and [book[k + 1] for k in range(10) if book[k] == "E"] == ["X", "Y"], says="(a) ½ each. (b) 8 of 10. (c) Long gaps are hit more often. (d) At double letters. (e) Try again instead of reading on, or one pass with a fair lot.")
    # 3 long messages
    ways = lambda *n: math.factorial(sum(n)) // math.prod(math.factorial(k) for k in n)  # noqa: E731
    src = [0.5, 0.25, 0.125, 0.125]
    var = sum(p * (log2(1 / p) - 1.75) ** 2 for p in src)
    a(3, ways(4, 2, 1, 1) == 840 and 2**14 == 16384 and H(src) == 1.75 and var == 0.6875 and _all([(840 / 16384, "0.051"), (log2(840) / 8, "1.21"), (log2(ways(40, 20, 10, 10)), "131.0"), (log2(ways(400, 200, 100, 100)), "1386"), (131.0 / 80, "1.64"), (1386 / 800, "1.73"), (root(var), "0.83"), (root(var / 800), "0.029")]) and 80 * 1.75 - 80 == 60, says="(a) $$2^{-14}$$; 840; 0.051. (b) 1.64, 1.73, towards 1.75. (c) Eighty A; $$2^{60}$$ times; it is only one. (d) The law of large numbers; 0.029.")
    # 4 the code by sums
    four, words, below = [0.4, 0.3, 0.2, 0.1], [], F(0)
    for p in four:
        size = math.ceil(log2(1 / p))
        words.append(format(int(below * 2**size), f"0{size}b"))
        below += F(round(10 * p), 10)
    cost = lambda code: sum(p * len(w) for p, w in zip(four, code))  # noqa: E731
    a(4, words == ["00", "01", "101", "1110"] and close(cost(words), 2.4) and rounds_to(H(four), "1.846") and close(cost(["0", "10", "110", "111"]), 1.9) and not any(v.startswith(w) for v in words for w in words if v != w), says="(a) 00, 01, 101, 1110. (b) 2.4 against H = 1.846. (c) Later sums are at least $$2^{-m}$$ away. (d) 0, 10, 110, 111 with 1.9; not minor here. (e) Less than 1/N per letter for blocks of N.")
    # 5 what a mistake costs
    a(5, _all([(h(0.01), "0.081"), (1000 * (1 - h(0.01)), "919"), (0.99 * log2(1 / 0.99), "0.0144"), (0.01 * log2(100), "0.0664"), (log2(C(1000, 10)), "77.8")]) and 2**10 == 1024 and close(h(0.99), h(0.01)), says="(a) 500 for a coin; it does not ask which digits are right. (b) 0.081 bits; 919 per second. (c) 990. (d) 919. (e) 100 with plain numbers, 81 with a good code.")
    # 6 the capacity
    some = 0.9 * 0.9 + 0.1 * 0.1
    a(6, _all([(1 - h(0.01), "0.919"), (1 - h(0.11), "0.500"), (1 - h(0.9), "0.531"), (some, "0.82"), (h(some), "0.680"), (h(0.1), "0.469"), (h(some) - h(0.1), "0.211")]) and h(0.5) == 1 and _top(lambda s: h(s * 0.9 + (1 - s) * 0.1) - h(0.1), 0.01, 0.99) == _top(lambda s: -abs(s - 0.5), 0.01, 0.99), says="(a) h(p), no. (b) 1, with equal shares; C = 1 − h(p). (c) 0.919, 0.500, 0, 0.531. (d) 0.211 against 0.531. (e) One bit for every two digits, and in no particular one.")
    # 7 three signs
    alpha = h(0.9)
    beta = 2**alpha
    rate = lambda q: (1 - 2 * q) * log2(1 / (1 - 2 * q)) + 2 * q * log2(1 / q) - 2 * q * alpha  # noqa: E731
    best = log2((beta + 2) / beta)
    a(7, all(rate(k / 1000) <= best + 1e-12 for k in range(1, 500)) and close(rate(1 / (beta + 2)), best) and _all([(beta / (beta + 2), "0.409"), (1 / (beta + 2), "0.295"), (best, "1.290"), (rate(1 / 3), "1.272")]), says="(a) Only the last two signs leave α open. (b) Surprise minus confusion is equal. (c) P = βQ. (d) log 3 and log 2. (e) 0.409, 0.295, 1.290 bits; 1.272 with equal shares, 1 without the third.")
    # 8 say it several times
    wrong = lambda m, p: sum(bin_(m, p)[m // 2 + 1:])  # noqa: E731
    a(8, _all([(wrong(3, 0.1), "0.028"), (wrong(3, 0.01), "0.000298"), (wrong(5, 0.01), "0.0000099"), (wrong(7, 0.01), "0.00000034"), ((1 - wrong(3, 0.01)) ** 1000, "0.742")]) and wrong(5, 0.01) > 1e-6 > wrong(7, 0.01) and close(wrong(3, 0.5), 0.5), says="(a) 0.028 and 0.000298; ⅓. (b) 0.0000099 and 0.00000034. (c) Seven; 0.14. (d) 0.742. (e) 0.919 would be possible.")
    # 9 Hamming's codes on this line
    hurt = lambda n: 1 - sum(bin_(n, 0.01)[:2])  # noqa: E731
    a(9, 7 - log2(8) == 4 and _all([(hurt(7), "0.0020"), (4 / 7, "0.571"), (1 - (1 - wrong(3, 0.01)) ** 4, "0.0012"), (hurt(31), "0.038"), (26 / 31, "0.839"), (hurt(127), "0.36"), (120 / 127, "0.945"), (120 - 127 * (1 - h(0.01)), "3.3")]), says="(a) 4/7, reached. (b) 0.0020 at 0.571, against 0.0012 at 0.333. (c) 0.038 at 0.839. (d) No, 36 blocks of 100 are damaged; at least 3.3 bits stay open. (e) Long blocks need many repairs.")
    # 10 the code drawn by lot
    near = lambda n, r: log2(sum(C(n, k) for k in range(r + 1)))  # noqa: E731
    noise = 1 - sum(C(1000, k) * 0.01**k * 0.99 ** (1000 - k) for k in range(21))
    a(10, _all([(noise, "0.0015"), (1 - sum(_events(10, 21)[:21]), "0.0016"), (near(1000, 20), "138.0"), (near(10000, 130), "996"), (2**-12, "0.00024"), (noise + 2**-12, "0.0017"), (1 - (1 - wrong(3, 0.01)) ** 850, "0.22"), ((10000 - 996 - 12) / 10000, "0.899")]) and 138 - 1000 == -862 and len(str(2**850)) == 256 and near(7, 1) == 3, says="(a) 0.0015. (b) $$2^{-862}$$. (c) At most $$2^{-12}$$ = 0.00024. (d) 0.0017 at rate 0.85; repetition 0.22 at rate 0.33. (e) 0.899; the number of errors is known better and better. (f) The list can't be stored.")
    # 11 read closely
    a(11, close(0.1 * 0.017, 0.0017) and rounds_to(0.919 / 0.5, "1.84"), says="(a) Not all can lie above their mean. (b) Markov; at most one in ten. (c) They can't be read; only an order helps the receiver. (d) 1.84, so Theorem 12 is not proven there.")

    # ----- Vitter -----
    # 12 the reservoir keeps every group
    def groups(n, end):
        """The exact chance of every reservoir, as a set."""
        now = {frozenset(range(1, n + 1)): F(1)}
        for t in range(n + 1, end + 1):
            new = {}
            for seats, p in now.items():
                new[seats] = new.get(seats, 0) + p * F(t - n, t)
                for out in seats:
                    other = seats - {out} | {t}
                    new[other] = new.get(other, 0) + p * F(1, t)
            now = new
        return now

    a(12, all(set(groups(n, m).values()) == {F(1, C(m, n))} and len(groups(n, m)) == C(m, n) for n, m in ((1, 6), (2, 4), (2, 7), (3, 7))), says="(a) n/t · t/(t + 1). (b) Both kinds of groups get 1/C(t + 1, n). (c) ⅙ each. (d) Equal chances for each one, but not for groups; it goes wrong when the stream has a rhythm.")
    # 13 five other ways
    a(13, F(5, 1000) / F(5, 9000) == 9 and rounds_to(0.9**50, "0.0052") and [F(1, 2) ** k for k in (1, 2)] == [F(1, 2), F(1, 4)], says="(a) No, the last ones win. (b) Yes. (c) No, the last ones win. (d) No, nine times as much for the small stream. (e) Merge by the random numbers.")
    # 14 the stream gets quiet
    inn = sum(10 / k for k in range(11, 10**6 + 1))
    more = sum(10 / k for k in range(10**6 + 1, 2 * 10**6 + 1))
    still = lambda n, t: math.prod(1 - n / k for k in range(t + 1, 2 * t + 1))  # noqa: E731
    a(14, _all([(inn, "114.6"), (10 * ln(1e5), "115"), (more, "6.9"), (still(10, 100000), "0.001"), (exp(-6.93), "0.001"), (20 * ln(1e5), "230")]) and close(still(1, 5000), 0.5) and 10**6 - 10 == 999990, says="(a) 115. (b) 7. (c) No; the last record always needs the chance n/t. (d) 999,990 against 230; one for the jump and one for the place. (e) 0.001 and ½.")
    # 15 the jump
    past = lambda n, t, s: math.prod((F(t + i - n, t + i) for i in range(1, s + 1)), start=F(1))  # noqa: E731

    def jump(n, t, end):
        """Mean and mean square of the jump, from its tails up to end."""
        tail, one, two = 1.0, 0.0, 0.0
        for s in range(1, end):
            tail *= (t + s - n) / (t + s)
            one += tail
            two += (2 * s - 1) * tail
        return one, two

    spread = lambda n, t, end: (lambda m: root(m[1] - m[0] ** 2) / m[0])(jump(n, t, end))  # noqa: E731
    a(15, [past(1, 10, s) for s in (10, 90, 990)] == [F(1, 2), F(1, 10), F(1, 100)] and close(jump(2, 40, 400000)[0], 39, rel=1e-3) and close(jump(10, 100, 5000)[0], 91 / 9, rel=1e-6) and _all([(root(100 / 98), "1.01"), (root(10 / 8), "1.12"), (root(3), "1.73")]) and close(spread(100, 20000, 20000), root(100 / 98), rel=0.01) and close(spread(10, 5000, 200000), root(10 / 8), rel=0.01), says="(a) ½, 0.1, 0.01. (b) Infinite, both ways. (c) The sum telescopes to t − 1. (d) The last jump runs beyond the end. (e) For large n: 1.01 at 100, 1.12 at 10, 1.73 at 3, infinite at 2.")
    # 16 four jumps by hand
    over = [float(past(3, 10, s + 1)) for s in range(9)]
    draw = (0.62, 0.15, 0.90, 0.30)
    a(16, _all(list(zip(over, ("0.727", "0.545", "0.420", "0.330", "0.264", "0.214", "0.176", "0.147")))) and [next(s for s, p in enumerate(over) if p <= v) for v in draw] == [1, 7, 0, 4] and [int(10 * (v ** (-1 / 3) - 1)) for v in draw] == [1, 8, 0, 4] and _all([(8 / 11, "0.73"), (64 / 67, "0.96")]), says="(a) 0.727, 0.545; 1, 7, 0, 4. (b) S > s exactly if V < P(S > s). (c) 1, 8, 0, 4; three times. (d) Rejection; 0.73 and 0.96. (e) Short jumps are counted faster.")
    # 17 the stopwatch
    clock = lambda size, n: (950 * n * ln(size / n) - 1250 * n) / 1e6  # noqa: E731
    a(17, _all([(clock(1e7, 1e2), "1.0"), (clock(1e7, 1e3), "7.5"), (clock(1e7, 1e4), "53"), (clock(1e7, 1e5), "312"), (clock(1e6, 5e5), "−296"), (clock(1e6, 1e4), "31")]), says="(a) 1.0, 7.5, 53, 312. (b) −296 seconds; far outside the data. (c) X counts each record, Z jumps. (d) The second R should be Z, the t should be n.")

    # ----- Student -----
    # 18 the yardstick
    even = lambda n, k: math.prod(n - 1 + 2 * i for i in range(k)) / n**k  # noqa: E731
    a(18, even(2, 1) == 0.5 and even(2, 2) == 0.75 == 3 * 4 / 16 and even(2, 3) == 15 / 8 == 15 * 8 / 64 and all(close(root(even(n, 2) / even(n, 1) ** 2 - 1), root(2 / (n - 1))) for n in (2, 4, 10, 100)) and _all([(root(2 / 3), "0.82"), (root(2 / 9), "0.47"), (root(2 / 99), "0.14"), (1 - 2 * _above(0.2 / root(2)), "0.11")]), says="(a) μ₂/2, as the formula says. (b) ¾ and 15/8, both right. (c) 0.82, 0.47, 0.14. (d) 0.11. (e) Four means do not fix a curve; he says so and tests it.")
    # 19 not correlated, not independent
    pop = [(-1, F(1, 6)), (0, F(2, 3)), (1, F(1, 6))]
    pairs = [(F((x + y) ** 2, 4), F((x - y) ** 2, 4), p * q) for x, p in pop for y, q in pop]
    of = lambda fn: sum(fn(u, s) * p for u, s, p in pairs)  # noqa: E731
    seen = {}
    for u, s, p in pairs:
        seen[u, s] = seen.get((u, s), 0) + p
    a(19, seen == {(0, 0): F(4, 9), (F(1, 4), F(1, 4)): F(4, 9), (1, 0): F(1, 18), (0, 1): F(1, 18)} and of(lambda u, s: u) == of(lambda u, s: s) == F(1, 6) and of(lambda u, s: u * s) == F(1, 36) and sum(x**4 * p for x, p in pop) == 3 * sum(x * x * p for x, p in pop) ** 2, says="(a) See the table. (b) ⅙, ⅙, 1/36; not correlated. (c) Not independent; infinite in one of 18. (d) μ₄ = 3μ₂², one condition only. (e) A round hill can be turned.")
    # 20 two and three measurements
    to = lambda n, z: 0.5 + _hits(n - 1, z * root(n - 1)) / 2  # noqa: E731
    flat = sum(min(p) < 0.5 < max(p) for p in ((rng.random(), rng.random()) for _ in range(40000))) / 40000
    a(20, all(close(to(2, math.tan(t)), 0.5 + t / math.pi, abs_=1e-4) and close(to(3, math.tan(t)), 0.5 + math.sin(t) / 2, abs_=1e-4) for t in (0.2, math.pi / 4, 1.1)) and close(flat, 0.5, abs_=0.01) and rounds_to(math.sin(math.pi / 4), "0.707"), says="(a) An even angle. (b) ½. (c) Above and below with ½ each. (d) 0.707. (e) That average does not settle.")
    # 21 a piece of the table
    mine = lambda z: 0.5 + (math.atan(z) + z / (1 + z * z)) / math.pi  # noqa: E731
    a(21, all(close(mine(z), to(4, z), abs_=1e-4) for z in (0.3, 1, 2)) and _all([(mine(1), "0.9092"), (mine(2), "0.9797"), (3.18 / root(3), "1.84"), (mine(1.84), "0.975"), (1.84 * 0.5, "0.92"), (1.96 * 0.5 / 2, "0.49")]), says="(a) As stated. (b) 0.909 and 0.980. (c) 1.84. (d) 0.92 degrees against 0.49.")
    # 22 ten people who can't sleep
    one = [0.7, -1.6, -0.2, -1.2, -0.1, 3.4, 3.7, 0.8, 0, 2.0]
    two = [1.9, 0.8, 1.1, 0.1, -0.1, 4.4, 5.5, 1.6, 4.6, 3.4]
    gain = [round(y - x, 1) for x, y in zip(one, two)]

    def z_of(v):
        m = sum(v) / len(v)
        s = root(sum((x - m) ** 2 for x in v) / len(v))
        return m, s, m / s

    apart = (z_of(two)[0] - z_of(one)[0]) / root((z_of(one)[1] ** 2 + z_of(two)[1] ** 2) / 9)
    signs = sum(sum(s * g for s, g in zip(turn, gain)) > sum(gain) - 1e-9 for turn in itertools.product((1, -1), repeat=10))
    rest = gain[:8] + gain[9:]
    a(22, gain == [1.2, 2.4, 1.3, 1.3, 0, 1.0, 1.8, 0.8, 4.6, 1.4] and signs == 2 and _all([(z_of(one)[0], "0.75"), (z_of(one)[1], "1.70"), (z_of(one)[2], "0.44"), (z_of(gain)[0], "1.58"), (z_of(gain)[1], "1.17"), (z_of(gain)[2], "1.35"), (0.8697 + 0.4 * 0.0464, "0.888"), (to(10, 0.44), "0.890"), (0.888 / 0.112, "8"), ((0.99819 + 0.99885) / 2, "0.9985"), (to(10, 1.3), "0.9982"), (to(10, 1.4), "0.99885"), (0.9985 / 0.0015, "666"), (apart, "1.86"), (2 / 1024, "0.002"), (z_of(rest)[0], "1.24"), (z_of(rest)[2], "2.0")]) and close(z_of(gain)[1] ** 2 / (z_of(one)[1] ** 2 + z_of(two)[1] ** 2), 0.2, abs_=0.02), says="(a) 0.75, 1.70, 0.44; 8 to 1. (b) 1.58, 1.17, 1.35; 666 to 1. (c) The differences between patients fall out. (d) In 2. (e) The mean falls to 1.24, z rises to 2.0.")
    # 23 the slipped column
    bell = lambda z: 1 - _above(z * root(7))  # noqa: E731
    column = {0.9: "0.99137", 1.0: "0.99592", 1.1: "0.99819", 1.2: "0.99925", 1.3: "0.99971", 1.4: "0.99989"}
    a(23, all(rounds_to(bell(z), s) for z, s in column.items()) and all(abs(p - bell(z + 0.1)) < 1.5e-5 for z, p in ((1.0, 0.99820), (1.1, 0.99926), (1.2, 0.99971))) and _all([(99819 / 181, "551"), (99986 / 14, "7142"), (1.3 * root(7), "3.44"), (_above(3.44), "0.00029"), (1.3 * root(10), "4.11"), (_above(4.11), "0.00002"), (to(10, 1.3), "0.9982")]) and close(0.99971 / 0.00029, 3400, rel=0.02) and close(0.99998 / 0.00002, 50000, rel=0.001), says="(a) Both divisions are right. (b) 3.44; 0.99971. (c) Three values have slipped up by one line. (d) About 3,400 to 1; yes. (e) 50,000 to 1.")
    # 24 two pots
    pots = lambda d: (sum(d) / 2, abs(d[0] - d[1]) / 2)  # noqa: E731
    odds = lambda d: (lambda p: p / (1 - p))(0.5 + math.atan(pots(d)[0] / pots(d)[1]) / math.pi)  # noqa: E731
    a(24, close(8.7 - 7.3, 1.4) and close(14.4 - 13.9, 0.5) and _all([(0.55 / 0.05, "11"), (0.95 / 0.45, "2.11"), (odds((0.5, 1.4)), "6"), (0.5 + 84.8 / 180, "0.971"), (0.5 + 64.6 / 180, "0.859"), (0.971 / 0.029, "33"), (math.degrees(math.atan(11)), "84.8"), (math.degrees(math.atan(2.11)), "64.6")]) and close(odds((0.5, 0.6)), 34, abs_=1), says="(a) 33 to 1. (b) 1.4 instead of 0.6. (c) 0.95, 0.45, 2.11; 6 to 1. (d) The scatter has grown nine times. (e) The usual scatter of pots; as a prior, or from many pairs.")
    # 25 all three together
    wait = [12, 25, 8, 31, 17, 22, 9, 40, 15, 21]
    mean, s, se = _line(wait)
    a(25, mean == 20 and _all([(s, "10.1"), (se, "3.19"), (2.26 * se, "7.2"), (10 + 10 * ln(400), "70"), (10 * ln(2), "7"), (1 - 0.99**6, "0.059"), (6 / (1 - h(0.01)), "6.5")]) and close(4000 / 300 * 20, 270, abs_=5) and close(1 / (1 - (1 - wrong(3, 0.01)) ** 6), 560, abs_=2) and close(_hits(9, 2.262), 0.95, abs_=0.001), says="(a) A reservoir of answers, asked at once. (b) 70, and 7 in the second half. (c) 20, between 13 and 27. (d) About 270. (e) 5.9 per cent; 6.5 bits. (f) Those who left, rounding, rushes, skewed waits.")
