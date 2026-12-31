"""Answer checks of Stage 19, discrete mathematics."""

from __future__ import annotations

import math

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
    a("table of pairs", _in_pairs(right) == [37, 18, 54, 12, 41, 58, 78, 70, 16, 61, 3, 1] and int(right) % 97 == 1 and 98 - int(right[:-2] + "00") % 97 == 89, says="a number of 24 digits has been divided by 97")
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
