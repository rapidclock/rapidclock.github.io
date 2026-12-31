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
