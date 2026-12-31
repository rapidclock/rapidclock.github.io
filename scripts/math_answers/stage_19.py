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
