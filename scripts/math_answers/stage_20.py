"""Answer checks of Stage 20, reading and reproducing papers."""

from __future__ import annotations

import itertools
import math
import random
from fractions import Fraction

from . import close, page, rounds_to
from .stage_12 import _all
from .stage_19 import _order

S = "/math/reading-papers/"


# ----- 20.1 the anatomy of a paper's mathematics -----
def _below(paper, box):
    """All boxes on which a box of the map rests, directly or not."""
    found, new = set(), list(paper.get(box, []))
    while new:
        b = new.pop()
        if b not in found:
            found.add(b)
            new += paper.get(b, [])
    return found


def _falls(paper, stone):
    return {b for b in paper if stone in _below(paper, b)}


_SEVEN = {"C6": ["T5", "C"], "T5": ["L2", "L4"], "L4": ["L3", "B"], "L3": ["[7]"], "L2": ["L1", "A"], "R7": ["L2"]}


@page(S + "anatomy-of-a-paper/")
def _(a):
    far = lambda length, width, posts=1: math.hypot(length / 2 / posts, width)  # noqa: E731
    a("problem", rounds_to(far(25, 12.5), "17.7") and far(25, 12.5) <= 1.6 * 20 and rounds_to(far(25, 12.5) / 1.6, "11"), says="17.7")
    a("steps 2 and 3", rounds_to(math.hypot(25, 12.5), "28") and _all([(far(25, 12.5) / 1.6, "11.05"), (far(25, 12.5) / 1.6 + 25 / 1.6, "26.7")]), says="make 26.7 seconds")
    a("step 5", 0.9 * 10 == 9 < far(25, 12.5, 2) < far(25, 12.5) and _all([(far(25, 12.5, 2), "14"), (far(25, 6.25, 2), "8.8")]), says="= 8.8$$ metres")
    error = math.sqrt(16**2 / 103 + 18**2 / 309)
    a("example 1", _all([(error, "1.88"), (6 - 1.96 * error, "2.3"), (6 + 1.96 * error, "9.7"), (0.8 * 70 + 0.2 * 56, "67.2"), (0.4 * 70 + 0.6 * 56, "61.6")]), says="The difference is 5.6 points")

    def looks(rule, values):
        seen = {}
        while len(seen) < 3:
            seen[rule(seen)] = None
            place = list(seen)[-1]
            seen[place] = values[place - 1]
            if seen[place]:
                return len(seen)
        return None

    rule_a = lambda seen: len(seen) + 1  # noqa: E731
    rule_b = lambda seen: 2 if not seen else (3 if seen[2] == 0 else 1) if len(seen) == 1 else ({1, 2, 3} - set(seen)).pop()  # noqa: E731
    problems = list(itertools.product((0, 1), repeat=3))
    one, two = ([looks(rule, v) for v in problems] for rule in (rule_a, rule_b))
    a("example 2", one == [None, 3, 2, 2, 1, 1, 1, 1] and two == [None, 2, 1, 1, 3, 2, 1, 1] and sorted(map(str, one)) == sorted(map(str, two)) and rounds_to(2**100 / 1e30, "1.3"), says="Exactly the same list.")
    a("example 3", rounds_to(2.7 / 0.086, "31") and rounds_to(1 / 0.086, "12"), says="31\\text{ milligrams.}")
    a(1, [m for m in "DAMPCS"] == ["D", "A", "M", "P", "C", "S"], says="D, A, M, P, C, S, and (g) is an A hidden in a P.")

    def together(points, lines):
        seen, new = {0}, [0]
        while new:
            p = new.pop()
            for q in range(points):
                if q not in seen and (min(p, q), max(p, q)) in lines:
                    seen.add(q)
                    new.append(q)
        return len(seen) == points

    thrifty = 0
    for many in range(2, 6):
        every = list(itertools.combinations(range(many), 2))
        for k in range(len(every) + 1):
            for lines in itertools.combinations(every, k):
                falls_apart = together(many, lines) and not any(together(many, set(lines) - {one}) for one in lines)
                assert falls_apart == (together(many, lines) and k == many - 1)
                thrifty += falls_apart
    a(2, thrifty == 1 + 3 + 16 + 125, says="(a) See above. (b) A–B–C. (c) Two routes make a ring, and a ring has a line to spare. (d) Yes, trees.")
    ground = {b for b in _below(_SEVEN, "C6") if b not in _SEVEN}
    a(3, ground == {"A", "B", "C", "[7]", "L1"} and _falls(_SEVEN, "[7]") == {"L3", "L4", "T5", "C6"} and _falls(_SEVEN, "A") == {"L2", "R7", "T5", "C6"} and _below(_SEVEN, "R7") == {"L2", "L1", "A"} and len(set(_SEVEN) | ground) == 11, says="(a) (A), (B), (C), [7], Lemma 1. (b) Lemmas 3 and 4, Theorem 5, Corollary 6. (c) Lemmas 1, 3, 4. (d) Lemmas 1 and 2, and (A). (e) (A), (C), Lemma 1.")
    again = {**_SEVEN, "L4": []}
    a(3, {b for b in _below(again, "C6") if b not in _SEVEN} == {"A", "C", "L1"}, says="(e) (A), (C), Lemma 1.")
    doubts = [1, 5, 2, 3]
    a(4, max(doubts) == 5 and sum(doubts) == 11 and rounds_to(100 * (1 - math.prod(1 - d / 100 for d in doubts)), "10.6") and sum(doubts) - 5 == 6 and 5 / 20 == 0.25, says="(a) 5 to 11 per cent. (b) 10.6. (c) (B), then at most 6. (d) 0.25 per cent.")
    a(5, rounds_to(26.25 ** (1 / (2 - math.log2(3))), "2626"), says='(a) The "if". (b) Which of the three. (c) From where on. (d) That it is an average.')
    a(6, 120 / 2 == 60 and 25000 / 2000 == 12.5 and rounds_to(25000 / 4 / 2000, "3.1"), says="(a) Life, L70B50. (b) 60. (c) 12.5 years and 3.1 years. (d) No.")
    a(7, (60 + 40 * 9) / 100 == 4.2 and rounds_to(10000 / 4.2, "2381") and rounds_to(10000 / 9, "1111"), says="(a) One. (b) M, then said as if it held in general. (c) About 2,400. (d) The machine, the factor nine, the size.")
    a(8, 5e9 * 8 / 64000 == 625000 and _all([(625000 / 86400, "7.2"), (30 * 86400 * 8000 / 1e9, "20.7"), (20 + 30 * 86400 * 8000 / 1e9, "41")]), says="(a) 7.2 days. (b) About 41 GB. (c) It is never switched off, only slow.")
    a(9, 90 * 2 == 180 and rounds_to(365 * 2 / 60, "12") and 10 / 2 == 5, says="(a) A ring. (b) They cannot disagree. (c) 3 and 12 minutes. (d) Every 5 days. (e) Mutual adjustment, mutual citation, testing on the same data.")
    empty = lambda share: 600 * share / 1.56 + 30 / 1.2  # noqa: E731
    a(10, _all([(empty(1 / 4), "121"), (empty(1 / 3), "153"), (empty(0.6), "256"), (100 * 155 * 1.56 / 600, "40"), (4 * 1.56, "6.24")]), says="(a) 121 s; an even share. (b) Yes, 153 s. (c) 256 s. (d) 40 per cent. (e) Get people used to the other doors.")
    small = {"L2": ["L1", "A"], "R7": ["L2"]}
    a(11, sum(all(o.index(u) < o.index(b) for b in small for u in small[b]) for o in itertools.permutations(["L1", "A", "L2", "R7"])) == 2, says="(a) Take out a box with nothing below it, again and again. (b) The numbers cannot grow in a ring. (c) Printed upwards, found downwards. (d) No; 2.")
    a(12, all(((n * n - 1) % 24 == 0) == (n % 2 != 0 and n % 3 != 0) and ((n**4 - 1) % 240 == 0) == (math.gcd(n, 30) == 1) for n in range(1, 2000)) and 624 == 26 * 24 and 1224 == 51 * 24 and 7**4 - 1 == 10 * 240, says="(c) If n is not divisible by 2 or 3. (d) 26 · 24 and 51 · 24. (e) Yes. (f) Exactly those without a common divisor with 30.")

    def wins(bar, known):
        if bar not in known:
            known[bar] = False
            for col, high in enumerate(bar):
                for row in range(high):
                    if (col, row) != (0, 0) and not known[bar]:
                        known[bar] = not wins(tuple(min(h, row) if c >= col else h for c, h in enumerate(bar)), known)
        return known[bar]

    a(13, all(wins((rows,) * cols, {}) == (rows * cols > 1) for rows in range(1, 5) for cols in range(1, 6)) and not wins((2, 1), {}) and close((2**0.5) ** 2, 2), says="(a) True; C is not needed. (b) Yes. (c) Steal the answer. (d) Which one, and how.")
    size = lambda n: math.ceil(math.log2(n) ** 5)  # noqa: E731
    a("paper", _order(31 % 29, 29) == 28 > math.log2(31) ** 2 and all(math.gcd(31, r) > 1 or _order(31 % r, r) <= math.log2(31) ** 2 for r in range(2, 29)) and math.floor(math.sqrt(28) * math.log2(31)) == 26 and [math.comb(9, k) % 9 for k in range(10)] == [1, 0, 0, 3, 0, 0, 3, 0, 0, 1], says="(b) r = 29, 26 polynomials")
    a("paper, footnote", size(5690034) == 5690034 and size(5690035) == 5690034 and _all([(math.log2(5690034), "22.44"), (math.log2(5690034) ** 5, "5690033.6"), (math.log2(5690035) ** 5, "5690033.9")]), says="(c) Exactly right.")


# ----- 20.2 notation you have never seen -----
def _ends(row):
    return [i + d for i, d in enumerate(row)]


def _jugglable(row):
    return len({e % len(row) for e in _ends(row)}) == len(row)


def _tricks(balls, many):
    """All rows of so many digits that can be juggled with exactly so many balls."""
    return {row for row in itertools.product(range(balls * many + 1), repeat=many) if sum(row) == balls * many and _jugglable(row)}


def _deciding(weights, quota):
    """For each voter the chance that turning its vote round changes the result."""
    everybody = list(itertools.product((0, 1), repeat=len(weights)))
    won = lambda x: sum(w * v for w, v in zip(weights, x)) >= quota  # noqa: E731
    return [Fraction(sum(won(x) != won((*x[:i], 1 - x[i], *x[i + 1 :])) for x in everybody), len(everybody)) for i in range(len(weights))]


def _heaps(n, k):
    return int(n == k) if n == 0 or k == 0 else k * _heaps(n - 1, k) + _heaps(n - 1, k - 1)


def _rings(n, k):
    return int(n == k) if n == 0 or k == 0 else (n - 1) * _rings(n - 1, k) + _rings(n - 1, k - 1)


def _cube(moves):
    """Where each sticker of a cube with 27 pieces goes. Letters R and U, a prime for backwards."""
    turn = {"R": lambda v: (v[0], v[2], -v[1]), "U": lambda v: (-v[2], v[1], v[0])}
    side = {"R": 0, "U": 1}
    stickers = [(p, tuple(p[k] if k == axis else 0 for k in range(3))) for p in itertools.product((-1, 0, 1), repeat=3) for axis in range(3) if p[axis]]
    result = {}
    for start in stickers:
        s = start
        for move in moves:
            for _ in range(3 if len(move) > 1 else 1):
                if s[0][side[move[0]]] == 1:
                    s = (turn[move[0]](s[0]), turn[move[0]](s[1]))
        result[start] = s
    return result


def _rounds(moves, right=lambda start, end: start == end):
    once, now, count = _cube(moves), _cube(moves), 1
    while not all(right(a, b) for a, b in now.items()):
        now, count = {a: once[b] for a, b in now.items()}, count + 1
    return count


@page(S + "notation-you-have-never-seen/")
def _(a):
    row = lambda text: [int(c) for c in text]  # noqa: E731
    a("step 4", _ends(row("531531")) == [5, 4, 3, 8, 7, 6] and _ends(row("432")) == [4, 4, 4], says="*Three balls come down at once*")
    a("steps 5 and 6", rounds_to((5 / 3) ** 2, "2.8") and all(sum(row(t)) / len(t) == 3 and _jugglable(row(t)) for t in ("3", "51", "531", "441")) and sum(row("97531")) / 5 == 5, says="it needs *five* balls")
    given = [0.7, 0.8, 0.6, 0.2]
    logs = [-math.log(p) for p in given]
    a("example 1", _all([*zip(logs, ("0.357", "0.223", "0.511", "1.609")), (sum(logs) / 4, "0.675"), (math.log(3), "1.10"), (math.log2(3), "1.58"), (math.log10(3), "0.48")]) and logs[3] > sum(logs) / 2, says="0.675")
    council = _deciding([4, 4, 4, 2, 2, 1], 12)
    a("example 2", council == [Fraction(5, 16)] * 3 + [Fraction(3, 16)] * 2 + [0] and _deciding([1, 1, 1], 2) == [Fraction(1, 2)] * 3, says="**Answer:** 3/16 and 5/16.")
    outside = lambda z: math.erfc(z / math.sqrt(2))  # noqa: E731
    pins = [7.97, 8.05, 8.01, 7.95, 8.02, 7.99, 8.04, 7.96, 8.06, 7.95]
    mean = sum(pins) / 10
    a("example 3", _all([(100 * outside(0.5), "62"), (outside(2.5), "0.0124"), (1 / outside(2.5), "81"), (mean, "8.00"), (math.sqrt(sum((p - mean) ** 2 for p in pins) / 9), "0.042")]), says="0.0124")
    a(1, [_jugglable(row(t)) for t in ("423", "633", "543", "52", "7333", "40")] == [True, True, False, False, True, True] and _jugglable(row("534")) and all(_jugglable(row(t)) for t in ("453", "345", "531", "315", "153")), says="(a) 423 with 3, 633 with 4, 7333 with 4, 40 with 2. (b) 534. (c) Two balls in one hand. (d) One.")
    x = [5, 9, 2, 7]
    a(2, max(x) == 9 and x.index(max(x)) + 1 == 2, says="the first is 9 and the second 2")
    a(3, (abs(-3), len({2, 3, 5, 7}), 1 * 4 - 2 * 3, abs(3 + 4j), 12 % 3 == 0, [n for n in range(1, 21) if n % 7 == 0], 3**2 - 1) == (3, 4, -2, 5, True, [7, 14], 8), says="3; 4; −2; 5; true; 7 and 14; the chance of rain given cloud; 8.")
    f = lambda v: 2 * v + 6  # noqa: E731
    a(4, f(2) == 10 and f(10) == 26 and f(f(1)) == 22 and f(1) ** 2 == 64 and close(math.sin(math.pi / 6), 0.5) and rounds_to(5.2**2, "27"), says="(a) The way back. (b) One over. (c) Twice. (d) Squared. (e) Back, and squared. (f) Labels.")
    a(5, [min(max(v - 500, 0), 10000) for v in (300, 2000, 20000)] == [0, 1500, 10000] and all(min(p, q) + max(p, q) == p + q for p in range(-5, 6) for q in range(-5, 6)), says="(a) Smaller, larger, the positive part. (b) The negative part; $$\\lvert x\\rvert$$. (d) 0, 1,500, 10,000. (e) No, it is the same with 0 and 1.")
    a(6, _all([(100 * 0.00015 / 6.6743, "0.0022"), (math.hypot(0.0004, 0.0009), "0.00098"), (0.0015 / math.hypot(0.0004, 0.0009), "1.5"), (12.48 * 3, "37.44")]), says="(a) The uncertainty in the last digits. (b) 2.7183(4), 1.5(2) · 10². (c) 0.0022 per cent; no, it is exact. (d) No. (e) It multiplied.")

    def tail(t, free):
        n = 40000
        c = math.gamma((free + 1) / 2) / math.sqrt(free * math.pi) / math.gamma(free / 2)
        return 1 - 2 * sum(c * (1 + (t * (k + 0.5) / n) ** 2 / free) ** (-(free + 1) / 2) for k in range(n)) * t / n

    a(7, _all([(tail(2.10, 38), "0.042"), (tail(2.10, 38) / 2, "0.021"), (tail(2.50, 24), "0.020"), ((1 + 2 * 4.21 / 57) ** (-57 / 2), "0.0197"), (2.10 * math.sqrt(2 / 20), "0.664")]), says="(a) Students minus groups; before it groups minus one. (b) 4 and 80. (c) Yes. (d) 0.0197. (e) Tested on one side only.")
    round_, undo = ["R", "U", "R'", "U'"], ["U", "R", "U'", "R'"]
    kind = lambda s: sum(map(abs, s[0]))  # noqa: E731
    a(8, _rounds(round_) == 6 and _rounds(["R", "U"]) == 105 and _rounds(round_ + undo) == 1 and _rounds(round_, lambda s, e: kind(s) != 2 or s == e) == 3 and _rounds(round_, lambda s, e: kind(s) != 3 or s[0] == e[0]) == 2 and _rounds(round_, lambda s, e: kind(s) != 3 or s == e) == 6, says="(a) Backwards, or another face; do R, then R′. (b) From the right. (c) U R U′ R′. (d) 3, 2, 6. (e) 3, 5, 7.")
    a(9, _all([(15 * math.sin(math.radians(50)), "11.5"), (28 * math.sin(math.radians(50)), "21.4")]), says="(a) New: G28, RA, BKN, M. (b) Minus 1. (c) Gusts up to 28. (d) 11.5 and 21.4 knots. (e) A landing beyond the limit.")
    a(10, _all([(-math.log10(0.001), "3"), (math.log2(1e6), "20"), (math.log(50000), "10.8"), (math.log2(50000), "15.6"), (math.log10(50000), "4.7"), (2.10 / math.log(2), "3.03"), (math.exp(2.10), "8.17"), (2**3.03, "8.17")]), says="(a) 10. (b) 2. (c) e. (d) Equally good, if A used ln. (e) Any.")
    fall = lambda v, m: math.prod(v - i for i in range(m))  # noqa: E731
    a(11, (fall(5, 2), fall(5, 3), fall(7, 2), fall(3, 4)) == (20, 60, 42, 0) and all(fall(v + 1, m) - fall(v, m) == m * fall(v, m - 1) for v in range(12) for m in range(1, 6)) and sum(k**2 for k in range(10)) == 285 and sum(k**3 for k in range(10)) == 2025 == 45**2, says="(a) Falling factors. (b) The slope of a power. (d) 285. (e) 2,025.")

    def exchange(r, i):
        r, j = list(r), (i + 1) % len(r)
        r[i], r[j] = r[j] + 1, r[i] - 1
        return tuple(r)

    path = lambda r: [r := exchange(r, i) for i in (0, 1, 0)]  # noqa: E731
    a(12, path((3, 3, 3)) == [(4, 2, 3), (4, 4, 1), (5, 3, 1)] and path((5, 5, 5)) == [(6, 4, 5), (6, 6, 3), (7, 5, 3)] and all(exchange(r, i) in _tricks(3, 3) for r in _tricks(3, 3) for i in range(3) if r[i]), says="(a) 423, 441, 531. (b) The ends are only exchanged. (c) 753 with five balls. (d) Nothing. (e) The sum of the squares falls until all digits are equal.")
    a(13, len(_tricks(1, 3)) == 7 and all(len(_tricks(b, n)) == (b + 1) ** n - b**n for b in (1, 2, 3) for n in (1, 2, 3)), says="(a) 2b + 1. (b) 7. (c), (d) $$(b+1)^n - b^n$$.")
    a("paper", _heaps(4, 2) == 7 and _rings(4, 2) == 11 and _heaps(5, 2) == 15 and _rings(5, 2) == 50 and [_heaps(3, k) for k in (3, 2, 1)] == [1, 3, 1] and sum(j * k for j in (1, 2, 3) for k in range(1, j + 1)) == 25, says="(d) 15 and 50")
    a("paper (c)", all(sum(math.comb(n, k.bit_length() - 1) for k in range(1, 2 ** (n + 1))) == 3**n for n in range(1, 9)), says="1 + 4 + 4 = 9 = 3")
    products = lambda n, k: sum(math.prod(c) for c in itertools.combinations(range(1, n + 1), k))  # noqa: E731
    a("paper (e)", products(4, 3) == 50 and products(4, 4) == 24 and sum(math.prod(c) for c in itertools.combinations_with_replacement((1, 2, 3), 3)) == 90 and all(products(n, k) == _rings(n + 1, n + 1 - k) for n in range(1, 7) for k in range(n + 1)), says="(e) It must be $$C_3(4)$$.")
