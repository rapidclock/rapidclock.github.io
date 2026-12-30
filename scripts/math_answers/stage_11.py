"""Answer checks of Stage 11, Series and approximation."""

from __future__ import annotations

import math

from . import F, close, page, rounds_to

S = "/math/series-and-approximation/"


def _all(pairs):
    """True when every (value, shown) pair rounds as shown."""
    return all(rounds_to(value, shown) for value, shown in pairs)


def _sum(term, a, b):
    """term(a) + ... + term(b), added with care."""
    return math.fsum(term(n) for n in range(a, b + 1))


# ----- 11.1 infinite series -----


def _harm(n):
    """The harmonic number 1 + 1/2 + ... + 1/n."""
    return _sum(lambda k: 1 / k, 1, n)


def _rounds1101(p, q, rounds):
    """1 - 1/2 + 1/3 - ... taken in rounds of p positive and q negative terms."""
    return _sum(lambda k: 1 / (2 * k - 1), 1, p * rounds) - _sum(lambda k: 1 / (2 * k), 1, q * rounds)


def _first(term, goal):
    """The number of terms after which the partial sum reaches the goal."""
    s, n = 0.0, 0
    while s < goal:
        n += 1
        s += term(n)
    return n


@page(S + "infinite-series/")
def _(a):
    ln, exp, sqrt, pi = math.log, math.exp, math.sqrt, math.pi
    ada, bo, cleo = (lambda n: 4 * 0.5 ** (n - 1)), (lambda n: 4 / n), (lambda n: 4 / n**2)
    table = {n: [f"{_sum(f, 1, n):.2f}" for f in (ada, bo, cleo)] for n in (1, 2, 5, 10, 20, 1000)}
    a("problem, the table", table[5] == ["7.75", "9.13", "5.85"] and table[10] == ["7.99", "11.72", "6.20"] and table[20] == ["8.00", "14.39", "6.38"] and table[1000] == ["8.00", "29.94", "6.58"], says="| 10 | 7.99 | 11.72 | 6.20 |")
    a("problem, 19 presses", _first(bo, 14) == 19 and _first(lambda n: 0.5 ** n, 0.99) == 7, says="he is there after 19 presses")
    a("step 4, two tails", _all([(4 * 0.5**12, "0.001"), (8 * 0.5**12, "0.002"), (4 / 64**2, "0.001"), (4 * (pi**2 / 6 - _sum(lambda n: 1 / n**2, 1, 63)), "0.063")]) and 4 * (pi**2 / 6 - _sum(lambda n: 1 / n**2, 1, 63)) > 60 * 4 / 64**2, says="more than sixty times the next step")
    s10 = _sum(lambda n: 1 / n**2, 1, 10)
    a("step 4, add the tail", _all([(s10, "1.5498"), (s10 + 1 / 11, "1.6407"), (s10 + 1 / 10, "1.6498"), (pi**2 / 6, "1.6449")]), says="between 1.6407 and 1.6498")
    a("step 5, a million terms", rounds_to(ln(10**6) + 0.577216, "14.4"), says="It is only 14.4 after a million terms")
    a("step 6, three sums", close(_rounds1101(1, 1, 4 * 10**5), ln(2), 1e-5) and close(_rounds1101(2, 1, 4 * 10**5), 1.5 * ln(2), 1e-5) and abs(_rounds1101(1, 4, 4 * 10**5)) < 1e-5 and rounds_to(1.5 * ln(2), "1.040"), says="close in on 1.040")
    a("formula, p and q", all(close(_rounds1101(p, q, 10**5), ln(2) + ln(p / q) / 2, 1e-5) for p, q in ((3, 1), (2, 5), (6, 1))), says="\\ln 2 + \\tfrac12 \\ln\\frac pq")
    left_a, left_b = [F(1)], [F(1)]
    for n in range(1, 51):
        left_a.append(left_a[-1] * (1 - F(1, n + 1)))
        left_b.append(left_b[-1] * (1 - F(1, (n + 1) ** 2)))
    a("example 1, the shares", all(left_a[n] == F(1, n + 1) and left_b[n] == F(n + 2, 2 * (n + 1)) and left_a[n - 1] - left_a[n] == F(1, n * (n + 1)) and left_b[n - 1] - left_b[n] == F(1, 2 * n * (n + 1)) for n in range(1, 51)), says="exactly half as many as in Ashford")
    a("example 1, the table", [f"{100 * float(v[n]):.1f}" for n in (5, 10, 50) for v in (left_a, left_b)] == ["16.7", "58.3", "9.1", "54.5", "2.0", "51.0"], says="| 10 | 9.1 % | 54.5 % |")
    a("example 1, the mean", _all([(_harm(10), "2.9"), (_harm(100), "5.2")]) and left_a[9] == F(1, 10), says="After ten years of watching it is 2.9 years.")
    db = lambda s: 10 * math.log10(s)
    s5 = _sum(lambda n: 1 / n**2, 1, 5)
    a("example 2 (a), (b)", _all([(s5, "1.4636"), (db(s5), "1.7"), (s5 + 1 / 6, "1.6303"), (s5 + 1 / 5, "1.6636"), (db(s5 + 1 / 6), "2.12"), (db(s5 + 1 / 5), "2.21")]), says="2.12 to 2.21 decibels more")
    a("example 2 (c)", _all([(2 * pi * _harm(100), "32.6"), (db(2 * pi * _harm(100)), "15.1"), (2 * pi * _harm(200), "36.9"), (db(2 * pi * _harm(200)), "15.7"), (2 * pi * ln(2), "4.4")]), says="For 200 rings it is 2π · 5.878 = 36.9, or 55.7 decibels.")
    a("example 2 (d)", _all([(6 / pi**2, "0.61"), (2 * pi * _harm(10), "18.4"), (2 * pi * (_harm(100) - _harm(10)), "14.2")]), says="1/1.645 = 61 per cent")
    a("example 3", _all([(3 * ln(2), "2.0794"), (2 * ln(2), "1.386"), (5.11 * 3 * ln(2), "10.6"), (5.11 * 2 * ln(2), "7.1"), (ln(2), "0.693")]) and close(2 * _sum(lambda k: 1 / (2 * k + 1), 10**5, 2 * 10**5 - 1), ln(2), 1e-5), says="exactly the difference between 2.079 and 1.386")
    a("wrong: the last height", all(F(1, n * (n + 1)) == F(n + 1, n) - F(n + 2, n + 1) for n in range(1, 30)) and F(1, 2) + F(1, 6) + F(1, 12) == F(3, 4), says="The sum is 2 − 1 = 1.")

    a(1, _all([(2.889, "2.889"), (0.5 - 2 / 3, "-0.167"), (0.5 - 2 / 3 + 3 / 4, "0.583"), (0.5 - 2 / 3 + 3 / 4 - 4 / 5, "-0.217"), (sqrt(2) - 1, "0.414"), (sqrt(3) - 1, "0.732"), (sqrt(5) - 1, "1.236"), (0.5 + 1 / 6 + 1 / 18, "0.722"), (0.5 + 1 / 6 + 1 / 18 + 1 / 54, "0.741")]) and close(0.5 / (1 - 1 / 3), 0.75), says="(a), (b) and (c) have no sum. (d) has the sum 0.75.")
    a(2, close(pi / 2 - math.atan(1), pi / 4) and F(2, 3) + F(1, 4) + F(2, 15) + F(1, 12) + F(1, 5) + F(1, 6) == F(3, 2) and _all([(2 / 3 + 1 / 4 + 2 / 15 + 1 / 12, "1.133"), (1 / 5 + 1 / 6, "0.367")]) and abs(_sum(lambda n: 2 / (n * n - 1), 2, 10**5) - 1.5) < 3e-5, says="(a) 1. (b) No sum. (c) π/4. (d) 3/2.")
    a(3, rounds_to(2 * ln(2), "1.386") and [2 * 0.5, 2.0, 1.0, 2.0] == [1, 2, 1, 2], says="(a) A, B, C, D in the order: geometric, 2/n with changing signs, 1/n, (n + 1)/n with changing signs. (b) A and B. (c) As the steps between the dots. (d) C.")
    p4 = lambda n: F(3 * n, n + 2)
    a(4, p4(1) == 1 and all(p4(n) - p4(n - 1) == F(6, (n + 1) * (n + 2)) for n in range(1, 40)) and rounds_to(float(p4(10) - p4(9)), "0.0455") and 3 - p4(598) == F(1, 100) and 3 - p4(597) > F(1, 100) and rounds_to(6 / (600 * 601), "0.0000166"), says="(a) 1 and 0.0455. (b) $$\\tfrac{6}{(n+1)(n+2)}$$. (c) 3; the tail is $$\\tfrac{6}{n+2}$$. (d) From n = 598 on; the next term is 0.0000166.")
    a(5, [sum([F(1), F(-1, 2), F(-1, 2), F(1, 3), F(1, 3), F(1, 3)][:k]) for k in range(1, 7)] == [1, F(1, 2), 0, F(1, 3), F(2, 3), 1], says="(a), (c) and (e) are true. (b), (d) and (f) are false.")
    wait = lambda p, cap: _sum(lambda n: min(2.0 ** (n - 1), cap) * p**n, 1, 900)
    a(6, _all([(0.3 / 0.4, "0.75"), (0.45 / 0.1, "4.5"), (0.6 * (1.2**7 - 1) / 0.2, "7.75"), ((1.2**7 - 1) / 0.2, "12.916"), (0.6**8 / 0.4, "0.04199"), (64 * 0.6**8 / 0.4, "2.69"), (wait(0.6, 64), "10.4"), (wait(0.3, 1e300), "0.75")]), says="(a) pⁿ, $$2^{n-1}$$ seconds, $$\\sum 2^{n-1}p^n$$. (b) 0.75 s and 4.5 s. (c) No mean from p = 0.5 on; rare waits are too long. (d) 10.4 s.")
    out = lambda n: 1 / (2 * n - 1)
    a(7, _first(out, 2) == 8 and _first(out, 2.5) == 21 and _all([(_sum(out, 1, 20), "2.480"), (_sum(out, 1, 21), "2.504"), (400 * 4 / 3, "533"), (exp(2 * (4 - 0.982)), "418"), (exp(1) ** 2, "7.4"), (_harm(30), "3.995"), (_harm(31), "4.027")]) and _first(out, 4) == 419 and 3050 < _first(out, 5) < 3150 and _first(lambda n: 1 / (2 * n), 2) == 31, says="(a) 533 km with x = 133 km. (b) 1/(2n − 1) loads; 400 · (1 + ⅓ + … + 1/(2n − 1)) km. (c) 8 and 21. (d) No; about 420 and 3,100. (e) ½ + ¼ + … + 1/(2n); 31 loads.")
    a(8, F(1, 8) == F(125, 1000) and _all([(1000 / 512, "1.95"), (9 + 1000 / 512, "10.95"), (10**6 / 2**19, "1.91"), (19 + 10**6 / 2**19, "20.9")]) and 2**19 == 524288, says="(a) Every term is 1. (b) 12 or 13. (c) 10.95 dollars. (d) 20.9 dollars. Do not lend the money: the infinite mean rests on prizes that nobody can pay.")
    s1000 = _sum(lambda n: 1 / n**2, 1, 1000)
    a(9, all(n * (2 * n + 1) - (n + 1) * (2 * n - 1) == 1 for n in range(1, 30)) and _all([(1 / 3 + 1 / 15 + 1 / 35, "0.4286"), (s1000, "1.643935"), (s1000 + 1 / 1000.5, "1.644934"), (ln(2) / 2, "0.347")]) and close(_rounds1101(1, 2, 10**5), ln(2) / 2, 1e-5), says="(a) The last height is ½; the sum is ½. (b) The tail is about 0.001; the value is 1.64493. (c) The new order changes the sum; S = ln 2.")
    a(10, all(sum(F(1, m) for m in range(2**k, 2 ** (k + 1))) <= 1 for k in range(1, 9)) and _all([(1 / 4 + 1 / 5 + 1 / 6 + 1 / 7, "0.76"), (1 - (pi**2 / 6 - 1), "0.355"), (4 * (_harm(101) - 1), "16.8"), (_harm(101) - 1, "4.197"), (exp(26 - 0.5772) / 1e9, "110")]), says="(a) Row k: at most 1 m wide and $$1/2^k$$ m high; heights together 1 m. (b) The sum is at most 1, so Cleo stays below 8 dB. (c) 35.5 %. (d) 16.8 m; about 110 billion tiles; no amount is enough.")
    five = [2 / (n * n * (n + 1) * (n + 2)) for n in range(1, 6)]
    third = 1 + 1 / 4 + 1 / 9 + _sum(lambda n: 6 / (n * n * (n + 1) * (n + 2) * (n + 3)), 1, 5)
    a(11, _all([(v, s) for v, s in zip(five, ("0.33333", "0.04167", "0.01111", "0.00417", "0.00190"))]) and _all([(1.25 + sum(five), "1.6422"), (pi**2 / 6 - 1.25 - sum(five), "0.0028"), (pi**2 / 6 - s5, "0.1813"), (third, "1.6442"), (pi**2 / 6 - third, "0.0008")]) and close(_sum(lambda n: 1 / (n * (n + 1) * (n + 2) * (n + 3)), 1, 10**4), 1 / 18, 1e-9) and pi**2 / 6 - _sum(lambda n: 1 / n**2, 1, 363) < pi**2 / 6 - 1.25 - sum(five) + 1e-6, says="(a) 1 + Σ 1/(n²(n + 1)). (b) 1 + ¼ + Σ 2/(n²(n + 1)(n + 2)). (c) 0.1813 and 0.0028. (d) 363. (e) They are 1, 1/2², 1/3².")
    ever = math.prod(1 - 10.0 ** -(n + 2) for n in range(1, 40))
    a(12, _all([(0.999**1000, "0.368"), (0.001 / 0.9, "0.00111")]) and ever >= 1 - 0.001 / 0.9 and 0.001 * pi**2 / 6 < 0.002 and close(3 + 2 * math.log10(1000), 9) and rounds_to(0.001 * pi**2 / 6, "0.0016"), says="(a) 0.001; 36.8 %; it goes to 0. (b) At least 99.889 %. (c) See above. (d) 9 copies in the year 1,000. (e) In theory lost, in practice safe for longer than the world exists.")
    walk, s, odd, even = [], 0.0, 1, 2
    while len(walk) < 40:
        if s <= 2:
            s, last, odd = s + 1 / odd, odd, odd + 2
        else:
            s, last, even = s - 1 / even, -even, even + 2
        walk.append((last, s))
    a(13, _all([(exp(2 * (2 - ln(2))), "13.65"), (ln(2) + ln(41 / 3) / 2, "2.0006"), (walk[7][1], "2.0218"), (walk[8][1], "1.5218"), (dict(walk)[41], "2.0041"), (dict(walk)[-4], "1.7541"), (dict(walk)[69], "2.0094"), (pi**2 / 8, "1.2337"), (pi**2 / 24, "0.4112"), (pi**2 / 12, "0.8225")]) and walk[7][0] == 15 and walk[8][0] == -2 and walk[9][0] == 17, says="(a) For example p = 41, q = 3. (b) 1 to 1/15, then −½, then 1/17; 2.0218, 1.5218, 2.0041, 1.7541. (c) Both heaps are endless and the terms go to 0. (d) The positive heap is finite; the sum is 0.8225 in every order.")
    a("paper (a), (b)", close(0.5 * 20 * 1, 10) and 4.5e12 < exp(30 - 0.577) < 6.5e12 and close(20 * pi**2 / 6, 32.9, 0.01), says="levels between 50 and 70")
    a("paper (c), one block", all(_sum(lambda n: n**-0.75 / _sum(lambda k: k**-0.75, 1, n - 1), n0 + 1, m) >= 0.5 for n0, m in ((2, 20), (5, 60))) and _sum(lambda k: k**-0.75, 1, 20) >= 2 * _sum(lambda k: k**-0.75, 1, 2), says="\\ge \\frac12")
