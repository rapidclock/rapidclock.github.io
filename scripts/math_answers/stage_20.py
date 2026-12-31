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
    again = {**_SEVEN, "L4": ["L1"]}
    a(3, {b for b in _below(again, "C6") if b not in _SEVEN} == {"A", "C", "L1"}, says="(e) (A), (C), Lemma 1.")
    doubts = [1, 5, 2, 3]
    a(4, max(doubts) == 5 and sum(doubts) == 11 and rounds_to(100 * (1 - math.prod(1 - d / 100 for d in doubts)), "10.6") and sum(doubts) - 5 == 6 and 5 / 20 == 0.25, says="(a) 5 to 11 per cent. (b) 10.6. (c) (B), then at most 6. (d) 0.25 per cent.")
    a(5, rounds_to(26.25 ** (1 / (2 - math.log2(3))), "2626"), says='(a) The "if". (b) Which of the three. (c) From where on. (d) That it is an average.')
    a(6, 120 / 2 == 60 and 25000 / 2000 == 12.5 and rounds_to(25000 / 4 / 2000, "3.1"), says="(a) Life, L70B50. (b) 60. (c) 12.5 years and 3.1 years. (d) No.")
    a(7, (60 + 40 * 9) / 100 == 4.2 and rounds_to(10000 / 4.2, "2381") and rounds_to(10000 / 9, "1111"), says="(a) One. (b) M, then C four times, said as if it held in general. (c) About 2,400. (d) The machine, the factor nine, the size.")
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


# ----- 20.3 filling the gaps -----
def _spoke(R, r, w, turn):
    """The true length of a spoke as the distance of two points in space."""
    t = math.radians(turn)
    return math.dist((R, 0, 0), (r * math.cos(t), r * math.sin(t), w))


def _crossed(k, r, R=301, holes=16):
    """How many spokes of the other lean one spoke meets on its side of the wheel."""
    at = lambda radius, place: complex(radius * math.cos(math.tau * place / holes), radius * math.sin(math.tau * place / holes))  # noqa: E731
    a, b = at(r, 0), at(R, k)
    count = 0
    for j in range(1, holes, 2):
        c, d = at(r, j), at(R, j - k)
        u, v, g = b - a, d - c, c - a
        det = u.real * v.imag - u.imag * v.real
        if abs(det) > 1e-9:
            s, t = (g.real * v.imag - g.imag * v.real) / det, (g.real * u.imag - g.imag * u.real) / det
            count += 0 < s < 1 and 0 < t < 1
    return count


def _touching(corners):
    """The radii of the three circles that touch each other and two sides each."""
    a, b, c = (math.dist(*(corners[j] for j in range(3) if j != i)) for i in range(3))
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    r = area / s
    middle = [(a * x + b * y + c * z) / (2 * s) for x, y, z in zip(*corners)]
    d = [math.dist(middle, p) for p in corners]
    return [r / (2 * (s - side)) * (s - r + 2 * far - sum(d)) for side, far in zip((a, b, c), d)], area, r


def _waiting(order, people=None):
    now = total = 0
    for minutes in order:
        now += minutes
        total += now * (people or {}).get(minutes, 1)
    return total


@page(S + "filling-the-gaps/")
def _(a):
    card = lambda R, r, w, t, sign=-1: math.sqrt(R * R + r * r + w * w + sign * 2 * R * r * math.cos(math.radians(t)))  # noqa: E731
    R, r, w = 301, 29, 35
    a("the card", all(close(card(R, r, side, t), _spoke(R, r, side, t)) for side in (0, 20, 35) for t in range(0, 181, 5)) and _all([(card(R, r, w, 67.5), "293.2"), (card(R, r, 20, 67.5), "291.8"), (card(R, r, w, 67.5, 1), "315"), (card(R, r, 0, 67.5), "291.1")]), says="**292 millimetres**")
    a("the crossings", all(_crossed(k, hub) == k for k in (1, 2, 3) for hub in (15, 29, 45, 60)) and _crossed(0, 29) == 0, says="**There are exactly k of them.**")
    wheel = lambda x: (1 + x) * (1 - x * x) / 2  # noqa: E731
    wind = 0.5 * 1.2 * math.pi * 4 * 8**3
    a("example 1", close(wheel(1 / 3), 16 / 27) and max(wheel(k / 3000) for k in range(3001)) <= 16 / 27 + 1e-12 and _all([(wind, "3860"), (wind * 16 / 27, "2288"), (4 * math.pi, "12.57"), (16 / 27, "0.593")]), says="2{,}288")
    share = [0.1 * 0.9**n for n in range(2000)]
    a("example 2", all(close(18 * p, 20 * q) for p, q in zip(share, share[1:])) and close(sum(share), 1) and close(sum(n * p for n, p in enumerate(share)), 9) and close(9 / 18 * 60, 30) and close(0.95 / 0.05, 19) and close(0.9 + 0.81 / 0.2, 4.95) and rounds_to(4.95 / 18 * 60, "16.5"), says="9/18 of an hour")
    even, area, big = _touching([(0, 0), (60, 0), (30, 30 * math.sqrt(3))])
    three = lambda radii: math.pi * sum(v * v for v in radii)  # noqa: E731
    thin, slim, wide = _touching([(0, 100), (-10, 0), (10, 0)])
    row = [wide * (1 - 2 * wide / 100) ** k for k in range(3)]
    a("example 3", _all([(even[0], "10.98"), (three(even), "1136"), (area, "1559"), (big, "17.32"), (big / 3, "5.77"), (three([big, big / 3, big / 3]), "1152"), (100 * three(even) / area, "72.9"), (100 * three([big, big / 3, big / 3]) / area, "73.9"), (three(thin), "357"), (three(row), "546"), (row[1], "7.41"), (row[2], "6.07")]) and close(even[0], 15 * (math.sqrt(3) - 1)), says="together **546**")
    x = (3 + math.sqrt(5)) / 2
    a(1, all(close(x**k + x**-k, v) for k, v in ((1, 3), (2, 7), (3, 18), (4, 47), (5, 123))), says="**123**")
    a(2, 9 - 7 == 2 and (1 - 2**3) / (1 - 2) == 7 and sum(p * q for p, q in itertools.combinations((1, 2, 3), 2)) == 11 and sum(p * q for p, q in itertools.permutations((1, 2, 3), 2)) == 22, says="Square, geometric series, parts, logarithm, zero and triangle, counted twice. The condition q ≠ 1 is missing in (b).")
    a(3, close(math.sqrt(6 * 3 * 2 * 1), 6) and all(sum(Fraction(1, j * (j + 1)) for j in range(1, n + 1)) == Fraction(n, n + 1) for n in range(1, 30)), says="(c) and (d) are false. In (d) the first test passed. *Two equal things is the most comfortable test, and it sees the least.*")
    a(4, 1**3 * 2 < 1 * 2**3 and all(close(max(p, q), (p + q + abs(p - q)) / 2) for p in range(-4, 5) for q in range(-4, 5)) and close(3**2, 12 * math.sqrt(3) * math.sqrt(3) / 4), says="Yes, no, yes, yes, no.")
    steps = lambda n: 3 * n + 40 * math.sqrt(n) + 7  # noqa: E731
    a(5, all(steps(n) <= min(50 * n, 80 * n, 40 * n + 40 * math.sqrt(n)) + 1e-9 for n in range(1, 3000)) and steps(1) == 50 and close(steps(10000) / 10000, 3.4007), says="(a) 40 and 80. (b) **50**. (c) 3.4007. (d) C + 1 ≤ C. The constant grows with n, so it is none.")
    came, family = (40, 10, 25, 5, 15), {25: 3}
    orders = list(itertools.permutations(came))
    a(6, (_waiting(came), _waiting(sorted(came)), min(map(_waiting, orders))) == (340, 200, 200) and min(orders, key=lambda o: _waiting(o, family)) == (5, 25, 10, 15, 40) and (_waiting((5, 25, 10, 15, 40), family), _waiting(sorted(came), family)) == (285, 310), says="(a) 68 and 40 minutes. (b) The sum falls by a − b. (c) Because among finitely many orders one is the best. (d) 5, 25, 10, 15, 40.")
    wanted = (12, 14, 15, 17, 18, 18, 20, 21, 22, 23, 24, 25, 26, 28, 30, 31, 33, 36, 40, 47)
    profit = lambda q, rest=0: sum(3.6 * min(q, d) + rest * max(q - d, 0) for d in wanted) / 20 - 2.1 * q  # noqa: E731
    a(7, max(range(60), key=profit) == 22 and max(range(60), key=lambda q: profit(q, 1.4)) == 28 and sum(wanted) == 500 and _all([(profit(22), "25.62"), (profit(21), "25.56"), (profit(23), "25.50"), (2.1 / 3.6, "0.583"), (0.7 / 2.2, "0.318")]), says="(a) All and almost none ✓. (b) The last basket must bring as much as it costs. (c) **22**. (d) 28. (e) Annoyed customers, and only twenty days.")
    many = 20000
    longer = sum((1 - v) / v for v in (0.5 + (k + 0.5) / (2 * many) for k in range(many))) / many
    a(8, close(longer, 2 * math.log(2) - 1, abs_=1e-6) and rounds_to(longer, "0.386"), says="(b) Both breaks in the right half. (c) Yes, seen on a ring. (e) No, it is **2 ln 2 − 1 = 0.386**.")
    p, q = 300 - math.sqrt(15000), 300 + math.sqrt(15000)
    a(9, _all([(p, "177.5"), (q, "422.5")]) and close(p * q * 0.8 / 2, 30000) and close(300 - p + 400 + 500 - q, 600) and rounds_to(300 + math.sqrt(30000), "473") and 100000 > 300**2, says="(b) −f. (c) f must not jump. (d) From the corner between 300 and 500: 177.5 and 422.5 metres. It is the only such line.")
    bent = lambda at: 500 * at * (3 - at)  # noqa: E731
    a(10, max(bent(k / 1000) for k in range(2001)) == bent(1.5) == 1125 and bent(1) == 1000 and max(250 * k / 100 * (4 - k / 100) for k in range(401)) == 1000, says="(a) 1,000 at x = 2. (b) 1,000. (c) **1,125** at x = 1.5, more than the wood can bear. (d) Symmetry finds candidates. It does not say whether they are peaks or valleys.")
    primes = lambda n: [v for v in range(2, n + 1) if n % v == 0 and all(v % u for u in range(2, int(v**0.5) + 1))]  # noqa: E731
    a(11, primes(923) == [13, 71] and primes(21) == [3, 7] and primes(101) == [101] and primes(16901) == [16901] and all(v % 4 == 1 for m in range(1, 60) for v in primes(m * m + 1) if v > 2), says='(a) One prime divisor leaves 3 and is new. (c) 21 = 3 · 7, because 3 · 3 leaves 1. (d) With a square instead. *"In the same way" was true once and false once, and nothing on the page tells which.*')
    ball = [(t, u) for t in ((k + 0.5) / 400 for k in range(400)) for u in ((k + 0.5) * math.tau / 400 for k in range(400))]
    cube = sum(t + math.sqrt(1 - t * t) * (abs(math.cos(u)) + abs(math.sin(u))) for t, u in ball) / len(ball)
    a(12, close(cube, 1.5, abs_=1e-3) and rounds_to(math.sqrt(3), "1.73") and close(1.8 / 4, 0.45), says="(a) All heights are equally likely. (b) In once, out once. (c) ½ = 2 · ¼. (d) πR² and **1.5**, between 1 and 1.73. (e) No, less than 0.45.")
    a(13, (6.5 - 1.5, 6.5 + 1.5) == (5, 8), says="(a) (1) to (3) are true. (b) **s = 6.5 and t = 1.5**. (c) E lies outside, F inside. (d) By a second figure. *The gap was hidden in the drawing, and there one looks last.*")
    best = lambda s, m: (s * math.log(s / (s + m)) if s else 0) + m * math.log(m / (s + m))  # noqa: E731
    rows, below = ((6, 3, 1), (0, 1, 9)), (6, 4, 10)
    pairs = [(seen, sum(line) * c / 20) for line in rows for seen, c in zip(line, below)]
    top = [best(*pair) for pair in pairs]
    plain = [best(s, m) if s >= m else -(s + m) * math.log(2) for s, m in pairs]
    a("paper", _all([*zip(top, ("-5.73", "-3.37", "-2.70", "0", "-1.91", "-9.12")), (plain[2], "-4.16"), (plain[3], "-2.08"), (plain[4], "-2.08"), (sum(top), "-22.83"), (sum(plain), "-26.54"), (100 * (sum(plain) / sum(top) - 1), "16"), (math.log(0.2), "-1.609")]), says="**16 per cent**")


# ----- 20.4 testing a claim -----
def _room(value, places):
    """The two ends of everything that is printed as this value with so many decimals."""
    return value - 0.5 * 10**-places, value + 0.5 * 10**-places


def _touch(result, places, *factors):
    """Whether a product of rounded factors, given as (value, decimals), can be printed as the result."""
    low = math.prod(_room(*f)[0] for f in factors)
    high = math.prod(_room(*f)[1] for f in factors)
    a, b = _room(result, places)
    return low <= b and a <= high


def _marked(mean, n, places=2):
    """Whether a mean of n whole numbers can be printed like this: tried with every sum near it."""
    around = round(mean * n)
    return any(abs(s / n - mean) <= 0.5 * 10**-places + 1e-12 for s in range(around - 3, around + 4))


@page("/math/reading-papers/testing-a-claim/")
def _(a):
    a("story", 8000 * 0.110 * 4000 == 3_520_000 and close(8000 * 0.070 * 4000, 2_240_000) and close(14e6 / 8000 / 4000, 0.4375) and 14e6 / 3500 == 4000 and close(2.24e6 / 3500, 640) and close(14 / 2.24, 6.25) and 25000 / 4000 == 6.25 and _all([(340000 / 14e6, "0.024"), (340000 / 2.24e6, "0.152"), (100 * 70 / 110, "64")]))
    a("the room of the saving", _all([(7950 * 0.069 * 3950 / 1e6, "2.17"), (8050 * 0.071 * 4050 / 1e6, "2.31"), (0.5 / 80 + 1 / 70 + 50 / 4000, "0.033")]))
    a("which means can occur", not _marked(2.35, 7) and _marked(2.29, 7) and _marked(2.43, 7) and min(n for n in range(1, 99) if _marked(2.35, n)) == 17 and [sum(_marked(3 + e / 100, n) for e in range(100)) for n in (7, 8, 20, 28, 90, 100, 120)] == [7, 12, 20, 28, 90, 100, 100])
    after = lambda q, d=0.1: d * q / (d * q + 1 - d)  # noqa: E731
    a("after a passed test", _all([(100 * after(0.2), "2.2"), (100 * after(0.9), "9.1"), (100 * after(1), "10"), (100 * after(0.04), "0.4")]))
    error = math.sqrt((3.1**2 + 2.9**2) / 20)
    ends = math.sqrt((3.05**2 + 2.85**2) / 20), math.sqrt((3.15**2 + 2.95**2) / 20)
    fromt = 14.35 - 2.695 * ends[1], 14.35 - 2.685 * ends[0]
    shares = 14.35 / 1.225, 14.35 / 1.215
    a("example 1", _marked(14.35, 20) and not _marked(11.08, 20) and [s / 20 for s in range(220, 245) if max(fromt[0], shares[0]) <= s / 20 <= min(fromt[1], shares[1])] == [11.75, 11.80] and _all([(error, "0.949"), (3.27 / error, "3.44"), (3.27 / ends[1], "3.39"), (3.27 / ends[0], "3.50"), (2.55 / error, "2.69"), (14.35 / 11.08, "1.295"), (14.35 / 11.80, "1.22"), (fromt[0], "11.75"), (fromt[1], "11.84"), (shares[0], "11.71"), (shares[1], "11.81")]))
    a("example 2", 160 * 90 * 4 == 57600 and close(160 * 90 * 45 / 25, 25920) and 3000 * 12 * 1.5 == 54000 and _all([(100000 / 54000, "1.85"), (22000 / 54000 * 60, "24"), (100000 / 14400, "6.9")]) and 2500 * 12 * 1.0 * 1.85 == 55500)
    a("example 3", not _marked(22.17, 25) and _marked(22.17, 24) and _marked(22.17, 300) and close(22.17 * 300, 6651) and close(25 * 22.17, 554.25))
    a(1, _all([(210 / 42.195, "4.977"), (0.977 * 60, "59"), (42.195 / 3.5, "12.1"), (42.195 * 4.75, "200.4"), ((4 + 59 / 60) * 42.195, "210.3")]), says="(a) Two; the pace and the speed are children. (b) The 4:45 must be 4:59. (c) For 3:20. (d) No, it is 14 seconds too fast for each kilometre.")
    a(2, 45e6 / 60000 == 750 and _all([(750 / 365, "2"), (4.5e6 / 60000 / 365 * 1000, "205"), (800 / 250, "3.2"), (800 / 60, "13"), (10000 / 365, "27"), (12 / 44, "0.27"), (100 * 12 / 44 / 0.5, "55")]), says="(a) No, ten times too much. (b) and (c) can be true. (d) No, at least ten times too much.")
    a(3, [_marked(m, n) for m, n in ((4.28, 18), (4.35, 18), (3.45, 40), (3.46, 40), (0.35, 8), (0.17, 12), (0.45, 21))] == [True, False, True, False, False, True, False] and not _marked(3.7, 5, 1) and all(_marked(4 + e / 100, 150) for e in range(100)), says="Possible are 4.28, 3.45 and 17 per cent. Not possible are 4.35, 3.46, 35 per cent, 45 per cent and 3.7. (e) Nothing.")
    a(4, _touch(8.9, 1, (2.4, 1), (3.7, 1)) and not _touch(320, -1, (88, 0), (3.5, 1)) and rounds_to(100 * 98 / 1940, "5.1") and _touch(1.8, 1, (1.3, 1), (1.3, 1)) and _all([(87.5 * 3.45, "301.9"), (88.5 * 3.55, "314.2"), (1.33**2, "1.77")]), says="(a) and (d) fit, (b) and (c) do not.")
    rolls = lambda n: sum(6 in roll for roll in itertools.product(range(1, 7), repeat=n)) / 6**n  # noqa: E731
    a(5, all(close(rolls(n), 1 - (5 / 6) ** n) for n in (1, 2, 3, 4)) and all(len(list(itertools.combinations(range(n), 2))) == n * (n - 1) // 2 for n in range(1, 8)) and all(close(1 / (1 / x + 1 / y), x * y / (x + y)) for x in (2, 3, 5) for y in (4, 7)) and close((2 * 3 + 5 * 4) / 7, sum([3, 3, 4, 4, 4, 4, 4]) / 7), says="Units, ceiling, special case, swap, special case. No single test finds all five.")
    a(6, _all([(2e9 / (365 * 24 * 60), "3805"), (2e9 / 3e6, "667"), (2e9 / 3e6 / 365, "1.8"), (2e9 / 3e6 / 60, "11.1"), (2e9 / (11 * 365) / 1000, "498")]) and close(2e9 / (11 * 365) / 3e6, 1 / 6, rel=0.01), says="(a) It fits, but it is a child. (b) 667 minutes a year, 1.8 a day. (c) 11 hours a year. (d) About 500,000, one in six.")
    a(7, close(20 * 3.7, 74) and _all([(74 / 19.25, "3.84"), (0.8 * 74 / 19.25, "3.1"), (4 * 0.8 * 19.25, "61.6"), (61.6 / 74, "0.83"), (50 * 3.7 / 0.2, "925"), (0.2 * 300 / 3.7, "16"), (74 / 0.3, "247")]), says="(a) 3.8 times. (b) About three times. (c) Yes, that fits. (d) Impossible, the number is at least three times too high.")
    a(8, close(4e6 * 0.001, 4000) and _all([(20 * math.log2(1000), "199"), (20 * math.log2(10000), "266"), (20 * math.log2(10), "66"), (4000 * 2**10 / 1e6, "4.1")]), says="(a) 4,000. (b) 200 minutes. (c) 66 minutes. (d) After 66 minutes; drying, because then they do not double. (e) It answers another question.")
    sea, land, europe = 1207 * 230 + 3000 * 80, 1_700_000 + 80_000 + 20_000, 120 * 200 + 300_000
    a(9, (sea, land, sea + land) == (517610, 1800000, 2317610) and 2 * (sea + land + europe) == 5283220 and divmod(5283220, 48) == (110067, 4) and 5283220 - 110060 * 48 == 340 and 110340 * 48 == 5296320 and _all([(1.7e6 / 4 * 1.5 / 1000, "638"), (1.7e6 / 4 * 1.5 / 25000, "25.5"), (5283220 * 0.8 / 1000, "4227"), (5283220 * 0.8 / 500, "8453")]), says="(a) It is right. (b) Counted: ships and soldiers on foot. Half of the sum is an assumption. (c) 110,067; the 340 is a remainder. (d) 640 km, 25 days. (e) If the food cannot suffice, the number is wrong.")
    a(10, close(0.7 * 83, 58.1) and _all([(58.1 / 150 * 60, "23"), (5 * 58.1, "290"), (100 * 30 / 83, "36"), (58.1 / (35 / 60), "100")]) and 150 / 5 == 30 and 30 / 0.2 == 150, says="(a) 58.1 kWh, at least 23 minutes. (b) Impossible for this car, possible for one with 290 kW. (c) Yes; two claims were mixed. (d) 100 kW.")
    endings = lambda n: len({f"{Fraction(k, n) - Fraction(k, n).__floor__():.2f}"[-2:] for k in range(n)})  # noqa: E731
    a(11, all(endings(n) == n for n in range(1, 100)) and _all([(0.28**2, "0.078")]) and sum(_marked(3 + e / 100, 84) for e in range(100)) == 84 and _marked(4.29, 84) and _marked(4.29, 28), says="(b) 7.8 per cent. (c) Grid of 1/84, it finds only one mistake in six. (d) One decimal: n below 10. Three: n below 1,000.")
    digits = (15, 3, 5, 4, 6, 12, 4, 3, 5, 3)
    far = lambda ks: sum(math.comb(60, k) * 0.2**k * 0.8 ** (60 - k) for k in ks)  # noqa: E731
    a(12, sum(digits) == 60 and digits[0] + digits[5] == 27 and _all([(math.sqrt(9.6), "3.1"), (15 / math.sqrt(9.6), "4.8"), (5 / math.sqrt(12), "1.4"), (5 / math.sqrt(12 * 60), "0.2"), (0.8**60 * 1e6, "1.5"), (far(range(27, 61)) * 1e5, "1"), (200 * (1 - far(range(6, 19))), "7")]), says="(a) 12 ± 3.1. (b) 4.8 standard deviations, no chance. (c) Rounding by eye; for the mean it is harmless. (d) 1.5 in a million, very suspicious. (e) About seven honest helpers get into trouble.")
    spread = lambda m, n=30: math.sqrt((7 - m) * (m - 1) * n / (n - 1))  # noqa: E731
    answers = [7] * 26 + [1] * 4
    middle = sum(answers) / 30
    a(13, close(middle, 6.2) and close(math.sqrt(sum((x - middle) ** 2 for x in answers) / 29), spread(6.2)) and _all([(spread(2.1), "2.36"), (spread(6.2), "2.07")]) and all(sum((x - sum(t) / 4) ** 2 for x in t) / 4 <= (7 - sum(t) / 4) * (sum(t) / 4 - 1) + 1e-9 for t in itertools.product(range(1, 8), repeat=4)), says="(c) At most 2.36, so 2.9 is impossible. (d) Possible, with nearly all answers at the two ends.")
    energy = lambda watts, hours: 1.58 * hours * watts / 1000  # noqa: E731
    runs = 979e6 / 300e3
    a("paper", _all([(energy(1415.78, 12), "27"), (0.954 * energy(1415.78, 12), "26"), (energy(1515.43, 274120), "656347"), (0.954 * energy(1515.43, 274120), "626155"), (626155 / 126000, "4.97"), (runs * 10, "32633"), (32623 * 4.5, "146804"), (8 * 274120 / 32633, "67"), (64 * 79.2 / (16 * 96), "3.3"), (626155 / 33544, "18.7"), (33544 / 126000, "0.27"), (626155 / 7096, "88"), (117480 * 0.2855296, "33544"), (117780 * 0.2855296, "33630")]) and close(runs * 84, 274120) and close(979e6 * 12 / 100e3, 117480) and close(32633 * 4.5, 146848.5))


# ----- 20.5 a derivation together -----
_GAS = 8.31e7


def _shift(t, radius, k, temperature, number=6.02e23):
    """Einstein's mean square along one axis after t seconds, in square centimetres."""
    return _GAS * temperature / number * t / (3 * math.pi * k * radius)


def _throws(start, times, right=0.5):
    """The heap of balls after so many throws of a coin, on average."""
    heap = dict(start)
    for _ in range(times):
        new = {}
        for place, many in heap.items():
            new[place + 1] = new.get(place + 1, 0) + right * many
            new[place - 1] = new.get(place - 1, 0) + (1 - right) * many
        heap = new
    return heap


_RINGS = [(34, 0.063), (78, 0.167), (106, 0.214), (103, 0.210), (75, 0.150), (49, 0.100), (30, 0.054), (17, 0.028), (9, 0.014)]
_FIRST = [(30, 8.9, 50.2, 66), (60, 13.4, 113.5, 59), (90, 14.2, 128, 78), (120, 15.2, 144, 89)]
_SECOND = [(30, 8.4, 45, 68), (60, 11.6, 86.5, 70.5), (90, 14.8, 140, 71), (120, 17.5, 195, 62)]
_SEVEN_SERIES = [(80, 100), (69.5, 900), (55, 400), (72.5, 1000), (78, 100), (64, 100), (68.8, 1500)]


@page("/math/reading-papers/a-derivation-together/")
def _(a):
    # The map: what falls when a support is taken away.
    needs = {"5": [("3",), ("4",)], "3": [("pressure",), ("friction",)], "4": [("independent",)], "pressure": [("2", "elsewhere")]}

    def stands(what, gone):
        return what not in gone and all(any(stands(s, gone) for s in options) for options in needs.get(what, []))

    a(1, stands("5", {"2"}) and not stands("5", {"friction"}) and stands("4", {"friction"}) and not stands("5", {"independent"}) and stands("3", {"independent"}), says="(a) § 5 on § 3 and § 4; § 3 on the pressure and the friction; § 4 on independent steps. (b) Only its result is needed. (c) Not proved, but thermodynamics is then not exactly valid. (d) Something on the map is wrong.")
    energy, thick = (1, 2, -2), (1, -1, -1)  # grams, centimetres, seconds
    area = tuple(e - k - p + t for e, k, p, t in zip(energy, thick, (0, 1, 0), (0, 0, 1)))
    a(2, area == (0, 2, 0) and close(math.sqrt(_shift(1, 2e-4, 0.01, 293) / _shift(1, 1e-4, 0.01, 293)), 1 / math.sqrt(2)), says="(a) k is the viscosity, P the radius, N the Avogadro number. (b) The table; k in g/(cm s). (c) cm. (d) N; for it R, T, k, P, t and $$\\lambda_x$$ must be known.")
    push = _GAS * 293 / 6.02e23
    fits = 98.1 / push
    a(3, _all([(push * 1e14, "4.04"), (1e9 * push / 981 * 1e8, "4.1"), (0.001 * _GAS * 293 / 1e7, "2.43"), (0.001 * _GAS * 293 / 1.013e6, "24"), (fits / 1e15, "2.4"), (math.pi / 6 * 1e13 * 1e-12, "5.2")]) and close(fits * math.pi / 6 * 1e-12, 1270, rel=0.005) and close(0.001 * _GAS * 293 / 981 / 100, 248, rel=0.01), says="(a) $$4.0 \\cdot 10^{-5}$$, or $$4 \\cdot 10^{-8}$$ cm of water. (b) 24 atmospheres. (c) $$2.4 \\cdot 10^{15}$$, and they would not fit in. (d) No. It is a stone, and what stands on it can be tested.")
    n, h = 7, 1e-6

    def free(v):
        return -push * (5.0 + n * math.log(v))

    work = sum(push * n / (0.5 + (i + 0.5) / 20000) / 20000 for i in range(10000))
    a(4, 2**7 == 128 and close(-(free(1 + h) - free(1 - h)) / (2 * h), push * n, rel=1e-6) and close(free(0.5) - free(1), work, rel=1e-6) and rounds_to(math.log10(math.e), "0.434"), says="(a) Halved. (b) Divided by 2ⁿ. (c) p = RTν/N; J drops out. (d) No forces, the same everywhere, independent, small in total; with large balls p is larger. (e) $$dz'_1$$. (f) From the factor 1 in the gas law.")

    # Equilibrium under a constant weight: the variation vanishes for every shift that is zero at the ends.
    weight, rt = 1.7, 0.6
    crowd = lambda x: math.exp(-weight * x / rt)  # noqa: E731

    def varied(shift, slope, steps=4000):
        total = 0.0
        for i in range(steps):
            x = (i + 0.5) / steps
            total += (weight * crowd(x) * shift(x) - rt * crowd(x) * slope(x)) / steps
        return total

    a(5, abs(varied(lambda x: x * (1 - x), lambda x: 1 - 2 * x)) < 1e-6 and abs(varied(lambda x: math.sin(3 * math.pi * x), lambda x: 3 * math.pi * math.cos(3 * math.pi * x))) < 1e-5 and abs(varied(lambda x: x, lambda x: 1)) > 0.01, says="(a) Kν dx and −∂p/∂x · dx; equal and opposite. (b) ν dx balls; the work comes out of the energy. (c) 1 + ∂δx/∂x. (d) Integration by parts; δx must be 0 at the ends. (e) Because it holds for every δx.")
    drag = 2.3
    spread = rt / drag
    a(6, all(close(crowd(x) * weight / drag, spread * weight / rt * crowd(x)) for x in (0, 0.3, 1, 4)) and close((3.0 * 5.0**2) / (3.0 * 5.0 / rt), 5.0 * rt), says="(a) νK/(6πkP). (b) From many to few. (c) D = RT/(6πkPN). (d) $$\\nu_0\\,e^{-GNx/(RT)}$$; both are νG/(6πkP). (e) 0 = 0; that the disorder does not notice the force. (f) D = cKRT/N, which depends on an imagined force.")
    sweet = 0.384 / 86400
    fat = push / (6 * math.pi * 0.01 * 0.5e-4)
    product = _GAS * 282.5 / (6 * math.pi * 0.0135 * sweet)
    a(7, _all([(sweet * 1e6, "4.44"), (product / 1e16, "2.08"), (product / 6.02e23 * 1e8, "3.4"), (fat * 1e9, "4.3"), (1 / (2 * sweet) / 3600, "31"), (1e-8 / (2 * sweet), "0.001"), (1 / (2 * fat) / 86400 / 365.25, "3.7"), (1e-8 / (2 * fat), "1.2")]) and close(sweet / fat, 1036, rel=0.01), says="(a) $$4.44 \\cdot 10^{-6}$$ cm²/s; NP = $$2.08 \\cdot 10^{16}$$. (b) $$3.4 \\cdot 10^{-8}$$ cm. (c) $$4.3 \\cdot 10^{-9}$$ cm²/s. (d) Sugar 31 hours and 0.001 s, fat 3.7 years and 1.2 s. (e) Mark it as open.")

    a(8, [sorted(_throws({0: 8}, k).items()) for k in (1, 2, 3)] == [[(-1, 4), (1, 4)], [(-2, 2), (0, 4), (2, 2)], [(-3, 1), (-1, 3), (1, 3), (3, 1)]] and _throws({0: 8}, 1, 0.75) == {1: 6, -1: 2} and 0.25 * 8 == 2, says="(a) 4, 4; then 2, 4, 2; then 1, 3, 3, 1; τ = 1, φ = ½ at ±1. (b) The t. (c) 2 at −1 and 6 at 1; it must be x − Δ; φ is even. (d) In taking the same share for all; 4 at −2 and 4 at 2. (e) Longer than the memory, shorter than any change of the crowd.")
    back = math.comb(100, 50) / 2**100
    a(9, _all([(back, "0.07959"), (1 / math.sqrt(50 * math.pi), "0.07979")]) and close(1 - back * math.sqrt(50 * math.pi), 1 / 400, rel=0.01) and (1 / 24) * 3 / (1 / 2) == 1 / 4 and close(1 / (4 * 25), 0.01), says="(a) 1, 0, and half the mean square. (b) Half the mean square of a step over τ; δ²/(2τ). (c) Through ∂ν/∂t = −∂q/∂x. (d) 1/(4n); after 25 throws.")
    heap = _throws({0: 8}, 3)
    D, t = 0.7, 1.9
    wave = lambda x: math.exp(-x * x / (4 * D * t)) / math.sqrt(4 * math.pi * D * t)  # noqa: E731
    grid = [-20 + 0.01 * i for i in range(4001)]
    a(10, sum(x * x * m for x, m in heap.items()) / 8 == 3 and close(0.01 * sum(map(wave, grid)), 1) and close(0.01 * sum(x * x * wave(x) for x in grid), 2 * D * t), says="(a) 2σ² = 4Dt. (b) The mean square grows by 2D per second. (c) t/τ times 2Dτ. (d) The bell, by the central limit theorem. (e) $$3\\lambda_x^2$$; in the microscope $$\\lambda_x\\sqrt2$$. (f) The third; it does not give the shape.")

    root = lambda s, k: math.sqrt(_shift(s, 0.5e-4, k, 290, 6e23))  # noqa: E731
    a(11, _all([(root(1, 0.0135) * 1e5, "7.9"), (root(1, 0.0135) / math.sqrt(2) * 1e4, "0.56"), (0.8 * math.sqrt(60), "6.2"), (root(60, 0.0135) * 1e4, "6.2"), (_shift(1, 0.5e-4, 0.0135, 290, 6e23) * 1e9, "6.31"), (3 * math.pi * 0.0135 * 0.5e-4 * 1e6, "6.36"), (_GAS * 290 / 6e23 * 1e14, "4.02")]), says="(a) 0.79 µm. (b) 0.56 µm; the factor √2. (c) 0.8 · √60 = 6.2. (d) Four times the time, or a quarter of the radius or of the viscosity.")
    line = 5 + 4.5 * (0.0152 - 0.0135) / (0.0152 - 0.0132)
    a(12, rounds_to(line, "9") and _all([(root(1, 0.0108) * 1e4, "0.89"), (math.sqrt(290 / 282.5), "1.013"), (math.sqrt(0.0132 / 0.0108), "1.106"), (math.sqrt(290 / 282.5 * 0.0132 / 0.0108), "1.12"), (0.0108 / 0.0135, "0.8"), (root(60, 0.0108) * 1e4, "6.9")]), says="(a) About 9°. (b) Probably from the dissertation. (c) 0.89 µm. (d) Not for the paper; N would be 20 per cent too small. (e) 1.3 per cent and 12 per cent.")
    mass = math.pi / 6 * 1e-12
    true = math.sqrt(_GAS * 290 / 6e23 / mass)
    memory = mass / (6 * math.pi * 0.0135 * 0.5e-4)
    a(13, _all([(0.8 / math.sqrt(60), "0.10"), (0.8 * math.sqrt(25), "4"), (0.8 * math.sqrt(2500), "40"), (true, "0.28"), (memory * 1e8, "4"), (true * memory * 1e8, "1.1")]) and close(1e-5 / memory, 240, rel=0.02) and close(true * 1e4 / 4, 700, rel=0.02) and close(true * memory * math.sqrt(1 / memory), root(1, 0.0135) / math.sqrt(2)), says="(a) 0.10, 0.8 and 4 µm/s. (b) 40 µm/s, and no end. (c) 0.28 cm/s, 700 times as fast. (d) $$4 \\cdot 10^{-8}$$ s, so there is room for τ. (e) The mean square over the time.")

    law = [math.exp(-(j**2) / 16) - math.exp(-((j + 1) ** 2) / 16) for j in range(9)]
    a(14, _all([(law[0], "0.061"), (law[3], "0.202"), (law[8], "0.012"), (1 - sum(law), "0.006"), (math.sqrt(math.pi) / 2, "0.8862")]) and [round(500 * q) for q in law] == [30, 80, 105, 101, 79, 52, 29, 14, 6] and close(sum(p for _, p in _RINGS), 1) and all(abs(m - 500 * q) < math.sqrt(500 * q) for (m, _), q in zip(_RINGS[:8], law)) and rounds_to(500 * (1 - sum(law)), "3"), says="(a) e² = 2λ². (b) 0.061, 0.202, 0.012, and 0.006 outside. (c) It is exactly 1, although some must be outside. (d) Yes, within the root of each count. (e) The theory gives .886; the two numbers seem to be exchanged.")
    counted = 30 / (7.84**2 / 2 * 1e-8) * _GAS * 293 / (3 * math.pi * 0.01 * 0.367e-4)
    a(15, _all([(7.84**2 / 2, "30.7"), (counted / 1e23, "6.9"), (18 / counted * 1e23, "2.6"), ((18 / counted) ** (1 / 3) * 1e8, "3"), (math.sqrt(34), "6"), (counted / 6.02e23, "1.14"), ((342 / 18) ** (1 / 3), "2.7")]), says="(a) $$6.9 \\cdot 10^{23}$$. (b) $$6.9 \\cdot 10^{24}$$; $$2.6 \\cdot 10^{-23}$$ g; $$3 \\cdot 10^{-8}$$ cm. (c) About 6 per cent.")
    child = [[2 * d * d / math.pi for _, d, _, _ in s] for s in (_FIRST, _SECOND)]
    const = [[N * x / t for t, _, x, N in s] for s in (_FIRST, _SECOND)]
    a(16, [[round(v, 1) for v in s] for s in child] == [[50.4, 114.3, 128.4, 147.1], [44.9, 85.7, 139.4, 195.0]] and sum(abs(c / row[2] - 1) < 0.01 for s, rows in zip(child, (_FIRST, _SECOND)) for c, row in zip(s, rows)) == 7 and [[round(v) for v in s] for s in const] == [[110, 112, 111, 107], [102, 102, 110, 101]] and _all([(111 * 11 / 12, "102"), (111 * 90 / 140, "71"), (101.5 * 90 / 140, "65"), ((68 + 70.5 + 65 + 62) / 4, "66.4"), (sum(r[3] for r in _FIRST) / 4, "73"), (sum(r[3] for r in _SECOND) / 4, "67.9")]), says="(a) Within 1 per cent, except the last of the first series. (b) 2. (c) One column was calculated from the other. (d) 71 fits the first series; it should be 65. (e) Hardly: 66.4 instead of 68. (f) Yes in the second series, roughly in the first.")
    phi = lambda z: math.erf(z / math.sqrt(2))  # noqa: E731
    bands = [221 * (phi((i + 1) * 1.7 / 6.2) - phi(i * 1.7 / 6.2)) for i in range(10)]
    one = 1 - phi(12 / math.sqrt(23))
    a(17, rounds_to(221 / math.sqrt(2), "156") and _all(list(zip(bands, ("47.8", "44.3", "38.2", "30.5", "22.6")))) and sum((38, 44, 33, 33, 35, 11, 14, 6, 5, 2)) == 221 and sum((48, 43, 40, 30, 23, 16, 11, 6, 4, 2)) == 223 and close(1 / one, 80, rel=0.03) and close(1 / (1 - (1 - one) ** 10), 8, rel=0.1), says="(a) 156, since the integral is 1/√2; the 2 in the exponent is missing. (b) No, its sum is 223. (c) 40 should be 38. (d) No: the worst of ten bands may lie 2.5 times the usual scatter away.")
    middle = sum(v * m for v, m in _SEVEN_SERIES) / 4100
    noise = [v / math.sqrt(m) for v, m in _SEVEN_SERIES]
    far = [abs(v - middle) / s for (v, _), s in zip(_SEVEN_SERIES, noise)]
    a(18, sum(m for _, m in _SEVEN_SERIES) == 4100 and _all([(middle, "68.9"), (750000 / 48, "15625"), (5.5 / 0.212, "26"), ((68.8 - 60.2) / noise[6], "4.8"), ((middle - 60.2) / (middle / math.sqrt(4100)), "8"), (70.5 / 1.14**3, "48"), (0.367 * 1.14, "0.42")]) and [i for i, z in enumerate(far) if z > 2] == [2] and rounds_to(far[2], "5"), says="(a) Mass 15,000-fold, radius 26-fold, viscosity 125-fold; P² would change N 26-fold. (b) Series III; its temperature was hardly known. (c) Almost 5 times, and 8 times. (d) The form of the law, not the exact N; the radius or the viscosity, but not the radius alone.")

    factor = _GAS * 293 / (3 * math.pi * 0.01 * 0.6e-4)
    seen = {1: 0.86, 2: 1.53, 4: 3.05, 8: 5.78}
    slope = (5.78 - 0.86) / 7
    a(19, _all([(factor / 1e15, "4.31"), (slope, "0.703"), (factor / (slope * 1e-8) / 1e23, "6.1"), (math.sqrt((0.86 - slope) / 2), "0.28"), (slope / 2, "0.35"), (0.157 + 0.703 * 2, "1.56"), (0.157 + 0.703 * 4, "2.97")]) and _all([(factor * t / (m * 1e-8) / 1e23, s) for (t, m), s in zip(seen.items(), ("5.0", "5.6", "5.6", "6.0"))]), says="(a) 5.0, 5.6, 5.6 and $$6.0 \\cdot 10^{23}$$, growing with t. (b) It adds 2ε². (c) D = 0.35 µm²/s, N = $$6.1 \\cdot 10^{23}$$, ε = 0.28 µm. (d) Yes, N becomes too small; but the error does not grow with t.")
    a(20, close(1 / 0.05**2, 400) and _all([(0.157 / (0.02 * 0.703), "11"), (0.02 * 0.703 / 0.025**2, "22"), (0.02 * 0.703 / 0.05**2, "5.6"), (400 / 20 * 15 / 60, "5"), (math.sqrt((100 / 12) ** 2 + 2.4**2 + 25), "10"), (math.sqrt((100 / 12) ** 2 + 2.4**2 + 2.5), "8.8"), (0.157 / 10.545, "0.015"), ((0.025 * 15) ** 2 / 10.545, "0.013")]), says="(a) From the fourth power of the bell; 400. (b) 11 s. (c) (vt)²; at most 22 s. (d) No t fits; subtract the common shift. (e) 5 minutes. (f) The radius; from 10 to 8.8 per cent.")
    dice = random.Random(5)
    ends = [sum(dice.choice((-1, 0, 1)) for _ in range(60)) for _ in range(4000)]
    a(21, close(sum(x * x for x in ends) / 4000, 40, rel=0.07), says="(a) and (b) The sheet above. (c) Compare the joint between § 3 and § 4, the memory, and your own marks.")


# ----- 20.6 a result together -----
_EVENING = ("DEFEDCBA", "DCDEFG", "DCBCDCBA")
_LINE = {c: Fraction(i, 6) for i, c in enumerate("ABCDEFG")}


def _td(book, walk, alpha, dial):
    """Sutton's rule (4) over one game: all corrections with the old book, added at the end."""
    book, prints, new = {**book, "A": 0, "G": 1}, dict.fromkeys("BCDEF", 0), dict(book)
    for here, there in zip(walk, walk[1:]):
        prints = {c: dial * p for c, p in prints.items()}
        prints[here] += 1
        for c in "BCDEF":
            new[c] += alpha * (book[there] - book[here]) * prints[c]
    return new


def _rms(book):
    return math.sqrt(sum((float(book[c]) - float(_LINE[c])) ** 2 for c in "BCDEF") / 5)


def _resting(walks, dial):
    """Read the same games again and again, with a small step."""
    book = dict.fromkeys("BCDEF", 0.5)
    for _ in range(4000):
        old = dict(book)
        for walk in walks:
            book = {c: book[c] + new - old[c] for c, new in _td(old, walk, 0.05, dial).items()}
    return book


def _mean_book(alpha, games):
    b, c = 1 / 3, 1 / 6
    for _ in range(games):
        b, c = b - alpha * (b - c / 2), c - alpha * (2 * c - b)
    return b, c, math.sqrt(2 * (b * b + c * c) / 5)


@page("/math/reading-papers/a-result-together/")
def _(a):
    half, tenth = dict.fromkeys("BCDEF", Fraction(1, 2)), Fraction(1, 10)
    # What rests on what: take the figures away, and no theorem speaks about learning speed.
    rests = {"better": {"figures"}, "same corrections": {"theorem 1"}, "right on average": {"theorem 2"}, "best at rest": {"theorem 3"}}
    a(1, [claim for claim, ground in rests.items() if ground <= {"figures"}] == ["better"], says='(a) P, P with S, M, S. (b) "More accurate" for most real problems. (c) The conclusion is more careful, and it counts. (d) Figures 3 to 5.')
    once = _td(half, "DCDEFG", tenth, 1)
    a(2, len("DCDEFG") - 1 == 5 and once["D"] - Fraction(1, 2) == 2 * tenth / 2 and _td(half, "DCDCDEFG", tenth, 1)["D"] == Fraction(1, 2) + 3 * tenth / 2, says="(a) The table; m = 5. (b) $$x_t$$. (c) Each visit adds α(z − number); three visits 3α(z − number). (d) $$P_t$$ is just the number in the notebook at the present square.")
    visits = {"B": 1, "C": 2, "D": 3, "E": 2, "F": 1}
    flow = {**visits, "A": 0, "G": 0}
    near = lambda c: (chr(ord(c) - 1), chr(ord(c) + 1))  # noqa: E731
    a(3, all(2 * _LINE[c] == sum(_LINE[n] for n in near(c)) and Fraction(sum(flow[n] for n in near(c)), 2) + (c == "D") == visits[c] for c in visits) and sum(visits.values()) == 9 and rounds_to(_rms(half), "0.236"), says="(a) A straight line. (b) p = h + Qp holds in every row. (c) 1, 2, 3, 2, 1; 9 throws. (d) 0.236; the error is the root of the mean over the five squares.")
    twice = _td(once, "DEFEDCBA", tenth, 1)
    a(4, [float(once[c]) for c in "BCDEF"] == [0.5, 0.55, 0.6, 0.55, 0.55] and _all([(float(twice[c]), v) for c, v in zip("BCDEF", ("0.45", "0.495", "0.48", "0.44", "0.495"))]) and close(0.5 * 0.9**2, 1 - 0.595), says="(a) 0.5, 0.55, 0.6, 0.55, 0.55. (b) 0.45, 0.495, 0.48, 0.44, 0.495. (c) 0.595 instead of 0.6, a difference of α²/2. (d) All at once.")
    dice = random.Random(3)
    f, g = [dice.random() for _ in range(6)], [dice.random() for _ in range(5)]
    pairs = {(t, k) for t in range(1, 5) for k in range(t, 5)}
    a(5, close(sum((f[5] - f[t]) * g[t] for t in range(1, 5)), sum((f[k + 1] - f[k]) * sum(g[t] for t in range(1, k + 1)) for k in range(1, 5))) and len(pairs) == 10 and pairs == {(t, k) for k in range(1, 5) for t in range(1, k + 1)}, says="(a) Telescoping. (b) All pairs t ≤ k. (c) First over k, then t from 1 to k. (d) Names of a running index are free; every change of forecast is passed on to all visits so far.")
    book = {c: Fraction(v, 10) for c, v in zip("BCDEF", (2, 3, 5, 6, 8))}
    moved = lambda dial: {c: float(v - book[c]) for c, v in _td(book, "DCDEFG", tenth, dial).items()}  # noqa: E731
    waits = {c: float(tenth * "DCDEFG".count(c) * (1 - book[c])) for c in "BCDEF"}
    a(6, all(close(moved(1)[c], waits[c], abs_=1e-12) for c in "BCDEF") and _all([(waits["C"], "0.07"), (waits["D"], "0.1"), (waits["E"], "0.04"), (waits["F"], "0.02")]), says="(a) 0, 0.07, 0.10, 0.04, 0.02. (b) The same. (c) Only the five visit counts. (d) Two running sums are enough; what remains is that (3) can correct during the game.")
    middle, none = moved(Fraction(1, 2)), moved(0)
    level = _td(half, "DEFG", tenth, Fraction(1, 4))
    a(7, _all([(middle["D"], "0.021"), (middle["C"], "0.033"), (middle["E"], "0.030"), (middle["F"], "0.020"), (none["D"], "-0.01"), (none["C"], "0.02"), (none["E"], "0.02"), (none["F"], "0.02")]) and [level[c] - Fraction(1, 2) for c in "FED"] == [Fraction(1, 20), Fraction(1, 80), Fraction(1, 320)], says="(a) Fade, then add. (b) The table. (c) λ = 0.5: D 0.021, C 0.033, E 0.030, F 0.020; λ = 0: D −0.01, C, E, F 0.02; no mistake. (d) 1; Bosse λ = 1, Kaija λ = 0. (e) F, E, D change by 0.5α times 1, λ, λ².")
    a(8, close(math.sqrt(0.1 * 0.9 / 100), 0.03) and close(0.1 * 1 + 0.9 * 0, 0.1) and close(1 - 0.1, 0.9), says='(a) 1 and 0.1; Kaija is right; after a loss Bosse is wrong by 0.1. (b) 0.3/√n; 100 games; on how well "bad" is known. (c) Kaija 0.1, Bosse 1. (d) The next step may depend only on the present square; split "bad" in two.')

    waiting, ahead = _resting(_EVENING, 1), _resting(_EVENING, 0)
    a(9, all(close(waiting[c], v, abs_=1e-9) for c, v in zip("BCDEF", (0, 1 / 5, 1 / 3, 1 / 3, 1 / 2))) and rounds_to(0.7**10 / 6, "0.0047") and rounds_to(2 / 30, "0.067"), says="(a) The share of visits followed by a win. (b) 0, ⅕, ⅓, ⅓, ½. (c) Factor 1 − Nα; 0.0047. (d) α > 2/N; for ten games below about 0.067.")
    a(10, all(close(ahead[c], v, abs_=1e-6) for c, v in zip("BCDEF", (1 / 18, 1 / 6, 1 / 3, 2 / 3, 5 / 6))), says="(a) The mean of the numbers after it. (b) The table. (c) 1/18, ⅙, ⅓, ⅔, ⅚. (d) At E and F: Kaija uses what is known about the neighbours.")

    def seen(numbers):
        gaps = [(float(numbers[c]) - (w[-1] == "G")) ** 2 for w in _EVENING for c in w[:-1]]
        return math.sqrt(sum(gaps) / len(gaps))

    a(11, _all([(seen(waiting), "0.417"), (seen(ahead), "0.451"), (_rms(waiting), "0.243"), (_rms(ahead), "0.117"), (seen(_LINE), "0.470")]), says="(a) 0.417 and 0.451. (b) 0.243 and 0.117. (c) 0.470, the worst; the exam rewards learning by heart. (d) Best on the seen games is not best on the coming ones.")
    moves = {c: [sum(w[i] == c and w[i + 1] == n for w in _EVENING for i in range(len(w) - 1)) for n in near(c)] for c in "BCDEF"}
    best = max(range(1, 1000), key=lambda r: 2 * math.log(r) + 3 * math.log(1000 - r))
    a(12, [Fraction(r, left + r) for left, r in moves.values()] == [Fraction(1, 3), Fraction(2, 5), Fraction(1, 3), Fraction(2, 3), Fraction(1, 2)] and best == 400 and rounds_to(100 * 2 * 0.4**10, "0.02") and rounds_to(100 * 2 * 0.4**5, "2.0"), says="(a) The shares: ⅓, ⅖, ⅓, ⅔, ½. (b) The same equations. (c) Exact if the counted chances were true; nothing is said about every evening. (d) F is missed with ⅖ in one game, 0.0001 in ten; about 0.02 of 100 evenings.")
    third, fifth = (0.189, 0.190, 0.191, 0.194, 0.200, 0.218, 0.247), (0.114, 0.108, 0.105, 0.105, 0.108, 0.113, 0.120, 0.130, 0.146, 0.169, 0.203)
    a(13, len(third) == 7 and len(fifth) == 11 and third.index(min(third)) == 0 and fifth.index(min(fifth)) == 2 and close((third[-1] - third[0]) / (0.01 * math.sqrt(2)), 4, abs_=0.2), says='(a) The label, the number of points, the place of the minimum. (b) Only the sentence. (c) The picture of the second experiment was printed twice. (d) Yes; clearly significant between λ = 1 and the small λ, not among the small ones. (e) "Inverse" should be "negative".')

    root = math.sqrt(3)
    b, c, far = _mean_book(0.1, 10)
    a(14, _all([((3 - root) / 2, "0.634"), ((3 + root) / 2, "2.366"), (b, "0.163"), (c, "0.114"), (far, "0.126"), (_mean_book(0.1, 1)[0], "0.3083")]) and close(0.311 * (1 - 0.0634) ** 10 + 0.022 * (1 - 0.2366) ** 10, b, abs_=0.001), says="(a) From the mean number of moves. (b) ⅓, ⅙, 0, −⅙, −⅓; mirror symmetry. (c) 0.634 and 2.366; almost everything lies in the slow direction. (d) At least 0.126; the picture has 0.175.")
    chances = [(2 / 3) ** (n - 1) / 3 for n in range(1, 400)]
    square = sum(n * n * p for n, p in enumerate(chances, 1))
    parts = {}
    for name, there, back in (("B", 3 / 5, 2 / 5), ("C", 3 / 4, 5 / 8), ("D", 1, 2 / 3)):
        many, truth = there * (1 + back) / (1 - back) ** 2, float(_LINE[name])
        value, keep = (truth - 0.5) ** 2, 1 - 0.2 * visits[name] + 0.01 * many
        for _ in range(10):
            value = keep * value + 0.01 * many * truth * (1 - truth)
        parts[name] = value
    total = math.sqrt((2 * parts["B"] + 2 * parts["C"] + parts["D"]) / 5)
    a(15, close(square, 15) and _all([(0.0375 / 0.45, "0.083"), ((2 / 3) ** 9, "0.026"), (parts["B"], "0.0316"), (parts["C"], "0.0607"), (parts["D"], "0.0831"), (total, "0.231")]) and close(1 - 6 * 0.4 + 15 * 0.16, 1), says="(a) Straight line; $$(\\tfrac23)^{j-1}$$; 3 and 15. (b) Independence removes the mixed term. (c) 0.083; no rest from α = 0.4 on. (d) Factor −3; about 26 of 1,000 games; there is the edge. (e) 0.231, and the mean of the roots is smaller.")
    news = dict(half)
    rows = []
    for _ in range(3):
        news = _td(news, "DEFG", Fraction(1, 2), 0)
        rows.append([float(news[k]) for k in "DEF"])
    a(16, rows == [[0.5, 0.5, 0.75], [0.5, 0.625, 0.875], [0.5625, 0.75, 0.9375]] and _td(half, "DEFG", Fraction(1, 2), 1)["D"] == Fraction(3, 4), says="(a) The table. (b) 0.75 for all. (c) 0.5625, 0.625, 0.75; the whole game must be stored. (d) With repeated reading only the resting place matters.")
    a(17, 100 * 10 * 9 == 9000 and rounds_to(math.sqrt(0.25 / 10), "0.16") and rounds_to(math.sqrt(0.25 * 15 / 90), "0.20"), says="(a) 3, 4 and 6. (b) 5 can; 1, 2 and 7 cannot or hardly. (c) 9,000. (d) About 0.16 to 0.2.")
    a(18, close((0.189 - 0.121) / 0.0076, 9, abs_=0.1) and close(0.176 - 0.121, 0.055) and close(0.247 - 0.189, 0.058), says="(a) 0.0076; nine errors. (b) Order, shape and the difference between the ends. (c) TD is better at rest, best at λ = 0. (d) No.")
    a(19, _all([(10 * (0.176 / 0.247) ** 2, "5.1"), (10 * (0.121 / 0.189) ** 2, "4.1")] + [(_mean_book(0.1, n)[2], v) for n, v in ((4, "0.184"), (5, "0.173"), (6, "0.162"))]) and min((4, 5, 6), key=lambda n: abs(_mean_book(0.1, n)[2] - 0.175)) == 5, says="(a) 5.1 and 4.1. (b) 0.184, 0.173, 0.162; five. (c) Larger, because there is less time. (d) All four curves fit with five games.")
    fight = _td({**half, "E": Fraction(7, 10), "F": Fraction(7, 10)}, "DEDEDEDEFG", Fraction(1, 2), 0)
    a(20, fight["D"] == Fraction(9, 10) and fight["E"] == Fraction(4, 10) and 1 - Fraction(7, 2) == Fraction(-5, 2) and 1 - 4 * Fraction(1, 2) == -1, says='(a) "Absolute terms" stands; λ = 0.3. (b) Only for few games. (c) D 0.9, E 0.4; the difference goes from 0.2 to −0.5; Bosse\'s factor is −1. (d) Better with a good α for each; not for a tiny α, and for a small λ the limit for α is lower.')
    still = {k: [len(w) - 1 - i for w in _EVENING for i, s in enumerate(w) if s == k] for k in "BCDEF"}
    times = dict(zip("ABCDEFG", (0, 49 / 18, 31 / 6, 19 / 3, 17 / 3, 23 / 6, 0)))
    a(21, all(close(times[k], 1 + (moves[k][0] * times[near(k)[0]] + moves[k][1] * times[near(k)[1]]) / sum(moves[k])) for k in "BCDEF") and rounds_to(sum(still["D"]) / 6, "4.67") and _all([(times["B"], "2.72"), (times["C"], "5.17"), (times["D"], "6.33"), (times["E"], "5.67"), (times["F"], "3.83")]) and all(i * (6 - i) == 1 + ((i - 1) * (7 - i) + (i + 1) * (5 - i)) / 2 for i in range(1, 6)), says="(a) T = 1 + mean of the neighbours, 0 at the ends. (b) Towards 1 + next number; towards the counted throws. (c) 4.67. (d) 2.72, 5.17, 6.33, 5.67, 3.83. (e) It holds for every evening.")
    a(22, close(1 - 0.1 * (3 - root) / 2, 0.93660, abs_=1e-5) and 15 * 0.4**2 - 6 * 0.4 < 1e-9, says="(a) and (b) The sheet and the report above. (c) Cross out every word about motives.")


# ----- 20.7 a first reproduction alone -----
_PLACES = "abcdefghi"
_L_ON, _T_ON = frozenset("adghi"), frozenset("abceh")


def _mark(picture, who):
    return 1 if who in picture else -1


def _card(i, j, pictures=(_L_ON, _T_ON)):
    """Hopfield's recipe (2) for sets of lit lanterns."""
    return 0 if i == j else sum(_mark(s, i) * _mark(s, j) for s in pictures)


def _sees(lit, i):
    return sum(_card(i, j) for j in lit)


def _quarrel(lit):
    """The energy (7): minus the sum of the entries over all lit pairs."""
    return -sum(_card(i, j) for i, j in itertools.combinations(sorted(lit), 2))


def _calm(lit):
    return all(_sees(lit, i) >= 0 if i in lit else _sees(lit, i) <= 0 for i in _PLACES)


def _endings(lit):
    """All states of rest that the hill can reach, one person at a time."""
    seen, todo, out = {lit}, [lit], set()
    while todo:
        now = todo.pop()
        moves = {now | {i} for i in _PLACES if _sees(now, i) > 0} | {now - {i} for i in _PLACES if _sees(now, i) < 0}
        moves -= {now}
        if not moves:
            out.add(now)
        todo += [m for m in moves if m not in seen]
        seen |= moves
    return out


def _beyond(z):
    """Area under the bell curve to the right of z."""
    return math.erfc(z / math.sqrt(2)) / 2


def _bits(p):
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


@page("/math/reading-papers/first-reproduction-alone/")
def _(a):
    kinds = {"0.0091": "calculated", "0.40": "calculated", "0.6": "counted", "2": "calculated", "root 2/pi": "calculated", "85": "counted"}
    a(1, [k for k, v in kinds.items() if v == "counted"] == ["0.6", "85"], says='(a) M, M, M, P, S; "sufficient", "severe". (b) Pencil: 0.0091, 0.40, 2, √(2/π), N(N/8), 50 ± 5. Experiment: 0.6, 85 per cent. (c) 0.40 and 0.6. (d) The two calculated numbers, and the reason for the difference.')
    negative = tuple(frozenset(_PLACES) - s for s in (_L_ON, _T_ON))
    a(2, all(_card(i, j) == _card(i, j, negative) for i in _PLACES for j in _PLACES), says="(a) The table. (b) +1 and −1; friend: mostly equal. (c) Nothing is said; we leave the lantern as it is. (d) $$H_i^{s'}$$. (e) No difference.")
    entries = {_card(i, j) for i in _PLACES for j in _PLACES if i != j}
    standing = {i: _sees(_L_ON, i) for i in _PLACES}
    a(3, entries == {-2, 0, 2} and [standing[i] for i in "ahfdgibce"] == [2, 2, -4, 4, 4, 4, -6, -6, -6] and _calm(_L_ON) and _calm(_T_ON) and rounds_to(sum(map(abs, standing.values())) / 9, "4.2"), says="(a) Groups a h, f, d g i, b c e; T is 2, −2 or 0. (b) Two groups, each with two hostile sides. (c) All signs are right; both pictures are at rest. (d) ±4.5; right on average, with deviations up to 2.5.")
    rest = [s for k in range(10) for s in map(frozenset, itertools.combinations(_PLACES, k)) if _calm(s)]
    middle = frozenset("adeh")
    a(4, _endings(frozenset("dhi")) == {_L_ON} and len(middle ^ _L_ON) == len(middle ^ _T_ON) == 3 and _endings(middle) == {_L_ON, _T_ON} and len(rest) == 9, says="(a) At the first look all errors vanish, in any order. (b) 3 and 3; L or T, depending on whether e or d looks first. (c) Nine; two wanted, two negatives, five others. (d) In (b).")
    way = [_quarrel(frozenset(s)) for s in ("adeh", "aeh", "abeh", "abceh")]
    a(5, [_quarrel(s) for s in (_L_ON, _T_ON, *negative, frozenset(), middle)] == [-8, -8, -6, -6, 0, 0] and way == [0, -2, -4, -8], says="(a) The sum of T over lit pairs, with a minus: −8, −8, −6, −6, 0, 0. (b) Two equal halves, thanks to the symmetry. (c) By the size of the sum, at least 1. (d) Finitely many states, none twice; at most 4. (e) 0, −2, −4, −8.")
    # Follower and contrarian: in every state exactly one of the two is unhappy.
    want = lambda v: (v[1], 1 - v[0])  # noqa: E731
    pairs = list(itertools.product((0, 1), repeat=2))
    swap = lambda v: (v[1], v[0])  # noqa: E731
    a(6, all(sum(x != y for x, y in zip(v, want(v))) == 1 for v in pairs) and swap(swap((1, 0))) == (1, 0) != swap((1, 0)) and -1 + 0.5 + 0.5 == 0, says="(a) 1 imitates, 2 contradicts; a circle of four states. (b) One after the other: rest; at once: endless swapping. (c) The symmetry; one change at a time. (d) + Σ U V. (e) The term with $$T_{ij}$$ is negative, that with $$T_{ji}$$ has mean 0; E falls on average.")
    m = sum(_mark(_T_ON, j) for j in _L_ON)
    lit = {i: 5 - 2 + _mark(_T_ON, i) * m for i in "ad"}
    dark = {i: -5 + _mark(_T_ON, i) * m for i in "fb"}
    a(7, m == -1 and all(standing[i] == v for i, v in {**lit, **dark}.items()) and math.sqrt(100 / 4) == 5, says="(a) Agreement minus disagreement among the lit lanterns; K = 50 ± 5. (b) 0; from −K to K. (c) As shown. (d) 2, 4, −4, −6. (e) Coin throws: 50, with standard deviation 5.")
    a(8, _all([(math.sqrt((n - 1) * 50), v) for n, v in ((5, "14.1"), (10, "21.2"), (15, "26.5"))]) and 9 * 50 == 450, says="(a) (n − 1)K signs, each with variance 1. (b) 14.1, 21.2, 26.5. (c) Eq. 3. (d) √(N/(2(n − 1))); it depends on n/N. (e) Central limit theorem; 450.")
    first = lambda n, N=100: _beyond(math.sqrt(N / (2 * (n - 1))))  # noqa: E731
    a(9, _all([(first(5), "0.0002"), (first(10), "0.0092"), (first(15), "0.029"), (_beyond(2.36), "0.0091"), (100 * first(5), "0.02"), (100 * first(15), "2.9"), ((1 - first(5)) ** 100, "0.98"), ((1 - first(10)) ** 100, "0.40"), ((1 - first(15)) ** 100, "0.05")]), says="(a) The area beyond z = √(N/(2(n − 1))). (b) 0.0002, 0.0092, 0.029; the author took z = 2.36. (c) Independence, then the exponential. (d) 0.02 and 0.98; 2.9 and 0.05. (e) One wrong command in 110, so almost one per picture.")
    ten = (26.0, 3.5, 1.6, 0.8, 0.4, 0.5, 1.4, 2.1, 2.5, 2.1)
    fifteen = (19.1, 3.2, 5.7, 3.2, 1.7, 1.5, 7.3, 19.2, 14.4, 3.3)
    whole = lambda bars, many: [round(many * b / sum(bars)) for b in bars]  # noqa: E731
    few = sum(math.exp(-2.94) * 2.94**k / math.factorial(k) for k in range(5))
    a(10, _all([(ten[0] / sum(ten), "0.64"), (fifteen[0] / sum(fifteen), "0.24"), (11.2 / sum(ten), "0.27"), (few, "0.83"), (18 / 45, "0.40")]) and sum(whole(ten, 100)) == 100 and sum(whole(fifteen, 45)) == 45 and sum(whole(fifteen, 45)[:4]) == 18, says='(a) 0.64, which fits "0.6"; 0.24 for n = 15. (b) The label 0.2 stands at 0.27. (c) 100 and 45. (d) Because E falls, a left picture never returns; not bad luck. (e) 0.40; the formula would have promised 83 per cent, because it does not know that errors pull others along.')
    heaps = [math.exp(-100 * _beyond(50 / s)) for s in (15.4, 20.4, 26.3)]
    a(11, _all(list(zip(heaps, ("0.94", "0.49", "0.06"))) + [(sum(heaps) / 3, "0.50"), ((0.08 + 0.55 + 1.95) / 3, "0.86"), (math.exp(-0.86), "0.42")]), says="(a) Different signs, the same nine overlaps. (b) √Σm². (c) 0.94, 0.49, 0.06; mean 0.50. (d) Jensen: $$e^{-x}$$ is bent upwards. (e) Lumps: same number, more rolls without any.")
    calm, storm = (4, -6, 2, 8, -4, 0, 6, -2, 6), (-12, 10, 4, -8, 14, 6, -10, 2, 8)
    sums = [sum(s * o for s, o in zip(signs, storm)) for signs in itertools.product((-1, 1), repeat=9)]
    size = lambda row: math.sqrt(sum(o * o for o in row))  # noqa: E731
    a(12, sum(map(abs, calm)) == 38 < 50 - 10 and sum(s > 50 for s in sums) == 13 and _all([(13 / 512, "0.025"), (_beyond(50 / size(storm)), "0.032"), (_beyond(50 / size(calm)), "0.0003")]), says="(a) 38; no wrong command is possible; the bell says 0.0003. (b) If the sizes of all overlaps add up to less than K − n. (c) 13 of 512, so 0.025, against 0.032. (d) For one picture only nine coins count, and in the tail nine are not enough. (e) Upwards.")
    room = lambda N, z: 1 + N / (2 * z * z)  # noqa: E731
    a(13, _all([(1000 * first(100, 1000), "12"), (10000 * first(1000, 10000), "126"), (room(1000, 3.115), "53"), (room(10000, 3.74), "358"), (1000 / (4 * math.log(1000)), "36"), (10000 / (4 * math.log(10000)), "271"), (1000 * _beyond(3.115), "0.92"), (10000 * _beyond(3.74), "0.92")]), says="(a) The table: 0.92, 12, 126 errors. (b) Nearly, up to a small share. (c) 53 and 358, so 5.3 and 3.6 per cent. (d) Yes: 36 and 271, the same size and the same fall.")
    signs = lambda n: _beyond(math.sqrt(100 / (n - 1)))  # noqa: E731
    a(14, close(signs(19), first(10)) and _all([((1 - signs(n)) ** 100, v) for n, v in ((10, "0.96"), (15, "0.69"), (19, "0.40"))]), says="(a) N, √((n − 1)N), z = √(N/(n − 1)). (b) n − 1 doubles; n = 19. (c) Half the sum of the card. (d) 0.96, 0.69, 0.40. (e) 18 shared numbers instead of nine, so fewer lumps.")
    delta = 1 / math.sqrt(2 * math.pi * 9)
    a(15, close(delta * math.sqrt(200), math.sqrt(100 / 18) * math.sqrt(2 / math.pi)) and _all([(0.5 + delta, "0.63"), (1 + 11 * 2 / math.pi, "8"), (1 + 8 * math.pi / 2, "13.6")]), says="(a) ½ + 1/√(2π(n − 1)). (b) Yes: √(N/(π(n − 1))) against √(N/(2(n − 1))). (c) n = 8 instead of 9, or 13.6 instead of 12. (d) The entries are mostly noise.")
    a(16, close(0.5 / math.sqrt(0.5), math.sqrt(0.5)) and rounds_to(_beyond(2.5), "0.0062") and Fraction(4, 9) / 4 == Fraction(1, 9) and rounds_to(500 / 9, "56"), says="(a) ½ against 1/√2. (b) √(1 − f). (c) 0.0062. (d) 56 per cent. (e) The signal-to-noise ratio decreases. (f) The falling energy; it is only observed.")
    both = lambda n: _beyond(math.sqrt(100 / (n - 1) * 2 / math.pi))  # noqa: E731
    held = lambda n: 100 * n * (1 - _bits(both(n)))  # noqa: E731
    a(17, 100 * 99 // 2 == 4950 and _all([(both(13), "0.0106"), (held(13) / 10, "119"), (held(15), "1318"), (held(20), "1576")]), says="(a) One sign for each pair. (b) 0.0106. (c) 1,190 bits, against 1,250. (d) Not at the first look: 1,318 and 1,576; only after the hill has come to rest.")
    ball = sum(math.comb(30, k) for k in range(6))
    near = lambda k: 1 - (1 - 2 * sum(math.comb(30, j) for j in range(k + 1)) / 2**30) ** 5  # noqa: E731
    a(18, ball == 174437 and _all([(100 * 10 * ball / 2**30, "0.16"), (near(10), "0.41"), (near(11), "0.67")]), says="(a) The negatives count too; 1/10. (b) 174,437; 0.16 per cent. (c) Different events, no contradiction. (d) Possible for some hills, not on average.")
    rows = [[2 * int(c) - 1 for c in p] for p in ("010101", "101001", "111101")]
    looks = lambda v: [sum(v[j] * sum(r[i] * r[j] for r in rows) for j in range(6) if j != i) for i in range(6)]  # noqa: E731
    a(19, looks([0, 1, 0, 1, 0, 1]) == [-1, 4, -1, 4, -5, 2] and looks([1, 0, 1, 0, 1, 0])[4] == -2, says="(a) Both sides turn their sign. (b) At the sum of the card. (c) −5 is right, −2 is wrong for a lit lantern. (d) 0 and 1. (e) Name both rules, try both, report both.")
    # Ivo follows Runa, Runa follows Carsten, Carsten contradicts Ivo: no state suits all three.
    a(20, not any(i == r and r == c and c != i for i, r, c in itertools.product((0, 1), repeat=3)), says="(a) Yes. (b) At most 60. (c) Not necessarily. (d) It can go on for ever. (e) It never comes to rest.")
    trains = 0.8 * (0.3 / 40) ** 2 + 0.2 * (3.8 / 40) ** 2
    a(21, close(0.8 * 0.3 + 0.2 * 3.8, 1) and _all([(math.exp(-1), "0.37"), (0.8 * math.exp(-0.3) + 0.2 * math.exp(-3.8), "0.60"), (0.025**2, "0.0006"), (trains, "0.0019"), (1 / trains / 10, "54")]), says="(a) $$e^{-1}$$, with independent trains. (b) For instance 80 per cent of the days with 0.3 and 20 per cent with 3.8. (c) 0.0006 against 0.0019. (d) The numbers of the single days.")
    wrong = sum(math.comb(100, k) for k in range(26)) / 2**100
    a(22, 10 * 100 == 1000 and rounds_to(4950 * math.log2(11) / 1000, "17") and rounds_to(1e7 * wrong, "2.8") and 30000 < 0.01 / wrong < 40000, says="(a) 1,000 against about 17,000 bits. (b) 3 in 10 million. (c) About 30,000. (d) No reader, no centre, soft failure. (e) None.")
    a(23, rounds_to(first(10), "0.0092") and rounds_to(11.2 / sum(ten), "0.27"), says="Reproduced: 0.0091, the falling energy, three factors, 0.6. Not derivable as printed: 0.40. Not confirmed: 85 per cent. Open: Figure 2 for n = 15.")


# ----- 20.8 a second reproduction alone -----
_HARSH, _MILD = (12, 15, 9, 14, 17, 11, 8, 13), (14, 12, 10, 14, 12, 13, 11, 13)
_ROUNDS = ("--++++--", "+--++-+-", "-+-+----", "-+--++-+")


def _toss(signs, row):
    return sum(v if s == "+" else -v for s, v in zip(signs, row))


def _all_tosses(row):
    return [_toss(signs, row) for signs in itertools.product("+-", repeat=len(row))]


def _cubic(eps):
    return eps ** 2 / 2 - eps ** 3 / 3


def _asked(n, eps):
    """The k of line (2.1), before rounding up."""
    return 4 * math.log(n) / _cubic(eps)


def _first_lid(beta, k, d):
    inner, power = 1 + (1 - beta) * k / (d - k), (d - k) / 2
    return beta ** (k / 2) * (inner ** power if inner > 0 or power != int(power) else inner ** int(power))


def _second_lid(beta, k):
    return math.exp(k / 2 * (1 - beta + math.log(beta)))


def _square_tail(k, r):
    """Chance that k squares of standard normal numbers add up to more than r, for even k."""
    return sum(math.exp(j * math.log(r / 2) - r / 2 - math.lgamma(j + 1)) for j in range(k // 2))


def _good_pair(k, eps):
    return _square_tail(k, k * (1 - eps)) - _square_tail(k, k * (1 + eps))


@page("/math/reading-papers/second-reproduction-alone/")
def _(a):
    gaps = [x - y for x, y in zip(_HARSH, _MILD)]
    pairs = [(_toss(s, _HARSH), _toss(s, _MILD)) for s in _ROUNDS]
    a(1, sum(_HARSH) == sum(_MILD) == 99 and sum(g * g for g in gaps) == 52 and pairs == [(3, -1), (3, 3), (-41, -47), (13, 1)] and sum((x - y) ** 2 for x, y in pairs) / 4 == 49 and sum(x * x for x in _HARSH + _MILD) == 2528, says="(a) 12.4 twice, 52. (b) Squares 16, 0, 36, 144. (c) 49. (d) With the differences. (e) About 2,528, without meaning.")
    two = _all_tosses((3, 5))
    a(2, sum(v * v for v in two) / 4 == 34 and sum(map(abs, two)) / 4 == 5 and rounds_to(math.sqrt(34), "5.83"), says="(a) 34. (b) The sum of the squares. (c) 5 in place of 5.83. (d) Yes.")
    spread = lambda row: sum(v ** 4 for v in _all_tosses(row)) / 2 ** len(row) - (sum(v * v for v in _all_tosses(row)) / 2 ** len(row)) ** 2
    rule = lambda row: 2 * sum(v * v for v in row) ** 2 - 2 * sum(v ** 4 for v in row)
    a(3, spread((3, 5)) == rule((3, 5)) == 900 and spread(gaps) == rule(gaps) == 3768 and _all([(math.sqrt(3768), "61"), (math.sqrt(3768) / 2, "31"), (100 * math.sqrt(2 / 10), "45"), (50 * math.sqrt(2 / 10), "22")]) and close(2 / 0.1 ** 2, 200), says="(a) See above. (b) 2D² minus twice the sum of fourth powers. (c) √2 D and √(2/k) D. (d) 45 and 22 per cent. (e) 200; nowhere.")
    a(4, 54 ** 2 == 2916 and 100 * 2916 == 291600 and rounds_to(math.sqrt(99), "9.95") and rounds_to(1000 / 1.2, "833"), says="(a) Yes. (b) 0 or 291,600 against 2,916 always. (c) 9.95 D, 833 days. (d) The same difference every day. (e) They put each difference into every round.")
    a(5, [math.ceil(_asked(n, e)) for n in (300, 10000) for e in (0.5, 0.1)] == [274, 4889, 443, 7895] and rounds_to(4 * math.log(2) / _cubic(0.5), "33") and math.ceil(9 / (0.25 - 2 * 0.125 / 3) * math.log(300)) + 1 == 310, says="(a) 274, 4,889, 443, 7,895. (b) A fixed addition; doubled; fourfold. (c) Nothing. (d) By one ninth.")
    first = lambda e: next(n for n in range(10, 10000) if _asked(n, e) <= n - 1)
    a(6, first(0.5) == 270 and first(0.1) == 7668 and rounds_to(_asked(7668, 0.1), "7,667.0") and _asked(269, 0.5) > 268, says="(a) n − 1 arrows span at most n − 1 dimensions. (b) Nothing. (c) 270 and 7,668. (d) One; no contradiction.")
    a(7, _all([(math.sqrt(0.9), "0.949"), (math.sqrt(1.1), "1.049"), (8 / 0.19 ** 2, "221.6"), (4 / _cubic(0.21), "210.9"), (4 / _cubic(0.1), "857")]), says="(a) Yes. (b) −5.1 to +4.9 per cent. (c) 0.19 and 0.21; 222 ln n.")
    text, book = {"Indyk": 12, "Johnson": 13, "Linial": 14, "Sivakumar": 15}, {"Indyk": 10, "Johnson": 11, "Linial": 12, "Sivakumar": 13}
    a(8, {text[w] - book[w] for w in text} == {2}, says='(a) A chance of a millionth. (b) Without "not", or with "1 −". (c) Shifted by two from [12] on; go by the names.')
    grid = [i / 1000 for i in range(1, 1000)]
    a(9, all(math.log(1 - x) <= -x - x * x / 2 for x in grid) and all(math.log(1 + 5 * x) <= 5 * x - 12.5 * x * x + 125 * x ** 3 / 3 for x in grid) and math.log(1.5) > 0.375 and close(_cubic(0.5) / 2, 1 / 24) and close(0.5 ** 2 / 4, 1 / 16), says="(a) By the derivative of the gap. (b) It is false. (c) See above. (d) The upper side.")
    a(10, close(math.comb(300, 2) * 2 / 300 ** 2, 1 - 1 / 300) and math.comb(300, 2) == 44850 and _all([(math.comb(1000, 2) * 2 * 1000 ** -1.95, "1.41"), (math.comb(1000, 2) * 2 * 1000 ** -2.05, "0.71")]), says="(a) 2 ln n in the exponent, twice. (b) 1 − 1/n; at least ½. (c) A sum of chances is an upper bound also for things that hang together. (d) At 4 the sum gets below 1.")
    a(11, rounds_to(10000 * math.log(100) / 10, "4,605") and math.ceil((4 * math.log(10000) + 2 * math.log(100)) / _cubic(0.1)) == 9869 and rounds_to(2 / _cubic(0.1), "429"), says="(a) 46,050. (b) By comparing all pairs. (c) 9,869. (d) Chance decides about the number of tries; each try is short.")
    a(12, rounds_to(100 * math.sqrt(7895 / 10 ** 6), "9") and close(math.sqrt(1000 / 20) / math.sqrt(1000), 1 / math.sqrt(20)), says="(a) To make up for the lost share. (b) Because f is linear. (c) (k/d)‖x‖², no. (d) 1/√k; the stretch is missing. (e) Only where lengths are compared with true ones.")
    a(13, close(sum(abs(math.cos(math.radians(g + 0.5))) <= 0.5 for g in range(360)) / 360, 1 / 3), says="(a) Only the mutual position counts. (b) The density depends only on the length. (c) Twice as many points along the diagonal. (d) See above. (e) ⅓.")
    bell = lambda f: sum(f(i / 50) * math.exp(-(i / 50) ** 2 / 2) for i in range(-1500, 1501)) / 50 / math.sqrt(2 * math.pi)
    a(14, close(bell(lambda x: x ** 2), 1, abs_=1e-6) and close(bell(lambda x: x ** 4), 3, abs_=1e-6) and close(bell(lambda x: math.exp(-4 * x * x)), 1 / 3, abs_=1e-6) and close(bell(lambda x: math.exp(0.3 * x * x)), 1 / math.sqrt(0.4), abs_=1e-6), says="(a) A bell with another width. (b) Infinite. (c) 1 and 3. (d) √(2/k) of the mean, as with the coins.")
    g = lambda t, b, k, d: (1 - 2 * t * k * b) ** (-(d - k) / 2) * (1 - 2 * t * (k * b - d)) ** (-k / 2)
    slope = (math.log(g(1e-7, 0.6, 5, 30)) - math.log(g(-1e-7, 0.6, 5, 30))) / 2e-7
    a(15, g(0, 0.6, 5, 30) == 1 and close(slope, 5 * 30 * (0.6 - 1), rel=1e-5), says="(a) L = S/T. (b) t > 0 in the second step, independence in the fourth. (c) 0 < t < 1/(2kβ). (d) 1. (e) kd(β − 1).")
    best = min(g(i / 100000, 0.5, 2, 4) for i in range(1, 49999))
    a(16, close(best, 0.75, abs_=1e-6) and close(g(1 / 6, 0.5, 2, 4), 0.75) and close(g(0.4 / (2 * 0.6 * (30 - 3)), 0.6, 5, 30), _first_lid(0.6, 5, 30)), says="(a) f has no roots. (b) Set the derivative of ln f to 0. (c) Yes, a single peak; yes, because k < d. (d) See above. (e) 1/6 and 0.75.")
    a(17, rounds_to(_second_lid(0.5, 2), "0.82") and close(_first_lid(0.5, 2, 4), 0.75) and all(_first_lid(b, 20, d) <= _second_lid(b, 20) for b in (0.3, 0.7, 1.2, 1.9) for d in (50, 100, 1000)), says="(a) $$1 + x \\le e^x$$. (b) d; the length of the lists plays no part. (c) 0.25, 0.75, 0.82. (d) The bell; 1.")
    a(18, _first_lid(1.5, 274, 400) < 0 and 274 * 1.5 == 411 and close(1 - 0.5 * 274 / 126, -11 / 126) and (400 - 274) // 2 == 63, says="(a) t becomes −t; 1 − β is negative. (b) It is true. (c) kβ ≥ d, chance 0. (d) A negative number. (e) The first bound fails there, the theorem holds; one more sentence.")
    a(19, _all([(math.exp(-2), "0.135"), (_second_lid(2, 2), "0.74"), (math.exp(-3), "0.050"), (_second_lid(3, 2), "0.41"), (2 * math.e, "5.4"), (3 * math.e, "8.2")]), says="(a) 0.25. (b) 0.135 and 0.74; 0.050 and 0.41. (c) eβ; it changes the height and not the speed.")
    z = 0.1 * math.sqrt(7895 / 2)
    lid = 2 * math.exp(-z * z / 2) / (z * math.sqrt(2 * math.pi))
    a(20, _all([(z, "6.283"), (lid * 1e10, "3.4"), (lid * math.comb(10000, 2), "0.017"), (8 * math.log(10000) / 0.01, "7,368"), (7895 / 6610, "1.19"), (2e-8 / lid, "59")]) and 0.02 < (1 - _good_pair(7896, 0.1)) * math.comb(10000, 2) < 0.04, says="(a) ε√(k/2). (b) 8 ln n/ε². (c) 3.4 · 10⁻¹⁰, 0.017; 98 per cent against 0.01. (d) From the lid, which is caution, and from the cube, which is needed. (e) Careful in the chance, much less so in k.")
    many = [44850 * (1 - _good_pair(k, 0.5)) for k in (120, 150, 210, 274)]
    a(21, _all(list(zip(many, ("14.6", "3.2", "0.16", "0.007")))) and _all([(100 * math.exp(-0.68), "51"), (_good_pair(4, 0.5), "0.54"), (1400 / 44850, "0.03"), (100 / 300, "0.33")]), says='(a) 0.33 against 99.4 per cent. (b) Means add up in any case. (c) 51 per cent; lumps. (d) 0.03 per cent of the pairs; "all or nearly all?" (e) 54 per cent; the need for k comes from what the pairs do not share.')
    a(22, _all([(math.hypot(100, 110.25), "148.8"), (2 * (2 * math.hypot(100, 110.25) / 10.25) ** 2 / 10, "169"), (math.sqrt(999) * 12, "379")]), says="(a) At most ε. (b) 0.90 stays similar; 0.02 is lost. (c) About 1,690. (d) No.")
    alike = lambda r: math.comb(600, 2) * sum(math.comb(r, j) * 7 ** j for j in range(3)) / 8 ** r
    a(23, math.comb(600, 2) == 179700 and rounds_to(179700 / 8 ** 5, "5.5") and next(r for r in range(1, 20) if 179700 / 8 ** r <= 0.01) == 9 and rounds_to(math.log(100, 8), "2.2") and rounds_to(alike(11), "0.058") and rounds_to(alike(12), "0.0087") and 8 ** 4 == 4096, says="(a) No, 5.5 pairs. (b) 9. (c) 2 or 3. (d) 12. (e) A list; the islands cannot see each other's data.")
    a(24, _all([(0.41 * math.sqrt(1.5), "0.50"), (100 * (1 - math.sqrt(0.75)), "13"), (100 * math.sqrt(0.75), "87")]), says="(a) 0.50 mm. (b) 13 per cent. (c) Fibres that stand upright; ask for the cut. (d) The root mean square length.")
    a(25, first(0.5) - 1 == 269 and first(0.1) - 1 == 7667, says="Proved: the theorem. False as printed: the first bound for kβ > d. Measured: 99.4 per cent. Open: whether fewer are enough.")


# ----- 20.9 a third reproduction alone -----
_TRIPLES = list(itertools.product((1, -1), repeat=3))
_ORDERED = [(i, j) for i in range(3) for j in range(3) if i != j]
_SINGLES = [c for c in _TRIPLES if abs(sum(c)) == 1]


def _cos(degrees):
    return math.cos(math.radians(degrees))


def _lists(theta):
    """Mean of the product for the arrow as a card, angle in degrees."""
    return -1 + theta / 90


def _sphere(many, seed=1964):
    """Arrows spread evenly over all directions."""
    coin = random.Random(seed)
    for _k in range(many):
        z, turn = coin.uniform(-1, 1), coin.uniform(0, 2 * math.pi)
        r = math.sqrt(1 - z * z)
        yield r * math.cos(turn), r * math.sin(turn), z


def _violated(x, y):
    """Right side minus left side of (15), for the angles x (a, b) and y (b, c) in a plane."""
    return abs(_cos(x) - _cos(x + y)) + _cos(y) - 1


@page("/math/reading-papers/third-reproduction-alone/")
def _(a):
    agree = [sum(c[i] == c[j] for i, j in _ORDERED) for c in _TRIPLES]
    bad = sum(math.comb(600, k) * 2 ** (600 - k) for k in range(151)) / 3 ** 600
    a(1, sorted(agree) == [2] * 6 + [6] * 2 and _all([(math.sqrt(600 * 2 / 9), "11.5"), (50 / math.sqrt(600 * 2 / 9), "4.3")]) and bad < 1e-5, says="(a) It is the same card. (b) 8; two with 6 of 6, six with 2 of 6. (c) 1/3. (d) No, 4.3 scatters. (e) That they are fair and independent of the cards; without this nothing is proved.")
    same = 0
    for c in _SINGLES:
        lonely = next(k for k in range(3) if c.count(c[k]) == 1)
        special = (lonely + 1) % 3
        for p, q in _ORDERED:
            same += c[p] == (-c[special] if p == special else c[q])
    a(2, Fraction(same, 36) == Fraction(1, 6) and (Fraction(1, 6) + Fraction(1, 3)) / 2 == Fraction(1, 4) and rounds_to(83 / 240, "0.346") and 300 + 150 == 450, says="(a) The cry names Espen's picture; Hedda agrees in a quarter of the cases with different pictures. (b) Yes, down to 1/6. (c) No. (d) Without waffles the share is that of cards.")
    a(3, all(close((1 - _cos(t)) / 2, math.sin(math.radians(t / 2)) ** 2, abs_=1e-12) for t in range(0, 181, 5)) and close((1 - _cos(120)) / 2, 0.75), says="(b) A has no b, B has no a. (c) ρ has no a and no b; it is not named there. (d) P = 2s − 1; s = sin²(θ/2). (e) Directions 120° apart, and one tent exchanges yes and no. (f) That (2) and (3) contradict each other, if everything is exact.")
    mirror = lambda t: ((_cos(t), _cos(t - 90)), (_cos(t - 90), -_cos(t)))
    times = lambda m, n: [[sum(m[i][k] * n[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    pair = ((0, 1 / math.sqrt(2)), (-1 / math.sqrt(2), 0))
    mean = lambda m, n: sum(pair[i][j] * times(times(m, pair), n)[i][j] for i in range(2) for j in range(2))
    a(4, all(close(mean(mirror(s), mirror(t)), -_cos(s - t), abs_=1e-12) and close(mean(mirror(s), ((1, 0), (0, 1))), 0, abs_=1e-12) for s in (0, 20, 77, 150) for t in (0, 35, 90, 200)), says="(a) A reflection; ±1, the two results. (b) −cos(α − β). (c) 0. (d) Checked, up to the rules of quantum theory.")
    up = [v for v in _sphere(60000) if v[2] > 0]
    tilted = lambda v, t: v[2] * _cos(t) + v[0] * _cos(t - 90)
    share = lambda t: sum(tilted(v, t) < 0 for v in up) / len(up)
    a(5, all(close(share(t), t / 180, abs_=0.012) for t in (20, 45, 90, 135)), says="(a) The share with −1 is θ′/π, in the plane and on the sphere. (b) A great circle, with the area 0. (c) +1 and 0; no rotation is needed. (d) The scatter comes from our not knowing λ.")
    turned = [90 * (1 - _cos(t)) for t in (30, 60, 90, 120, 150)]
    best = math.degrees(math.asin(2 / math.pi))
    weighted = sum(v[2] * (1 if tilted(v, 60) > 0 else -1) for v in up) / sum(v[2] for v in up)
    a(6, _all(list(zip(turned, ("12.1", "45", "90", "135", "167.9")))) and _all([(best, "39.5"), (best - 90 * (1 - _cos(best)), "18.9"), (180 - best, "140.5")]) and close(weighted, 0.5, abs_=0.012), says='(a) 12.1°, 45°, 90°, 135°, 167.9°. (b) "Towards p" is wrong for θ > 90°. (c) 39.5°, by 18.9°. (d) cos θ, directly. (e) It is refuted by an example.')
    ball = list(_sphere(40000, 9))
    signs = lambda t: sum((v[2] > 0) == (tilted(v, t) > 0) for v in ball) / len(ball)
    a(7, all(close(1 - signs(t), t / 180, abs_=0.012) for t in (30, 60, 120)) and close(1 - 2 / 3, 1 / 3) and close(_lists(120), 1 / 3), says="(a) B(a, b) should be B(b, λ). (b) The share θ/π has different signs. (c) Both hold. (d) An arrow; 1/3.")
    a(8, _all([(best, "39.5"), (_lists(best) + _cos(best), "0.2105"), (_lists(best), "-0.5607"), (1 / math.sin(math.radians(3)) ** 2, "365"), (180 / 6, "30"), ((1 - _cos(45)) / 2, "0.146")]), says="(a) Slopes 0 and 2/π. (b) 39.5°, 0.2105. (c) 1 in 365, 1 in 30. (d) θ²/4 and θ/π: four times and twice.")
    a(9, close(sum(v[2] ** 2 for v in ball) / len(ball), 1 / 3, abs_=0.01) and rounds_to((2 / 3) ** 17, "0.001") and rounds_to(9 * 0.5 / (_lists(45) + _cos(45)) ** 2, "105"), says="(a) $$\\lambda_1^2$$ has the mean ⅓. (b) The second. (c) Yes, with two more numbers on the card. (d) About 17 and 105.")
    a(10, all(close(_lists(90 * (1 - _cos(t))), -_cos(t), abs_=1e-12) for t in range(0, 181, 10)) and close(90 * (1 - _cos(60)), 45), says="(a) −cos θ. (b) The direction b must be known at the first magnet. (c) No. (d) No, each side alone is a coin.")
    a(11, close(0.01 - 0.99, -0.98) and close(2 * 0.01, 0.02), says="(a) The mean of 1 + AB is zero, and 1 + AB is never negative. (b) No, only two directions are used. (c) −0.98; 0.02.")
    a(12, all(abs(x * y - x * z) == 1 - y * z for x, y, z in _TRIPLES) and close(1 - 0.5, 0.5) and close(_violated(60, 60), 0.5) and close(1 + _lists(60), abs(_lists(60) - _lists(120))), says='(a) "Let c be another unit vector." (b) Three times: $$A_b^2 = 1$$, $$\\lvert A_aA_b\\rvert = 1$$ and $$A_bA_c \\le 1$$. (c) Equal for each card; the ≥ comes from averaging. (d) Kept; with b or c turned, ½ ≥ 1, false.')
    step = lambda t: math.sin(math.radians(t / 2)) ** 2
    a(13, _all([(1 - _cos(10), "0.0152"), (2 * math.sin(math.radians(5)), "0.1743"), (step(1), "0.0000762"), (step(10), "0.00760")]) and 99 < step(10) / step(1) < 100, says="(a) y²/2 against y; 0.0152 against 0.1743. (b) The card changes its answer between b and c. (c) It must change on one of the ten steps. (d) 0.0000762 and 0.00760, a hundred times. (e) See above.")
    top = max(_violated(x, y) for x in range(0, 181) for y in range(0, 181))
    a(14, rounds_to(_violated(45, 45), "0.414") and close(top, 0.5) and close(_violated(60, 60), 0.5) and rounds_to(2 * math.sin(math.radians(22.5)) + _cos(45) - 1, "0.472"), says="(a) 0.414. (b) ½, at 60° between b and c, a along b − c. (c) The three pictures of the fair.")
    blur = lambda t: 1 - ((1 + _cos(t)) / 2) ** 2
    a(15, _all([((1 + _cos(5)) / 2, "0.9981"), (blur(5), "0.0038"), (blur(10), "0.0151")]), says="(a) It describes real devices, and it removes isolated exceptions. (b) 0.0038. (c) A bar is missing over a · b; then the triangle inequality. (d) δ; the claim is about ε.")
    a(16, rounds_to(100 * math.sin(math.radians(5)), "8.7") and close(sum(abs(v[2]) < math.sin(math.radians(5)) for v in ball) / len(ball), 0.0872, abs_=0.006), says="(a) The mean answer of one card within the cone; 8.7 per cent. (b) The integral sign is missing. (c) The inequality (21). (d) Because the product is ≥ −1; the absolute value changes nothing.")
    w = (0.3, -0.7, 0.9, -0.2)
    a(17, close(w[0] * w[1] - w[0] * w[3], w[0] * w[1] * (1 + w[2] * w[3]) - w[0] * w[3] * (1 + w[2] * w[1])) and _all([((math.sqrt(2) - 1) / 4, "0.1036"), ((math.sqrt(2) - 1) / 4 - blur(5), "0.0998"), (1 / 8 - blur(5), "0.121")]), says="(a) ∝ in place of ρ, and a missing bracket. (b) A product that stands in both integrals. (c) 1 + 1 + 2 = 4. (d) 0.0998; 0.121. (e) More: a distance.")
    a(18, close(0.8, 2 - 1.5 * 0.8) and rounds_to(2 / (1 + math.sqrt(2)), "0.828") and close((1 - 0.8) / 2, 0.1), says="(a) $$\\lvert P(a,b)-P(a,c)\\rvert$$ ≤ 2 + P(b, b) + P(b, c). (b) 0.828 and 0.8. (c) At most in 10 per cent.")
    fours = [abs(x * y - x * z) + abs(d * y + d * z) for x, y, z, d in itertools.product((1, -1), repeat=4)]
    a(19, set(fours) == {2} and close(abs(_cos(45) - _cos(135)) + abs(_cos(45) + _cos(45)), 2 * math.sqrt(2)) and _all([(1 / math.sqrt(2), "0.707"), ((math.sqrt(2) - 1) / 2, "0.2071"), (_lists(best) + _cos(best), "0.2105")]), says="(a) The sum of the two absolute values is at most 2. (b) 2√2, with 45° between neighbours. (c) The diagonals of a rhombus. (d) 0.707. (e) ε ≥ 0.2071; (10) has 0.2105.")
    kept = [(c, p, q, hidden) for c in _SINGLES for hidden in range(3) if c.count(c[hidden]) == 2 for p in range(3) for q in range(3)]
    seen = [(c[p] == c[q]) for c, p, q, hidden in kept if q != hidden and p != q]
    as_no = lambda equal: [c[p] == (-1 if q == hidden else c[q]) for c, p, q, hidden in kept if (p == q) == equal]
    a(20, Fraction(sum(seen), len(seen)) == Fraction(1, 4) and Fraction(sum(as_no(True)), len(as_no(True))) == Fraction(5, 6) and Fraction(sum(as_no(False)), len(as_no(False))) == Fraction(1, 3), says="(a) One of the two equal pictures on the card is the blurred one. (b) 1 and 1/4; a third. (c) No. (d) Count all rounds; 5/6 and 1/3. (e) That the counted pairs are a fair sample has to be assumed or made unnecessary.")
    a(21, _all([(80 / 340, "0.24"), (1280 / 2.998e8 * 1e6, "4.27")]) and close(4.27 - 3.7 - 0.48, 0.09), says="(a) 0.24 s. (b) 4.27 µs. (c) 90 ns. (d) The cards could know the settings; ρ would depend on a and b. (e) No; one can only move the cause further back.")
    error = 2 * math.sqrt((1 - 0.605 ** 2) / (245 / 4))
    a(22, _all([(error, "0.203"), (0.42 / 0.2, "2.1"), (0.5 * math.erfc(2.1 / math.sqrt(2)), "0.018"), (2.42 / (2 * math.sqrt(2)), "0.86"), (4 * math.sqrt(0.5) / math.sqrt(245), "0.18")]) and 1420 < 245 * (5 * 0.203 / 0.42) ** 2 < 1440, says="(a) 0.203. (b) 2.1 errors, 0.018. (c) Above all that the pairs are independent of what came before; 0.039. (d) About 1,430. (e) 0.86.")
    few = [(x + y, x + z, y + z) for x in range(19) for y in range(16) for z in range(16) if x + y == 18 and y + z == 15]
    a(23, sorted({d for _s, d, _t in few}) == list(range(3, 34, 2)) and 18 + 15 + 46 == 79, says="(a) At most 33, and the sum must be even. (b) The odd numbers from 3 to 33. (c) Not the same pictures, or not judged independently. (d) Only the first.")
    a(24, close(3 - 6 * 0.6, -0.6) and close(3 + 6 * -0.5, 0) and close(3 + 6 * -1 / 3, 1) and min(sum(c) ** 2 for c in _TRIPLES) == 1 and close(_cos(120), -0.5) and close(2 / 3 - 1, -1 / 3), says="(a) The variance of the sum would be negative; −½. (b) −⅓. (c) 120° apart; arrows can do more than ±1. (d) If values are missing, each pair comes from different days.")
    ring = max(sum(c[k] != c[(k + 1) % 5] for k in range(5)) for c in itertools.product((0, 1), repeat=5))
    lines = {sum((_cos(144 * k - t - 0.3) > 0) != (_cos(144 * (k + 1) - t - 0.3) > 0) for k in range(5)) for t in range(360)}
    ratio, place = min(((t / math.pi) / ((1 - math.cos(t)) / 2), t) for t in (i / 10000 for i in range(1000, 31416)))
    a(25, ring == 4 and lines == {4} and _all([(ratio, "0.8786"), (math.degrees(place), "133.6")]), says="(a) 4. (b) 4 on average and always. (c) 0.8786, at 133.6°. (d) The best division is itself an arrangement, so the best arrangement has at least as many points. (e) (10) against (3).")
    a(26, _all([((math.sqrt(2) - 1) / 4, "0.104"), ((math.sqrt(2) - 1) / 2, "0.207"), (_lists(best) + _cos(best), "0.211")]), says="Two assumptions in (2), one more in the experiment. (15) and (22) proved. Six slips and a torn sentence. ε at least 0.104, truly at least 0.207.")
