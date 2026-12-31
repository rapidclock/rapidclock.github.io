"""Answer checks of Stage 19, discrete mathematics."""

from __future__ import annotations

import itertools
import math
import random
from fractions import Fraction

from . import close, page, rounds_to
from .stage_12 import _all

S = "/math/discrete-mathematics/"


# ----- 19.1 divisibility, primes and Euclid's algorithm -----


def _made(a, b):
    """gcd d with d = x a + y b, and the number of divisions, from the table with three columns."""
    row, new, steps = (a, 1, 0), (b, 0, 1), 0
    while new[0]:
        q = row[0] // new[0]
        row, new, steps = new, tuple(s - q * t for s, t in zip(row, new)), steps + 1
    return (*row, steps)


def _spots(step, marks):
    """How many marks of a wheel touch the road."""
    return len({step * k % marks for k in range(marks)})


def _positive(a, b, c):
    """All ways to make c from a and b without negative numbers."""
    return [(x, (c - a * x) // b) for x in range(c // a + 1) if (c - a * x) % b == 0]


def _prime(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def _bricks(n):
    """The primes of n with repetition."""
    out, d = [], 2
    while n > 1:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    return out


def _spread(strokes, places):
    """Bjorklund's method, as in Toussaint's paper."""
    front, rest, first = ["x"] * strokes, ["."] * (places - strokes), True
    while rest and (first or len(rest) > 1):
        n, first = min(len(front), len(rest)), False
        front, rest = [front[i] + rest[i] for i in range(n)], front[n:] or rest[n:]
    return "".join(front + rest)


def _gaps(pattern):
    on = [i for i, c in enumerate(pattern) if c == "x"]
    return [(b - a - 1) % len(pattern) + 1 for a, b in zip(on, on[1:] + on[:1])]


@page(S + "divisibility-and-euclid/")
def _(a):
    a("bicycle", _spots(48, 18) == 3 and _spots(49, 18) == 18 and _spots(46, 15) == 15 and [48 * k % 18 for k in range(4)] == [0, 12, 6, 0], says="number of spots")
    a("squares", _made(48, 18) == (6, -1, 3, 3) and _made(10403, 9991)[0] == 103 and 101 * 103 == 10403 and 97 * 103 == 9991, says="10,403 = 101 · 103")
    a("table 171 and 64", _made(171, 64)[:3] == (1, 3, -8) and 171 * 15 - 64 * 40 == 5, says="3 · 171 − 8 · 64 = 1")
    a("reach", {48 * x + 18 * y for x in range(-9, 10) for y in range(-30, 31)} >= set(range(-60, 61, 6)) and math.gcd(60, 45) == 15, says="exactly the multiples of gcd")
    a("two steps halve", all(y == 0 or 2 * (x % y) < x for x in range(1, 200) for y in range(1, x + 1)) and rounds_to(300 / math.log10(2), "997"), says="less than half as large")
    a("lcm", math.lcm(48, 18) == 144 and math.lcm(48, 18) * 6 == 48 * 18, says="lcm(48, 18) = 144")
    a("timers", _made(14, 9)[:3] == (1, 2, -3) and 2 * 14 - 2 * 9 == 10 and min(max(14 * x, 9 * y) for x in range(40) for y in range(40) if abs(14 * x - 9 * y) == 10) == 28, says="28 minutes is the shortest")
    a("balance", 2 * 60 - 84 == 36 and math.gcd(60, 84) == 12 and [c for c in range(1, 21) if math.gcd(12, c) == 1] == [1, 5, 7, 11, 13, 17, 19], says="1, 5, 7, 11, 13, 17 or 19 grams")
    a("balance, few weights", min(abs(x) + abs(y) for x in range(-20, 21) for y in range(-20, 21) if 84 * x + 60 * y == 300) == 5, says="five weights of 60")
    a("bolts", _made(664, 423)[:3] == (1, -86, 135) and _all([(1087 / 18, "60.4"), (966 / 60.39, "16.00"), (423 / 64, "6.6"), (423 / 54, "7.8"), (423 / 7, "60.4"), (664 / 60.4, "11.0")]), says="Sixteen bolts, each 60.4 grams")
    a("bolts, errors", [2 * 664 - 3 * 423, -7 * 664 + 11 * 423] == [59, 5] and 7 + 11 == 18, says="wrong by 18")
    a("eggs", not _positive(7, 5, 23) and 7 * 4 - 5 == 23, says="you cannot buy 23")
    a(1, [math.gcd(126, 90), math.gcd(1485, 1001), math.gcd(2021, 1763)] == [18, 11, 43] and 43 * 47 == 2021 and 43 * 41 == 1763 and all(math.gcd(n, n + 1) == 1 and math.gcd(n, n + 2) == 2 - n % 2 for n in range(1, 60)), says="(a) 18. (b) 11. (c) 43; 43 · 47 and 43 · 41. (d) 1; 2 for even n, 1 for odd n.")
    a(2, _made(35, 6)[:3] == (1, -1, 6) and _made(126, 90)[:3] == (18, -2, 3) and _made(37, 23)[:3] == (1, 5, -8) and not _positive(37, 23, 100) and _positive(37, 23, 166) == [(2, 4)], says="(a) x = −1, y = 6. (b) x = −2, y = 3. (c) x = 5, y = −8. (d) none; only (2, 4).")
    a(3, _bricks(360) == [2, 2, 2, 3, 3, 5] and _bricks(2100) == [2, 2, 3, 5, 5, 7] and math.gcd(360, 2100) == 60 and math.lcm(360, 2100) == 12600 and sum(360 % d == 0 for d in range(1, 361)) == 24 and _prime(1009) and _bricks(1007) == [19, 53], says="(a) gcd 60, lcm 12,600. (b) 24. (c) 1,009 is a prime, 1,007 = 19 · 53 is not; the primes up to 31 are enough.")
    small = range(1, 16)
    a(4, all(c % x == 0 for x in small for b in small for c in range(1, 60) if math.gcd(x, b) == 1 and b * c % x == 0) and all(math.gcd(2 * x, 2 * y) == 2 * math.gcd(x, y) for x in small for y in small) and 36 % 6 == 0 and 4 % 6 and 9 % 6 and 12 % 4 == 12 % 6 == 0 and 12 % 24, says="(a) true. (b) false, 6 divides 4 · 9. (c) true. (d) false, 4 and 6 in 12. (e) true.")
    a(5, math.gcd(0, 12) == 12 and divmod(-17, 5) == (-4, 3) and math.lcm(4, 6, 10) == 60 and 100 % math.gcd(12, 18), says="(a) 12. (b) −4, remainder 3. (c) 60. (d) no solution, because 6 does not divide 100.")
    pairs = {(f, b): _spots(f, 2 * b) for f in range(44, 49) for b in range(15, 19) if 2.7 <= f / b < 3}
    a(6, _spots(48, 36) == 3 and _spots(49, 36) == 36 and sorted(pairs.values()) == [8, 15, 16, 17, 17, 32, 32, 34] and pairs[47, 17] == 34 and pairs[45, 16] == pairs[47, 16] == 32 and all(_spots(f, 2 * b) == _spots(f, b) * (1 + f // math.gcd(f, b) % 2) for f in range(30, 60) for b in range(11, 22)), says="(a) 3. (b) 36. (c) it doubles the number exactly when the shortened fraction has an odd top. (d) 47/17 with 34 spots, then 45/16 and 47/16 with 32.")
    a(7, math.gcd(2520, 3120) == 120 and math.gcd(2525, 3125) == 25 and 101 * 125 == 12625 and [j for j in range(1, 11) if math.gcd(2520 + j, 3120 + j) > j] == [5] and close((2520 - 21 * 115) / 20, 5.25) and close((3120 - 26 * 115) / 25, 5.2), says="(a) 120 mm. (b) 20 mm. (c) no tile fits except for j = 5. (d) joints of 5.25 mm in one direction and 5.2 mm in the other. An exact equation says no, and a quarter of a millimetre of freedom says yes. Ask which of your numbers are really fixed.")
    a(8, math.lcm(48, 32) == 96 and math.lcm(4 * 48, 32) == 192 and math.lcm(40, 32) == math.lcm(160, 32) == 160 and rounds_to(112 * 200 / 60, "373") and 373 // 192 == 1 and 373 // 160 == 2, says="(a) 96. (b) 192. (c) 160 and 160. (d) once with 48 counts, twice with 40.")
    a(9, math.lcm(13, 17) == 221 and (2024 - 221, 2024 + 221) == (1803, 2245) and all(sum(n * k % p == 0 for k in range(60)) * p == 60 * math.gcd(n, p) for n in (12, 13, 14) for p in (2, 3, 4, 5, 6)), says="(a) 1803 and 2245. (b) gcd(n, p)/p. (c) see the table. (d) it shows that 13 avoids every short rhythm as well as possible, and it does not show that such an enemy existed.")
    meet = lambda every, start: [t for t in range(start, 2000, every) if t % 10 == 0]  # noqa: E731
    a(10, meet(14, 4)[:3] == [60, 130, 200] and not meet(14, 3) and all(bool(meet(14, s)) == (s % 2 == 0) for s in range(14)) and all(meet(13, s) for s in range(13)), says="(a) at minute 60, then every 70 minutes. (b) never. (c) every odd minute. (d) no. (e) clocks drift, so couple the machines.")
    missing = lambda p, q: [n for n in range(p * q) if not _positive(p, q, n)]  # noqa: E731
    bags = {6 * x + 9 * y + 20 * z for x in range(20) for y in range(20) for z in range(9)}
    a(11, missing(3, 5) == [1, 2, 4, 7] and len(missing(5, 7)) == 12 and all(max(missing(p, q)) == p * q - p - q and 2 * len(missing(p, q)) == (p - 1) * (q - 1) for p in range(2, 9) for q in range(2, 9) if math.gcd(p, q) == 1) and max(set(range(100)) - bags) == 43, says="(a) move x in steps of b. (b) exactly when y < 0; the largest is ab − a − b, and for 3 and 5 it is 7. (c) 4 and 12, (a − 1)(b − 1)/2. (d) 43.")
    fib = [0, 1]
    while len(fib) < 20:
        fib.append(fib[-1] + fib[-2])
    worst = {n: min(y for x in range(1, 90) for y in range(1, x) if _made(x, y)[3] == n) for n in range(1, 8)}
    a(12, _made(21, 13)[3] == 6 and all(worst[n] == fib[n + 1] for n in worst) and rounds_to(1 / math.log10((1 + math.sqrt(5)) / 2), "4.785"), says="(a) the Fibonacci numbers. (b) six. (c) b ≥ r + s and induction. (d) fewer than 4.785 D + 1, so at most about five for each digit.")
    earth, saturn, cut = 77708431, 2640858, []
    row, new = (earth, 1, 0), (saturn, 0, 1)
    for _k in range(5):
        cut.append(row[0] // new[0])
        row, new = new, tuple(s - cut[-1] * t for s, t in zip(row, new))
    a(13, cut == [29, 2, 2, 1, 5] and new == (47374, 40, -1177) and close(29 + 1 / (2 + 1 / (2 + 1)), 206 / 7) and rounds_to(360 * (100 * saturn / earth - 700 / 206), "0.13") and rounds_to(206 / 7 - earth / saturn, "0.0031") and rounds_to(earth / saturn, "29.42545"), says="(a) 29, 2, 2, 1, 5. (b) 29, 59/2, 147/5, 206/7, 1177/40. (c) 0.13 degrees. (d) neighbours differ only by 1 over the product of their bottoms, and the truth lies between them.")
    a("paper, rhythms", _spread(5, 13) == "x..x.x..x.x.." and _spread(5, 8) == "x.xx.xx." and _spread(4, 12) == "x..x..x..x.." and _gaps(_spread(5, 13)) == [3, 2, 3, 2, 3], says="with the distances 3, 2, 3, 2, 3")
    a("paper, quick way", all("".join("x" if (i * k) % n < k else "." for i in range(n)) in _spread(k, n) * 2 for n in range(2, 25) for k in range(1, n)) and [13 * i // 5 for i in range(5)] == [0, 2, 5, 7, 10], says="0, 2, 5, 7, 10")
    a("paper, slip", len("x..x..x..x..x....") == 17 and _gaps(_spread(5, 16)) == [3, 3, 3, 3, 4] and _gaps("x..x..x...x.x...") == [3, 3, 4, 2, 4], says="17 and not 16")
    pairs2 = [math.gcd(x, y) == 1 for x in range(1, 301) for y in range(1, 301)]
    a("relatively prime by chance", close(sum(pairs2) / len(pairs2), 6 / math.pi**2, abs_=0.004), says="About 61 pairs in 100")


# ----- 19.2 modular arithmetic -----


def _in_pairs(digits):
    """The remainders on division by 97, pair by pair, with 100 = 3."""
    here, out = 0, []
    for k in range(0, len(digits), 2):
        here = (3 * here + int(digits[k:k + 2])) % 97
        out.append(here)
    return out


def _orbit(step, start):
    """Tail and ring of a walk."""
    path = [start]
    while (z := step(path[-1])) not in path:
        path.append(z)
    return path[:path.index(z)], path[path.index(z):]


def _sit(c, r, n):
    """All places x with c x at r on the dial of n."""
    return [x for x in range(n) if (c * x - r) % n == 0]


@page(S + "modular-arithmetic/")
def _(a):
    from datetime import date

    right, typed = "370400440532013000131489", "370400440582013000131489"
    a("garden", 9 * 17 == 153 == 21 * 7 + 6 and [24 % 7, -1 % 7, (17 + 9) % 7] == [3, 6, 5] and 2026 % 7 == 3 and 1999 % 7 == 4 and 2026 * 1999 == 4049974 and 4049974 % 7 == 5, says="153 = 21 · 7 + 6")
    a("table of pairs", _in_pairs(right) == [37, 18, 54, 12, 41, 58, 78, 70, 16, 61, 3, 1] and int(right) % 97 == 1 and 98 - int(right[:-2] + "00") % 97 == 89, says="you know what a number of 24 digits leaves on division by 97")
    a("mistake", _in_pairs(typed)[5:] == [11, 34, 35, 8, 37, 28, 76] and [(y - x) % 97 for x, y in zip(_in_pairs(right), _in_pairs(typed))][5:] == [50, 53, 62, 89, 73, 25, 75], says="(From 58 to 11 it is −47, which is 50.)")
    a("every wrong digit", all(d * 10**k % 97 for d in range(1, 10) for k in range(40)) and all(9 * d * 10**k % 97 for d in range(1, 10) for k in range(40)) and (141 - 44) % 97 == 0, says="one wrong digit is always noticed")
    a("swap at any distance", next(k for k in range(1, 200) if pow(10, k, 97) == 1) == 96 and max(n for n in range(2, 100) if _prime(n)) == 97, says="a swap is noticed at any distance")
    a("ladder", [pow(10, e, 97) for e in (1, 2, 4, 8, 16, 23)] == [10, 3, 9, 81, 62, 56] and int("4" + right[1:]) % 97 == 57 and 16**2 == 2 * 97 + 62, says="the last line will be 1 + 56 = 57")
    a("number of products", max(e.bit_length() - 1 + e.bit_count() - 1 for e in range(1, 10**6 + 1, 1)) <= 38 and 2 * ((10**300 - 1).bit_length() - 1) == 1992, says="at most 38 multiplications")
    a("rings", _orbit(lambda z: 3 * z % 7, 1) == ([], [1, 3, 2, 6, 4, 5]) and _orbit(lambda z: 2 * z % 7, 1)[1] == [1, 2, 4] and _orbit(lambda z: 2 * z % 12, 1) == ([1, 2], [4, 8]) and all((_orbit(lambda z: s * z % n, 1)[0] == []) == (math.gcd(s, n) == 1) for n in range(2, 40) for s in range(1, n)), says="exactly when a and n are relatively prime")
    a("cancelling", all(((c * x - c * y) % n == 0) == ((x - y) % (n // math.gcd(c, n)) == 0) for n in range(2, 16) for c in range(1, 16) for x in range(n) for y in range(n)) and pow(2, 10, 7) == 2 and pow(2, 3, 7) == 1, says="the dial becomes smaller")
    june = {y: date(y, 6, 14).weekday() for y in range(1998, 2027)}
    a("ticket", [y for y in range(1998, 2011) if june[y] == 4] == [2002] and june[2026] == 6 and june[2010] == 0 and june[2013] == 4 and (16 + 4) % 7 == 6, says="The concert was in 2002.")
    stain = [_in_pairs(f"991200421{d}603851102970")[-1] for d in range(10)]
    a("stain", stain[0] == 39 and stain[7] == 1 and stain.count(1) == 1 and pow(3, 6, 97) == 50 and [50 * k % 97 for k in range(1, 8)] == [50, 3, 53, 6, 56, 9, 59], says="AT70 9912 0042 1760 3851")
    total = lambda s: sum(int(c) * (1 + 2 * (i % 2)) for i, c in enumerate(s))  # noqa: E731
    a("barcode", total("4012345726091") == 100 and total("4012345276091") == 90 and sum(2 * (x - y) % 10 == 0 for x in range(10) for y in range(10) if x != y) == 10, says="one swap in nine slips through")
    a("cancel with 9", _sit(6, 6, 9) == [1, 4, 7], says="and that allows 1, 4 and 7")
    a(1, [1000 % 7, -17 % 6, 47 * 38 % 5, (15 + 100) % 24, (15 - 100) % 24, 2026**3 % 5] == [6, 1, 1, 19, 11, 1], says="(a) Sunday. (b) 1. (c) 1. (d) 19 o'clock and 11 o'clock. (e) 1.")
    a(2, all((x - y) % 4 == 0 for x in range(60) for y in range(60) if (x - y) % 12 == 0) and 4 % 12 and 12 % 24 and (9 - 1) % 8 == 0 and (3 - 1) % 8 and (3 + 1) % 8 and 2**3 % 3 == 2, says="Only (a) is true.")
    a(3, pow(3, 100, 7) == 4 and pow(7, 222, 10) == 9 and pow(2, 1000, 100) == 76 and 1000 .bit_length() - 1 + 1000 .bit_count() - 1 == 14, says="(a) At 4. (b) 9. (c) 76. (d) 14 instead of 999.")
    n = 123456789
    a(4, [n % 9, n % 11, n % 7, n % 13, 789 - 456 + 123] == [0, 5, 1, 1, 456] and all(1000 % p == p - 1 for p in (7, 11, 13)) and all(1001 * k % 1001 == 0 for k in (417, 100, 999)), says="(a) 0 and 5. (b) It stands at −1 on each. N leaves 1 on division by 7 and 1 on division by 13. (c) It is a multiple of 1,001. (d) Because 100 is at 0 on the dial of 4.")
    a(5, [_sit(5, 1, 12), _sit(4, 2, 6), _sit(6, 4, 9), _sit(6, 3, 9)] == [[5], [2, 5], [], [2, 5, 8]], says="(a) 5. (b) 2 and 5. (c) None. (d) 2, 5 and 8.")
    free = lambda t, s=0: (t - s) % 6 in (4, 5)  # noqa: E731
    a(6, next(t for t in range(5, 400, 7) if free(t) and free(t + 1)) == 40 and sum(free(t) or free(t + 1) for t in range(5, 42, 7)) == 3 and [s for s in range(18) if free(19, s) and free(20, s)] == [3, 9, 15] and sum(t % 8 in (6, 7) and (t + 1) % 8 in (6, 7) for t in range(5, 56, 7)) == 1, says="(a) 4 and 5; 5 and 6. (b) The days 40 and 41, in the sixth week, and then every six weeks. (c) Three. (d) By three days (or 9, or 15). (e) On a dial of 7 the free days never move. Take a length that is relatively prime to 7.")
    visits = {s: len(_orbit(lambda z: (z + s) % 12, 0)[1]) for s in range(1, 12)}
    a(7, [7 * k % 12 for k in range(12)] == [0, 7, 2, 9, 4, 11, 6, 1, 8, 3, 10, 5] and [s for s in visits if visits[s] == 12] == [1, 5, 7, 11] and [visits[s] for s in (3, 4, 8)] == [4, 3, 3] and 49 % 12 == 1 and (2 - 3) % 12 == 11 and sorted(-x % 12 for x in (0, 4, 7)) == [0, 5, 8] and sorted((x - 5) % 12 for x in (0, 5, 8)) == [0, 3, 7], says="(a) The circle of fifths, all twelve notes, back after 12. (b) 1, 5, 7, 11; 4, 3 and 3 notes. (c) The usual order, because 49 ≡ 1. (d) D♯, G♯, A♯; one grips B. (e) F minor.")
    a(8, [(i, (4 - i) % 7) for i in range(7) if i < (4 - i) % 7] == [(0, 4), (1, 3), (5, 6)] and all(_sit(2, r, 7) == [4 * r % 7] for r in range(7)) and _sit(2, 4, 8) == [2, 6] and _sit(2, 5, 8) == [], says="(a) 0–4, 1–3, 5–6, and 2 rests. (b) The opponent is r − i. (c) They meet in round i + j. (d) Player 4r, on the dial of 7. (e) The new one plays against the one who rests. (f) In round 4 two rest, in round 5 nobody, and it takes eight rounds.")
    book = [4520, 2875, 6190, 9360, 1235, 780, 4000, 525]
    swapped = [v for v in book if v // 100 % 10 * 1000 + v // 1000 * 100 + v % 100 - v == 5400]
    a(9, sum(book) == 29485 and 34885 - 29485 == 5400 == 9 * 600 and swapped == [2875] and 600 not in book and 2710 % 9 == 1 and 2 * 1355 == 2710 and 4837 * 628 == 3037636 and 3037363 % 9 == 7 and 3073636 % 9 == 3037636 % 9 == 1, says="(a) It changes by a multiple of 9. (b) 28.75 should be 82.75. (c) A slipped decimal point; no entry fits. (d) No swap. Look for 27.10 or for 13.55 with a wrong sign. (e) The first is shown to be wrong, the second passes and is wrong all the same.")

    def lost(steps, last=100):
        """What is still missing when the player who has to move has lost."""
        out = []
        for d in range(last + 1):
            if not any(d - s in out for s in steps):
                out.append(d)
        return out

    a(10, [100 - d for d in lost(range(1, 11))][::-1] == [1, 12, 23, 34, 45, 56, 67, 78, 89, 100] and [100 - d for d in lost(range(1, 8))][::-1][:3] == [4, 12, 20] and 99 in lost(range(1, 11), 99) and all((d in lost((1, 3, 4))) == (d % 7 in (0, 2)) for d in range(101)), says="(a) One needs from 1 to 10 after any answer; 78, 67, and so on. (b) Says 1, then completes to 11; whoever begins wins. (c) 4, 12, 20, …, 92. (d) The second player. (e) The missing amount should be at 0 or 2 on the dial of 7.")
    fib = [0, 1]
    while len(fib) < 2027:
        fib.append(fib[-1] + fib[-2])
    back = lambda m: next(k for k in range(1, 400) if fib[k] % m == 0 and fib[k + 1] % m == 1)  # noqa: E731
    a(11, back(10) == 60 and back(2) == 3 and fib[46] == 1836311903 and fib[2026] % 10 == 3 and _orbit(lambda p: (p[1], (p[1] + 2 * p[0]) % 10), (0, 1)) == ([(0, 1)], [(1, 1), (1, 3), (3, 5), (5, 1)]), says="(a) After at most 100 steps. (b) The rule can be reversed. (c) 3. (d) Three; exactly every third one is even. (e) Yes, the 0.")
    two = lambda n: [(x, y) for x in range(46) for y in range(x, 46) if x * x + y * y == n]  # noqa: E731
    a(12, {(x * x + y * y) % 4 for x in range(4) for y in range(4)} == {0, 1, 2} and not two(2027) and two(2026) == [(1, 45)] and two(2025) == [(0, 45), (27, 36)] and {(x * x + y * y + z * z) % 8 for x in range(8) for y in range(8) for z in range(8)} == set(range(7)) and 2031 % 8 == 7 and not two(21) and 21 % 4 == 1 and all(int("1" * k) % 4 == 3 for k in range(2, 12)), says="(a) At 0 or 1; at 0, 1 or 2. (b) No, yes, yes. (c) All numbers at 7 on the dial of 8; 2,031. (d) They are at 3 on the dial of 4. (e) No. The condition is necessary, not sufficient.")
    a(13, [w for w in range(10) if all(w * d % 10 for d in range(1, 10))] == [1, 3, 7, 9] and all((v - w) * 5 % 10 == 0 for v in (1, 3, 7, 9) for w in (1, 3, 7, 9)) and all((v - w) * (x - y) % 11 for v in range(1, 11) for w in range(1, 11) for x in range(11) for y in range(11) if v != w and x != y), says="(a) Those at 1, 3, 7 and 9. (b) By (v − w)(b − a); a swap of two digits that differ by 5 is always missed. (c) 11 is prime and divides neither factor. (d) The value 10 needs a sign of its own, the X. (e) No, it leaves the assumption of (b).")
    six, seven = (_orbit(lambda z: s * z % 13, 1)[1] for s in (6, 7))
    a("paper, twins", six == [1, 6, 10, 8, 9, 2, 12, 7, 3, 5, 4, 11] and seven == [1, 7, 10, 5, 9, 11, 12, 6, 3, 8, 4, 2] and all(x == y if k % 2 == 0 else x + y == 13 for k, (x, y) in enumerate(zip(six, seven))) and len(_orbit(lambda z: 5 * z % 13, 1)[1]) == 4, says="every second number is equal, and the others add up to 13")
    m = 2**31 - 1
    z = 1
    for _k in range(10000):
        z = 16807 * z % m
    a("paper, standard", z == 1043618065 and divmod(m, 16807) == (127773, 2836) and divmod(m, 48271) == (44488, 3399) and close(1e10 / (2 * m), 2.33, abs_=0.01), says="must be 1,043,618,065")
    a("paper, RANDU", (65539**2 - 6 * 65539 + 9) == 2**32 and 65539**2 % 2**31 == 393225 == 6 * 65539 - 9 and [25173 % 2, 13849 % 2, 25173 % 4, 13849 % 4] == [1, 1, 1, 1], says="all of them lie on 15 planes")


# ----- 19.3 inverses, Fermat and Euler -----


def _phi(n):
    return sum(math.gcd(k, n) == 1 for k in range(1, n + 1))


def _order(b, n):
    """The number of steps until the powers of b stand at 1."""
    k, z = 1, b % n
    while z != 1:
        z, k = z * b % n, k + 1
    return k


def _faro(deck, out=True):
    """A perfect shuffle; out: the top card stays on top."""
    half = len(deck) // 2
    first, second = (deck[:half], deck[half:]) if out else (deck[half:], deck[:half])
    return [c for pair in zip(first, second) for c in pair]


def _back(size, out=True):
    new = list(range(size))
    deck, count = _faro(new, out), 1
    while deck != new:
        deck, count = _faro(deck, out), count + 1
    return count


@page(S + "inverses-fermat-and-euler/")
def _(a):
    a("deck of 52", _back(52) == 8 == _order(2, 51) and _back(52, False) == 52 == _order(2, 53) and _back(54) == 52 and _back(54, False) == 20 == _order(2, 55), says="It comes back after 52 shuffles.")
    deck = _faro(list(range(52)))
    a("places double", all(deck.index(k) == 2 * k % 51 for k in range(51)) and deck[51] == 51 and all(_faro(list(range(1, 53)), False).index(k) + 1 == 2 * k % 53 for k in range(1, 53)) and pow(2, 8, 53) == 44 and 256 == 5 * 51 + 1, says="on the dial of 51")
    a("inverse of 2", 2 * 26 % 51 == 1 and 14 * 26 == 7 * 51 + 7 and 2**7 == 2 * 51 + 26 and pow(2, 4, 51) ** 2 % 51 == 1 and pow(2, 26, 53) == 52, says="Back at 7, and no fraction was needed.")
    a("coffee stain", _made(97, 50)[:3] == (1, -17, 33) and 33 * 50 == 17 * 97 + 1 and 33 * 59 == 1947 and 1947 % 97 == 7, says="So 33 is the inverse of 50.")
    a("Fermat and Euler", all(pow(b, p - 1, p) == 1 for p in range(2, 60) if _prime(p) for b in range(1, p)) and all(pow(b, _phi(n), n) == 1 % n for n in range(1, 60) for b in range(1, 60) if math.gcd(b, n) == 1) and [3 * k % 7 for k in range(1, 7)] == [3, 6, 2, 5, 1, 4], says="the same numbers as the upper one")
    a("two dials", len({(k % 3, k % 5) for k in range(15)}) == 15 and [_phi(n) for n in (15, 51, 55, 1000)] == [8, 32, 40, 400] and (8 % 3, 8 % 5) == (2, 3) and all(_phi(m * n) == _phi(m) * _phi(n) for m in range(1, 13) for n in range(1, 13) if math.gcd(m, n) == 1), says="So φ(51) = 2 · 16 = 32.")
    a("order divides", all(_phi(n) % _order(b, n) == 0 for n in range(2, 50) for b in range(1, n) if math.gcd(b, n) == 1) and [pow(2, k, 53) for k in (4, 13, 26)] == [16, 30, 52] and _back(32) == 5 and _back(30, False) == 5, says="is a divisor of φ(n)")
    a("uses", pow(3, 1000, 17) == pow(3, 8, 17) == 16 and 3**3 % 11 == 5 and pow(5, 7, 11) == 3 and all(pow(pow(x, 3, 11), 7, 11) == x for x in range(11)), says="An exponent is undone by its inverse")
    a("store", _made(96, 35)[:3] == (1, -4, 11) and 11 * 35 == 385 == 4 * 96 + 1 and [11 * k % 96 for k in (2, 13, -1)] == [22, 47, 85], says="11 pulses")
    digits = str(10**42 // 49).zfill(42)
    a("frieze", digits.startswith("020408163265306122448979591836734693877551") and _order(10, 49) == 42 == _phi(49) and [pow(10, k, 49) for k in (6, 14, 21)] == [8, 30, 48] and all(int(x) + int(y) == 9 for x, y in zip(digits[:21], digits[21:])), says="The length is 42.")
    a("frieze, short ones", [n for n in range(2, 1000) if math.gcd(n, 10) == 1 and _order(10, n) == 2] == [11, 33, 99] and [n for n in range(2, 1000) if math.gcd(n, 10) == 1 and _order(10, n) == 3] == [27, 37, 111, 333, 999] and _order(10, 13) == 6, says="3 and 9; 11, 33, 99; 27, 37, 111, 333, 999")
    a("lights", 341 == 11 * 31 and pow(2, 10, 341) == 1 and pow(2, 340, 341) == 1 and pow(2, 85, 341) == 32 and (math.gcd(31, 341), math.gcd(33, 341)) == (31, 11) and _spots(11, 341) == 31 and _prime(337) and not any(_prime(n) for n in range(338, 347)) and _prime(347), says="At the step of 11 only 31 lights blink.")
    a("get wrong", pow(3, 1000, 17) != pow(3, 14, 17) and 1000 % 17 == 14 and pow(2, 14, 15) == 4 and _phi(9) == 6 and 2**4 % 12 == 4, says="is at 4, not at 1")
    a(1, [pow(3, -1, 10), pow(5, -1, 12), pow(8, -1, 9), pow(27, -1, 40)] == [7, 5, 8, 3] and math.gcd(6, 9) == 3, says="(a) 7. (b) 5. (c) None. (d) 8. (e) 3.")
    a(2, [_sit(7, 4, 26), _sit(14, 6, 26), _sit(14, 5, 26), _sit(35, 40, 96)] == [[8], [6, 19], [], [56]], says="(a) 8. (b) 6 and 19. (c) None. (d) 56.")
    a(3, [_phi(n) for n in (12, 77, 97, 100, 36)] == [4, 60, 96, 40, 12] and all((_phi(n) == n - 1) == _prime(n) for n in range(2, 80)), says="(a) 4. (b) 60, 96, 40. (c) 12. (d) For the prime numbers.")
    a(4, pow(5, 1000, 13) == 1 and pow(3, 2026, 100) == pow(3, 26, 100) == 29 and pow(7, 11, 13) == 2 and [x for x in range(11) if x**3 % 11 == 5] == [3] and _order(3, 100) == 20, says="(a) At 1. (b) 29. (c) 2. (d) 3.")
    a(5, math.gcd(1 + 1, 10) == 2 and not _prime(341) and all(not _prime(n) for n in range(2, 60) for b in range(1, n) if pow(b, n - 1, n) != 1) and all(_prime(n) for n in range(2, 60) for b in range(1, n) if math.gcd(b, n) == 1 and _order(b, n) == n - 1), says="True: (a), (c), (e), (f). False: (b), (d).")
    trick = list(range(52))
    for out in (False, True, False, False, True):
        trick = _faro(trick, out)
    a(6, _back(32) == 5 and _back(32, False) == 10 and trick.index(0) == 22 and [n for n in range(4, 400, 2) if _order(2, n - 1) == 8] == [18, 52, 86, 256], says="(a) 5 and 10. (b) Five. (c) k + k or k + (k + 1) cards lie above it. (d) In, out, in, in, out. (e) 18, 52, 86 and 256 cards.")
    send = lambda text, f: "".join(chr(f(ord(c) - 65) % 26 + 65) if c.isalpha() else c for c in text)  # noqa: E731
    a(7, send("KEY", lambda x: 7 * x + 3) == "VFP" and send("GAF VFP HZ NQYFS GAF EFDS", lambda y: 15 * (y - 3)) == "THE KEY IS UNDER THE PEAR" and 26 * _phi(26) == 312 and [(m, n) for m in range(26) for n in range(26) if (4 * m + n) % 26 == 5 and (19 * m + n) % 26 == 6] == [(7, 3)] and 4 * 13 % 26 == 0, says="(a) VFP. (b) x ≡ 15(y − 3). (c) THE KEY IS UNDER THE PEAR. (d) 312 (311 that change something); other a lay letters on top of each other. (e) From two equations: a = 7 and b = 3.")
    camp = lambda r, s, t: [n for n in range(385) if (n % 5, n % 7, n % 11) == (r, s, t)]  # noqa: E731
    a(8, camp(2, 4, 3) == [102] and [(b % 5, b % 7, b % 11) for b in (231, 330, 210)] == [(1, 0, 0), (0, 1, 0), (0, 0, 1)] and (231 * 2 + 330 * 4 + 210 * 3) == 2412 == 6 * 385 + 102 and camp(1, 3, 2) == [101] and not [n for n in range(200) if n % 6 == 1 and n % 9 == 2], says="(a) 102. (b) 231, 330 and 210; 231r + 330s + 210t on the dial of 385. (c) One child is missing. (d) They share the divisor 3; remainders that differ on the dial of 3 cannot appear together.")
    jump = lambda n: (n - 1) // 2 if n % 2 else n // 2 - (1 if n % 4 == 0 else 2)  # noqa: E731
    a(9, [s for s in range(1, 12) if _spots(s, 12) == 12] == [1, 5, 7, 11] and _phi(6) == 2 and all(math.gcd(jump(n), n) == 1 and jump(n) > 1 for n in [5, *range(7, 200)]) and jump(6) == 1, says="(a) 1, 5, 7, 11; 5 (or 7). (b) Jumps with an inverse; a and n − a are the same star. (c) φ(6) = 2, both go to the neighbour; change the jump on the way. (d) The three jumps have no common divisor with n and are larger than 1.")
    fits = lambda lo, hi, top: sorted({n for n in range(1, top + 1) for k in range(n + 1) if lo <= 100 * k / n < hi})  # noqa: E731
    a(10, _all([(400 / 7, "57.142857"), (300 / 13, "23.0769"), (500 / 37, "13.5135"), (700 / 12, "58.3")]) and 230769 * 13 == 999999 * 3 and 135 * 37 == 999 * 5 and fits(58.25, 58.35, 40) == [12, 24, 36], says="(a) 4/7, at least 7. (b) 13. (c) 5/37. (d) One knows only a divisor, so a lower bound. (e) 12, 24 and 36.")
    a(11, all([x for x in range(p) if x * x % p == 1] == [1, p - 1] for p in range(3, 60) if _prime(p)) and all(math.factorial(p - 1) % p == p - 1 for p in range(2, 40) if _prime(p)) and all(math.factorial(n - 1) % n == 0 for n in range(5, 60) if not _prime(n)) and 3628801 == 11 * 329891 and [pow(k, -1, 11) for k in (2, 3, 5, 7)] == [6, 4, 9, 8], says="(a) p divides one of the factors x − 1 and x + 1. (b) 1 and 10; −1. (c) All others cancel in pairs. (d) 0. (e) It takes about n steps.")
    fooled = [b for b in range(1, 561) if pow(b, 560, 561) == 1]
    a(12, len(fooled) == 320 == _phi(561) and rounds_to(100 * 240 / 560, "43") and pow(2, 280, 561) == 1 and pow(2, 140, 561) == 67 and 67**2 == 8 * 561 + 1 and (math.gcd(66, 561), math.gcd(68, 561)) == (33, 17), says="(a) 560 is a multiple of 2, 10 and 16. (b) It is a multiple of all three primes; for each such a the test says \"at 1\". (Numbers like 561 are called **Carmichael numbers**.) (c) The 240 with a common divisor, 43 per cent. (d) 33 and 17.")
    a(13, [_phi(d) for d in (12, 6, 4, 3, 2, 1)] == [4, 2, 2, 2, 1, 1] and all(sum(_phi(d) for d in range(1, n + 1) if n % d == 0) == n for n in range(1, 80)) and all(sum(12 // math.gcd(k, 12) == d for k in range(1, 13)) == _phi(d) for d in (1, 2, 3, 4, 6, 12)), says="(a) 4, 2, 2, 2, 1, 1: the values of φ. (b) Sort the n fractions by their cancelled denominators. (c) p − 1 and (p − 1)(q − 1). (d) φ(d), for each divisor d of 12.")
    lots = lambda x, y, p, b: sum(((m * x + n) % p) % b == ((m * y + n) % p) % b for m in range(1, p) for n in range(p))  # noqa: E731
    a("paper, lots", lots(1, 4, 7, 3) == 10 and {(m, n): ((m + n) % 7, (4 * m + n) % 7) for m in range(1, 7) for n in range(7)}[1, 1] == (2, 5) and ((6 + 1) % 7, (24 + 1) % 7) == (0, 4) and len({((m + n) % 7, (4 * m + n) % 7) for m in range(1, 7) for n in range(7)}) == 42, says="(c) 10, allowed are 14.")
    a("paper, without n", [m for m in range(1, 23) if m % 23 % 10 == 11 * m % 23 % 10] == [1, 2, 21, 22] and 1000 % 31 == 8 and 1000 == 31 * 32 + 8, says="Under 4, allowed would be 2.2.")


# ----- 19.4 public-key cryptography by hand -----


def _key(p, q, e):
    """The size of the dial and the private exponent."""
    return p * q, pow(e, -1, (p - 1) * (q - 1))


def _letters(text):
    n = [ord(c) - 64 for c in text]
    return [100 * n[i] + n[i + 1] for i in range(0, len(n), 2)]


def _with_all(keys):
    """The method of Heninger and others: each key against the product."""
    everything = math.prod(keys)
    return [math.gcd(n, everything % n**2 // n) for n in keys]


@page(S + "public-key-by-hand/")
def _(a):
    a("Aiko says 75", (16**2 % 101, 54**2 % 101, 2 * 88 % 101) == (54, 88, 75) and pow(2, 17, 101) == 75 and [k for k in range(100) if pow(2, k, 101) == 75] == [17], says="So Aiko says 75.")
    a("box opens", pow(2, 44, 101) == 71 and pow(71, 17, 101) == 25 == pow(75, 44, 101) and [pow(75, 2**k, 101) for k in range(1, 6)] == [70, 52, 78, 24, 71] and 71 * 78 % 101 == 84 and 84 * 52 % 101 == 25, says="The box opens at 25.")
    a("the coast", 75 * 71 % 101 == 73 == pow(2, 61, 101), says="So 73.")
    a("long ring", [pow(10, k, 101) for k in range(1, 5)] == [10, 100, 91, 1] and pow(2, 50, 101) == 100 and pow(2, 20, 101) == 95 and _order(2, 101) == 100 and _order(5, 101) == 25, says="Neither is at 1.")
    a("lock", _key(5, 11, 3) == (55, 27) and 8**3 % 55 == 17 and pow(17, 27, 55) == 8 and [pow(17, 2**k, 55) for k in range(1, 5)] == [14, 31, 26, 16], says="The exponent for opening is the inverse of 3 on the dial of 40, and that is 27")
    a("every message", all(pow(m, 81, 55) == m for m in range(55)) and all(pow(m, 1 + 4060 * 2, 4189) == m for m in range(4189)), says="There is no exception.")
    a("signature", pow(13, 27, 55) == 7 and 7**3 % 55 == 13 and pow(14, 27, 55) != 7, says="On the dial of 55 it is at 7.")
    a("from phi", 55 + 1 - 40 == 16 and all(x * x - 16 * x + 55 == 0 for x in (5, 11)), says="has the roots 5 and 11")
    a("sizes", rounds_to(math.log2(10), "3.32") and close(617 * math.log2(10), 2050, abs_=1), says="So 617 digits make about 2,050 squarings.")
    a("postcard", _key(59, 71, 3) == (4189, 2707) and [pow(m, 3, 4189) for m in _letters("DOCK")] == [657, 3211] and (2707 % 58, 2707 % 70) == (39, 47) and (657 % 59, pow(8, 39, 59), 657 % 71, pow(18, 47, 71)) == (8, 2, 18, 60) and [x % 59 for x in range(60, 416, 71)] == [1, 13, 25, 37, 49, 2] and (3211 % 59, pow(25, 39, 59), 3211 % 71, pow(16, 47, 71)) == (25, 16, 16, 27), says="The card says DOCK.")
    a("three cards", [c**5 % 59 for c in (3, 4, 5)] == [7, 21, 57] and (5 * 35 % 58, 11 * 37 % 58) == (1, 1) and pow(7, 35, 59) == 3 and pow(21, 11, 59) == 12 and pow(12, 35, 59) == 53 and pow(53, 37, 59) == 4, says="Sol has the four and wins.")
    a("marked card", [pow(c, 29, 59) for c in (2, 3, 4, 5)] == [58, 1, 1, 1] and (11**2 % 59, 8**2 % 59) == (3, 5) and [pow(pow(c, 5, 59), 29, 59) for c in (2, 3, 4)] == [58, 1, 1], says="The one that gives −1 is the two.")
    a("ballots", _key(47, 83, 7) == (3901, 539) and [v**7 % 3901 for v in (1, 2, 3, 4)] == [1, 128, 2187, 780] and (pow(1372, 7, 3901), pow(2542, 7, 3901)) == (860, 1955) and (pow(860, 539, 3901), pow(1955, 539, 3901)) == (1372, 2542) and 4 * 389 == 1556 and 3890 + 4 < 3901 < 3900 + 4, says="Now Isa's list has 4 · 389 = 1,556 entries.")
    a("get wrong", pow(3, -1, 55) == 37 and pow(17, 37, 55) == 52 and 54**2 % 55 == 1 and 12**3 == 1728, says="is at 52, not at 8")
    a(1, (2**5 % 29, 2**11 % 29) == (3, 18) and pow(18, 5, 29) == 15 == pow(3, 11, 29) and 54 % 29 == 25 == pow(2, 16, 29), says="(a) 3 and 18. (b) Both get 15. (c) 25, which is useless.")
    a(2, _key(11, 17, 3) == (187, 107) and _key(11, 17, 7)[1] == 23 and [e for e in (3, 5, 7, 15) if math.gcd(e, 160) == 1] == [3, 7], says="(a) 187 and 160. (b) 3 and 7. (c) 107. (d) 23.")
    a(3, 10**5 % 91 == 82 and _key(7, 13, 5) == (91, 29) and pow(82, 29, 91) == 10 and (pow(82, 29, 7), pow(82, 29, 13)) == (3, 10), says="(a) 82. (b) 29. (c) 10.")
    halves = lambda n, phi: ((n + 1 - phi) ** 2 - 4 * n)  # noqa: E731
    a(4, halves(2173, 2080) == 12**2 and halves(1517, 1440) == 4**2 and halves(187, 158) == 152 and 53 * 41 == 2173 and 41 * 37 == 1517, says="(a) 53 and 41. (b) 41 and 37. (c) 152 is not a square, and 158 is not a multiple of 4.")
    a(5, 65537 == 2**16 + 1 and pow(3, 25, 9) == 0 and pow(2, 25, 9) == 2, says="True: (b), (f). False: (a), (c), (d), (e).")
    a(6, [_order(g, 101) for g in (10, 5, 100)] == [4, 25, 2] and (pow(3, 20, 101), pow(3, 50, 101)) == (84, 100) and _order(3, 101) == 100 and _order(4, 101) == 50 and [g for g in range(1, 83) if _order(g, 83) < 41] == [1, 82], says="(a) 4, 25 and 2. (b) 4, 25 and 2. (c) The powers 50 and 20. (d) 3 passes, 4 does not. (e) All except 1 and 82 have a long ring.")
    a(7, [pow(2, k, 83) for k in (15, 29, 7)] == [66, 20, 45] and pow(45, 15, 83) == 47 == pow(66, 7, 83) and pow(45, 29, 83) == 62 == pow(20, 7, 83) and pow(20, 15, 83) == 22, says="(a) 66 and 20; both hear 45. (b) 47 and 62. (c) With the powers of 7; read and change everything. (d) It shows whether both have the same secret. (e) Fenn compares on a road that the stranger does not control.")
    a(8, pow(240, 3, 3127) == 2660 and pow(10, -1, 3127) == 2189 and 2660 * pow(11 * 2189, 3, 3127) % 3127 == 476 == pow(264, 3, 3127) and 245 * 11 * 2189 % 3127 == 1833, says="(b) 476. (c) 264³ is at 476 too. (d) Nonsense, 1,833.")
    seats = [101 * k for k in range(1, 40) if 101 * k < 2911]
    a(9, _key(41, 71, 3) == (2911, 1867) and 35**3 % 2911 == 2121 and 50**3 % 2911 == 2738 and len(seats) == 28 and rounds_to(2911 / 28, "104") and pow(2013, 3, 2911) == 1212 and pow(591, 3, 2911) == 239 == 1212 * 2121 % 2911 and 239 not in seats, says="(a) Yes. (b) 2,738 is no seat written twice. (c) 1 in 104, about a hundred. (d) It passes the power test, but 239 has the wrong form. (e) No; with a password, yes.")
    a(10, 1011**2 - 1022117 == 4 and 1013 * 1009 == 1022117 and 1039**2 - 1078351 == 1170 and 1040**2 - 1078351 == 57**2 and 1097 * 983 == 1078351 and rounds_to(114**2 / (8 * math.sqrt(1078351)), "1.6") and all(map(_prime, (1009, 1013, 983, 1097))), says="(b) 1,013 · 1,009. (c) 1,097 · 983. (d) 1.6, and it took two steps. (e) One.")
    listed = [pow(2, j, 101) for j in range(10)]
    back = [71 * pow(65, i, 101) % 101 for i in range(5)]
    a(11, 14 * 65 % 101 == 1 and listed == [1, 2, 4, 8, 16, 32, 64, 27, 54, 7] and 75 * 65 % 101 == listed[7] and back == [71, 70, 5, 22, 16] and not set(back[:4]) & set(listed) and 75 not in listed, says="(c) 17. (d) 44. (e) About 2√p; at least 160 binary digits.")
    a(12, (pow(11, 15, 31), pow(11, 10, 31), pow(11, 6, 31)) == (30, 5, 4) and [pow(3, 6 * k, 31) for k in range(5)] == [1, 16, 8, 4, 2] and pow(3, 20, 31) == 5 and [x for x in range(30) if (x % 2, x % 3, x % 5) == (1, 2, 3)] == [23] and pow(3, 23, 31) == 11, says="(a) x is odd. (b) x is at 2. (c) x is at 3. (d) 23. (e) p − 1 must have a large prime divisor; 82 = 2 · 41 is as good as it gets.")
    a(13, (pow(24, 5, 91), pow(24, 7, 91)) == (33, 80) and pow(33, 3, 91) * pow(80, -2, 91) % 91 == 24 and pow(30, -1, 91) == 88, says="(a) x = 3, y = −2. (b) The exponents add up to 1. (c) 24. (d) gcd(5, 7) = 1 and an inverse of 80. (e) From e and d comes a multiple of φ(n), and from that the factors.")
    a("paper, two keys", math.gcd(4189, 3763) == 71 and _key(53, 71, 3) == (3763, 2427), says="The common divisor is 71.")
    a("paper, against the product", math.prod((15, 77, 26, 35)) == 1051050 and _with_all([15, 77, 26, 35]) == [5, 7, 1, 35] and (1051050 % 225, 1051050 % 77**2, 1051050 % 26**2, 1051050 % 35**2) == (75, 1617, 546, 0), says="(b) 5, 7, 1 and 35.")
    nine = [p * q for p in (101, 103, 107, 109, 113, 127, 131, 137, 139) for q in (101, 103, 107, 109, 113, 127, 131, 137, 139) if p < q]
    a("paper, nine primes", len(nine) == 36 and _with_all(nine) == nine and {sum(1 < math.gcd(n, m) < n for m in nine) for n in nine} == {14}, says="(d) 36; 14; the key itself.")
    sign = lambda h, k, x, r: pow(k, -1, 29) * (h + x * r) % 29  # noqa: E731
    a("paper, DSA", [(k, x) for k in range(1, 29) for x in range(1, 29) if (sign(9, k, x, 12), sign(22, k, x, 12)) == (16, 22)] == [(7, 11)], says="(e) k = 7 and x = 11.")
    keys = 11170883
    a("paper, numbers", _all([(keys * (keys - 1) / 2 / 1e13, "6"), (100 * 105728 / 10216363, "1.03"), (100 * 1013 / 3821639, "0.027"), (100 * 64081 / 12828613, "0.50")]) and 28 < 15e-6 * keys**2 / 2 / 3.156e7 < 31, says="but the quotient is 0.027")
    a("starting states", rounds_to(400 * (1 - (1 - 1 / 1000) ** 399), "132") and 400 * 399 // 2 == 79800, says="But there are 79,800 pairs of machines.")


# ----- 19.5 divide-and-conquer recurrences ---------------------------------
def _work(n, jobs, cut, spot, single=0):
    """T(n) from the rule itself, with a heap of size 1 costing single."""
    if n <= 1:
        return single
    return jobs * _work(n // cut, jobs, cut, spot, single) + spot(n)


def _tau_pairs(row):
    return sum(row[i] > row[j] for i in range(len(row)) for j in range(i + 1, len(row)))


def _root_of(f, lo, hi):
    """The zero of a falling function."""
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo


_FORD = {3: 3, 4: 5, 5: 7, 7: 13, 9: 19, 11: 26, 13: 34, 15: 42, 21: 66}


@page(S + "divide-and-conquer-recurrences/")
def _(a):
    n = 4096
    sort, middle, both = _work(n, 2, 2, lambda s: s), _work(n, 1, 2, lambda s: s), _work(n, 4, 2, lambda s: s, 1)
    a("the three jobs", sort == 49152 == n * 12 and middle == 8190 and n * n == 16777216 and both == 2 * n * n - n, says="| sorting | 49,152 |")
    a("in hours and days", _all([(sort / 3600, "13.7"), (middle / 3600, "2.3"), (n * n / 86400, "194")]), says="| the middle | 8,190 | 2¼ hours |")
    a("half of the comparing is carrying", close(n * n / both, 0.5, rel=1e-3) and both > 33e6, says="half of everything, and it grows like n²")
    a("three jobs in place of four", rounds_to(0.75**12, "0.032") and rounds_to(math.log2(3), "1.585"), says="0.032")
    seams = _work(n, 4, 4, lambda s: 2 * math.isqrt(s))
    a("the ceiling", seams == 8064 == 2 * 64 * 63 and 2 * 128 * 127 == 32512 and rounds_to(seams / 60, "134") and 128 / seams < 0.02 and 4096 / seams > 0.5, says="2 · 64 · 63 = 8,064")
    a("evening out the brightness", _work(n, 4, 4, lambda s: s / 4) == 6144, says="That makes 6,144 minutes more.")
    a("many hands", rounds_to(sort / middle, "6.0") and 512 * 9 + 1024 + 2048 + 4096 == 11776 and 64 * 6 + sum(2**k for k in range(7, 13)) == 8448 and _work(n, 1, 2, lambda s: s / 2) == 4095, says="**Answer:** 11,776 and 8,448 seconds")
    m = 100_000
    mean = 2 * (m + 1) * sum(1 / k for k in range(1, m + 1)) - 4 * m
    a("sorted already", m * (m - 1) // 2 == 4999950000 and close(m * (m - 1) / 2 / 2e7, 250, rel=1e-3) and 1.9e6 < mean < 2.1e6, says="4,999,950,000")
    a("rows of a cut at 30 to 70", math.floor(math.log(m) / math.log(1 / 0.7)) == 32 and math.ceil(math.log2(m)) == 17, says="that makes 32 rows in place of 17")

    a(1, all([_work(9, 9, 3, lambda s: s, 1) == 117, _work(3, 9, 3, lambda s: s, 1) == 12, _work(8, 2, 2, lambda s: s * s) == 120 - 8, _work(8, 2, 2, lambda s: s * s, 1) == 120, rounds_to(math.log2(5), "2.32"), 2 * math.sqrt(1 / 4) == 1]), says="(a) n log n. (b) √n log n. (c) n². (d) log n. (e) About $$n^{2.32}$$. (f) n².")
    t3 = [_work(2**k, 3, 2, lambda s: s, 1) for k in range(1, 9)]
    a(2, t3[:3] == [5, 19, 65] and all(t == 3 * 3**k - 2 * 2**k for k, t in enumerate(t3, 1)), says="(a) 5, 19, 65. (b) It gives the same three numbers. (c) It is the sum of the rows $$n(3/2)^j$$.")
    a(3, _work(16, 4, 2, lambda s: s * s, 1) == 1280 and all(_work(2**k, 4, 2, lambda s: s * s, 1) == 4**k * (k + 1) for k in range(1, 9)), says="(b) 1,280. (c) n²($$\\log_2 n$$ + 1).")
    L = math.log(64)
    a(4, all([close(4 ** (L / math.log(2)), 64**2), close(3 ** (L / math.log(9)), 8), close(2 ** (L / math.log(8)), 4), close(7 ** (L / math.log(2)), 117649), rounds_to(math.log2(7), "2.807"), 64**3 / 7**6 > 2]), says="(a) n². (b) √n. (c) $$n^{1/3}$$. (d) $$n^{2.807}$$.")
    a(5, all([rounds_to(2 / math.log2(3), "1.26"), close(1 / (1 - 0.9), 10), 1 / (1 - 0.5) == 2]), says="Only (a) is true.")
    wins, seconds, field = 0, set(), list(range(32))
    rng = random.Random(6)
    for _ in range(4000):
        rng.shuffle(field)
        left, lost = field[:], []
        while len(left) > 1:
            pairs = list(zip(left[::2], left[1::2]))
            lost.append([max(p) for p in pairs if min(p) == 0])
            left = [min(p) for p in pairs]
        wins += lost[-1] == [1]
        seconds.add(len(lost))
        assert any(1 in row for row in lost)
    a(6, close(wins / 4000, 16 / 31, abs_=0.03) and seconds == {5} and _work(32, 2, 2, lambda s: 1) == 31 and _work(32, 1, 2, lambda s: 1) == 5 and 32 + 5 - 2 == 35, says="(a) 31 matches in 5 rounds. (b) 16/31, a little more than one half. (c) The five who lost to the winner. (d) 35.")
    r = 2 ** (1 / 3)
    vol, skin, cross = 2 * math.pi / 4 * 1.2**2 * 4.8, 2 * math.pi * 1.2 * 4.8, 2 * math.pi / 4 * 1.2**2
    allskin = skin * (r**16 - 1) / (r - 1)
    a(7, _all([(vol, "10.9"), (16 * vol, "174"), (skin, "36.2"), (32 * skin, "1158"), (allskin, "5475"), (cross, "2.26"), (32 * cross, "72.4"), (500 / cross, "221"), (500 / cross / 32, "6.9"), (1 / r, "0.794"), (skin * (r**5 - 1) / (r - 1) / allskin, "0.055"), (1 - (r**13 - 1) / (r**16 - 1), "0.51")]), says="(a) By 1; 10.9 cm³ and 174 cm³. (b) By 1.26; half of it in the last three. (c) 2.2 metres and 7 centimetres in a second. (d) It must reach the finest tubes.")
    dov = [3, 1, 4, 8, 2, 5, 7, 6]
    a(8, _tau_pairs(dov) == 8 and _tau_pairs(dov[:4]) == 1 == _tau_pairs(dov[4:]) and sum(x > y for x in dov[:4] for y in dov[4:]) == 6 and _all([(1 - 16 / 28, "0.43"), (17 * 2**17 / 1e6, "2.2"), (2**17 * (2**17 - 1) / 2 / 1e6, "8590")]), says="(a) 28 pairs, 8 turned round. (b) 1, 1 and 6. (c) Add the number of films in the left heap each time one is taken from the right. (d) 2.2 million against 8,590 million.")
    big = 2**20
    a(9, close(_work(big, 1, 2, lambda s: s * s) / big**2, 4 / 3, rel=1e-6) and close(20 / (4 / 3), 15) and close(sum(3.0**-j for j in range(20)), 1.5, rel=1e-6) and rounds_to((1.41 + 2 / 1.41) / 2, "1.4142199") and abs((1.41 + 2 / 1.41) / 2 - math.sqrt(2)) < abs((1.4 + 2 / 1.4) / 2 - math.sqrt(2)), says="(a) 20. (b) R(n) = R(n/2) + n², about $$\\tfrac43 n^2$$. (c) 15 times. (d) $$\\tfrac32$$ of the last round. (e) Yes, since each round repairs the errors of the one before.")
    plan = {stop: 3 * 4096 * int(math.log2(4096 / stop)) + (0 if stop == 1 else 4096 * stop / 4) for stop in (32, 16, 8, 1)}
    a(10, plan == {32: 118784, 16: 114688, 8: 118784, 1: 147456} and 8**2 / 4 == 16 and 3 * 8 + 2 * 4**2 / 4 == 32 and 40**2 / 4 == 400 and 3 * 40 + 2 * 20**2 / 4 == 320 and 24**2 / 8 == 3 * 24, says="(a) 16 against 32, and 400 against 320 seconds. (b) At 24. (c) 118,784, 114,688, 118,784 and 147,456 seconds. (d) Nothing: all are of the size n log n.")

    def entropy(p):
        return -p * math.log2(p) - (1 - p) * math.log2(1 - p)

    a(11, _all([(math.log(6561) / math.log(3), "8"), (math.log(6561) / math.log(1.5), "21.7"), (entropy(1 / 3), "0.918"), (1 / entropy(1 / 3), "1.089"), (1 / entropy(0.01), "12.4"), (1 / math.log2(3), "0.63"), (1 / math.log2(1.5), "1.71")]), says="(a) n. (b) 8 and about 22. (c) It lies between two fixed multiples of n log n. (d) k = 1/0.918 = 1.089.")
    ends = [0, 1]
    while len(ends) < 12:
        ends.append(ends[-1] + ends[-2])
    p = _root_of(lambda q: 0.2**q + 0.7**q - 1, 0, 1)
    gold = (1 + math.sqrt(5)) / 2
    a(12, ends[11] == 89 and _all([(math.log2(gold), "0.694"), (gold**10, "123"), (89 / gold**10, "0.72"), (55 / gold**9, "0.72"), (p, "0.84")]), says="(a) 1, 2, 3, 5, …, 89, the Fibonacci numbers. (b) $$2^{-p} + 4^{-p} = 1$$, p = 0.694. (c) 123 against 89, a fixed factor of 0.72. (d) p = 0.84, below 1, so T(n) grows like n.")
    a(13, _work(1024, 2, 2, lambda s: s * math.log2(s)) == 56320 and rounds_to(_work(1024, 2, 2, lambda s: s / math.log2(s)), "2999") and _work(8, 2, 2, lambda s: s * math.log2(s)) == 48 and _work(4, 2, 2, lambda s: s / math.log2(s)) == 6, says="(a) 56,320; like n (log n)². (b) 2,999; like n log log n. (c) Like log n · log log n.")

    rows = [[89, 42, 55, 93, 77], [13, 69, 41, 16, 30], [24, 57, 70, 92, 58], [79, 23, 86, 11, 37], [62, 45, 33, 59, 90]]
    marks = [sorted(c)[2] for c in rows]
    every = sorted(sum(rows, []))
    a("the paper's method on 25 numbers", marks == [77, 30, 58, 37, 59] and sorted(marks)[2] == 58 and every.index(58) + 1 == 14 and len(every) - 12 == 13, says="In fact 58 has the rank 14.")
    a("h(c) from the formula of the paper", all(sum(math.ceil(math.log2(3 * j / 4)) for j in range(1, c + 1)) == h for c, h in _FORD.items()), says="h(7) = 13, h(9) = 19, h(11) = 26, h(13) = 34, h(15) = 42")
    k = {c: 4 * (h + c) / (c - 3) for c, h in _FORD.items() if c > 4}
    direct = {c: (_FORD[c] / c + 1) / (1 - 1 / c - (1 - (c + 1) / (4 * c))) for c in k}
    a("the bound for each length", all(close(k[c], direct[c]) for c in k) and min(k, key=k.get) == 11 and _all([(k[5], "24"), (k[7], "20"), (k[9], "18.67"), (k[11], "18.5"), (k[13], "18.8"), (k[15], "19"), (k[21], "19.33")]) and close(k[21], 58 / 3), says="k = 58/3 = 19.33")
    a("columns of four", close(1 / 4 + 7 / 10, 19 / 20) and close((5 / 4 + 1) * 20, 45) and close(2 * 3 / 20, 3 * 2 / 20), says="k = (9/4) · 20 = 45")


# ----- 19.6 analysing an algorithm -----------------------------------------
def _rails(n, rails):
    """Metres there and back for n coats on short rails, coat by coat."""
    each = n // rails
    return sum(2 * (i + 0.05 * j) for i in range(1, rails + 1) for j in range(1, each + 1))


def _gate(turns, d, side):
    """Metres until the gate at distance d is reached; side 0 is the side of the first try."""
    walked = 0
    for k, x in enumerate(turns):
        if k % 2 == side and x >= d:
            return walked + d
        walked += 2 * x
    raise AssertionError


def _court(asks, answers):
    """Gale and Shapley: pairs (asked: asker), the stage of every request, number of stages."""
    tried, held, free, when, stage = [0] * len(asks), {}, set(range(len(asks))), {}, 0
    while free:
        stage += 1
        for a in sorted(free):
            b = asks[a][tried[a]]
            tried[a] += 1
            when[a, b] = stage
            held.setdefault(b, []).append(a)
        free = set()
        for b, row in held.items():
            row.sort(key=answers[b].index)
            free |= set(row[1:])
            held[b] = row[:1]
    return {b: row[0] for b, row in held.items()}, when, stage


def _from_table(rows):
    """Lists of wishes of both sides from a table with two ranks in each field."""
    n = len(rows)
    asks = [sorted(range(n), key=lambda b, r=r: r[b][0]) for r in rows]
    answers = [sorted(range(n), key=lambda a, b=b: rows[a][b][1]) for b in range(n)]
    return asks, answers


def _calm(pairs, asks, answers):
    """No two who would both rather have each other. pairs[b] = a."""
    of = {a: b for b, a in pairs.items()}
    return not any(asks[a].index(b) < asks[a].index(of[a]) and answers[b].index(a) < answers[b].index(pairs[b]) for a in of for b in pairs)


@page(S + "analysing-an-algorithm/")
def _(a):
    a("one rail", close(sum(0.1 * k for k in range(1, 401)), 8020) and close(2 * 0.1 * 1600 * 1601 / 2, 256160) and round(256160 / 16040) == 16, says="0.1 · 80,200 = 8,020 metres")
    a("two bounds", 0.025 * 400**2 == 4000 and close(0.1 * 400**2, 16000), says="the walk is between 4 and 16 kilometres")
    a("best, worst, average", 400 * 401 // 2 == 80200 and 400 * 403 / 4 == 40300 and close(sum((m + 1) / 2 for m in range(1, 401)), 40300), says="For 400 guests it is 40,300.")
    a("short rails", [round(_rails(1600, r)) for r in (1, 4, 8, 10, 16, 40)] == [131280, 40080, 30480, 30480, 35280, 68880] and rounds_to(2 * (1600 * 10 + 80 * (1600 / 9 + 1)) / 1000, "61"), says="| 8 | 30,480 |")
    a("four times the guests", close(_rails(400, 4) / 8020, 0.5, abs_=0.01) and close(_rails(1600, 8) / 128080, 0.25, abs_=0.02), says="with 400 guests it saves one half, with 1,600 three quarters")
    plan_a, plan_b = [10 * k for k in range(1, 200)], [10 * 2**k for k in range(20)]
    a("the gate, plan A", _gate(plan_a, 500, 0) == 26000 and _gate(plan_a, 500, 1) == 25000, says="25{,}500 + 500 = 26{,}000")
    a("the gate, plan B", _gate(plan_b, 500, 0) == 1760 and _gate(plan_b, 500, 1) == 3040 and rounds_to(_gate(plan_b, 320.01, 1) / 320.01, "8.94"), says="2,860/320 = 8.94")
    a("never nine times", all(_gate(plan_b, d + e, s) < 9 * (d + e) for d in range(10, 3000, 7) for e in (0, 0.01) for s in (0, 1)) and max(_gate(plan_b, 10 * 2**k + 1e-9, k % 2) / (10 * 2**k) for k in range(12)) > 8.99, says="plan B costs less than nine times the way")
    a("the factor of the plan", [round(1 + 2 * q * q / (q - 1), 9) for q in (1.5, 2, 3)] == [10, 9, 10], says="For q = 1.5 that is 10, for q = 3 it is 10, for q = 2 it is 9.")
    a("the photograph", _tau_pairs([5, 2, 4, 1, 3]) == 7 and 30 * 29 / 2 == 435 and 30 * 29 / 4 == 217.5, says="For n = 30: 0, 435 and 217.5.")
    a("two pointers", rounds_to(40000**2 / 1000 / 86400, "19") and 40000**2 / 1000 / 86400 > 18 and rounds_to(40000 * 40001 / 2 / 1000 / 86400, "9") and [n * (n + 1) // 2 for n in (5, 10)] == [15, 55], says="800 million looks. That is 9 days.")

    n = 16
    a(1, [sum(1 for i in range(1, n + 1) for j in range(i + 1, n + 1)), int(math.log2(n)), 10 * n, sum(n // i for i in range(1, n + 1)), sum((1, 2, 4, 8, 16)), math.comb(n, 3)] == [120, 4, 160, 50, 31, 560], says="(a) 120, n². (b) 4, log n. (c) 160, n. (d) 50, n log n. (e) 31, n. (f) 560, n³.")
    s = sum(math.sqrt(k) for k in range(1, 101))
    low, high = 2 / 3 * 100**1.5, 2 / 3 * (101**1.5 - 1)
    a(2, 353 < 50 * math.sqrt(50) < low < s < high < 1000 and _all([(low, "666.7"), (high, "676.0"), (s, "671.46"), ((low + high) / 2, "671.3")]), says="(a) Between 353 and 1,000. (b) Between 666.7 and 676.0. (c) Θ(n√n).")
    a(3, 99 + 98 == 197 and 50 + 49 + 49 == 148 == 3 * 100 // 2 - 2, says="(a) 197, in general 2n − 3. (b) 148, for even n it is 3n/2 − 2. (c) The same growth, but a quarter less work.")
    a(4, _all([(12.9 * 256 / 60, "55"), (4.7 * 16 * math.log(64000) / math.log(4000), "100"), (12.9 * (35 / 4) ** 2, "988")]), says="(a) n², n log n, no growth. (b) About 55 minutes and about 100 seconds. (c) It has not grown *yet*.")
    a(5, rounds_to(100000 * math.log2(100000) / 1e6 - 0.15, "1.5"), says="True are (b), (c) and (e).")
    turned, wheels = 0, "00"
    for k in range(1, 101):
        new = f"{k % 100:02d}"
        turned += sum(x != y for x, y in zip(wheels, new))
        wheels = new
    a(6, sum(10**k for k in range(1, 7)) == 1111110 and turned == 110 and sum(x != y for x, y in zip("099999", "100000")) == 6, says="(a) Six. (b) 1,111,110. (c) 1.11. (d) Less than 2. (e) Six each time, because going back wins no time for the left wheels.")
    a(7, 12000 * 11999 // 2 == 71994000 and rounds_to(12000 * math.log2(12000), "162609") and 300 * 780 == 234000 and rounds_to(3000 * 2999 / 2e6, "4.5") and rounds_to(71994000 / (12000 * math.log2(12000) + 11999), "412"), says="(a) 71,994,000. (b) Equal ones stand side by side; about 174,600. (c) 234,000. (d) One code with 3,000 addresses costs 4.5 million.")
    drops, at = [], 0
    for f in range(14, 0, -1):
        at += f
        drops.append(at)
    a(8, drops[:4] == [14, 27, 39, 50] and drops[-1] == 105 and 13 * 14 // 2 == 91 and max(k + 1 + min(d, 100) - (drops[k - 1] if k else 0) - 1 for k, d in enumerate(drops) if k == 0 or drops[k - 1] < 100) == 14 and math.ceil(math.log2(101)) == 7, says="(a) Floor by floor, up to 100. (b) 19. (c) 14. (d) n, √(2n) and $$\\log_2 n$$.")
    a(9, 12 * 3 == 36 and close(sum(0.25**k for k in range(12)), 4 / 3, rel=1e-6) and rounds_to(1 / (1 - 1 / 26), "1.04"), says="(a) 36 million; only A in the text. (b) Less than 4/3. (c) The worst case is no invention. (d) Each comparison moves either the text pointer or the word forward.")
    row = [3, 5, 1, 8, 2, 7, 4, 6]
    free, rings = set(range(1, 9)), []
    while free:
        k, ring = min(free), []
        while k in free:
            free.remove(k)
            ring.append(k)
            k = row.index(k) + 1
        rings.append(ring)
    a(10, _tau_pairs(row) == 11 and rings == [[1, 3], [2, 5], [4, 7, 6, 8]] and sum(len(r) + 1 for r in rings) == 11 and sum(len(r) - 1 for r in rings) == 5, says="(a) 11. (b) 5. (c) Three rings, 3 + 3 + 5 moves. (d) Wrong barrels plus rings; at most 12.")
    primes = [p for p in range(2, 1001) if all(p % q for q in range(2, math.isqrt(p) + 1))]
    a(11, sum(100 // p - 1 for p in (2, 3, 5, 7)) == 113 and len(primes) == 168 and rounds_to(sum(1 / p for p in primes), "2.198") and sum(10**6 // p - 1 for p in primes) == 2197839 and rounds_to(sum(1 / k for k in range(2, 1001)), "6.49"), says="(a) 113. (b) One factor is at most √n. (c) 6.5 million. (d) 2.2 million; more than 50 million.")
    a(12, 2**6 < math.factorial(5) < 2**7 and 2**9 < 1000 < 2**10 and math.comb(10, 5) == 252 and 2**7 < 252 < 2**8 and rounds_to(math.lgamma(5001) / math.log(2) / 100, "542") and rounds_to(math.lgamma(5001) / math.log(10) / 100, "163"), says="(a) 64 is less than 120. (b) Ten, and that is enough. (c) 252; at least 8. (d) No, it asks questions with ten answers.")

    def meet(m):
        return sum(2 / (j - i + 1) for i in range(1, m + 1) for j in range(i + 1, m + 1))

    a(13, close(meet(3), 8 / 3) and all(close(meet(m), 2 * (m + 1) * sum(1 / k for k in range(1, m + 1)) - 4 * m) for m in (2, 5, 20, 60)), says="(b) 2/(j − i + 1). (c) 8/3. (d) It is the same formula, $$2(n+1)H_n - 4n$$.")

    small = [[(1, 3), (2, 2), (3, 1)], [(3, 1), (1, 3), (2, 2)], [(2, 2), (3, 1), (1, 3)]]
    asks, answers = _from_table(small)
    calm = [p for p in ({0: x, 1: y, 2: 3 - x - y} for x in range(3) for y in range(3) if x != y) if _calm(p, asks, answers)]
    a("paper, three stable sets", len(calm) == 3 and {0: 2, 1: 0, 2: 1} in calm and _court(asks, answers) == ({0: 0, 1: 1, 2: 2}, {(0, 0): 1, (1, 1): 1, (2, 2): 1}, 1), says="α with B, β with C, γ with A")
    large = [[(1, 3), (2, 2), (3, 1), (4, 3)], [(1, 4), (2, 3), (3, 2), (4, 4)], [(3, 1), (1, 4), (2, 3), (4, 2)], [(2, 2), (3, 1), (1, 4), (4, 1)]]
    asks4, answers4 = _from_table(large)
    pairs, when, stages = _court(asks4, answers4)
    a("paper, ten stages", stages == 10 == 4**2 - 2 * 4 + 2 and pairs == {2: 0, 3: 1, 0: 2, 1: 3} and when == {(0, 0): 1, (0, 1): 5, (0, 2): 9, (1, 0): 1, (1, 1): 2, (1, 2): 6, (1, 3): 10, (2, 1): 1, (2, 2): 3, (2, 0): 7, (3, 2): 1, (3, 0): 4, (3, 1): 8} and _calm(pairs, asks4, answers4), says="(b) Ten stages; α–C, β–D, γ–A, δ–B.")
    lie = [[1, 2, 0], asks[1], asks[2]]
    after, _, more = _court(lie, answers)
    a("paper, the lie", after == {1: 0, 2: 1, 0: 2} and more + 1 == 4, says="After four stages the result of (a) has come out.")
    wish = {0: (1, 2, 3), 1: (2, 0, 3), 2: (0, 1, 3)}
    split = [((0, 3), (1, 2)), ((1, 3), (0, 2)), ((2, 3), (0, 1))]
    a("paper, no stable rooms", all(any(wish[x].index(y) < wish[x].index(r[1 - r.index(x)]) and wish[y].index(x) < wish[y].index(q[1 - q.index(y)]) for r in s2 for q in s2 if r != q for x in r if x != 3 for y in q if y != 3) for s2 in split), says="The three stand in a ring")


# ----- 19.7 graphs -----
def _lumps(points, lines):
    """The number of pieces into which the points fall."""
    boss = {p: p for p in points}

    def top(p):
        while boss[p] != p:
            p = boss[p]
        return p

    for x, y in lines:
        boss[top(x)] = top(y)
    return len({top(p) for p in points})


def _ends(lines):
    """The degree of every point that has a line."""
    out = {}
    for x, y in lines:
        out[x] = out.get(x, 0) + 1
        out[y] = out.get(y, 0) + 1
    return out


def _far(points, lines):
    """All shortest ways; lines maps a pair of points to its length."""
    d = {(p, q): 0 if p == q else min(lines.get((p, q), math.inf), lines.get((q, p), math.inf)) for p in points for q in points}
    for k in points:
        for p in points:
            for q in points:
                d[p, q] = min(d[p, q], d[p, k] + d[k, q])
    return d


def _tour(names, lines):
    """Does this row of points use each of the lines exactly once?"""
    return sorted(tuple(sorted(s)) for s in itertools.pairwise(names)) == sorted(tuple(sorted(s)) for s in lines)


def _colours(lines, rounds):
    """The bag of colours of Weisfeiler and Lehman after some rounds."""
    near = {}
    for x, y in lines:
        near.setdefault(x, []).append(y)
        near.setdefault(y, []).append(x)
    colour = dict.fromkeys(near, "o")
    for _ in range(rounds):
        colour = {p: "(" + colour[p] + "".join(sorted(colour[q] for q in near[p])) + ")" for p in near}
    return sorted(colour.values())


def _leaves_code(lines):
    """Take away the smallest leaf again and again and write down its neighbour."""
    lines, code = [set(s) for s in lines], []
    while len(lines) > 1:
        ends = [p for s in lines for p in s]
        leaf = min(p for p in ends if ends.count(p) == 1)
        s = next(s for s in lines if leaf in s)
        code += s - {leaf}
        lines.remove(s)
    return code


@page(S + "graphs/")
def _(a):
    metres = {"AB": 400, "BC": 350, "AD": 300, "BE": 250, "CF": 350, "DE": 350, "EF": 400, "DG": 250, "EH": 300, "FH": 200, "GH": 350}
    town, ends = "ABCDEFGH", _ends(metres)
    a("village", sum(metres.values()) == 3500 and [ends[c] for c in town] == [2, 3, 2, 3, 4, 3, 2, 3] and sum(ends.values()) == 22, says="2 + 3 + 2 + 3 + 4 + 3 + 2 + 3 = 22")
    d = _far(town, {tuple(s): m for s, m in metres.items()})
    ways = [d["B", "D"] + d["F", "H"], d["B", "F"] + d["D", "H"], d["B", "H"] + d["D", "F"]]
    a("pairings", ways == [800, 1250, 1300] and 3500 + 1250 == 4750 and (d["B", "D"], d["F", "H"], d["B", "F"], d["D", "H"], d["B", "H"], d["D", "F"]) == (600, 200, 650, 600, 550, 750), says="The best is 800 metres, so 4,300 in all.")
    a("route", _tour("EBADEFCBEHFHGDE", [*metres, "DE", "BE", "FH"]) and all(sum(_ends([*metres, *twice])[c] % 2 for c in town) == 0 for twice in (["DE", "BE", "FH"], ["BE", "EF", "DG", "GH"])), says="E B A D E F C B E H F H G D E")
    a("pairings of twenty", math.prod(range(1, 20, 2)) == 654729075, says="With twenty there are 654,729,075.")
    trees = [t for t in itertools.combinations(metres, 7) if _lumps(town, t) == 1]
    a("seven streets", trees and _lumps(town, metres) == 1 and not any(_lumps(town, t) == 1 for t in itertools.combinations(metres, 6)) and ("BC", "AD", "BE", "DE", "DG", "EH", "FH") in trees, says="here 11 − 7 = 4")
    left, right = ["ab", "ac", "ad", "de", "ef"], ["ab", "ac", "cd", "ae", "ef"]
    a("two trees", all(sorted(_ends(t).values()) == [1, 1, 1, 2, 2, 3] and _lumps("abcdef", t) == 1 for t in (left, right)) and _colours(left, 1) == _colours(right, 1) and _colours(left, 2) != _colours(right, 2), says="Told apart after round 2.")

    panes = [((x, y), (x + 1, y)) for x in range(3) for y in range(4)] + [((x, y), (x, y + 1)) for x in range(4) for y in range(3)]
    odd = [p for p, k in _ends(panes).items() if k % 2]
    a("window", len(panes) == 24 and len(odd) == 8 and [(24 + 4 - k) * 3 + 8 * k for k in (4, 3, 2, 1)] == [104, 99, 94, 89] and 28 * 3 + 8 == 92 and 15 * 300 / 3600 == 1.25, says="One thread, three lines twice, 89 seconds.")
    pipes = {"WA": 30, "WB": 45, "AB": 25, "AC": 60, "BD": 50, "CD": 35, "CE": 40, "DE": 55, "DF": 70, "EG": 65, "FG": 20, "FH": 38, "GH": 48}
    taps, net = "WABCDEFGH", []
    for s in sorted(pipes, key=pipes.get):
        if _lumps(taps, [*net, s]) < _lumps(taps, net):
            net.append(s)
    cost = min(sum(pipes[s] for s in t) for t in itertools.combinations(pipes, 8) if _lumps(taps, t) == 1)
    safe = [(sum(pipes[s] for s in t), len(t)) for k in (8, 9, 10) for t in itertools.combinations(pipes, k) if all(_lumps(taps, [s for s in t if s != x]) == 1 for x in t)]
    a("pipes", net == "FG AB WA CD FH CE BD EG".split() and sum(pipes[s] for s in net) == cost == 303 and min(safe) == (446, 9) and min(k for _, k in safe) == 9, says="(b) FG, AB, WA, CD, FH, CE, BD, EG, 303 metres.")
    round12 = [(k, (k + 1) % 12) for k in range(12)] + [(k, k + 6) for k in range(6)]
    five = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 3), (2, 4)]
    seven = [(5 + p, 5 + q) for p, q in [(k, (k + 1) % 7) for k in range(7)] + [(1, 4), (2, 6), (3, 5)]]
    bad = [*five, *seven, (0, 5)]
    a("radio", set(_ends(bad).values()) == set(_ends(round12).values()) == {3} and len(bad) == len(round12) == 18 and _lumps(range(12), bad[:-1]) == 2 and all(_lumps(range(12), [s for s in round12 if s not in out]) == 1 for out in itertools.combinations(round12, 2)), says="Now let any two connections fail.")
    a("nearest first", 9 + 29 == 38 and 10 + 10 == 20, says="29 apart: 38 kilometres. The other way it is 10 + 10 = 20.")

    one = [(1, 2), (1, 3), (2, 3), (3, 4), (5, 6), (6, 7), (6, 8)]
    a(1, [_ends(one)[k] for k in range(1, 9)] == [2, 2, 3, 1, 1, 3, 1, 1] and _lumps(range(1, 9), one) == 2 and len(one) - 8 + 2 == 1, says="(a) 2, 2, 3, 1, 1, 3, 1, 1, sum 14. (b) 2. (c) 1. (d) 4, 5, 7, 8. (e) Either one lump fewer or one ring more.")
    old = ["KN", "KN", "KS", "KS", "KL", "LN", "LS"]
    a(2, _ends(old) == {"K": 5, "N": 3, "S": 3, "L": 3} and _tour("KNLSKL", ["KN", "KS", "KL", "LN", "LS"]) and all(sum(k % 2 for k in _ends([*old, x + y]).values()) == 2 for x, y in itertools.combinations("KNSL", 2)), says="(a) No, four odd points. (b) Between any two of the four. (c) 2. (d) Yes, from one island to the other.")
    all10 = list(itertools.combinations(range(5), 2))
    lists = {tuple(sorted((sum(p in s for s in g) for p in range(5)), reverse=True)) for k in range(11) for g in itertools.combinations(all10, k)}
    a(3, [t in lists for t in ((3, 3, 2, 2, 1), (4, 1, 1, 1, 1), (4, 4, 2, 1, 1), (3, 3, 2, 2, 2), (5, 3, 2, 1, 1))] == [False, True, False, True, False], says="(a) No, odd sum. (b) Yes, a star. (c) No. (d) Yes, a ring with one line across. (e) No.")
    a(4, 20 - 1 == 19 and 20 - 3 == 17 and 23 - 19 == 4 and 3 * 14 + 16 == 2 * (14 + 15) and 14 + 15 == 29, says="(a) 19. (b) 17. (c) 4. (d) 14 inner points, 29 lines.")
    a(5, 7 * 3 % 2 == 1 and set(_ends([(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)]).values()) == {2} and list(_ends([(0, 1), (1, 2)]).values()) == [1, 2, 1], says="(a) F (b) F (c) T (d) T (e) F (f) T.")

    def more(c, h, n=0, o=0):
        twice = 4 * c + h + 3 * n + 2 * o
        return twice / 2 - (c + h + n + o - 1)

    a(6, all(more(n, 2 * n + 2) == 0 for n in range(1, 20)) and more(6, 6) == 4 and more(8, 10, 4, 2) == 6 and (4 * 7 + 13) % 2 == 1 and more(6, 12) == 1, says="(a) 2n + 2. (b) 4. (c) 6. (d) The sum of the degrees is odd. (e) Each has one ring or one double bond.")

    def chain(n):
        """The longest chain of dominoes with n different numbers."""
        pairs = list(itertools.combinations(range(n), 2))
        for k in range(len(pairs)):
            for out in itertools.combinations(pairs, k):
                rest = [s for s in pairs if s not in out]
                if sum(v % 2 for v in _ends(rest).values()) <= 2 and _lumps(_ends(rest), rest) == 1:
                    return len(rest) + n
        return n

    a(7, chain(7) == 28 and chain(6) == 19 and chain(10) == 51 and 10 * 11 // 2 == 55, says="(a) Everybody joined to everybody, all degrees 6. (b) 2 and 5. (c) 19. (d) 51.")
    row = "0001011100"
    a(8, len({row[k : k + 3] for k in range(8)}) == 8 and 40000 / 2 / 3600 > 5.5 and rounds_to(10003 / 2 / 60, "83") and 60 + 23 == 83, says="(a) 20,000 seconds, more than 5½ hours. (b) An arrow is a code; ten in, ten out. (c) 10,003 presses, about 1 h 23 min, and not fewer. (d) For example 0001011100. (e) A pause after wrong attempts.")
    fights = "AF AH FC HC CE EB EG BI GI ID".split()
    fine = [t for k in range(10) for t in itertools.combinations("ABCDEFGHI", k) if "A" in t and all((s[0] in t) != (s[1] in t) for s in fights)]
    a(9, fine == [tuple("ABCDG")] and not any((s[0] in fine[0]) != (s[1] in fine[0]) for s in ["AD"]) and all(s in [*fights, "DA"] or s[::-1] in [*fights, "DA"] for s in ("AF", "FC", "CE", "EB", "BI", "ID", "DA")), says="(a) A, B, C, D, G and E, F, H, I. (b) A ring of seven. (c) If there is no odd ring. (d) No, there is no longer one forced step after the other.")
    a(10, (5 * 12 + 6 * 20) / 3 == 60 and (5 * 12 + 6 * 20) / 2 == 90 and 60 - 90 + 32 == 2 and close(90 * 4.5, 405) and all(5 * p + 6 * h != 0 and (5 * p + 6 * h) / 3 - (5 * p + 6 * h) / 2 + p + h == 2 for p, h in ((12, 0), (12, 2), (12, 20))), says="(a) Each cuts one piece into two. (b) p = 12. (c) 60 corners, 90 seams, 4.05 m. (d) Yes, if some seams are sewn twice.")
    ten = [(k, (k + 1) % 5) for k in range(5)] + [(k, k + 5) for k in range(5)] + [(5 + k, 5 + (k + 2) % 5) for k in range(5)]
    apart = _far(range(10), dict.fromkeys(ten, 1))
    a(11, 1 + 4 + 12 + 36 == 53 and max(apart.values()) == 2 and set(_ends(ten).values()) == {3} and 2 * 3**5 - 1 == 485 and 2 * 3**6 - 1 == 1457 and 25 // 2 + 40 // 2 == 32 and rounds_to((1 + 150 * sum(149**k for k in range(4))) / 1e6, "500") and 1 + 150 * sum(149**k for k in range(5)) > 8e9, says="(a) 53. (b) 10. (c) At least 6; carpet 32; ring 500. (d) At least 5; it is only a bound from below.")
    every = [t for t in itertools.combinations(itertools.combinations(range(1, 6), 2), 4) if _lumps(range(1, 6), t) == 1]
    a(12, _leaves_code([(1, 3), (2, 3), (3, 4), (4, 5)]) == [3, 3, 4] and _leaves_code([(2, 4), (3, 1), (4, 1), (1, 5)]) == [4, 1, 1] and len(every) == len({tuple(_leaves_code(t)) for t in every}) == 125 and 4**2 == 16 and 8**6 == 262144 and [n ** (n - 1) / math.factorial(n) for n in (1, 2, 3)] == [1, 1, 1.5] and close(64 / 24, 8 / 3), says="(a) 3, 3, 4. (b) Degree minus 1; 2–4, 1–3, 1–4, 1–5. (c) 16 and 262,144. (d) $$n^{n-1}/n!$$, the same numbers.")
    beat = {"A": "BC", "B": "CD", "C": "DE", "D": "EA", "E": "AB"}
    a(13, all(y in beat[x] for line in ("DEABC", "CDEAB", "EABC", "EAC", "AC") for x, y in itertools.pairwise(line)) and sum(math.ceil(math.log2(k + 1)) for k in range(1, 8)) == 17, says='(a) D E A B C. (b) Somewhere it changes from "lost" to "beaten". (c) No. (d) 17.')

    bags = ([1, 3], [1, 3, 3], [1, 1, 3, 3])
    a("paper, three ways", [sum(b) for b in bags] == [4, 7, 8] and close(7 / 3, sum(bags[1]) / 3) and sum(bags[0]) / 2 == sum(bags[2]) / 4 == 2 and {max(b) for b in bags} == {3}, says="Only the sum has three different values.")
    ring, twos = ["ab", "bc", "cd", "de", "ef", "fa"], ["ab", "bc", "ca", "de", "ef", "fd"]
    six = ["ab", "bc", "cd", "de", "ef", "fa", "eg", "gh", "hi", "ij", "jf"]
    fives = ["ab", "bc", "cd", "de", "ea", "fg", "gh", "hi", "ij", "jf", "af"]
    a("paper, never", all(_colours(ring, k) == _colours(twos, k) and _colours(six, k) == _colours(fives, k) for k in range(1, 12)) and len(six) == len(fives) == 11 and _lumps("abcdef", twos) == 2, says="(b) It never tells them apart.")
    a("paper, digits", close(2 * 0.1 + 0.01 + 3 * 0.001, 0.213) and close(3 * 0.1 + 5 * 0.001, 0.305) and close(10 * 0.001, 0.01), says="0.1 + 0.1 + 0.01 + 0.003 = 0.213")

    def mean(bag, power):
        return sum(Fraction(1, 5 ** (power * (1 + "abc".index(x)))) for x in bag) / len(bag)

    a("paper, the square", mean("acc", 1) == mean("abbc", 1) == Fraction(9, 125) and mean("acc", 2) == Fraction(209, 15625) and mean("abbc", 2) == Fraction(169, 15625) and Fraction(1, 16) > Fraction(1, 24), says="The means are 209/15,625 and 169/15,625, different.")

    def bend(x):
        return max(0.0, x)

    a("paper, bend", all(close(sum(bend(w * x) for x in (1, 1, 1, 1, 1)), sum(bend(w * x) for x in (2, 3))) for w in (-3, -0.5, 0, 0.7, 4)) and sum(bend(x - 1) for x in (1, 1, 1, 1, 1)) == 0 and sum(bend(x - 1) for x in (2, 3)) == 3, says="(e) 5w or 0 for both; with a shift 0 and 3.")
    a("paper, folds", 18 < 188 / 10 < 19 and 100 / 19 > 5 and round((90.0 - 89.4) / 100 * 188) == 1, says="There a single graph is worth more than five percentage points.")


# ----- 19.8 counting arguments -----
def _boxes(prices):
    """How many baskets cost each amount, the empty one left out."""
    out = {}
    for size in range(1, len(prices) + 1):
        for basket in itertools.combinations(prices, size):
            out[sum(basket)] = out.get(sum(basket), 0) + 1
    return out


def _faultless(n, count):
    """Inclusion and exclusion when all faults are alike; the sum after each step."""
    out, total = [], 0
    for k in range(n + 1):
        total += (-1) ** k * math.comb(n, k) * count(k)
        out.append(total)
    return out


def _moved(n):
    """Derangements by the two-term rule."""
    a, b = 1, 0
    for k in range(2, n + 1):
        a, b = b, (k - 1) * (a + b)
    return b if n else a


def _dichotomies(points, weights):
    return 2 * sum(math.comb(points - 1, k) for k in range(weights))


def _held(step, total):
    """The most numbers from 0 to total of which no two are step apart."""
    return sum((len(range(place, total + 1, step)) + 1) // 2 for place in range(step))


def _longest(row, up=True):
    """For each place the longest rising (or falling) selection that ends there."""
    best = []
    for i, x in enumerate(row):
        best.append(1 + max((best[j] for j in range(i) if (row[j] < x) == up), default=0))
    return best


def _threes(friends):
    """Groups of three among six in which all or none know each other."""
    know = {frozenset(p) for p in friends}
    return sum(sum(frozenset(p) in know for p in itertools.combinations(t, 2)) in (0, 3) for t in itertools.combinations(range(6), 3))


@page(S + "counting-arguments/")
def _(a):
    tags = [99, 98, 96, 93, 87, 79, 66, 53, 37, 12]
    boxes = _boxes(tags)
    top = sum(range(90, 100))
    a("example", 2**10 - 1 == 1023 and top == 945 and top - 10 + 1 == 936 and sum(boxes.values()) == 1023, says="1,023 baskets do not fit singly into 936 boxes")
    pairs = sum(sum(x) == sum(y) for n in range(1, 10) for x in itertools.combinations(tags, n) for m in range(n, 11 - n) for y in itertools.combinations([t for t in tags if t not in x], m) if n < m or x < y)
    a("example", pairs == 60 and (3**10 - 2 * 2**10 + 1) // 2 == 28501, says="There are 60 such pairs in all")
    a("example", 2**1000 > 10**301 and 1000 * (10**298 - 1) < 10**301, says="no basket costs more than")
    eight = [40, 60, 71, 77, 80, 82, 83, 84]
    a("example", len(_boxes(eight)) == 255 and sum(range(92, 100)) - 9 == 755 and sum(range(91, 100)) - 9 == 846, says="all 255 sums are different")
    nine = [77, 117, 137, 148, 154, 157, 159, 160, 161]
    a("example", len(_boxes(nine)) == 511, says="the dearest one is at least 161 euros")
    sums = list(itertools.accumulate([5, 3, 8, 2, 6, 4, 9]))
    a("example", sums == [5, 8, 16, 18, 24, 28, 37] and [s % 7 for s in sums] == [5, 1, 2, 4, 3, 0, 2] and 2 + 6 + 4 + 9 == 21, says="the first six trays have 28 rolls, and the last four have 21")
    a("example", rounds_to(1200000 / 150001, "7.99995") and math.ceil(1200000 / 150001) == 8, says="at least *eight* people")
    a("example", 240 * 3 // 18 == 40 and 240 * 3 // 20 == 36, says="So there are 720/18 = 40 clubs")
    steps = [1000, 1000 - 500 - 333 - 200, -33 + 166 + 100 + 66, 299 - 33]
    a("example", steps[1:] == [-33, 299, 266] and sum(math.gcd(n, 30) == 1 for n in range(1, 1001)) == 266, says="299 − 33 = 266")

    plan = [[(1, 2, 3), (4, 5, 6), (7, 8, 9)], [(1, 4, 7), (2, 5, 8), (3, 6, 9)], [(1, 6, 8), (2, 4, 9), (3, 5, 7)], [(1, 5, 9), (2, 6, 7), (3, 4, 8)]]
    met = [p for evening in plan for table in evening for p in itertools.combinations(table, 2)]
    a("example", len(met) == len(set(met)) == 36 and all(sorted(sum(e, ())) == list(range(1, 10)) for e in plan), says="at least 36/9 = 4 evenings are needed")
    full = lambda n: _faultless(6, lambda k: ((6 - k) / 6) ** n)  # noqa: E731
    a("example", _all([((5 / 6) ** 12, "0.1122"), (6 * (5 / 6) ** 12, "0.6729")]), says="at most 67 per cent")
    a("example", _all([(full(12)[1], "0.3271"), (full(12)[2], "0.4427"), (full(12)[3], "0.4378"), (full(12)[-1], "0.4378")]), says="1, then 0.3271, then 0.4427, then 0.4378")
    a("example", _all([(math.log(120) / math.log(1.2), "26.3"), (full(26)[-1], "0.9480"), (full(27)[-1], "0.9566")]), says="And 27 give 0.9566")
    rare = [0.198] * 5 + [0.01]
    lucky = lambda n: sum((-1) ** k * sum((1 - sum(c)) ** n for c in itertools.combinations(rare, k)) for k in range(7))  # noqa: E731
    a("example", _all([(0.99**27, "0.762"), (5 * 0.802**27, "0.013"), (lucky(27), "0.2339")]) and lucky(298) < 0.95 < lucky(299), says="it would take 299 packets")
    played = [sum(i + j >= 13 for j in range(1, 13) if j != i) for i in range(1, 13)]
    a("example", played == [1, 2, 3, 4, 5, 6, 6, 7, 8, 9, 10, 11], says="Only persons 6 and 7 share")

    a(1, 26 * 26 + 1 == 677 and len({frozenset((k, 101 - k)) for k in range(1, 101)}) + 1 == 51 and rounds_to(math.sqrt(2), "1.414") and math.ceil(500 / 8) == 63 and 500 // 8 == 62, says="(a) 677. (b) 51. (c) Four squares with a diagonal of 1.414 m. (d) At least 63, and at most 62.")
    lifts = [sum((2 * i + j) % 20 == floor for i in range(10) for j in range(6)) for floor in range(20)]
    a(2, 5 * 12 // 4 == 15 and set(lifts) == {3} and 360 * 5 // 24 == 75 and all(sum(k * math.comb(n, k) for k in range(n + 1)) == n * 2 ** (n - 1) for n in range(1, 12)), says="(a) 15. (b) At least 10. (c) At least 75. (d) Team first or captain first.")
    parts = [sum(420 // math.prod(c) for c in itertools.combinations((2, 3, 5, 7), k)) for k in range(5)]
    a(3, parts == [420, 494, 202, 34, 2] and _phi(420) == 96 == 420 - 494 + 202 - 34 + 2 and rounds_to(1000 * 8 / 30, "266.7"), says="(a) 96. (b) The terms of the product are the steps. (c) 420 · ½ · ⅔ · ⅘ · 6/7 = 96.")
    jobs = sum(len(set(w)) == 3 for w in itertools.product(range(3), repeat=7))
    a(4, jobs == 1806 == _faultless(3, lambda k: (3 - k) ** 7)[-1] and rounds_to(jobs / 3**7, "0.826") and jobs // 6 == 301 and 7 * 6 * 5 * 3**4 == 17010, says='(a) 1,806. (b) 0.826. (c) 301. (d) The "first job" of a person is not fixed, so most ways are counted several times.')
    a(5, all(len({x % 7 for x in random.sample(range(1000), 8)}) < 8 for _ in range(200)) and 20 // 6 == 3 and 22 * 3 % 4 == 2 and 0.5 * 2.6 == 1.3, says="(a) True. (b) False. (c) True. (d) False. (e) True. (f) False.")
    a(6, _all([(math.comb(200000, 2) / 2**32, "4.7"), (math.log2(math.comb(10**9, 2) * 10**6), "78.7")]) and close(math.comb(200000, 2) / 2**128, 5.9e-29, rel=0.01) and close(4.7 / 2**96, 5.9e-29, rel=0.01), says="(a) More photos than fingerprints; but existing is not meeting. (b) About 4.7. (c) $$5.9\\cdot10^{-29}$$. (d) 79 bits. (e) When somebody looks for collisions on purpose.")
    good = sum(all(q // 2 != i // 2 for i, q in enumerate(p)) for p in itertools.permutations(range(6)))
    rooks = [1, 12, 54, 112, 108, 48, 8]
    so_far = list(itertools.accumulate((-1) ** k * r * math.factorial(6 - k) for k, r in enumerate(rooks)))
    a(7, good == 80 and so_far == [720, -720, 576, -96, 120, 72, 80] and 720 / good == 9, says="(a) Three blocks of 2 by 2. (b) 80. (c) 9. (d) The As draw the Bs, the Bs draw the As, and the Cs are left with themselves.")
    lacks = [set(range(1, 61)), set(range(61, 111)), set(range(111, 151)), set(range(151, 181))]
    a(8, 200 - len(set().union(*lacks)) == 20 and [len(s) / 2 for s in lacks] == [30, 25, 20, 15] and rounds_to(0.7 * 0.75 * 0.8 * 0.85, "0.357") and 0.7 * 200 == 140, says="(a) 20. (b) Lay the lacks one after the other. (c) 140. (d) Independence; hardly. (e) Nothing.")
    even = math.comb(50, 20) / math.comb(60, 30)
    a(9, _all([(500 / 512, "0.977"), (even, "0.000399"), (1000 * even, "0.40"), (600 / 512, "1.17"), (1200 * even, "0.48")]) and math.ceil(512 / 12) == 43, says="(a) 1/512. (b) 0.977, so a plan without a bad list exists. (c) Toss and check, at most about 43 times on average. (d) Yes, 0.40. (e) Coins say nothing, equal shifts give 0.48.")
    days = [1] * 13 + [2] + [1] * 15 + [15]
    totals = [0, *itertools.accumulate(days)]
    a(10, len(days) == 30 and totals[-1] == 45 and not any(y - x == 31 for x in totals for y in totals) and [k for k in range(1, 46) if _held(k, 45) < 31] == list(range(1, 31)) and _held(15, 45) == 30, says="(a) 60 numbers up to 59. (b) It is silent. (c) At most two, so at most 30 in all, but there are 31. (d) It can be avoided.")
    lines = list(itertools.combinations(range(6), 2))
    fewest = min(_threes([p for i, p in enumerate(lines) if code >> i & 1]) for code in range(1, 2**15, 2))
    a(11, fewest == 2 == _threes([(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)]) and max(r * (5 - r) for r in range(6)) == 6, says="(a) At least three of the five on one side. (b) The ring of five. (c) At most 36 corners, two for each mixed three, so at most 18 mixed. (d) Two groups of three.")
    kept = [sum(sum(q == i for i, q in enumerate(p)) == j for p in itertools.permutations(range(5))) for j in range(6)]
    a(12, [_moved(n) for n in range(1, 9)] == [0, 1, 2, 9, 44, 265, 1854, 14833] and kept == [math.comb(5, j) * _moved(5 - j) for j in range(6)] == [44, 45, 20, 10, 0, 1], says="(a) Exchange or not. (b) 0, 1, 2, 9, 44, 265, 1,854, 14,833. (c) $$\\tbinom nj D(n-j)$$, chance about $$e^{-1}/j!$$. (d) One.")
    a(12, _all([(math.exp(-1), "0.368"), (math.exp(-1) / 2, "0.184"), (math.exp(-1) / 6, "0.061")]), says="0.368 for none, 0.368 for one, 0.184 for two, 0.061 for three")
    books, stuck = [24, 17, 30, 21, 19, 27, 15, 22, 32, 20], [3, 2, 1, 6, 5, 4, 9, 8, 7]
    labels = list(zip(_longest(stuck), _longest(stuck, False)))
    a(13, max(_longest(books)) == max(_longest(books, False)) == 4 and set(labels) == set(itertools.product((1, 2, 3), repeat=2)), says="(a) 17, 21, 27, 32. (b) The right one of two has a larger first or a larger second number. (c) Ten books, nine pairs; 3, 2, 1, 6, 5, 4, 9, 8, 7. (d) Eleven rising or eleven falling are always there, so they are no sign of a trend.")

    table = [[_dichotomies(n, d) for d in (1, 2, 3, 4)] for n in range(1, 7)]
    a("example", table == [[2, 2, 2, 2], [2, 4, 4, 4], [2, 6, 8, 8], [2, 8, 14, 16], [2, 10, 22, 30], [2, 12, 32, 52]], says="| 6 | 2 | 12 | 32 | 52 |")
    learn = lambda n, d: _dichotomies(n, d) / 2**n  # noqa: E731
    a("example", all(learn(2 * d, d) == 0.5 for d in range(1, 30)) and rounds_to(learn(150, 100), "0.99998") and close(learn(300, 100), 2.6e-9, rel=0.02) and _all([(math.sqrt(149) / 2, "6.1"), (math.sqrt(299) / 2, "8.6")]), says="150: worth nothing, 300: remarkable")
    a("example", Fraction(_dichotomies(10, 2), _dichotomies(10, 3)) == Fraction(5, 23) and rounds_to(5 / 23, "0.217"), says="That is 5/23 = 0.217")
    held = lambda n, d: 2 * n * _dichotomies(n - 1, d - 1) / _dichotomies(n, d)  # noqa: E731
    a("example", all(held(n, 2) == 2 for n in range(2, 60)) and all(close(held(10**5, d), 2 * (d - 1), rel=1e-3) for d in (3, 5, 9)) and close(held(4000, 1000) / 2000, 1, rel=0.01), says="in general to 2(d − 1)")
    a("example", _dichotomies(5, 5) == _dichotomies(5, 6) == 32, says="It should be C(5, 6)")


# ----- 19.9 mixed practice -----
_EXAM_PAIRS = ["AB", "BC", "CD", "DE", "EA", "FA", "FB", "FC", "FD", "FE", "GA", "GF", "GC", "HB", "HG", "HD"]


def _slots(pairs, points, k):
    """Can the points be coloured with k colours so that no pair shares one?"""
    done = {}

    def go(i):
        if i == len(points):
            return True
        for c in range(k):
            if all(done.get(q) != c for p, q in [*pairs, *[(y, x) for x, y in pairs]] if p == points[i]):
                done[points[i]] = c
                if go(i + 1):
                    return True
                del done[points[i]]
        return False

    return go(0)


def _first_free(pairs, order):
    """How many slots does the rule 'first free slot' use in this order?"""
    done = {}
    for v in order:
        used = {done.get(q) for p, q in [*pairs, *[(y, x) for x, y in pairs]] if p == v}
        done[v] = next(c for c in itertools.count(1) if c not in used)
    return max(done.values())


def _turned(row):
    row = [x for x in row if x]
    return sum(x > y for x, y in itertools.combinations(row, 2))


def _slides(start, wide):
    """All arrangements that can be reached by pushing blocks, with the number of moves."""
    seen, front = {start: 0}, [start]
    while front:
        later = []
        for s in front:
            z = s.index(0)
            for w in (z - wide, z + wide, z - 1 if z % wide else -1, z + 1 if z % wide < wide - 1 else -1):
                if 0 <= w < len(s):
                    t = list(s)
                    t[z], t[w] = t[w], 0
                    t = tuple(t)
                    if t not in seen:
                        seen[t] = seen[s] + 1
                        later.append(t)
        front = later
    return seen


def _joining(nights):
    """Pieces, gigabytes written in all and the worst night of the third plan."""
    pieces, total, worst = [], 0, 0
    for _ in range(nights):
        pieces.append(1)
        now = 1
        while len(pieces) > 1 and pieces[-1] == pieces[-2]:
            pieces[-2:] = [2 * pieces[-1]]
            now += pieces[-1]
        total, worst = total + now, max(worst, now)
    return pieces, total, worst


def _pile(heights):
    """Nearest higher one to the west for each house, and the comparisons."""
    pile, answers, steps = [], [], []
    for i, h in enumerate(heights):
        steps.append(0)
        while pile:
            steps[-1] += 1
            if heights[pile[-1]] > h:
                break
            pile.pop()
        answers.append(pile[-1] + 1 if pile else 0)
        pile.append(i)
    return answers, steps


def _weekday(year):
    """29 February as 0 (Sunday) to 6, counted from the Sunday in 2004."""
    leap = lambda y: y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)  # noqa: E731
    return sum(365 + leap(y) for y in range(2004, year)) % 7


@page(S + "mixed-practice/")
def _(a):
    a(1, [math.gcd(123456, 123459), 1000 % 7, pow(7, 222, 10), 8 * 8 % 63, 7 * 3 % 2, 100 - 6, sum(n % 4 > 0 and n % 6 > 0 for n in range(1, 601)), 24 - 1] == [3, 6, 9, 1, 1, 94, 400, 23], says="(a) 3. (b) Wednesday. (c) 9. (d) 8. (e) n² log n. (f) No. (g) 94. (h) 400. (i) 23.")

    rules = {"A": lambda x: x + 5, "B": lambda x: x * x, "C": lambda x: 5 * x, "D": lambda x: 2 * x, "E": lambda x: -x, "F": lambda x: 7 * x, "G": lambda x: x + 7}
    ways = {k: frozenset(frozenset((x, f(x) % 12)) for x in range(12)) for k, f in rules.items()}
    alone = [k for k, f in rules.items() if len({f(x) % 12 for x in range(12)}) == 12]
    a(2, ways["A"] == ways["G"] and len(set(ways.values())) == 6 and alone == list("ACEFG") and [k for k in range(1, 12) if 12 // math.gcd(k, 12) == 4] == [3, 9] and {4 * x % 12 for x in range(12)} == {0, 4, 8}, says="(a) 1 C, 2 E, 3 A and G, 4 D, 5 F, 6 B. (b) A, C, E, F, G. (c) 12; k = 3 or 9. (d) Two choices on each of two dials. (e) At 0, or back and forth between 4 and 8.")
    a(2, [x for x in range(12) if x * x % 12 == x] == [0, 1, 4, 9] and sum(len(w) == 2 for w in ways["D"]) == 10, says="So there are 11 − 1 = 10 different lines")

    way = lambda w, h: (math.lcm(w, h), math.lcm(w, h) // w - 1 + math.lcm(w, h) // h - 1)  # noqa: E731
    a(3, way(84, 60) == (420, 10) and _all([(42 * math.sqrt(2), "59.4"), (498 * math.sqrt(2), "704")]) and rounds_to(59.4 * 0.3 / 50.4, "0.35") and way(83, 60)[0] == 4980, says="(a) 59.4 m, ten walls, the opposite corner. (b) At most 35 per cent. (c) 704 m, and everything is clean. (d) A rule is not chance; what decides is the gcd.")
    a(3, _all([(2 * 12 / math.sqrt(2), "17"), (2 / math.sqrt(2), "1.4"), (59.4 * 0.3, "17.8"), (8.4 * 6, "50.4")]), says="14 centimetres")

    calls = {k: k - 2 ** (k.bit_length() - 1) for k in range(1, 1024)}
    lost = {1}
    for k in range(2, 1024):
        if calls[k] in lost:
            lost.add(k)
    known = sum(0.95 ** k.bit_count() for k in range(1024)) / 1024
    a(4, len(lost) == 512 and close(known, 0.975**10) and rounds_to(1024 * (1 - known), "229") and rounds_to((1 - known) ** 2, "0.05"), says="(a) At most doubling. (b) In minute t, k calls k + 2ᵗ⁻¹. (c) 512. (d) About 229. (e) Pass on the job, a second chain, call back.")

    cubes = [x**3 % 10 for x in range(10)]
    a(5, 7 * 11 * 13 == 1001 and 37**5 == 69343957 and all((x**5 - x) % 10 == 0 for x in range(100)) and cubes == [0, 1, 8, 7, 4, 5, 6, 3, 2, 9] and len({x * x % 10 for x in range(10)}) == 6 and (5274 - 2457) % 9 == 0, says="(a) 1,001 = 7 · 11 · 13. (b) Multiples of 9. (c) Last digit by the dial of 10, first digit by size. (d) Cubes yes, squares no. (e) 0 and 9 cannot be told apart.")

    n = 3e9
    a(6, 20000 * 19999 / 2 / 1e7 // 1 == 19 and _all([(n * n / 2 / 1e7 / 3.156e7 / 1000, "14"), (7 * n * math.log2(n) / 1e7 / 3600, "18")]) and math.hypot(0.5, 0.5) < 1, says="(a) 20 s; 14,000 years. (b) Pairs across the line, in a strip of 2δ. (c) Eight boxes with at most one tree each. (d) $$7n\\log_2 n$$, about 18 hours. (e) Every pair is separated by some line, so it is found in a strip or not at all.")
    a(7, 6 - 9 + 5 == 2 and 5 * 4 > 2 * 9 and [3 * k - 6 for k in (4, 5, 9, 12)] == [6, 9, 21, 30] and math.ceil(66 / 30) == 3 and math.ceil(36 / 21) == 2, says="(a) 18 sides are not 20. (b) One. (c) 3n − 6. (d) At least 3. (e) The count says 2, the truth is 3.")

    flashes = lambda first, step: set(range(first, 3000, step))  # noqa: E731
    one, two, three = flashes(3, 12), flashes(5, 15), flashes(11, 20)
    begin = [b for b in range(15) if one & flashes(b, 15) & three]
    a(8, sorted(one & three)[:3] == [51, 111, 171] and not one & two and begin == [6] and rounds_to(1 / 0.06, "17"), says="(a) At 51 s, then every 60 s. (b) Never. (c) At second 6; every 60 s. (d) After about 17 minutes they meet.")

    plan = {**dict.fromkeys("ACH", 1), **dict.fromkeys("BDG", 2), "E": 3, "F": 4}
    pairs = [tuple(p) for p in _EXAM_PAIRS]
    big = [(x, y.lower()) for x in "PQRS" for y in "PQRS" if x != y]
    without = {gone: _slots([p for p in pairs if p != tuple(gone)], "ABCDEFGH", 3) for gone in ("EA", "HG", "AB")}
    a(9, not _slots(pairs, "ABCDEFGH", 3) and all(plan[x] != plan[y] for x, y in pairs) and _first_free(big, "PpQqRrSs") == 4 and _slots(big, "PQRSpqrs", 2) and without == {"EA": True, "HG": False, "AB": False}, says="(a) Four. (b) ACH, BDG, E, F. (c) At most D colours are blocked. (d) Four instead of two. (e) With A E yes, with G H or A B no.")

    cube = next(x for x in range(1, 55 * 46 * 87) if x % 55 == 36 and x % 46 == 29 and x % 87 == 37)
    a(10, cube == 29791 == 31**3 and 46**3 < 55 * 46 * 87 == 220110 and math.gcd(55, 46) == math.gcd(55, 87) == math.gcd(46, 87) == 1, says="(a) Its places on three dials. (b) Smaller than their product. (c) 29,791 and 31. (d) Yes, quickly. (e) Random digits in front of each message.")
    a(10, 5 * 37 % 46 == 1 and 296 % 46 == 20 and 37 + 20 * 87 == 1777 and 13 * 17 % 55 == 1 and 612 % 55 == 7 and 1777 + 7 * 4002 == 29791, says="1,777 + 7 · 4,002 = **29,791**")

    scales = [((1, 2, 3, 4), (5, 6, 7, 8)), ((4, 10, 11, 12), (1, 2, 7, 8)), ((2, 7, 9, 12), (3, 6, 8, 10))]
    seen = {tuple(w * ((d in left) - (d in right)) for left, right in scales): (d, w) for d in range(1, 13) for w in (1, -1)}
    a(11, len(seen) == 24 and seen[1, -1, 0] == (1, 1) and seen[0, 1, 1] == (12, 1) and not [k for k in range(7) if 2 * k <= 9 and 2 * (13 - 2 * k) <= 9], says="(a) 24 cases against 9 and 27. (b) Too many cases are left. (c) Drum 1 heavier; drum 12 heavier. (d) Tracks neither equal nor opposite. (e) No.")

    answers, steps = _pile([9, 4, 7, 3, 5, 6, 2, 8, 5, 11, 6])
    a(12, answers == [0, 1, 1, 3, 3, 3, 6, 1, 8, 0, 10] and sum(steps) == 18 and all(sum(_pile([random.randint(1, 30) for _ in range(40)])[1]) <= 80 for _ in range(50)), says="(a) See the tables. (b) n(n − 1)/2, in a rising street. (c) What is covered is never needed again. (d) At most 2n. (e) 18.")
    a(12, steps == [0, 1, 2, 1, 2, 2, 1, 4, 1, 3, 1], says="0, 1, 2, 1, 2, 2, 1, 4, 1, 3, 1")

    trio = all(any(sum(t) % 3 == 0 for t in itertools.combinations(five, 3)) for five in itertools.product(range(3), repeat=5))
    clocks = all(any(x % 4 == p and x % 6 == q and x % 9 == r for x in range(36)) for p in range(4) for q in range(6) for r in range(9) if (p - q) % 2 == 0 and (q - r) % 3 == 0)
    a(13, math.gcd(2, 4) == 2 and 16 % 15 == 1 and trio and clocks and 995 < 100 * math.log2(995) and 997 > 100 * math.log2(997), says="(a) False. (b) True for primes. (c) From about n = 1,000 on. (d) False. (e) True if it hangs together. (f) True. (g) True. (h) False. (i) Depends on how the work grows.")

    leaps = [y for y in range(2000, 2400) if y % 4 == 0 and (y % 100 or y % 400 == 0)]
    a(14, [_weekday(y) for y in (2008, 2012, 2016, 2020, 2024, 2028, 2032)] == [5, 3, 1, 6, 4, 2, 0] and [_weekday(y) for y in (2096, 2104)] == [3, 5] and len(leaps) == 97 and 146097 == 20871 * 7, says="(a) Friday; five days on. (b) 2032. (c) Wednesday and Friday. (d) 97 is not a multiple of 7. (e) Yes, 20,871 weeks.")
    share = [sum((_weekday(y) if y >= 2004 else _weekday(y + 400)) == day for y in leaps) for day in range(7)]
    a(14, share == [13, 15, 13, 15, 13, 14, 14], says="15 Mondays, 15 Wednesdays, 14 Fridays, 14 Saturdays and 13 each of the others")

    middle, right = (8, 1, 3, 4, 0, 2, 7, 6, 5), (2, 8, 1, 0, 4, 3, 7, 6, 5)
    reach = _slides((1, 2, 3, 4, 5, 6, 7, 8, 0), 3)
    a(15, len(reach) == 181440 == math.factorial(9) // 2 and max(reach.values()) == 31 and reach[middle] == 14 and right not in reach, says="(a) Nothing; an odd number. (b) Turned pairs plus row of the gap: 4 against 5. (c) The turned pairs alone. (d) The middle one. (e) 181,440.")
    a(15, _turned(middle) == 12 and _turned(right) == 11 and all(_turned(s) % 2 == 0 for s in itertools.islice(reach, 5000)), says="Odd, so impossible.")

    a(16, [x for x in range(12) if 5 * x % 12 == 10] == [2] and [x for x in range(12) if 4 * x % 12 == 8] == [2, 5, 8, 11] and pow(2, 100, 7) == 2 and math.ceil(25 / 12) == 3 and 100 - 150 + 60 - 5 == 5, says="1 and 5 are right. The others: 2, 5, 8, 11; 2; n²; 5.")

    rounds = [{frozenset((i, (r - i) % 7 if (r - i) % 7 != i else 7)) for i in range(7)} for r in range(7)]
    games = [g for r in rounds for g in r]
    a(17, all(len(r) == 4 and len(frozenset().union(*r)) == 8 for r in rounds) and len(set(games)) == 28 and rounds[3] == {frozenset(p) for p in ((0, 3), (1, 2), (4, 6), (5, 7))}, says="(a) 7. (b) The one with 2i = r plays against 7. (c) 0–3, 1–2, 4–6, 5–7. (d) Only two patterns alternate, and no two teams may have the same one. (e) A free place, nine weekends.")

    wrong = lambda k, people=1000: (1 - math.exp(-k * people / 10000)) ** k  # noqa: E731
    a(18, _all([(math.exp(-0.7), "0.497"), (wrong(7), "0.0082"), (wrong(7, 2000), "0.138"), (wrong(1), "0.095"), (wrong(12), "0.0136"), (10 * math.log(2), "6.9"), (1000 * math.log2(100), "6644")]) and min(range(1, 20), key=wrong) == 7, says="(a) No; yes. (b) 0.497. (c) 0.0082. (d) 7, when half is marked. (e) 0.138, unnoticed. (f) At least 100¹⁰⁰⁰ states.")

    pieces, total, worst = _joining(365)
    a(19, 365 * 366 // 2 == 66795 and pieces == [256, 64, 32, 8, 4, 1] and total == 2989 and worst == 511 and _joining(256)[1] == 2304 and _joining(4)[1] == 12 and rounds_to(total / 365, "8.2"), says="(a) 66,795. (b) 365, in 365 pieces. (c) 256, 64, 32, 8, 4, 1. (d) 2,304, like n log n. (e) 511; 8.2. (f) The third, if only one copy exists.")

    shaken = {0: set()}
    names = [("h", 0), ("h", 1), *[(c, s) for c in range(4) for s in (0, 1)]]
    grip = {frozenset(((c, 1), x)) for c in range(4) for x in names if x[0] == "h" or x[0] > c}
    shaken = {p: sum(p in g for g in grip) for p in names}
    a(20, sorted(v for p, v in shaken.items() if p != ("h", 0)) == list(range(9)) and shaken["h", 0] == shaken["h", 1] == 4 and len(grip) == 20 and all(shaken[c, 0] + shaken[c, 1] == 8 for c in range(4)), says="(a) 0 to 8. (b) The one with 0. (c) 4. (d) 4. (e) No.")

    rings = lambda n, k: len({min(w[i:] + w[:i] for i in range(n)) for w in itertools.product(range(k), repeat=n)})  # noqa: E731
    a(21, rings(6, 3) == 130 and rings(12, 2) == 352 and [3 ** math.gcd(d, 6) for d in range(6)] == [729, 3, 9, 27, 9, 3] and rings(7, 2) == (2**7 - 2) // 7 + 2 and all((k**p - k) % p == 0 for p in (2, 3, 5, 7, 11) for k in range(20)), says="(a) 729; repeating patterns arise from fewer rows. (b) 729, 3, 9, 27, 9, 3. (c) 130. (d) p divides kᵖ − k. (e) 352.")

    a(22, all(min(d, 13 - d) <= 6 for d in range(1, 13)) and math.comb(124, 5) == 124 * 123 * 122 * 121 and math.comb(125, 5) > 125 * 124 * 123 * 122 and (11 + 5) % 13 == 3, says="(a) Yes. (b) d or 13 − d is at most 6. (c) By their 3! orders. (d) Jack of hearts, king of clubs, 2 of diamonds, 7 of spades. (e) 124.")

    odd = 1024 * math.log(2) / 2
    left = math.prod(1 - 1 / p for p in range(3, 98) if _prime(p))
    a(23, _all([(odd, "355"), (left, "0.24"), (left * odd, "85"), (2 * odd * 1536 * 512 / 3e9, "0.19")]) and 2 * 2 * 4 == 16, says="(a) 355. (b) About 1,536. (c) 0.19 s. (d) Four times as fast; the product of the 1 − 1/p. (e) 16. (f) The same prime everywhere, and all keys can be broken.")

    primes = 2**64 / (64 * math.log(2))
    a(24, close(primes, 4.2e17, rel=0.02) and close(1e9 / primes, 2.4e-9, rel=0.01) and math.ceil(math.log2(1e9)) * 128 == 3840 and len(_bricks(30)) == 3, says="(a) 128; different for sure, equal very probably. (b) Their product would be too large. (c) At most 2.4 · 10⁻⁹. (d) Double, add, reduce. (e) Then the bad pairs are fixed for ever. (f) By halving, 3,840 bits.")


# ----- 19.10 paper lab -----
def _euler_sign(a, b):
    """J(a, b) by the recipe of Rivest, Shamir and Adleman, section VII B."""
    if a == 1:
        return 1
    if a % 2 == 0:
        return _euler_sign(a // 2, b) * (-1) ** ((b * b - 1) // 8)
    return _euler_sign(b % a, a) * (-1) ** ((a - 1) * (b - 1) // 4)


def _fooled(b):
    """All a from 1 to b - 1 with which b passes the test of Solovay and Strassen."""
    return [a for a in range(1, b) if math.gcd(a, b) == 1 and pow(a, (b - 1) // 2, b) == _euler_sign(a, b) % b]


def _until_small(m, h, step):
    """Encipher m until the result is below h: the result and the number of steps."""
    m, k = step(m), 1
    while m >= h:
        m, k = step(m), k + 1
    return m, k


def _three_squares(n, stop):
    """Steps for a square with n binary digits, 8n^2 at school and 70n for each halving."""
    if n <= stop:
        return 8 * n * n if n > 1 else 1
    return 3 * _three_squares(n // 2, stop) + 70 * n


def _schroeppel(digits):
    size = digits * math.log(10)
    return math.exp(math.sqrt(size * math.log(size)))


def _sieve(digits):
    size = digits * math.log(10)
    return math.exp(1.923 * size ** (1 / 3) * math.log(size) ** (2 / 3))


@page(S + "paper-lab/")
def _(a):
    n, e, d = 47 * 59, 17, 157
    a(1, 10000 * 9999 // 2 == 49995000 and 7 * 6 // 2 == 21, says="(a) 49,995,000; 9,999 each. (b) 10,000. (c) 10,000, and the office reads along. (d) 10,000; everybody meets the keeper once. (e) Protection against changes.")
    strings = list(itertools.product(range(26), repeat=3))
    kinds = [sum(len(set(s)) == k for s in strings) for k in (1, 2, 3)]
    bits = math.log2(math.factorial(26))
    a(2, kinds == [26, 1950, 15600] and _all([(bits, "88.4"), (math.log2(26), "4.70"), (bits / 3.2, "27.6")]) and all(len(set(w)) == 3 for w in ("the", "cat", "you")) and len(set("see")) == 2, says="(a) the, cat, you; 15,600. (b) 26!; $$2^{88.4-3.2n}$$; from 28 letters on. (c) All; nothing but the length. (d) The key grows with the text.")

    def moves(order):
        rows = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        for source, target in order:
            rows[target] = [(x + y) % 2 for x, y in zip(rows[target], rows[source])]
        return rows

    def times(table, column):
        return [sum(x * y for x, y in zip(row, column)) % 2 for row in table]

    lock, key = moves([(0, 1), (1, 2), (2, 0)]), moves([(2, 0), (1, 2), (0, 1)])
    a(3, lock == [[0, 1, 1], [1, 1, 0], [1, 1, 1]] and key == [[1, 0, 1], [1, 1, 1], [0, 1, 1]] and times(lock, [1, 0, 1]) == [1, 1, 0] and times(key, [1, 1, 0]) == [1, 0, 1] and all(times(key, times(lock, list(m))) == list(m) for m in itertools.product((0, 1), repeat=3)) and 10**12 / 8 / 10**9 == 125, says="(a) (1, 1, 0). (b) E, and its inverse D. (c) (1, 0, 1). (d) n; a million; 125 gigabytes. (e) A gap that grows exponentially.")
    cost = lambda x: x.bit_length() + x.bit_count() - 2  # noqa: E731
    a(4, cost(18) == 5 and cost(2**200 - 1) == 398 and rounds_to(2**100 / 1e30, "1.27") and all(cost(x) <= 2 * x.bit_length() - 2 for x in range(2, 3000)), says="(a) 5; 17. (b) b + w − 2. (c) 398; 1.27 · $$10^{30}$$. (d) 20 digits, 40 multiplications. (e) That logarithms are hard, and that nobody gets by without them.")
    q, secret = 107, {"Nika": 10, "Tamme": 25, "Rieke": 47}
    said = {k: pow(2, x, q) for k, x in secret.items()}
    pairs = [(k, m, pow(said[k], secret[m], q), pow(said[m], secret[k], q)) for k, m in itertools.combinations(secret, 2)]
    a(5, _order(2, q) == 106 and list(said.values()) == [61, 88, 5] and [p[2] for p in pairs] == [37, 56, 84] == [p[3] for p in pairs], says="(a) 61, 88, 5. (b) 37, 56, 84. (c) All pairs; one number each. (d) The key never changes. (e) Who is at the other end.")
    a(6, _all([(26**6 * 1e6 / 1e14, "3.1"), (26**6 * 0.1 / 1e6, "31"), (26**6 * 1e6 / 1e12 / 60, "5"), (24 / math.log10(26), "17.0"), (26**17 / 1e24, "1.1"), (26**16 / 1e22, "4.4")]), says="(a) No. (b) 3.1 · 10¹⁴; 31 million dollars; five minutes. (c) 17 letters. (d) No; a random number for each user.")
    f = lambda x: pow(5, x, 23)  # noqa: E731
    chain = [3]
    for _k in range(6):
        chain.append(f(chain[-1]))
    marks = min(range(1, 5000), key=lambda s: s + 2592000 / s)
    a(7, chain == [3, 10, 9, 11, 22, 1, 5] and 30 * 86400 == 2592000 and marks == 1610, says="(a) 3, 10, 9, 11, 22, 1, 5; it stores 5; you say 1, then 22. (b) A logarithm. (c) Both right. (d) The last word accepted. (e) T/s; s = 1,610.")
    a(7, _all([(2592000 / 2e6, "1.3")]), says="**1.3 million**")
    images = [[f(x) for x in row] for row in ((7, 12), (14, 6), (20, 8))]
    a(8, images == [[17, 18], [13, 8], [12, 16]] and 5000 / 10**6 == 0.005 and (5000 + 2 * 50 * 100) / 10**6 == 0.015 and 2**52 / 2**50 == 4 and rounds_to(2**26 / 1e6, "67"), says="(a) 17, 18; 13, 8; 12, 16; signature 12, 14, 8. (b) 001 and 111. (c) 0.5 and 1.5 per cent. (d) $$2^{26}$$; about 4; swap the contracts. (e) Over 160.")
    hits = {"a": 1, "b": 3, "d": 2}
    a(9, rounds_to(sum(k * k for k in hits.values()) / 6, "2.33") and close(sum((k + 1) * math.exp(-1) / math.factorial(k) for k in range(40)), 2) and rounds_to(100 * math.exp(-1), "37"), says="(a) 1; 2.33. (b) 1/N; nearly 2. (c) k others, Poisson with the mean 1. (d) 37 per cent. (e) For a login a small factor, for reading other letters nothing.")
    counts = {}
    for k in range(5):
        for some in itertools.combinations((2, 3, 5, 7), k):
            counts[sum(some)] = counts.get(sum(some), 0) + 1
    packs = [sum(some) for k in range(6) for some in itertools.combinations((2, 3, 7, 15, 31), k)]
    tries = sum(Fraction(c, 16) * Fraction(16, c) for c in counts.values())
    a(10, sorted(counts) == [0, 2, 3, 5, 7, 8, 9, 10, 12, 14, 15, 17] and tries == 12 and _all([(math.log2(100 * 2**32), "38.6"), (100 - math.log2(100 * 2**32), "61.4")]) and 40 in packs and 28 not in packs and len(set(packs)) == 32, says="(a) 12. (b) As many tries as there are different sums. (c) $$2^{38.6}$$. (d) Some y has at least $$2^{61.4}$$. (e) Begin with the largest; 40 = 31 + 7 + 2, and 28 cannot be packed.")
    clear = "0920 1900 0112 1200 0718 0505 1100 2015 0013 0500".split()
    sent = "0948 2342 1084 1444 2663 2390 0778 0774 0219 1655".split()
    a(11, [f"{pow(int(m), e, n):04d}" for m in clear] == sent and [f"{pow(int(c), d, n):04d}" for c in sent] == clear and pow(d, -1, 2668) == e, says="(a) 17. (b) 948. (c) 0500. (d) 7 and 8; true if the two empty steps are not counted.")
    recipe = lambda x: x.bit_length() + x.bit_count()  # noqa: E731
    a(11, recipe(17) == 7 and recipe(15) == 8 > 2 * math.log2(15) and _all([(2 * math.log2(17), "8.2"), (2 * math.log2(15), "7.8")]) and all(recipe(x) - 2 <= 2 * math.log2(x) for x in range(2, 3000)), says="7 and 8; true if the two empty steps are not counted")
    still = [m for m in range(n) if pow(m, e, n) == m]
    a(12, still == [0, 1, 235, 236, 471, 2302, 2537, 2538, 2772] and math.gcd(470, n) == 47 and all(1 < math.gcd(m - 1, n) < n or 1 < math.gcd(m, n) < n for m in still if m not in (0, 1, 2772)) and 1335 * 1335 % 2668 == 1 and all(pow(m, 1335, n) == m for m in range(n)), says="(a) 0000, 0001. (b) 0, 1, 235, 236, 471, 2,302, 2,537, 2,538, 2,772. (c) gcd(470, 2,773) = 47. (d) 0, 1 and −1 on both dials. (e) Allowed; e = 1,335; it changes nothing.")
    a(12, all((1 + math.gcd(x - 1, 46)) * (1 + math.gcd(x - 1, 58)) >= 9 for x in range(1, 2668) if math.gcd(x, 2668) == 1), says="at least nine addresses")
    sign = lambda m: pow(m, d, n)  # noqa: E731
    blind = 1234 * pow(2, e, n) % n
    a(13, (sign(8), sign(125)) == (1249, 953) and 1249 * 953 % n == 680 == sign(1000) and blind == 2077 and sign(blind) == 1452 and 1452 // 2 == 726 == sign(1234) and pow(726, e, n) == 1234, says="(a) 680. (b) 2,077; 726. (c) Nothing. (d) Votes and coins; open 99 of 100. (e) Sign g(m).")
    cube = lambda m: pow(m, 3, 55)  # noqa: E731
    walks = {m: _until_small(m, 40, cube) for m in range(40)}
    c, steps = 948, 0
    while pow(c, e, n) != 948:
        c, steps = pow(c, e, n), steps + 1
    a(14, walks[6] == (6, 4) and walks[14] == (4, 2) and walks[20] == (25, 1) and sum(k for _m, k in walks.values()) == 52 and len({m for m, _k in walks.values()}) == 40 and (c, steps) == (920, 43) and _order(17, 1334) == 44, says="(a) 6, 4, 25. (b) E runs in rings. (c) Each large number is met at most once. (d) 44; one step before the end stands 920. (e) Against short rings.")
    a(14, _order(17, 23) == 22 and _order(17, 29) == 4, says="lcm(22, 4) = **44**")
    roots = [pow(x, 667, n) for x in range(1, n) if math.gcd(x, n) == 1]
    a(15, e * d - 1 == 2668 == 4 * 667 and pow(2, 667, n) == 471 and 471**2 % n == 1 and pow(3, 667, n) == 1 and 2 * sum(r not in (1, n - 1) for r in roots) == len(roots), says="(a) 4 · 667. (b) gcd(470, 2,773) = 47. (c) It is the trivial root; one half. (d) No, n must be new.")
    rows = {50: "1.4e10", 75: "9.0e12", 100: "2.3e15", 200: "1.2e23", 300: "1.5e29", 500: "1.3e39"}
    a(16, all(f"{_schroeppel(k):.1e}".replace("e+", "e") == v for k, v in rows.items()) and _all([(_schroeppel(50) / 3.6e9, "3.9"), (_schroeppel(75) / 8.64e10, "104"), (_schroeppel(100) / 3.156e13, "74"), (_schroeppel(200) / 3.156e13 / 1e9, "3.8"), (_schroeppel(300) / 3.156e13 / 1e15, "4.9"), (_schroeppel(500) / 3.156e13 / 1e25, "4.2")]), says="3.8 · 10⁹ years")
    a(16, _all([(_schroeppel(200) / _sieve(200), "30"), (_schroeppel(617) / 1e44, "1.3"), (_sieve(617) / 1e35, "1.6"), (_schroeppel(200) / _schroeppel(100) / 1e7, "5"), (_schroeppel(129) / 3.156e13 / 1e4, "2.3")]), says="(a) All are $$e^{\\sqrt{L\\ln L}}$$. (b) Right. (c) 5 · 10⁷; 8; 10⁵⁰. (d) One slow machine, and no better method. (e) 30 times fewer; about 10⁹ times fewer.")
    a(17, _all([(100 * math.log(10) / 2, "115"), (114 / 32, "3.6"), (100 * (114 / 32) / (1 + 114 / 32), "78")]) and 114 / 2**107 < 1 / 2**100 < 114 / 2**106, says="(a) 230.26/2. (b) Passing, given composite. (c) 3.6; up to 78 per cent. (d) The condition is turned round; no.")
    a(18, _fooled(15) == [1, 14] and pow(2, 7, 15) == 8 and _euler_sign(14, 15) == -1 and [x * 2 % 15 for x in _fooled(15)] == [2, 13] and rounds_to(100 * 12 / 14, "86"), says="(a) Witness; liar. (b) Products of agreements agree. (c) Pair each liar with liar times w. (d) 2 and 13; 12 of 14.")
    a(18, len(_fooled(561)) == 80, says="only 80 of 560 are liars here")
    printed = lambda m, x, y, s: Fraction(2) ** (m - s) * (x + y) ** 2 + (4**m - Fraction(2) ** (m - s)) * x * x + (1 - Fraction(2) ** (m - s)) * y * y  # noqa: E731
    a(19, printed(2, 2, 1, 4) == 66 and all(printed(m, x, y, 0) == (2**m * x + y) ** 2 for m in range(1, 6) for x in range(2**m) for y in range(2**m)) and 4 * 13**2 + 4 * 13 + 1 == 729 == 27**2, says="(a) 2 and 1; 66 in place of 81. (b) $$2^m$$ at all three places. (c) Three against four. (d) Split off the last digit.")
    parts, beats = [1], [1]
    for r in range(12):
        parts.append(3 * parts[-1] + 2**r)
        beats.append(beats[-1] + r)
    a(20, parts == [2 * 3**r - 2**r for r in range(13)] and beats == [1 + r * (r - 1) // 2 for r in range(13)], says="(a) s. (b) Time against parts; m² log m always. (c) $$2^r$$ digits. (d) $$2\\cdot3^r-2^r$$ and 1 + r(r − 1)/2. (e) $$m^{1.585}\\log^2m$$.")
    a(21, 5263 * 2914 == 15336382 == 10000 * 52 * 29 + 100 * (115 * 43 - 52 * 29 - 63 * 14) + 63 * 14 and (5263 + 2914, 5263 - 2914) == (8177, 2349) and (4**10, 3**10) == (1048576, 59049), says="(a) 15,336,382. (b) Six; only a factor 2. (c) 1,048,576 and 59,049. (d) No, three independent quantities need three products.")
    a(22, all(_three_squares(2**m, 1) == 141 * 3**m - 140 * 2**m for m in range(12)) and rounds_to(26.25 ** (1 / (2 - math.log2(3))), "2626") and 3 * 8 * 18**2 + 70 * 36 < 8 * 36**2 and 3 * 8 * 17**2 + 70 * 34 > 8 * 34**2, says="(a) n ≥ 3. (b) 141 · 3ᵐ − 140 · 2ᵐ. (c) About 2,626; one may choose at each halving. (d) From 36 digits on. (e) 33.6, 24.7 and 8.95 million.")
    a(22, _all([(8 * 2048**2 / 1e6, "33.6"), (_three_squares(2048, 1) / 1e6, "24.7"), (_three_squares(2048, 32) / 1e6, "8.95"), (729 * 8192 / 1e6, "5.97")]) and 62 * 2 + 24 == 148, says="Together **8.95 million**")
    left, right = (1, 2, 3), (3, 2, 1)
    product = [sum(left[i] * right[k - i] for i in range(3) if 0 <= k - i < 3) for k in range(5)]
    value = lambda c, x: sum(v * x ** (len(c) - 1 - i) for i, v in enumerate(c))  # noqa: E731
    a(23, product == [3, 8, 14, 8, 3] and [value(product, x) for x in (0, 1, -1, 2, 10)] == [3, 36, 4, 187, 39483] == [value(left, x) * value(right, x) for x in (0, 1, -1, 2, 10)] and _all([(math.log(2 * k - 1) / math.log(k), v) for k, v in ((2, "1.585"), (3, "1.465"), (10, "1.279"), (1000, "1.100"))]), says="(a) 4; five. (b) 3, 36, 4, 187, 3; 39,483. (c) 0, 1 and the first coefficient. (d) $$\\log_k(2k-1)$$; it goes to 1. (e) The numbers in front.")
    a(24, sign(920) == 192 and (192 % 47, 192 % 59) == (4, 15) and (428 % 47, 428 % 59) == (5, 15) and pow(428, e, n) == 743 and math.gcd(743 - 920, n) == 59 and _all([(3072 * 3 * 8.95e6 / 1e10, "8.2"), (2 * 1536 * 3 * 2.94e6 / 1e10, "2.7"), (_three_squares(1024, 32) / 1e6, "2.94")]), says="(a) n multiplications of n²; 8 and 6. (b) 4 and 3. (c) 8.2 · 10¹⁰ and 2.7 · 10¹⁰; 0.08 and 0.03 seconds. (d) gcd(177, 2,773) = 59; test the signature first.")
    a(25, (pow(2, 8, q), pow(2, 15, q)) == (42, 26) and pow(26, 8, q) == pow(42, 15, q) == 13 and sign(2642) == 2662 and pow(2662, e, n) == 2642, says="(a) 42 and 26; 13. (b) 2,662; to the 17th power. (c) So that it cannot be used again. (d) By a signature of somebody whose key is in the telephone. (e) See the list.")
