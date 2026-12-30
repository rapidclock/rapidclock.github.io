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
