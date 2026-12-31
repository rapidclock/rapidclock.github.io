"""Answer checks of Stage 11, Series and approximation."""

from __future__ import annotations

import cmath
import itertools
import math
import struct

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


# ----- 11.2 tests for convergence -----


def _zone(n):
    """The strength of ring n in the model of the zone plate."""
    return 200 / (200 + n)


def _sums_of(term, n):
    """The partial sums as a list, with the sum of the first k terms at place k."""
    out = [0.0]
    for k in range(1, n + 1):
        out.append(out[-1] + term(k))
    return out


def _eta(p):
    """1 - 1/2^p + 1/3^p - ... , by repeated means of neighbours."""
    s = _sums_of(lambda k: (-1) ** (k + 1) / k**p, 60)[20:]
    while len(s) > 1:
        s = [(x + y) / 2 for x, y in zip(s, s[1:])]
    return s[0]


@page(S + "tests-for-convergence/")
def _(a):
    ln, exp, sqrt, pi = math.log, math.exp, math.sqrt, math.pi
    home = [1.0]
    for n in range(1, 2001):
        home.append(home[-1] * (2 * n - 1) / (2 * n))
    a("problem, the chances", all(close(home[n], math.comb(2 * n, n) / 4**n, 1e-9) for n in (1, 5, 40)) and abs(home[2000] * sqrt(pi * 2000) - 1) < 1e-3, says="the chance is about 1/√(πn)")
    back = {}
    for name, u in (("corridor", home), ("hall", [h * h for h in home])):
        first = [0.0]
        for n in range(1, 51):
            first.append(u[n] - sum(first[k] * u[n - k] for k in range(1, n)))
        back[name] = [100 * sum(first[: k + 1]) for k in (1, 5, 50)]
    a("problem, the table", _all([(v, s) for v, s in zip(back["corridor"] + back["hall"], ("50.0", "75.4", "92.0", "25.0", "42.1", "58.3"))]), says="| 100 | 92.0 | 58.3 | 31.2 |")
    a("step 2, the factors", _all([(2**0.5, "1.41"), (2**-0.5, "0.71"), (ln(2), "0.69"), (ln(2) / pi, "0.22"), (0.516 / 1.516, "0.34")]) and rounds_to(_sum(lambda m: 1 / m, 2**12, 2**13 - 1), "0.69"), says="f = 0.516/1.516 = 0.34")
    a("step 3, the quotients", rounds_to((3e6 + 5) * 1e12 / (1e18 - 1e6 + 1), "3.00") and rounds_to(1e4 * math.sin(1e-4), "1.000") and rounds_to(2e8 * (1 - math.cos(1e-4)), "1.000"), says="goes to 3. The series converges")
    sq = lambda n: n * n / 2**n
    a("step 4, the ratios", _all([(sq(n + 1) / sq(n), s) for n, s in ((1, "2"), (2, "1.125"), (3, "0.889"), (4, "0.781"), (5, "0.72"))]) and _all([(sq(5), "0.78")]), says="The first factors are 2, 1.125, 0.889, 0.781, 0.72.")
    a("step 4, two warnings", 1.0e42 < 100**100 / math.factorial(100) < 1.1e42 and rounds_to(math.factorial(9) / 10**9, "0.00036") and all(math.factorial(n + 1) / 10 ** (n + 1) < math.factorial(n) / 10**n for n in range(1, 9)) and rounds_to(1 / exp(1), "0.37"), says="down to 0.00036")
    a("step 4, the tail", _all([(121 / 2048, "0.0591"), (0.5 * (12 / 11) ** 2, "0.595"), (0.0591 / 0.405, "0.146"), (6 - _sum(sq, 1, 10), "0.143")]) and close(_sum(sq, 1, 80), 6), says="In fact it is 0.143.")
    a("step 5, the lost share", _all([(100 / 101, "0.9901"), ((100 / 101) ** 2, "0.9803")]) and all(F((2 * n + 1) ** 1, 2 * n + 2) == F(math.comb(2 * n + 2, n + 1), 4 * math.comb(2 * n, n)) for n in range(1, 12)), says="At n = 100 the ratio of 1/n is 0.9901 and that of 1/n² is 0.9803.")
    slow, less = _sum(lambda n: 1 / (n * ln(n)), 2, 10**6), _sum(lambda n: 1 / (n * ln(n) ** 2), 2, 10**6)
    gap = slow - ln(ln(10**6 + 0.5))
    a("step 5, the border", _all([(slow, "3.42"), (less, "2.037"), (less + 1 / ln(10**6 + 0.5), "2.110")]) and 28.5 < exp(5 - gap) / ln(10) < 29.5 and 4316 < exp(10 - gap) / ln(10) < 4326, says="After a million terms the first sum is 3.42.")
    root = _sums_of(lambda k: (-1) ** (k + 1) / sqrt(k), 12)
    a("step 6, the middle", _all([(root[9], "0.767"), (root[10], "0.451"), ((root[9] + root[10]) / 2, "0.609"), (_eta(0.5), "0.605")]) and (0.5 / ((root[9] + root[10]) / 2 - _eta(0.5))) ** 2 > 10**4 and rounds_to(pi**2 / 6, "1.64"), says="Their mean is 0.609. The sum is 0.605.")
    signs = _sums_of(lambda k: (1, 1, -1, -1)[(k - 1) % 4] / k, 8)
    a("step 7, partial sums", _all([(signs[k], s) for k, s in zip(range(1, 9), ("1", "1.5", "1.17", "0.92", "1.12", "1.28", "1.14", "1.02"))]), says="The partial sums are 1, 1.5, 1.17, 0.92, 1.12, 1.28, 1.14, 1.02.")
    fall = lambda n: n**-1.3
    a("formula, the blocks", all(2**k * fall(2 ** (k + 1)) <= _sum(fall, 2**k, 2 ** (k + 1) - 1) <= 2**k * fall(2**k) for k in range(12)), says="\\text{block } k")
    b, w = [1, 1, -1, 1, -1, -1, 1, -1], [F(1, k) for k in range(1, 9)]
    run = [sum(b[: k + 1]) for k in range(8)]
    a("formula, by parts", sum(x * y for x, y in zip(b, w)) == run[7] * w[7] + sum(run[k] * (w[k] - w[k + 1]) for k in range(7)), says="B_n w_n")
    need = lambda n: 400 * n / 1.04**n
    fund = [260000.0]
    for n in range(1, 60):
        fund.append(fund[-1] * 1.04 - 400 * n)
    a("example 1", _all([(1 / 1.04, "0.9615"), (need(1), "385"), (need(10), "2702"), (need(25), "3751"), (need(100), "792"), (need(200), "31"), (_sum(need, 1, 100), "235052"), (_sum(need, 1, 3000), "260000"), (260000 - _sum(need, 1, 100), "24948"), (need(101), "769"), (102 / 101 / 1.04, "0.9711")]) and need(25) > need(24) and close(need(26), need(25)) and close(400 * 1.02 / 0.02**2, 1020000) and abs(769 / 0.0289 - 26600) < 50, says="The first hundred terms add up to 235,052")
    a("example 1, the fund", all(close(fund[k] - fund[k - 1], 10000, 1e-6) for k in range(1, 60)), says="Again it goes up by 10,000.")
    rings = _sums_of(lambda n: (-1) ** (n + 1) * _zone(n), 40001)
    whole = (rings[40000] + rings[40001]) / 2
    odd = sum(_zone(n) for n in range(1, 20, 2))
    a("example 2 (a), (b)", _all([(rings[1], "0.995"), (rings[2], "0.005"), (rings[10], "0.0237"), (rings[11], "0.9716"), ((rings[10] + rings[11]) / 2, "0.498"), (whole, "0.499"), (rings[1] / whole, "2.0"), ((rings[1] / whole) ** 2, "4"), (rings[2] / whole, "0.01"), ((rings[2] / whole) ** 2, "0.0001")]), says="The true value is 0.499.")
    a("example 2 (c), (d)", _all([(odd, "9.53"), (odd / whole, "19.1"), ((odd / whole) ** 2, "365"), (whole - rings[1], "-0.496"), ((whole - rings[1]) ** 2, "0.246"), (whole**2, "0.249"), (((whole - rings[1]) / whole) ** 2, "0.99")]), says="the brightness is 19.1² = 365 times as large")
    water = [500, 429, 375, 333, 300, 273]
    q = [v / u for u, v in zip(water, water[1:])]
    a("example 3, the ratios", [round(3000 / (n + 5)) for n in range(1, 7)] == water and _all([(v, s) for v, s in zip(q, ("0.858", "0.874", "0.888", "0.901", "0.910"))]) and _all([(sum(q) / 5, "0.886"), (500 * 0.886**5, "273")]) and abs(500 / 0.114 - 4390) < 5, says="The mean ratio is 0.886.")
    a("example 3, upside down", _all([(1 - v, s) for v, s in zip(q, ("0.142", "0.126", "0.112", "0.099", "0.090"))]) and _all([(1 / (1 - v), s) for v, s in zip(q, ("7.0", "7.9", "8.9", "10.1", "11.1"))]), says="| 1 divided by it | 7.0 | 7.9 | 8.9 | 10.1 | 11.1 |")
    came = lambda d: _sum(lambda n: 3000 / (n + 5), 1, d)
    a("example 3, the basin", came(19) < 4500 < came(20) and rounds_to(came(30), "5590") and abs(came(100) - 8860) < 5 and abs(came(365) - 12600) < 50 and abs(3000 * ln(2) - 2080) < 1, says="The basin ran over on day 20.")

    a(1, all(1 / (n * n + 3 * n) < 1 / n**2 for n in range(1, 50)) and rounds_to(1e8 / (1e8 + 1), "1.000") and rounds_to(10001 / 20007, "0.500") and _all([(1 / (1 - 0.5), "2"), (1 / (1 - 0.5**10), "1.001")]) and [n for n in range(1, 9) if 5 / (n + 1) >= 1] == [1, 2, 3, 4], says="(a), (d), (e) and (f) converge. (b) and (c) diverge.")
    a(2, _all([(100**1.01, "104.7"), (100**-1.01, "0.00955"), (1 / 15, "0.067")]) and all(1 / (n * n - 10) <= 2 / n**2 for n in range(5, 99)) and all(1 / (n * n - 10) > 1 / n**2 for n in range(4, 99)) and ln(3) > 1, says="(b) and (d) are proofs. (a) is true but not proved. (c) and (e) are false: (c) converges, (e) diverges.")
    dd = [F(105, 100) ** n / n for n in range(1, 40)]
    a(3, dd[19] == dd[20] == min(dd) and all(F(n, n + 2) == F(1, (n + 1) * (n + 2)) / F(1, n * (n + 1)) for n in range(1, 20)) and rounds_to(sqrt(1e6 / (1e6 + 1)) * 1e6 - 1e6, "-0.5"), says="A and C converge, B and D diverge. D is smallest at n = 20 and 21.")
    cube = lambda n: F(n * n, 3**n)
    s6 = float(sum(cube(n) for n in range(1, 7)))
    a(4, _all([(float(cube(n)), s) for n, s in enumerate(("0.3333", "0.4444", "0.3333", "0.1975", "0.1029", "0.0494", "0.0224"), 1)]) and close(0.3333 + 0.4444 + 0.3333 + 0.1975 + 0.1029 + 0.0494, 1.4608) and _all([((8 / 7) ** 2 / 3, "0.4354"), (0.0224 / 0.5646, "0.0397"), (s6 + float(cube(7)), "1.483"), (s6 + float(cube(7)) / 0.5646, "1.501")]) and F(4, 9) / F(8, 27) == F(3, 2), says="It converges, and the sum is between 1.483 and 1.501 (exactly 1.5).")
    eta3 = _sums_of(lambda n: (-1) ** (n + 1) / n**3, 2001)
    m1, m2 = (root[9] + root[10]) / 2, (root[10] + root[11]) / 2
    a(5, _all([(eta3[9], "0.9021"), (eta3[10], "0.9011"), ((eta3[9] + eta3[10]) / 2, "0.9016"), (eta3[2001], "0.9015"), (root[9], "0.7670"), (root[10], "0.4507"), (root[11], "0.7522"), (0.6089, "0.6089"), (m2, "0.6015"), ((m1 + m2) / 2, "0.6052"), (_eta(0.5), "0.6049")]) and rounds_to(0.6052 - 0.6049, "0.0003") and close(sqrt(10**6), 1000), says="(a) 9 terms, 0.902. (b) 999,999 terms, or 0.605 from three partial sums. (c) It diverges.")
    left = [sum(1 / x for x in range(10 ** (k - 1), 10**k) if "4" not in str(x)) for k in range(1, 5)]
    a(6, [sum(1 for x in range(10 ** (k - 1), 10**k) if "4" not in str(x)) for k in (1, 2, 3)] == [8, 72, 648] and _all([(left[0], "2.579"), (left[1], "1.910"), (8 / 9 * 0.9**99, "0.000026"), (1 / (8 / 9 * 0.9**99) / 1000, "38"), (8 / (1 - 0.9), "80")]) and sum(left) < 21.3, says="(a) 8, 72, and $$8 \\cdot 9^{k-1}$$. (b) 80, so the series converges. (c) 0.0026 per cent, one in 38,000.")
    a(7, _all([(_sum(lambda n: n**-1.5, 1, 58), "2.351"), (2.351 / 2.612, "0.900"), (2 / 0.2612, "7.657"), (7.657**2 - 0.5, "58"), (10 / 1.058, "9.45"), (9.45**10 / 1e9, "5.7"), (ln(10**6) + 0.577, "14.39"), (ln(10**9) + 0.577, "21.30"), (10.65 - 0.577, "10.073")]) and abs(exp(6.62) - 750) < 2 and abs(exp(10.073) - 23700) < 50 and rounds_to(_sum(lambda n: n**-1.5, 1, 10**5) + 2 / sqrt(10**5 + 0.5), "2.612"), says="(a) s > 1. (b) 58. (c) About 5.7 billion. (d) About 750, and about 23,700.")
    a(8, 2**21 == 2097152 and 2**12 == 4096 and _all([(ln(2**21), "14.556"), (ln(2**21) + 0.577, "15.13"), (48 * ln(2), "33.27"), (48 * ln(2) + 0.577, "33.85"), (2**48 / 1e14, "2.8"), (2**48 / 1e9 / 86400, "3.3"), (1 / 4096, "0.00024"), (15.40 - 15.13, "0.27"), (1.64493 - 1.64473, "0.0002")]) and rounds_to(pi**2 / 6, "1.64493"), says="(a) At n = 2,097,152. (b) About 15.13. (c) At n = 2.8 · 10¹⁴, with 33.85, after about three days. (d) At n = 4,096, and three digits are right.")
    prime = bytearray([1]) * (10**5 + 3)
    prime[0] = prime[1] = 0
    for i in range(2, 317):
        if prime[i]:
            prime[i * i :: i] = bytes(len(range(i * i, 10**5 + 3, i)))
    twins = _sum(lambda i: 1 / i + 1 / (i + 2) if prime[i] and prime[i + 2] else 0.0, 3, 10**5)
    a(9, _all([(ln(10**7), "16.118"), (2.64 / 16.118, "0.164"), (1.7384 + 0.164, "1.902"), (264 / ln(10), "115")]) and rounds_to(twins + 2.64 / ln(10**5), "1.90"), says="(a) It diverges. (b) It converges. (c) About 1.902. (d) Up to about 10¹¹⁵.")
    u, chain = 1.0, []
    for n in range(1, 9):
        u *= 0.75 * (2 * n - 1) / (2 * n)
        chain.append(u)
    a(10, _all([(v, s) for v, s in zip(chain, ("0.375", "0.2109", "0.1318", "0.0865", "0.0584", "0.0401", "0.0280", "0.0197"))]) and _all([(0.375 + 0.2109 + 0.1318 + 0.0865 + 0.0584 + 0.0401 + 0.0280 + 0.0197, "0.9504"), (0.75 * 0.0197, "0.0148"), (0.0148 / 0.25, "0.059"), (0.9504 + 0.059, "1.009"), (4 * 0.505 * 0.495, "0.9999")]) and close(_sum(lambda n: math.comb(2 * n, n) * (3 / 16) ** n, 1, 300), 1, 1e-6), says="(a) It converges, so the robot may be lost. (b) Between 0.950 and 1.010. (c) ½. (d) 99 of 100, on average 99 times.")
    a(11, close(10**9 / (3 * 10**9 + 100), 1 / 3, 1e-6) and _sum(lambda n: 1 / n if math.isqrt(n) ** 2 == n else 1 / n**2, 1, 10**4) < 2 * pi**2 / 6 and 1 / ln(10**100) < 0.005, says="(a) See above. (b) It diverges. (c) No: 1/(n ln n). (d) Yes, it is needed.")
    a(12, all(close(0.5**n / sqrt(0.5 ** (n - 1)), (1 / sqrt(2)) ** (n + 1)) for n in range(1, 30)) and rounds_to(0.5 / (1 - 0.7071), "1.707") and all(0.5**n / sqrt(0.5 ** (n - 1)) <= 2 * (sqrt(0.5 ** (n - 1)) - sqrt(0.5**n)) for n in range(1, 30)), says="(a) It goes to infinity. (b) The sum is at most $$2\\sqrt{r_0}$$. (c) $$\\left(\\tfrac{1}{\\sqrt2}\\right)^{n+1}$$, with the sum 1.707. (d) No.")
    four = _sums_of(lambda k: (1, 1, -1, -1)[(k - 1) % 4] / k, 40001)
    a(13, _all([(pi / 4, "0.7854"), (ln(2) / 2, "0.3466"), (pi / 4 + ln(2) / 2, "1.1320"), (four[40], "1.107"), (four[42], "1.155")]) and close(four[40001], pi / 4 + ln(2) / 2, 1e-4) and all(abs(sum(math.cos(k * t) for k in range(1, n + 1))) <= 1 / abs(math.sin(t / 2)) for t in (0.3, 1.0, 2.5, 4.0) for n in range(1, 60)), says="(a) See above. (b) Converges, diverges, converges. (c) π/4 + ½ ln 2 = 1.132. (d) For all θ that are not a multiple of 360°.")

    h1023 = _sum(lambda j: 1 / j, 1, 1023)
    a("paper, the blocks", all(2 ** (2 * j - 1) < 1 + sum(4 * i for i in range(1, 2**j + 1)) for j in range(1, 8)) and F(1, 128) == F(2 ** (2 * 5 - 1), 4 * 2 ** (2 * 5 + 4)), says="128 \\ln(6n)")
    a("paper, the lost 4", _all([(_sum(lambda j: 1 / j**2, 51, 200000), "0.0198"), (4 * 0.0198, "0.079"), (1 / 50, "0.020")]), says="As it stands, the step is false.")
    a("paper (a), (b)", _all([(h1023, "7.51"), (4 * 7.51, "30.0"), (4 / 30, "0.13"), (_sum(lambda j: 1 / j, 512, 1023), "0.694"), (4 * 0.694, "2.78"), (2.78 / 30, "0.09"), (2 / 2.612 / 10, "0.077"), (2 / 2.612 / 100, "0.0077")]), says="2.78/30 = 9 per cent")
    bound = lambda n: (1 + math.log2(n)) * 128 * ln(6 * n)
    a("paper (e)", _all([(math.log2(1000), "9.97"), (ln(6000), "8.70")]) and abs(bound(1000) - 12200) < 50 and bound(9500) > 2 * 9500 - 2 and bound(10200) < 2 * 10200 - 2, says="The bound beats 2n − 2 only from about n = 10,000 on.")


# ----- 11.3 power series -----


def _times(a, b, n):
    """The product of two power series, as lists with n terms."""
    return [sum(a[i] * b[k - i] for i in range(k + 1) if i < len(a) and k - i < len(b)) for k in range(n)]


def _recip(a, n):
    """The list of 1/A for a series A with a first number that is not 0."""
    out = []
    for k in range(n):
        out.append(((1 if k == 0 else 0) - sum((a[i] if i < len(a) else 0) * out[k - i] for i in range(1, k + 1))) / F(a[0]))
    return out


def _at(c, x):
    """The value of a list of coefficients at x."""
    v = 0
    for one in reversed(c):
        v = v * x + one
    return v


def _digits(p, q, n):
    """The first n digits of p/q behind the point."""
    return str(p * 10**n // q).zfill(n)


@page(S + "power-series/")
def _(a):
    ln, exp, sqrt, pi, fact = math.log, math.exp, math.sqrt, math.pi, math.factorial
    ones = [F(1)] * 40
    root = [F(1)]
    for k in range(39):
        root.append(root[-1] * (F(1, 2) - k) / (k + 1))
    log1 = [F(0)] + [F((-1) ** (k + 1), k) for k in range(1, 40)]
    a("problem, two fractions", _digits(100, 9899, 20) == "01010203050813213455" and _digits(10100, 970299, 16) == "0104091625364964", says="01\\,01\\,02\\,03\\,05\\,08\\,13\\,21\\,34\\,55")
    a("step 1", _digits(1, 99, 8) == "01010101" and _digits(1, 999, 9) == "001001001" and _digits(100, 9899, 24)[20:22] == "90", says="its 1 is carried over to the 89")
    a("step 2, the slow end", 680 < ln(0.001) / ln(0.99) < 700, says="At x = 0.99 you need about 700 terms for three digits.")
    a("step 3", _recip([F(2), F(-1)], 4) == [F(1, 2), F(1, 4), F(1, 8), F(1, 16)] and _recip([1, 0, 1], 7) == [1, 0, -1, 0, 1, 0, -1], says="\\frac12 + \\frac x4 + \\frac{x^2}{8} + \\frac{x^3}{16}")
    a("step 4", close(abs(complex(-2, 3)), sqrt(13)) and rounds_to(sqrt(13), "3.6") and abs((-2 + 3j) ** 2 + 4 * (-2 + 3j) + 13) < 1e-12, says="So R = 3.6.")
    squares = _times([0, 1, 1], _recip([1, -3, 3, -1], 9), 9)
    a("step 5, the squares", squares == [n * n for n in range(9)] and rounds_to(0.01 * 1.01, "0.0101") and close(0.99**3, 0.970299), says="At x = 0.01 the right side is 0.0101/0.970299.")
    a("step 5, the angle", _all([(0.2**3 / 3, "0.002667"), (0.2**5 / 5, "0.000064"), (0.2 - 0.002667 + 0.000064, "0.197397"), (math.atan(0.2), "0.197396")]), says="= 0.197397")
    fib = _times([0, 1], _recip([1, -1, -1], 12), 12)
    a("step 6, Fibonacci", fib == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89] and _all([((sqrt(5) - 1) / 2, "0.618"), (1 / 0.618, "1.618")]) and close(0.01 / 0.9899, 100 / 9899), says="At x = 0.01 this is 0.01/0.9899 = 100/9899.")
    a("step 6, the root", root[:5] == [1, F(1, 2), F(-1, 8), F(1, 16), F(-5, 128)] and _times(root, root, 12) == [1, 1] + [0] * 10, says="\\frac{5x^4}{128}")
    a("step 7", all(close(sum(x**k - x ** (k + 1) for k in range(n)), 1 - x**n) for x in (0.1, 0.5, 0.9) for n in (1, 4, 9)) and 0.5**10 < 0.001 < 0.999**1000, says="After n terms it is $$1 - x^n$$.")
    a("formula, the product", _times([2, 3, 5], [7, 11, 13], 3) == [14, 2 * 11 + 3 * 7, 2 * 13 + 3 * 11 + 5 * 7], says="a_0b_2 + a_1b_1 + a_2b_0")

    lean = [F(1), 0, 0]
    for n in range(3, 25):
        lean.append(-lean[n - 3] / F(n * (n - 1)))
    u_of = lambda u: _at([lean[3 * k] for k in range(5)], u)
    lo, hi = 7.0, 8.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if _at([float(lean[3 * k]) for k in range(8)], mid) > 0 else (lo, mid)
    a("example 1, the series", [lean[3 * k] for k in range(5)] == [1, F(-1, 6), F(1, 180), F(-1, 12960), F(1, 1710720)] and _all([(float(u_of(F(7))), "0.0805"), (float(u_of(F(8))), "-0.0149"), (float(u_of(F(78, 10))), "0.0035"), (float(u_of(F(784, 100))), "-0.0002"), (lo, "7.837"), (lo ** (1 / 3), "1.986")]), says="So u = 7.837, and t is its cube root, 1.986.")
    rod = lambda e, r, d: e * r * r / (4 * d * 9.81)
    a("example 1, the lengths", _all([(rod(2e11, 0.0005, 7850), "0.162"), (0.162 ** (1 / 3), "0.545"), (1.986 * 0.545, "1.08")]) and 48 < 1.986 * rod(1e10, 0.25, 900) ** (1 / 3) < 53 and close(8 ** (2 / 3), 4), says="= 1.08 metres")
    g = lambda x: 0.7 * x / (1 - 0.3 * x)
    p = [0] + [0.7 * 0.3 ** (n - 1) for n in range(1, 40)]
    a("example 2", close(_at(p, 0.9), g(0.9), 1e-9) and _all([(1 / 0.3, "3.33"), (0.63 / 0.73, "0.863"), (0.7 / 0.49, "1.43"), (0.49 * 0.27, "0.132"), (sum(n * v for n, v in enumerate(p)), "1.43")]) and close(_times(p, p, 5)[4], 0.1323), says="So the chance is 0.49 · 0.27 = 0.132.")
    watch = lambda h, n: 8000 * sum((-1) ** (k + 1) * (exp(h / 8000) - 1) ** k / k for k in range(1, n + 1))
    a("example 3, the watch", [round(watch(h, 6)) for h in (500, 1500, 3000, 4500, 5500, 8000)] == [500, 1500, 2997, 4403, 4932, -12320] and [round(watch(h, 8)) for h in (1500, 3000, 8000)] == [1500, 2999, -37768], says="At 8,000 metres it now shows −37,768.")
    x45 = exp(4500 / 8000) - 1
    a("example 3, the border", _all([(exp(1), "2.72"), (8000 * ln(2), "5545"), (x45, "0.755"), (x45**7 / 7, "0.020"), (1 - exp(-1), "0.632")]) and abs(8000 * sum((1 - exp(-1)) ** k / k for k in range(1, 16)) - 8000) < 1, says="that is a height of 8000 · ln 2 = 5,545 metres")
    a("example 3, the repair", _all([(0.5**3 / 3, "0.041667"), (0.5**5 / 5, "0.00625"), (0.5**7 / 7, "0.001116"), (2 * (0.5 + 0.041667 + 0.00625 + 0.001116), "1.09807"), (ln(3), "1.09861"), (8000 * 1.09807, "8785"), (8000 * ln(3), "8789")]), says="The watch would show 8,785 instead of 8,789 metres.")
    a("mistakes", rounds_to(ln(2), "0.69") and _times(_recip([1, -1], 6), _recip([1, -1], 6), 6) == [1, 2, 3, 4, 5, 6], says="ln 2 + x/2 − x²/8 + …")

    a(1, close(3.61 / 4, 0.9025) and close(9 / 4, 2.25) and all(1 / sqrt(k) > 1 / sqrt(k + 1) for k in range(1, 9)), says="(a) −3 < x < 3. (b) −1 ≤ x < 1. (c) −5 ≤ x ≤ 5. (d) −2 < x < 2. (e) all x. (f) only x = 0.")
    a(2, _recip([1, 5], 4) == [1, -5, 25, -125] and _recip([4, -1], 4) == [F(1, 4), F(1, 16), F(1, 64), F(1, 256)] and [3 * v for v in _recip([2, 0, 1], 7)] == [F(3, 2), 0, F(-3, 4), 0, F(3, 8), 0, F(-3, 16)] and _recip([1, -3, 3, -1], 4) == [1, 3, 6, 10] and _all([(1 / 0.729, "1.3717"), (sqrt(2), "1.41")]), says="(a) 1 − 5x + 25x² − 125x³, R = 0.2. (b) 1/4 + x/16 + x²/64 + x³/256, R = 4. (c) x² + x⁵ + x⁸ + x¹¹, R = 1. (d) 3/2 − 3x²/4 + 3x⁴/8 − 3x⁶/16, R = √2. (e) 1 + 3x + 6x² + 10x³, R = 1. (f) −x − x²/2 − x³/3 − x⁴/4, R = 1.")
    a(3, abs(1 + 1j * 1j) < 1e-12 and abs(_at([(-1.0) ** k / fact(k) for k in range(14)], 2.5) - exp(-2.5)) < 1e-3 and abs(_at([float(v) for v in log1[:16]], 1.5)) > 10, says="(a) 1, 2, ∞, 1. (b) C. (c) A. (d) The pole-like fall at −1 fixes the radius for both sides.")
    s = lambda f, n=200: _sum(f, 1, n)
    a(4, close(s(lambda n: n / 3**n), 3 / 4) and close(s(lambda n: 1 / (n * 2**n)), ln(2)) and close(s(lambda n: 2.0**n / fact(n), 60) + 1, exp(2)) and close(s(lambda n: n * n / 4**n), 20 / 27) and close(sum((-1) ** k / ((2 * k + 1) * 3**k) for k in range(60)), sqrt(3) * pi / 6) and _all([(exp(2), "7.389"), (sqrt(3) * pi / 6, "0.9069"), (20 / 27, "0.741"), (0.3333 + 0.2222 + 0.1111 + 0.0494 + 0.0206 + 0.0082, "0.745"), (1 - 0.1111 + 0.0222 - 0.0053 + 0.0014, "0.9072")]), says="(a) 3/4. (b) ln 2 = 0.693. (c) e² = 7.389. (d) 20/27 = 0.741. (e) √3 · π/6 = 0.907.")
    lists = [ones]
    for _ in range(3):
        lists.append(_times(lists[-1], ones, 6))
    a(5, [v[:4] for v in lists] == [[1, 1, 1, 1], [1, 2, 3, 4], [1, 3, 6, 10], [1, 4, 10, 20]] and _times([-v if k % 2 == 0 else v for k, v in enumerate(log1)], ones, 6) == [0] + [sum(F(1, j) for j in range(1, k + 1)) for k in range(1, 6)] and close(s(lambda n: _harm(n) / 2**n, 90), 2 * ln(2)) and _all([(2 * ln(2), "1.386"), (0.5 + 0.375 + 0.2292 + 0.1302 + 0.0714 + 0.0383, "1.344")]), says="(a) Running totals. (b) 1, 1, 1, 1; 1, 2, 3, 4; 1, 3, 6, 10; 1, 4, 10, 20, from Pascal's triangle. (c) The harmonic numbers. (d) 2 ln 2 = 1.386. (e) Multiplying by 1 − x. It gives the differences.")
    well = lambda u: -0.5772157 - ln(u) + sum((-1) ** (k + 1) * u**k / (k * fact(k)) for k in range(1, 25))
    us = [1e4 * 0.0002 / (4 * 0.005 * 86400 * d) for d in (1, 10, 100)]
    c = 0.01 / (4 * pi * 0.005)
    tail = lambda u: sum(exp(-u * exp(t)) * 0.001 for t in [0.0005 + 0.001 * i for i in range(9000)])
    a(6, close(tail(0.1), well(0.1), 1e-4) and _all([(well(0.1), "1.8229"), (-0.57722 + 2.30259 + 0.1 - 0.0025 + 0.00006, "1.82293"), (us[0], "0.001157"), (well(us[0]), "6.186"), (well(us[1]), "8.487"), (well(us[2]), "10.790"), (c, "0.1592"), (c * well(us[0]), "0.98"), (c * 6.1855, "0.984"), (c * 8.487, "1.351"), (c * 10.790, "1.717"), (c * ln(10), "0.366"), (well(1), "0.219"), (-0.5772 + 1 - 0.25 + 0.0556 - 0.0104 + 0.0017 - 0.0002, "0.219"), (well(0.01), "4.04")]), says="(a) u − u²/4 + u³/18 − …, R = ∞. (b) 1.8229, three terms. (c) 0.98, 1.35 and 1.72 metres. (d) ln u changes by the same amount for each factor of 10. It never stops by itself. (e) For u below about 0.01. At u = 1 it gives −0.58 instead of 0.22.")
    shows = _recip([1, -1, -1, -1], 11)
    a(7, shows == [1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274] and _recip([1, 0, -1, -1], 11) == [1, 0, 1, 1, 1, 2, 2, 3, 4, 5, 7] and _all([(274 / 149, "1.839"), (1 / 0.5437, "1.839")]) and abs(1 - 0.5437 - 0.5437**2 - 0.5437**3) < 1e-3 and math.comb(4, 2) == 6, says="(a) $$a_n = a_{n-1} + a_{n-2} + a_{n-3}$$. (b) 1/(1 − x − x² − x³). (c) 274. (d) 1.839 per minute. (e) Only 1 minute. 7 programmes.")
    r4 = lambda x, n=4: _at([float(v) for v in root[:n]], x)
    a(8, _all([(1 + 0.02 - 0.0002 + 0.000004, "1.019804"), (5 * 1.019804, "5.09902"), (sqrt(26), "5.0990195"), (24 / 1024, "0.0234375"), (1 - 0.0117188 - 0.0000687 - 0.0000008, "0.9882117"), (32 * 0.9882117, "31.62277"), (sqrt(1000), "31.6227766"), (1 + 1 / 49, "1.020408"), (1.4 * (1 + 0.0102041 - 0.0000521), "1.4142128"), (5.09902**2, "26.000005"), (1.4142128**2, "1.999998")]) and _all([(r4(1, n), t) for n, t in zip((1, 2, 3, 4, 5), ("1", "1.5", "1.375", "1.4375", "1.3984"))]) and abs(1.4142128 - sqrt(2)) < 1e-6, says="(a) 5.09902. (b) 31.62277. (c) 1, 1.5, 1.375, 1.4375, 1.3984: far too slow. (d) 1.414213. (e) Split off the square of a good guess.")
    flips = [math.comb(8, k) * 0.01**k * 0.99 ** (8 - k) for k in range(9)]
    a(9, _all([(0.98**8, "0.85076"), ((1 + 0.98**8) / 2, "0.92538"), (0.99**8, "0.92274"), (sum(flips[2::2]), "0.00264"), (28 * 0.01**2 * 0.99**6, "0.00264"), (0.98**1000 * 1e9, "2")]) and close(sum(flips[::2]), (1 + 0.98**8) / 2), says="(a) One factor for each bit. (b) The chance of an even number. (c) 0.0026. (d) Half of all cases pass, so the check says nothing. The same for the long block.")
    chain = [F((-1) ** k, fact(k) ** 2) for k in range(12)]
    swing = lambda u: _at([float(v) for v in chain], u)
    a(10, [abs(1 / chain[k]) for k in range(1, 6)] == [1, 4, 36, 576, 14400] and _all([(1 - 1.4 + 0.49 - 0.07622 + 0.00667 - 0.00037, "0.0201"), (1 - 1.45 + 0.52563 - 0.08468 + 0.00767 - 0.00045, "-0.0018"), (1.4 + 0.05 * 0.0201 / 0.0219, "1.446"), (2 * pi * sqrt(1 / 14.19), "1.67"), (2 * pi * sqrt(1 / 9.81), "2.01"), (1 / 1.446, "0.69")]) and swing(1.4455) > 0 > swing(1.4465), says="(a) $$\\sum (-1)^n \\tfrac{u^n}{(n!)^2}$$. (b) ∞. (c) 1.446. (d) 1.67 seconds against 2.01 seconds.")
    cubes = _times([0, 1, 4, 1], _recip([1, -4, 6, -4, 1], 9), 9)
    blocks = [_digits(1, 998001, 3000)[3 * k : 3 * k + 3] for k in range(1000)]
    a(11, cubes == [n**3 for n in range(9)] and 1000**2 + 4 * 1000 + 1 == 1004001 and _digits(1004001000, 996005996001, 12) == "001008027064" and 999**2 == 998001 and set(f"{k:03d}" for k in range(1000)) - set(blocks) == {"998"} and _digits(1, 98, 14) == "01020408163265" and _digits(1, 998, 30) == "001002004008016032064128256513", says="(a) 1004001000/996005996001. (b) It is 1/999², which carries 1, 2, 3, … The 998 is missing, because of the carry. (c) Powers of 2, right up to 32. 1/998 is right up to 256. (d) No, R = 0.")
    hands = [1]
    for n in range(1, 7):
        hands.append(sum(hands[i] * hands[n - 1 - i] for i in range(n)))
    four = [root[k] * (-4) ** k for k in range(7)]
    a(12, hands[:6] == [1, 1, 2, 5, 14, 42] and four == [1, -2, -2, -4, -10, -28, -84] and [-v / 2 for v in four[1:]] == hands[:6] and 1 * 14 + 1 * 5 + 2 * 2 + 5 * 1 + 14 * 1 == 42, says="(a) 1, 2, 5. (b) As shown. (c) $$C = \\tfrac{1 - \\sqrt{1-4x}}{2x}$$. (d) 1, 1, 2, 5, 14, 42. Ten people: 42. (e) Nearly 4.")
    near = 0.9999
    a(13, abs(math.atan(near) - pi / 4) < 1e-4 and rounds_to(pi / 4, "0.785") and rounds_to(sum((-1) ** k / (2 * k + 1) for k in range(6)), "0.744") and rounds_to(sum((-1) ** k / (2 * k + 1) for k in range(7)), "0.821") and close((1 - 0.9) * sum((1 if k % 2 == 0 else 0) * 0.9**k for k in range(600)), 1 / 1.9), says="(a) to (c) as shown. (d) π/4 and ln 2. (e) f(x) = 1/(1 + x) goes to ½, but the series has no sum. No contradiction: the reverse was never claimed.")

    town = [86, 150, 363, 238, 109, 54]
    z = sum(k * n for k, n in enumerate(town)) / 1000
    q = [k * n / 1000 / z for k, n in enumerate(town)][1:]
    second = sum(k * (k - 1) * n for k, n in enumerate(town)) / 1000
    a("paper (a), (b)", sum(town) == 1000 and close(z, 2.296) and close(second, 4.542) and _all([(4.542 / 2.296, "1.978"), (1 + 1.978, "2.98")]) and _all([(v, t) for v, t in zip(q, ("0.0653", "0.3162", "0.3110", "0.1899", "0.1176"))]), says="So 4.542/2.296 = 1.978.")
    u, walk = 0.0, [0.0]
    for _ in range(9):
        u = _at(q, u)
        walk.append(u)
    share = 1 - _at([n / 1000 for n in town], u)
    a("paper (c)", _all([(v, t) for v, t in zip(walk, ("0", "0.0653", "0.0874", "0.0955", "0.0985", "0.0997", "0.1001", "0.1003", "0.1004", "0.1004"))]) and _all([(0.086 + 0.0151 + 0.0037 + 0.0002, "0.1050"), (0.15 * 0.1004, "0.0151"), (0.363 * 0.1004**2, "0.0037"), (0.238 * 0.1004**3, "0.0002"), (share, "0.895")]), says="So u = 0.1004.")
    a("paper (d)", _all([(0.150 * 0.0653, "0.0098"), (0.150 * 0.0653 * 0.3162, "0.0031"), (0.363 * 0.0653**2, "0.0015")]) and close(0.0031 + 0.0015, 0.0046), says="Three: 0.0031 + 0.0015 = 0.0046.")

    def reached(t):
        v = 0.0
        for _ in range(3000):
            v = _at(q, 1 - t + t * v)
        return 1 - _at([n / 1000 for n in town], 1 - t + t * v)

    a("paper (e)", _all([(1 / 1.978, "0.506"), (reached(0.6), "0.40"), (reached(0.8), "0.77"), (reached(1), "0.895")]) and reached(0.5) < 1e-6 and reached(0.4) < 1e-6, says="So the border is t = 1/1.978 = 0.506.")
    a("paper (f)", [-v * (-1) ** k for k, v in enumerate(root[1:5], 1)] == [F(1, 2), F(1, 8), F(1, 16), F(5, 128)] and close(float(sum(-v * (-1) ** k for k, v in enumerate(root[1:], 1))), 1, 0.1), says="Take the chances ½, ⅛, 1/16, 5/128, …")


# ----- 11.4 taylor polynomials -----


@page(S + "taylor-polynomials/")
def _(a):
    ln, exp, sqrt, pi, sin, cos, tan, fact = math.log, math.exp, math.sqrt, math.pi, math.sin, math.cos, math.tan, math.factorial
    e_x = [F(1, fact(k)) for k in range(14)]
    sine = [F(0) if k % 2 == 0 else F((-1) ** (k // 2), fact(k)) for k in range(14)]
    cosine = [F(0) if k % 2 else F((-1) ** (k // 2), fact(k)) for k in range(14)]

    def way(t, n):
        return ([0, 30 * t, 30 * t, 30 * t - 1.8 * t**3][n], [0, 0, 9 * t * t, 9 * t * t][n])

    def off(t, n):
        x, y = way(t, n)
        return math.hypot(x - 50 * sin(0.6 * t), y - 50 * (1 - cos(0.6 * t)))

    table = {0.2: ("6.00", "0.36", "0.014", "0.0004"), 2: ("56", "35", "14", "4"), 5: ("100", "174", "190", "150")}
    a("problem, the misses", all(rounds_to(off(t, n), v) for t, row in table.items() for n, v in enumerate(row)) and 15 < off(0.2, 0) / off(0.2, 1) < 25 and 24 < off(0.2, 1) / off(0.2, 2) < 26 and 30 < off(0.2, 2) / off(0.2, 3) < 36, says="| Dee: + its change | 0.0004 | 4 | 150 |")
    a("step 2, the root", _all([(10 + 0.05 * 4 - 0.000125 * 16, "10.198"), (sqrt(104), "10.198039")]) and close(-0.25 * 100**-1.5, -0.00025), says="True: 10.198039.")
    rows = {0.4: ("0.92106", "0.0789", "0.001061"), 0.2: ("0.98007", "0.0199", "0.0000666"), 0.1: ("0.99500", "0.0050", "0.0000042")}
    a("step 3, the misses", all(_all([(cos(h), r[0]), (1 - cos(h), r[1]), (cos(h) - 1 + h * h / 2, r[2])]) for h, r in rows.items()) and close(0.5 * 18 * 0.04, 0.36), says="| 0.2 | 0.98007 | 0.0199 | 0.0000666 |")
    a("step 4", rounds_to(50 / 30, "1.7"), says="In 50/30 = 1.7 seconds")
    sec = _recip(cosine, 8)
    a("step 5", _times(e_x, cosine, 4) == [1, 1, 0, F(-1, 3)] and sec[:5] == [1, 0, F(1, 2), 0, F(5, 24)] and abs(exp(-0.09) - (1 - 0.09 + 0.09**2 / 2)) < 0.09**3, says="= 1 + x²/2 + 5x⁴/24")
    a("step 6", rounds_to((0.01 - sin(0.01)) / 0.01**3, "0.1667"), says="the limit is 1/6")
    a("step 7", _all([(0.01 * sqrt(2) / 0.1, "0.14"), (0.01 * sqrt(6) / 0.01, "2.4"), (0.01 * sqrt(20) / 0.001, "45")]) and close(30 * 0.36, 10.8), says="its true value is 10.8")

    d = 1500 - sqrt(1500**2 - 75**2)
    a("example 1", _all([(75**2 / 3000, "1.875"), (75**4 / (8 * 1500**3), "0.00117"), (75**6 / (16 * 1500**5), "0.0000015"), (d, "1.876173"), (1.17 / 4, "0.29"), (2 * 1.17 / 4, "0.59"), (0.55 / 4, "0.14"), (50**4 / (8 * 2000**3) * 1000, "0.098"), (0.098 / 4 * 2, "0.05")]) and 75**4 == 31640625 and 8 * 1500**3 == 27000000000 and 50**4 == 6250000 and 8 * 2000**3 == 64000000000, says="1,500 − √(2,250,000 − 5,625) = 1.876173 mm")
    b = 30 / 340
    a("example 2", _all([(b, "0.0882"), (600 / 0.911765, "658.06"), (600 * 1.08824, "652.94"), (600 / (1 - b) - 600 * (1 + b), "5.1"), (600 * 0.00779, "4.7"), (sqrt(0.003), "0.0548"), (0.0548 * 340, "18.6"), (18.6 * 3.6, "67")]) and abs(sqrt(1.01 / 0.99) - (1 + 0.01 + 0.00005)) < 1e-6, says="600 · 0.00779 = 4.7 hertz")
    a("example 3", _all([(40 / 35 + 40 / 15, "3.81"), ((40 / 35 + 40 / 15 - 3.2) * 60, "37"), (3.2 * 1.16, "3.71"), (3.2 * (1.16 + 0.4**4), "3.79"), (1.6 * 0.6, "0.96"), (1.6 * 1.4, "2.24")]), says="= 1.14 + 2.67 = 3.81 hours")
    a("mistakes", _times([0, 1, 1], [0, 1, 1], 5) == [0, 0, 1, 2, 1], says="1 + x + 2x² + 2x³ + x⁴")

    a(1, _all([(2 + 0.1 - 0.0025 + 0.000125, "2.097625"), (sqrt(4.4), "2.097618")]) and all(close(4 + 10 * h + 6 * h * h + h**3, (2 + h) ** 3 - 2 * (2 + h)) for h in (-1.5, 0.3, 4)) and [F(1), F(2), F(4, 2), F(8, 6)] == [2**k * e_x[k] for k in range(4)], says="(a) 1 + 2h + 2h² + 4h³/3. (b) 1 − h + h² − h³. (c) 2 + h/4 − h²/64 + h³/512. (d) 1 − h²/2. (e) 4 + 10h + 6h² + h³, exact.")
    p3 = lambda h: 5 - 2 * h + 2 * h * h - h**3
    a(2, _all([(p3(0.1), "4.819"), (p3(-0.2), "5.488"), (-2 + 0.4 - 0.03, "-1.63"), (p3(2), "1")]) and 16 - 24 < 0 and close(-2 + 4 * 0.5 - 3 * 0.25, -0.75), says="(a) 5 − 2h + 2h² − h³. (b) 4.819 and 5.488. (c) −1.63. (d) Nothing. (e) $$P_2$$ says yes, $$P_3$$ says no. You do not know enough.")
    a(3, sin(-1.6) < 0 < sin(1.6) and cos(0.9) > 0 > -sin(0.9), says="(a) B 0, D 1, A 2, C 3. (b) f′ > 0, f″ < 0. (c) −1.6 with f″ > 0, 0 with f″ = 0, 1.6 with f″ < 0. (d) R.")
    tangent = _times(sine, sec, 8)
    inner = [0, 0, F(-1, 2), 0, F(1, 24)]
    a(4, _times([0, 0, 1], e_x, 5) == [0, 0, 1, 1, F(1, 2)] and _recip([1, 1, 1], 4) == [1, -1, 0, 1] and [u - v / 2 for u, v in zip(inner, _times(inner, inner, 5))] == [0, 0, F(-1, 2), 0, F(-1, 12)] and tangent[:6] == [0, 1, 0, F(1, 3), 0, F(2, 15)] and _all([(0.3 + 0.009 + 0.000324, "0.309324"), (tan(0.3), "0.309336"), (2 * 0.3**5 / 15, "0.000324")]), says="(a) x² + x³ + x⁴/2. (b) 1 − x + x³. (c) −x²/2 − x⁴/12. (d) x + x³/3 + 2x⁵/15.")
    x = 0.01
    a(5, abs((exp(x) - 1 - x) / x**2 - 0.5) < 0.01 and abs((x - math.atan(x)) / x**3 - 1 / 3) < 1e-3 and abs((tan(x) - sin(x)) / x**3 - 0.5) < 1e-3 and abs((exp(x) + exp(-x) - 2) / (1 - cos(x)) - 2) < 1e-3 and close(cosine[4] - F(1, 8), F(-1, 12)) and _all([(cos(0.5), "0.877583"), (exp(-0.125), "0.882497"), (-0.004914 / 0.0625, "-0.0786")]), says="(a) ½. (b) ⅓. (c) ½. (d) 2. (e) −1/12.")
    cost = lambda t: 60 / t + 2.4 * t
    a(6, close(cost(5), 24) and close(cost(6), 24.4) and close(cost(4), 24.6) and close(cost(3), 27.2) and _all([(24 + 0.48 - 0.096, "24.38"), (24 + 0.48 + 0.096, "24.58"), (-60 / 16 + 2.4, "-1.35"), ((27.2 - 24.6) / 24.6 * 100, "11"), (24.6 + 1.35, "25.95")]), says="(a) 5 days, 24 euros. (b) 24 + 12x² − 12x³. (c) 24.40 and 24.60. (d) 2 per cent and 0.5 per cent. (e) No. At the edge the first order counts.")
    high = lambda t, k: (1 + k) * cos(t) + t * sin(t)
    a(7, abs((high(0.01, 0.3) - 1.3) / 0.0001 - 0.35) < 1e-3 and high(0.3, 0.9) > 1.9 and high(0.3, 1) < 2 and high(0.3, 1.1) < 2.1 and _all([(high(0.5, 1), "1.994878"), (2 - 0.0625 / 12, "1.994792")]) and F(2, 24) - F(1, 6) == F(-1, 12), says="(a) R + b + ½(R − b)θ². (b) b < R. (c) −Rθ⁴/12: it falls. (d) Just under 30 centimetres. With a person it is never stable.")
    w = 2 * pi / 365
    gain = lambda t: 4 * (1 - cos(w * t))
    a(8, _all([(w, "0.017214"), (2 * w * w, "0.0005927"), (0.0005927 * 3600, "2.13"), (3600 * gain(3), "19"), (3600 * 2 * w * w * 7**2, "105"), (3600 * 2 * w * w * 14**2, "418"), (418 / 60, "7.0"), (4 * w, "0.06886"), (0.06886 * 3600, "248"), (248 / 60, "4.1"), (418 / 248, "1.7"), (2.134 * 900 / 60, "32.0"), (60 * gain(30), "31.3"), (2 * (w * 91) ** 2, "4.91"), (gain(91), "3.98"), (4 * (w * 30) ** 4 / 24, "0.0119")]), says="(a) 2.13 t² seconds. (b) 19 seconds, 1.7 minutes, 7 minutes. (c) 4.1 minutes a day, so 1.7 days. (d) 32.0 against 31.3 minutes, and 4.91 against 3.98 hours.")
    dim = _times(_times(cosine, cosine, 5), _times(cosine, cosine, 5), 5)
    t1, t3 = pi / 18, pi / 6
    a(9, dim == [1, 0, -2, 0, F(5, 3)] and _all([(1 - 2 * t1**2, "0.9391"), (1 - 2 * t1**2 + 5 * t1**4 / 3, "0.9406"), (cos(t1) ** 4, "0.9406"), (1 - 2 * t3**2, "0.452"), (1 - 2 * t3**2 + 5 * t3**4 / 3, "0.577"), (0.006**0.25, "0.278"), (math.degrees(0.278), "16"), (1 + 2 * t3**2, "1.548"), (0.5625 * 1.548, "0.871"), (cos(0.27925) ** 4, "0.8538"), (1 - 2 * 0.27925**2, "0.8440")]) and close(cos(t3) ** 4, 0.5625), says="(a) 1 − 2θ² + 5θ⁴/3. (b) 0.939, 0.941, 0.941 and 0.452, 0.577, 0.5625. (c) About 16°. (d) 13 per cent.")
    a(10, _all([((exp(0.6) + exp(-0.6)) / 2, "1.185"), (1 + 0.02 * 9, "1.18"), (1 + 0.02 * 4.5, "1.09"), (ln(1.18) / 0.2, "0.83")]), says="(a) The average of s². (b) 18 per cent, exactly 18.5. (c) 9 per cent. (d) 0.83 degrees. (e) f(m) + ½f″(m) · average of (X − m)². Larger if f″ > 0.")
    h = 0.1
    a(11, _all([((exp(h) - 1) / h, "1.0517"), ((exp(h) - exp(-h)) / (2 * h), "1.00167"), ((-1.5 + 2 * exp(h) - 0.5 * exp(2 * h)) / h, "0.99640"), (2 * exp(0.1), "2.2103418"), (exp(0.2) / 2, "0.6107014"), ((-1.5 + 2.2103418 - 0.6107014) / 0.1, "0.99640")]) and F(-3, 2) + 2 - F(1, 2) == 0 and 2 - 2 * F(1, 2) == 1 and F(2, 6) - F(4, 6) == F(-1, 3), says="(a) ½h f″. (b) ⅙h²f‴. (c) A = −3/2, B = 2, C = −½, miss −⅓h²f‴. (d) 1.0517, 1.00167, 0.99640.")
    a(12, _all([(exp(-1), "0.368"), (exp(-4), "0.018"), (exp(-1 / 0.09), "0.000015"), (exp(-25), "0.000000000014")]) and 1e-44 < exp(-100) < 1e-43 and exp(-100) * 1e10 < 1e-33, says="(a) 0.37, 0.018, 0.000015, and then practically nothing. (b), (c) As shown. (d) All 0, R = ∞, sum 0. (e) No: f is not the sum of a power series.")
    a(13, fact(9) // 6 == 60480 and fact(8) == 40320 and fact(100) // fact(98) == 9900 and _times([0, 0, 1], e_x, 4)[3] * 6 == 6, says="(a) As shown. (b) −60,480 and 0. (c) 40,320 and 0. (d) 9,900.")

    a("paper (a)", close(0.5 * 5 * 0.04, 0.1) and close(0.5 * 0.05 * 1, 0.025), says="½ · 5 · 0.04 = 0.1, and ½ · 0.05 · 1 = 0.025")
    a("paper (c) to (e)", (0 + 0 - 2) ** 2 == 4 and 0.5 * 2 * 9 == 9 and all(close((p + q) ** 2, p * p + 2 * p * q + q * q) for p, q in ((-1, -1), (0.3, 2))) and rounds_to(2578**2 / 1e6, "6.6"), says="With h = k = −1 it is 2, and that is the whole difference.")


# ----- 11.5 the series everyone uses -----


def _seven(v):
    """v as a 32-bit number, which has about seven digits."""
    return struct.unpack("f", struct.pack("f", v))[0]


def _newton(a, n):
    """The first n coefficients of (1 + x) to the power a."""
    c = [F(1)]
    for k in range(n - 1):
        c.append(c[-1] * (F(a) - k) / (k + 1))
    return c


@page(S + "the-series-everyone-uses/")
def _(a):
    ln, exp, sqrt, pi, sin, cos, fact = math.log, math.exp, math.sqrt, math.pi, math.sin, math.cos, math.factorial
    ex = lambda x, n: sum(x**k / fact(k) for k in range(n))
    a("problem, the napkin", _all([(0.6 * (1 - 0.06 * (1 - 0.018)), "0.564648"), (sin(0.6), "0.564642"), (1 - 0.1 + 0.005 - 0.000167, "0.904833"), (exp(-0.1), "0.904837"), (1 + 0.05 - 0.00125 + 0.0000625, "1.048813"), (sqrt(1.1), "1.048809"), (0.2 - 0.02 + 0.002667 - 0.0004, "0.182267"), (ln(1.2), "0.182322")]), says="| ln 1.2 | 0.2 − 0.02 + 0.002667 − 0.0004 | 0.182267 | 0.182322 |")

    def chip(x, terms=80):
        s = t = 1.0
        for k in range(1, terms):
            t = _seven(_seven(t * x) / k)
            s = _seven(s + t)
        return s

    a("problem, the crackle", _all([(chip(-12.0), "-0.0009"), (exp(-12), "0.0000061")]), says="The true value is 0.0000061.")
    a("step 3, the rows", _newton(3, 6) == [1, 3, 3, 1, 0, 0] and _newton(-1, 5) == [1, -1, 1, -1, 1] and _newton(-2, 5) == [1, -2, 3, -4, 5] and _newton(F(1, 2), 5) == [1, F(1, 2), F(-1, 8), F(1, 16), F(-5, 128)] and _newton(F(-1, 2), 5) == [1, F(-1, 2), F(3, 8), F(-5, 16), F(35, 128)], says="| −½ | 1, −½, ⅜, −5/16, 35/128, … |")
    a("step 3, the law", all(close(float((k + 1) * c[k + 1] + k * c[k]), float(F(1, 3) * c[k])) for c in [_newton(F(1, 3), 9)] for k in range(8)), says="$$(k+1)c_{k+1} + k\\,c_k = a\\,c_k$$")
    a("step 5", _all([(100**3 / 6, "166667"), (100**5 / 120, "83333333"), (10 * ln(2), "6.931472"), (0.024 - 0.024**2 / 2 + 0.024**3 / 3, "0.023717"), (ln(1000), "6.907755"), (ln(2) / 2, "0.35")]) and close(1024 / 1.024, 1000), says="= 6.931472 − 0.023717 = 6.907755")
    a("step 6", rounds_to((sqrt(25 + 0.09) - 5) * 1000, "9") and _newton(F(-1, 2), 3)[2] == F(3, 8), says="which is 9 millimetres")
    a("step 7", _all([(1 - 0.5 + 1 / 8 - 1 / 48 + 1 / 384, "0.607"), (exp(-0.5), "0.6065")]), says="$$e^{-1/2}$$ = 0.6065")

    q, e = pi / 2, pi / 4
    sizes = [("1.5708", "0.7854"), ("0.6460", "0.0807"), ("0.0797", "0.00249"), ("0.00468", "0.0000366"), ("0.000160", "0.0000003")]
    a("example 1, the terms", all(_all([(q ** (2 * k + 1) / fact(2 * k + 1), u), (e ** (2 * k + 1) / fact(2 * k + 1), v)]) for k, (u, v) in enumerate(sizes)) and rounds_to(q**11 / fact(11), "0.0000036") and rounds_to(0.5 / 32768, "0.000015") and 44100 * 9 == 396900, says="396,900 multiplications a second")
    x = math.radians(40)
    a("example 1, by hand", _all([(x, "0.698132"), (x * x, "0.487388"), (1 - 0.487388 / 42, "0.988396"), (0.487388 / 20 * 0.988396, "0.024087"), (0.487388 / 6 * 0.975913, "0.079275"), (0.698132 * 0.920725, "0.642788"), (sin(x), "0.642788")]), says="times x: 0.642788")
    s = ln(2) / 12
    a("example 2 (a), (b)", _all([(s, "0.0577623"), (s * s / 2, "0.0016682"), (s**3 / 6, "0.0000321"), (1 + 0.0577623 + 0.0016682 + 0.0000321 + 0.0000005, "1.0594631"), (2 ** (1 / 12), "1.0594631"), (7 * s, "0.404336"), (ex(7 * s, 7), "1.498307"), (1 + 0.404336 + 0.081744 + 0.011017 + 0.001114 + 0.000090 + 0.000006, "1.498307"), ((1.5 / 1.498307 - 1) * 100, "0.11")]), says="= 1.498307")
    t = 3 / 44100
    a("example 2 (c)", _all([(t, "0.000068"), (t * t / 2, "0.0000000023"), (1 - (1 - t) ** 44100 / exp(-3), "0.0001"), (44100 * t**3 / 6, "0.000000002")]), says="9/(2 · 44,100) = 0.0001")
    d = ln(10) / 20
    a("example 2 (d), (e)", _all([(d, "0.1151293"), (1 + 0.1151293 + 0.0066274 + 0.0002543 + 0.0000073, "1.1220183"), (10**0.05, "1.1220185"), (ln(2) / 0.1151293, "6.02"), (10 / 288, "0.034722"), (1 + 0.017361 - 0.000151 + 0.000003, "1.017213"), (sqrt(298 / 288), "1.017213"), ((2 ** (1 / 12) - 1) * 100, "5.95")]), says="1 + 0.017361 − 0.000151 + 0.000003 = 1.017213")
    r = -12 + 17 * ln(2)
    a("example 3", _all([(12**12 / fact(12), "18614"), (r, "-0.216498"), (1 - 0.216498 + 0.023436 - 0.001691 + 0.000092, "0.805339"), (0.805339 / 131072, "0.00000614425"), (exp(-12), "0.00000614421"), (chip(-8.0), "0.000349"), (exp(-8), "0.000335")]) and 12**11 * 12 == 12**12 and 2**17 == 131072 and 9 < math.log10(18614 / 6.14e-6) < 10, says="Divided by 131,072 this gives 0.00000614425.")

    third = _newton(F(1, 3), 5)
    a(1, third[:4] == [1, F(1, 3), F(-1, 9), F(5, 81)] and [2**k * v for k, v in enumerate(_newton(-2, 4))] == [1, -4, 12, -32] and F(27, 6) == F(9, 2) and F(243, 120) == F(81, 40) and F(2187, 5040) == F(243, 560) and rounds_to(1 + 0.110333 - 0.012173 + 0.002239, "1.100399") and close(1.1**3, 1.331), says="(a) 1 − 2x + 2x² − 4x³/3, all x. (b) 3x − 9x³/2 + 81x⁵/40 − 243x⁷/560, all x. (c) 1 − 4x + 12x² − 32x³, inside ½. (d) 1 + x/3 − x²/9 + 5x³/81, inside 1. (e) −x² − x⁴/2 − x⁶/3 − x⁸/4, inside 1.")
    half = _newton(F(-1, 2), 40)
    a(2, close(sum((-1) ** k * pi ** (2 * k) / fact(2 * k) for k in range(20)), -1) and [half[k] * F(-1, 2) ** k for k in range(4)] == [1, F(1, 4), F(3, 32), F(5, 128)] and abs(float(sum(half[k] * F(-1, 2) ** k for k in range(40))) - sqrt(2)) < 1e-6 and _all([(ln(1.5), "0.405465"), (sin(3), "0.1411"), (1 + 0.25 + 0.09375 + 0.03906, "1.3828")]), says="(a) −1. (b) ln 1.5. (c) √2. (d) sin 3. (e) 2.")
    a(3, _all([(0.25 / 6 * 0.9875, "0.041146"), (0.5 * 0.958854, "0.479427"), (0.25 / 12 * 0.991667, "0.020660"), (0.125 * 0.979340, "0.122418"), (0.5**7 / 5040, "0.0000016"), (0.5**8 / 40320, "0.0000001"), (0.479427**2, "0.229850"), (0.877582**2, "0.770150")]) and abs(sin(0.5) - 0.479427) < 2e-6 and abs(cos(0.5) - 0.877582) < 1e-6, says="(a) 0.479427 and 0.877582. (b) 0.0000016 and 0.0000001. (c) It fits. (d) The law holds for every x.")
    y = 100 - 32 * pi
    a(4, _all([(7 - 10 * 0.6931472, "0.068528"), (ex(0.068528, 5), "1.070931"), (1.070931 * 1024, "1096.633"), (exp(7), "1096.633"), (y, "-0.530965"), (-0.530965 + 0.024949 - 0.000352 + 0.000002, "-0.506366"), (sin(100), "-0.506366"), (1 - 0.066667 - 0.004444 - 0.000494 - 0.000066, "0.928329"), (5 * 0.928329, "4.64165"), (100 ** (1 / 3), "4.64159"), (ln(0.8), "-0.2231436"), (3 * ln(2), "2.0794415"), (-0.2231436 - 2.0794415, "-2.3025851"), (ln(0.1), "-2.3025851")]) and close(0.1**3, 1.024 / 1024), says="(a) 1,096.633, with x = 0.0685. (b) −0.50637, with x = −0.531. (c) 4.6416, with x = −0.2. (d) −2.302585, with x = −0.2.")
    a(5, [F(3) ** k / fact(k) for k in range(5)] == [1, 3, F(9, 2), F(9, 2), F(27, 8)] and rounds_to(3 - 4.5 + 2.025 - 0.434 + 0.054 - 0.004, "0.141") and 85 < 4.5 / exp(-3) < 95 and 31 < 4.5 / sin(3) < 33 and all(0.8 * k / (k + 1) < 0.8 for k in range(1, 50)), says="(a) A is $$e^3$$, B is ln 1.8, C is sin 3. (b) 1/(1 − 0.8). (c) $$e^{-3}$$.")
    need = lambda p: ln(2) / ln(1 + p / 100)
    a(6, _all([(100 * ln(2) / 200, "0.3466"), (2.685 / 0.3466, "7.7"), (0.685 / 0.3466, "2.0"), (need(2), "35.00"), (need(8), "9.006"), (need(20), "3.80"), (76.2 / 20, "3.81"), (69.3 - 0.3466 * 8, "66.5"), (66.5 / 8, "8.3"), (0.92**8.3, "0.5005")]), says="(a) (ln 2/r)(1 + r/2). (b) 69.3 + 0.35 p. (c) 7.7 and 2.0 per cent. (d) 35.0, 9.0 and 3.8 years. (e) 66.5, so 8.3 years.")
    u = 0.2 - 0.002666667 + 0.000064 - 0.000001829 + 0.000000057
    a(7, _all([(u, "0.197395561"), (1 / 239, "0.004184100"), (1 / 239**3 / 3, "0.000000024"), (16 * 0.197395561, "3.158328976"), (4 * 0.004184076, "0.016736304"), (3.158328976 - 0.016736304, "3.141592672"), (pi, "3.141592654"), (100 / math.log10(25), "71.5"), (0.2**11 / 11, "0.0000000019"), (16 * 0.2**11 / 11, "0.00000003")]) and abs(16 * math.atan(0.2) - 4 * math.atan(1 / 239) - pi) < 1e-12 and 16 * 0.2 * 25.0**-71 / 143 < 1e-100 < 16 * 0.2 * 25.0**-70 / 141, says="(a) 0.197395561. (b) 0.004184076. (c) 3.14159267, seven digits. (d) About 50 million. (e) About 71.")
    kk = sin(math.radians(40)) ** 2
    g, h = 1.0, cos(math.radians(40))
    for _i in range(6):
        g, h = (g + h) / 2, sqrt(g * h)
    a(8, _all([(math.radians(80), "1.39626"), (1.39626**2, "1.94954"), (1 + 1.94954 / 16, "1.1218"), (kk, "0.41318"), (kk**2, "0.17071"), (kk / 4, "0.10329"), (9 * kk**2 / 64, "0.02401"), (1 + 0.10329 + 0.02401, "1.1273"), (1 / g, "1.1375"), (25 * kk**3 / 256, "0.0069"), (1225 * kk**4 / 16384, "0.0022"), ((63 / 256) ** 2 * kk**5, "0.0007"), (1.1273 + 0.0069 + 0.0022 + 0.0007, "1.1371")]) and half[2] ** 2 == F(9, 64) and half[3] ** 2 == F(25, 256), says="(a) 1 + ½k² sin²φ + ⅜k⁴ sin⁴φ. (b) 1 + k²/4 + 9k⁴/64. (c) 1 + θ₀²/16. (d) 1.122, 1.127, exactly 1.1375. (e) Because k² < 1. It fails at 180°.")
    n = 31536000
    a(9, _all([(0.05 / n * 1e9, "1.58549"), (n * 2e-9, "0.063072"), (exp(0.063072), "1.0651"), (exp(0.05), "1.05127"), (n * (0.05 / n) ** 2 / 2 * 1e10, "0.4"), ((1.5e-9) ** (1 / 3), "0.0011")]) and round(1 + 0.05 / n, 9) == 1.000000002 and close(1.0651035 - 1.0512711, 0.0138324, 1e-6), says="(a) 1.585 · 10⁻⁹, stored as 1.000000002. (b) 6.5 instead of 5.13 per cent. (c) n · x = 0.05, x keeps its digits. (d) In 1 + x. (e) Below about 0.001.")
    fall = lambda km: (1 + km / 6371) ** -2
    a(10, _all([(3.64 / 6371, "0.000571"), (1000 * fall(3.64), "998.86"), (11 / 6371, "0.001727"), ((1 - fall(11)) * 100, "0.344"), (400 / 6371, "0.0628"), (1 - 2 * 400 / 6371, "0.8744"), (1 - 2 * 400 / 6371 + 3 * (400 / 6371) ** 2, "0.8863"), (fall(400), "0.8853"), (sqrt(0.01 / 3), "0.0577"), (4 * (400 / 6371) ** 3, "0.00099")]) and 360 < 6371 * sqrt(0.01 / 3) < 375, says="(a) 1 − 2h/R + 3h²/R². (b) 998.86 grams, and 1,000. (c) 0.34 per cent less. (d) 0.874, 0.886, exactly 0.885. They fall. (e) About 370 kilometres.")
    central = [F(math.comb(2 * k, k), 4**k) for k in range(8)]
    a(11, central == [(-1) ** k * half[k] for k in range(8)] and close(sum(math.comb(2 * k, k) * (3 / 16) ** k for k in range(300)), 2) and [central[k] / (2 * k + 1) for k in range(4)] == [1, F(1, 6), F(3, 40), F(5, 112)] and _all([(0.5 + 0.0208333 + 0.0023438 + 0.0003488, "0.5235259"), (6 * 0.5235259, "3.141155"), (pi / 6, "0.5235988"), (float(central[4]) / 9 * 0.5**9, "0.0000593")]), says="(a) As shown. (b) 2. (c) x + x³/6 + 3x⁵/40 + 5x⁷/112. (d) 3.14116. (e) $$\\tbinom{2n}{n}/4^n$$, the coefficient itself.")
    a(12, rounds_to(6 * exp(1) - 16, "0.3097") and all(0 < fact(m) * exp(1) - math.floor(fact(m) * exp(1)) < 1 / m for m in range(1, 9)), says="(a) All up to k = q. (b) Between 0 and 1/q. (c) A whole number between 0 and 1 does not exist. (d) The same, with the rest q/$$10^{2n+1}$$.")
    b = _newton(F(1, 2), 9)
    a(13, sum(b[k] * b[2 - k] for k in range(3)) == 0 and _times(b, b, 9) == [1, 1] + [0] * 7 and sum(math.comb(4, k) ** 2 for k in range(5)) == 70 == math.comb(8, 4) and _times(_newton(F(1, 3), 7), _newton(F(5, 7), 7), 7) == _newton(F(1, 3) + F(5, 7), 7), says="(a) The sum of $$\\tbinom ak \\tbinom b{n-k}$$. (b) 0 = −⅛ + ¼ − ⅛. (c) Sorting committees by the number of women. (d) $$\\tbinom{2n}{n}$$. (e) Yes. It proves Newton's series for every fraction.")

    cut = lambda m: (1 - 0.999**m) / 0.001
    a("paper (a) to (d)", _all([(cut(1), "1"), (cut(8), "7.97"), (cut(600), "451"), (ln(0.001) / ln(0.999), "6904"), (ln(0.00001) / ln(0.999), "11507"), (0.999**601 / 0.001, "548"), (-ln(0.001) - sum(0.999**j / j for j in range(1, 601)), "0.45")]) and 124 < 1000 / cut(8) < 126, says="For N = 600 the bound is 548, and the true tail is 0.45.")
    a("paper (e)", _all([(1 / 0.9, "1.11"), (1 / 0.9 + 2, "3.11")]) and close(1 / 0.001 + 2, 1002), says="At P = 0.9 it is 3.11 instead of 1.11")


# ----- 11.6 euler's formula, proved -----


def _strokes(z, n):
    """The places after 1, 2 … n strokes of the walk of e to the power z."""
    here, stroke, out = 0j, 1 + 0j, []
    for k in range(n):
        here += stroke
        out.append(here)
        stroke = stroke * z / (k + 1)
    return out


def _near(z, w, eps):
    """Two places in the plane that differ by less than eps."""
    return abs(z - w) < eps


@page(S + "eulers-formula-proved/")
def _(a):
    ln, exp, sqrt, pi, sin, cos, fact, rad = math.log, math.exp, math.sqrt, math.pi, math.sin, math.cos, math.factorial, math.radians

    def throw(deg, drop=0.0):
        x, v = deg * pi / 180, 13 - drop * (deg - 35)
        up = v * cmath.sin(x)
        return v * cmath.cos(x) / 9.81 * (up + cmath.sqrt(up * up + 2 * 9.81 * 2.1))

    far = lambda deg: throw(deg).real
    side = throw(35 + 0.01j)
    a("problem, the table", _all([(far(35), "18.77439"), (far(36), "18.89100"), (far(35.01), "18.77565"), (far(35.001), "18.77452"), (far(35.0001), "18.77441"), (18.891 - 18.77439, "0.1166"), ((18.77565 - 18.77439) / 0.01, "0.126"), ((18.77452 - 18.77439) / 0.001, "0.13"), ((18.77441 - 18.77439) / 0.0001, "0.2")]), says="35.0001 | 18.77441 | 0.2")
    a("problem, the side", _all([(side.real, "18.774395"), (side.imag, "0.00125218"), (side.imag / 0.01, "0.125218"), (throw(35 + 0.0001j).imag, "0.0000125218"), (throw(35 + 1e-20j).imag / 1e-20, "0.125218")]), says="0.125218 metres for each degree")
    a("step 1", _near(1 / (1 - 0.5j), 0.8 + 0.4j, 1e-12) and _near(sum(0.5j**k for k in range(5)), 0.8125 + 0.375j, 1e-12) and close(sum(0.5**k for k in range(5)), 1.9375) and rounds_to(abs(0.8125 + 0.375j - (0.8 + 0.4j)), "0.028"), says="The true distance is 0.028.")
    a("step 2, turning", _near(sum(1j**k / k for k in range(1, 40001)), complex(-ln(2) / 2, pi / 4), 1e-4), says="With an endless length, it depends on the directions.")
    walk = _strokes(2j, 9)
    lens = [2.0**k / fact(k) for k in range(9)]
    a("step 3", _all([(exp(2), "7.389"), (exp(2) - sum(lens[:1]), "6.3891"), (exp(2) - sum(lens[:4]), "1.0557"), (exp(2) - sum(lens[:5]), "0.3891"), (exp(2) - sum(lens[:7]), "0.0335"), (exp(2) - sum(lens), "0.0018"), (walk[8].real, "-0.4159"), (walk[8].imag, "0.9079"), (walk[6].real, "-0.4222"), (lens[8], "0.0063")]) and all(abs(p - cmath.exp(2j)) <= exp(2) - sum(lens[: k + 1]) for k, p in enumerate(walk)), says="0.0063 east | −0.4159 + 0.9079i | 0.0018")
    binom = [math.comb(4, k) / 4**k for k in range(5)]
    a("step 5", _all([(binom[2], "0.375"), (binom[3], "0.0625"), (binom[4], "0.0039"), (1 / 6, "0.1667"), (1 / 24, "0.0417"), (exp(0.02), "1.0202"), (8 / 3 / 100**2, "0.00027"), (abs((1 + 0.02j) ** 100), "1.0202"), (2 - cmath.phase((1 + 0.02j) ** 100), "0.00027"), (exp(2) - 1.02**100, "0.144"), (abs(cmath.exp(2j) - (1 + 0.02j) ** 100), "0.020")]), says="the bound is 0.144, and the true miss is 0.020")
    a("step 6", all(sum(F(1, fact(j) * fact(n - j)) for j in range(n + 1)) == F(2**n, fact(n)) for n in range(9)) and _near(cmath.exp(0.3 + 1.1j) * cmath.exp(-0.7 + 2j), cmath.exp(-0.4 + 3.1j), 1e-12), says="how many products lie on a diagonal")

    tee = 2.4 / 343
    echo = lambda f: 1 / (1 - 0.8 * cmath.exp(-2j * pi * f * tee))
    z = 0.8 * cmath.exp(-0.3114j)
    a("example 1", _all([(tee, "0.006997"), (1 / tee, "142.9"), (2 / tee, "285.8"), (3 / tee, "428.8"), (1.5 / tee, "214.4"), (1.25 / tee, "178.6"), (abs(echo(1.5 / tee)), "0.56"), (1 / 1.64, "0.610"), (0.8 / 1.64, "0.488"), (abs(echo(1.25 / tee)), "0.78"), (2 * pi * (150 * tee - 1), "0.3114"), (z.real, "0.7615"), (z.imag, "-0.2451"), (abs(1 - z), "0.3420"), (abs(echo(150)), "2.92"), (math.degrees(0.3114), "18"), (14 * tee, "0.10"), (1 / 1.3, "0.77"), (1 / 0.7, "1.43"), (1.8 / 0.2, "9")]) and close(abs(echo(1 / tee)), 5) and 0.8**14 < 0.05 < 0.8**13 and 12 * math.log2(150 * tee) < 1, says="so there is a value for every note")
    a("example 2", _near((2 + 0.1j) ** 3, 7.94 + 1.199j, 1e-12) and _near((25 + 1j) * 0.8 + (25 + 1j) ** 2 / 14, 64.5714286 + 4.3714286j, 1e-6) and _all([((1 / (2 + 0.1j)).real, "0.498753"), ((1 / (2 + 0.1j)).imag, "-0.0249377"), (0.25 - 0.249377, "0.000623"), (sqrt(16.04), "4.004997"), (math.atan(0.05), "0.0499584"), (cmath.sqrt(4 + 0.2j).imag, "0.0499844"), (0.0499844 / 0.2, "0.249922"), (4.371 / 3.6, "1.2")]), says="The slope is 4.371 metres for each metre per second.")
    fee = lambda x: 40 * exp(-x / 4)
    cost = lambda x: 6 * abs(x) + 4 * abs(x - 3) + 5 * abs(x - 8) + fee(x)
    slope = lambda x: -fee(x) / 4
    a("example 3", _all([(slope(5), "-2.865"), (slope(6), "-2.231"), (slope(8), "-1.353"), (slope(10), "-0.821"), (cost(10), "101"), (cost(5), "64.4602"), (cost(5.01), "64.4816"), (sqrt(4 + 0.0001), "2.000025"), (5 + slope(5), "2.135"), (0.05 - 0.0286504, "0.0213496"), (cost(3), "61.89")]) and min(range(0, 1001), key=lambda k: cost(k / 100)) == 300, says="the car park at 3, with 61.89 euros a day")
    a("wrong ideas", _all([(exp(10), "22026")]) and len(str(60**60 // fact(60))) == 25, says="For z = 10i the way is 22,026 long")

    b1 = (1 + 1j) / 2
    a(1, _near(1 / (1 - 1j / 3), 0.9 + 0.3j, 1e-12) and _near(1 / (1 - b1), 1 + 1j, 1e-12) and _near(sum(b1**k for k in range(9)), 1 + 0.9375j, 1e-12) and rounds_to(abs(b1) ** 9 / (1 - abs(b1)), "0.15") and close(abs(0.6 + 0.8j), 1), says="(a) 0.9 + 0.3i. (b) 1 + i. (c) No end. (d) No end.")
    five = _strokes(0.8j, 5)[-1]
    a(2, _all([(five.real, "0.697067"), (five.imag, "0.714667"), (exp(0.8) - 2.2224, "0.003141"), (abs(cmath.exp(0.8j) - five), "0.002713"), (0.8**5 / 120, "0.002731"), (cos(0.8), "0.696707"), (sin(0.8), "0.717356")]), says="(a) 0.697067 + 0.714667i. (b) 0.003141. (c) 0.002713, the leash holds. (d) The next stroke alone has the length 0.002731.")
    w = cmath.exp(3 + 4j)
    a(3, _near(6 / (3 - 4j), 0.72 + 0.96j, 1e-12) and _all([(w.real, "-13.13"), (w.imag, "-15.20"), (exp(5), "148.4"), (exp(3), "20.09")]) and close(sqrt(13.13**2 + 15.2**2), exp(3), 1e-3) and sum((1 + (1j**k).real) / k for k in range(1, 200001)) > 6, says="(a) Arrives, finite way. (b) Arrives, but the way is endless. (c) 0.72 + 0.96i, finite way. (d) −13.13 − 15.20i, finite way. (e) Does not arrive, because of the east ledger.")
    turn = lambda t: complex(cos(t), sin(t))
    a(4, all(_near((turn(t + 1e-6) - turn(t - 1e-6)) / 2e-6, 1j * turn(t), 1e-8) and _near(turn(t) * cmath.exp(-1j * t), 1, 1e-12) for t in (0.0, 0.7, 2.0, 5.0)), says="(a) Both are −sin θ + i cos θ. (b) 0. (c) g is 1 everywhere, and that is Euler's formula. (d) The walk arrives, the layers may be differentiated, and the exponents add.")
    a(5, _all([(math.degrees(3), "171.9"), (exp(1), "2.718"), (math.degrees(2), "114.6"), (exp(-1), "0.368"), (exp(-2), "0.135"), (exp(sqrt(5)), "9.36")]), says="(a) A: 3i, B: 1 + 2i, C: −1 + 2i, D: −2. (b) See the table. (c) Same size of z, so the same length of way; the real part decides about the distance.")
    fall = throw(35 + 0.01j, 0.05)
    best = max(range(3000, 5000), key=lambda k: far(k / 100)) / 100
    a(6, _all([(side.real, "18.774394851"), (side.imag, "0.001252182"), (fall.real, "18.774394971"), (fall.imag, "-0.000017162"), (0.1252 + 0.0017, "0.1269"), (0.1269 / 0.05, "2.54"), (far(35), "18.774393996"), (-2 * 0.000000855 / 0.01**2, "-0.0171"), (0.1252 / 0.0171, "7.3"), (best, "41.9"), (far(best) - far(35), "0.44"), (2 * 18.77 / 13, "2.9")]), says="(a) 0.1252 m and −0.0017 m for each degree. (b) About 2.54 m for each m/s. (c) −0.0171 m per degree squared. (d) About 42.3°; the curve is not a parabola. (e) About three; the east ledger needs a subtraction.")
    s1, s2 = 8 * pi / 125, 8 * pi / 25
    a(7, _all([(s1, "0.201"), (s1**2, "0.040"), (s2, "1.005"), (s2**2, "1.011"), (exp(-(s1**2)), "0.960"), (exp(-(s2**2)), "0.364"), (1 - s1**2, "0.96"), (1 - s2**2, "-0.01")]) and all(F(fact(2 * m), 2**m * fact(m)) / fact(2 * m) == F(1, 2**m * fact(m)) for m in range(8)), says="(a) $$1 - \\tfrac{\\sigma^2}{2}$$, and the power falls by σ². (b) 0.201 and 96 %; 1.005 and −1 %. (c) An angle of one radian is not small. (d) $$e^{-\\sigma^2}$$: 96 % and 36 %. A dented wok is fine for Wi-Fi and poor for satellite television.")
    y = math.acosh(1.5 * sin(rad(60)))
    rate = 2 * pi / 0.65 * math.sinh(y)
    a(8, _all([(1.5 * sin(rad(60)), "1.2990"), (y, "0.7553"), (math.sinh(y), "0.8292"), (2 * pi / 0.65, "9.666"), (rate, "8.015"), (exp(-0.1 * rate), "0.449"), (exp(-0.5 * rate), "0.018"), (exp(-rate), "0.0003")]) and _near(cmath.sin(pi / 2 - 1j * y), 1.5 * sin(rad(60)), 1e-12) and _near(cmath.cos(pi / 2 - 1j * y), 1j * math.sinh(y), 1e-12) and close(1.6875 - 0.6875, 1), says="(a) 1.299, larger than 1. (b) y = ±0.7553. (c) It fades as $$e^{-0.8292kx}$$. (d) 0.449, 0.018 and 0.0003; ridges are dark, grooves are bright.")
    buzz = lambda t, r=0.9: (1 - r * cos(t)) / (1 - 2 * r * cos(t) + r * r)
    a(9, _all([(buzz(0), "10"), (buzz(pi / 2), "0.552"), (buzz(pi), "0.526"), (buzz(0.1), "5.50"), (buzz(0.11), "5.05"), (buzz(0.12), "4.64"), (math.degrees(0.111), "6.4")]) and close(sum(0.9**k * cos(0.3 * k) for k in range(600)), buzz(0.3)), says="(a) See above. (b) 10, 0.552, 0.526. (c) About 0.11; a sharp peak in every swing. (d) A smaller r; at r = 1 there is no sum.")
    w = cmath.exp(1j * rad(300))
    a(10, _near(w, 0.5 - 0.8660254j, 1e-6) and _near(cmath.sqrt(w), turn(rad(-30)), 1e-12) and _near(turn(rad(150)) ** 2, w, 1e-12) and _near(cmath.exp(1j * pi), -1, 1e-12), says="(a) −1. (b) The second; 1 has forgotten the turn. (c) For whole numbers t. (d) It shows −30° and should show 150°. Store the angle.")
    prod = lambda p, q: (p[0] * q[0], p[0] * q[1] + p[1] * q[0])
    a(11, prod(prod((1, 1), (1, 1)), (1, 1)) == (1, 3) and rounds_to(3 * exp(1), "8.155") and prod((F(5), F(7)), (F(1, 5), F(-7, 25))) == (1, 0), says="(a) The product rule. (b) No miss. (c) $$\\tfrac1c - \\tfrac{d}{c^2}\\varepsilon$$, not for c = 0. (d) 3e = 8.155. (e) Dual numbers have no error and need slightly less work.")
    saw = lambda t, n: sum(sin(k * t) / k for k in range(1, n + 1))
    a(12, _all([((pi - 1) / 2, "1.0708"), (sin(1), "0.8415"), (sin(2) / 2, "0.4546"), (sin(3) / 3, "0.0470"), (0.8415 + 0.4546 + 0.0470, "1.3431"), (saw(1, 20), "1.0726")]) and abs(saw(1, 40000) - (pi - 1) / 2) < 1e-4 and abs(saw(pi / 2, 40000) - pi / 4) < 1e-4 and abs(sum(cos(k) / k for k in range(1, 40001)) + ln(2 * sin(0.5))) < 1e-4 and all(_near(1 - turn(t), 2 * sin(t / 2) * cmath.exp(1j * (t - pi) / 2), 1e-12) for t in (0.3, 2.0, 6.0)), says="(a) See above. (b) See above. (c) $$-\\ln\\left(2\\sin\\tfrac\\theta2\\right)$$ and $$\\tfrac{\\pi - \\theta}{2}$$. (d) 1 − ⅓ + ⅕ − … = π/4. (e) 0 against π/2; the sum takes the middle of the jump.")
    five = [(-1) ** k * 1.57079 ** (2 * k) / fact(2 * k) for k in range(6)]
    a(13, _all([(1.6**4 / 24, "0.27307"), (1 - 1.28 + 0.27307, "-0.00693"), (cos(1.6), "-0.02920"), (sin(1.6), "0.99957"), (1.6 - 0.0292 / 0.99957, "1.57079"), (five[1], "-1.233691"), (five[2], "0.253665"), (five[3], "-0.020863"), (five[4], "0.000919"), (five[5], "-0.000025"), (1 - 1.233691 + 0.253665 - 0.020863 + 0.000919, "0.000030"), (4 * 1.5708, "6.283")]), says="(a) See above. (b) C(1.6) ≤ −0.0069. (c) 1. (d) i and 1; both repeat after 4q. (e) q = 1.571, half of π.")

    third = 4.5 * 3.5 * 2.5 * 1.5**1.5
    a("paper (a), (b)", _all([(4.5 * 1.5**3.5, "18.600813"), (third, "72.34"), (third / 6 * 1e-4, "0.001206"), (((1.5 + 0.01) ** 4.5 - (1.5 - 0.01) ** 4.5) / 0.02, "18.602018345"), (((1.5 + 0.01j) ** 4.5).imag / 0.01, "18.599607128"), (18.602018 - 18.600813, "0.001205"), (18.599607 - 18.600813, "-0.001206"), (4.5 * 3.5 * 2.5 * 1.5 * 0.5 / sqrt(1.5) / 120 * 1e-8 * 1e9, "2.0")]) and abs((18.602018345 + 18.599607128) / 2 - 18.6008127365) < 1e-9, says="(18.602018345 + 18.599607128)/2 = 18.600812737.")
    grain = 2.0**-53
    a("paper (c), (d)", _all([(grain * 1e16, "1.1102"), (20.539126 * 2, "41.078"), (20.539126 * 2e-16 / grain, "37.0"), (36 * grain / 2e-16, "19.98"), (38 * grain / 2e-16, "21.09"), (1.5**4.5, "6.2"), (2.0**-55 * 1e17, "2.8")]) and 1e-17 < 2.0**-56, says="So the difference of the two values was 37 grains.")
    inner = lambda x: (1 - cmath.cos(x)) / (x * x)
    other = lambda x: 2 * cmath.sin(x / 2) ** 2 / (x * x)
    a("paper, inside F", _all([(-1e-4 / 12, "-0.0000083"), (other(1e-4 + 1e-20j).imag / 1e-20, "-0.0000083333")]) and all(4.3e-5 < inner(complex(1e-4, h)).imag / h < 4.5e-5 for h in (1e-10, 1e-20)), says="It has the wrong sign, and it does not change when you change h")


# ----- 11.7 how good is the approximation? -----


def _cosine(t, order):
    """The series of the cosine up to a power."""
    return sum((-1) ** k * t ** (2 * k) / math.factorial(2 * k) for k in range(order // 2 + 1))


def _reach(true, short, share=0.01):
    """Where a short form first misses by this share of the truth, for positive x."""
    good, bad = 1e-6, 1.5
    for _ in range(60):
        middle = (good + bad) / 2
        good, bad = (middle, bad) if abs(short(middle) / true(middle) - 1) <= share else (good, middle)
    return good


@page(S + "how-good-is-the-approximation/")
def _(a):
    ln, exp, sqrt, sin, cos, fact, rad, deg = math.log, math.exp, math.sqrt, math.sin, math.cos, math.factorial, math.radians, math.degrees
    top = rad(70)
    far = lambda d, order=None: 40 * (cos(rad(d)) if order is None else _cosine(rad(d), order))
    a("problem, the table", _all([(far(10), "39.392"), (far(10, 2), "39.391"), (far(10, 4), "39.392"), (far(30), "34.641"), (far(30, 2), "34.517"), (far(30, 4), "34.642"), (far(50), "25.712"), (far(50, 2), "24.769"), (far(50, 4), "25.736"), (far(70), "13.681"), (far(70, 2), "10.147"), (far(70, 4), "13.861"), (40 * top**6 / 720, "0.18"), (top, "1.22173")]), says="70° | 13.681 | 10.147 | 13.861")
    a("step 1", _all([(8 / 6, "1.33"), (exp(2) - 5, "2.39"), (exp(2) * 8 / 6, "9.9")]), says="The miss is 2.39, almost twice as much.")
    a("step 3", 40 * top**6 / 720 <= 0.185 and rounds_to(40 * 1.2218**6 / 720, "0.185") and rounds_to(50 * 1.2218**6 / 720, "0.231") and 50 * 1.2218**6 / 720 <= 0.232, says="and get 23.2 centimetres")
    a("step 4", 40 * top**4 / 24 <= 3.72 and all(far(d, 4) >= far(d) >= far(d, 2) for d in range(71)) and all(1 - h * h / 20 <= (h - sin(h)) / (h**3 / 6) <= 1 for h in (0.1, 0.5, 1.0, 2.0)) and exp(2) - 5 <= 8 / 3 and rounds_to(8 / 3, "2.67"), says="The true miss is 2.39. This is much closer than the 9.9")
    xi = deg(math.acos((far(70, 4) - far(70)) / (40 * top**6 / 720)))
    a("step 5", _all([(xi, "13"), ((2 / (10.2 - sqrt(104))) ** (2 / 3), "101.3")]) and all(close(_sum(lambda i: (2 - (i + 0.5) / 5000) ** n / fact(n) * exp((i + 0.5) / 5000) / 5000, 0, 9999), exp(2) - sum(2**k / fact(k) for k in range(n + 1)), 1e-6) for n in (1, 2, 4)), says="For the crane at 70° it is ξ = 13°.")

    def powers(x):
        term, terms = 1.0, []
        for k in range(1, 160):
            terms.append(term)
            term *= x / k
        return next(n for n in range(150) if math.fsum(terms[n + 1:]) < 1e-10 * exp(x))

    a("step 6", [powers(x) for x in (1.0, 2.0, 10.0, 20.0)] == [12, 16, 36, 54], says="up to the 12th at x = 1, up to the 16th at x = 2, the 36th at x = 10 and the 54th at x = 20")
    a("step 7", close(1000 * 0.01**2, 0.1), says="at x = 0.01 the miss can be 0.1")

    def shift(r, length, n=20000):
        s = [(i + 0.5) * length / n for i in range(n)]
        return math.fsum(sin(v * v / (2 * r * length)) for v in s) * length / n - r * (1 - cos(length / (2 * r)))

    a("example 1", F(1, 6) - F(1, 8) == F(1, 24) and F(1, 336) - F(1, 384) == F(1, 2688) and F(24, 2688) == F(1, 112) and _all([(20**4 / (336 * 50**3), "0.0038"), (400 / 1200 - 20**4 / (2688 * 50**3), "0.332857"), (3600 / 7200 - 60**4 / (2688 * 300**3), "0.499821"), (shift(50, 20), "0.3329"), (shift(300, 60), "0.4998"), (100 / 112, "0.9"), (2400 / 42240, "0.06"), (1 - shift(50, 50) / (2500 / 1200), "0.009")]) and abs(shift(50, 50) - 2500 / 1200) <= 0.01 * shift(50, 50), says="As long as the transition is not longer than the radius, the rule is right to 1 per cent.")
    forms = ((sin, lambda x: x, "0.2441", 0.2437), (cos, lambda x: 1, "0.1408", 0.1407), (cos, lambda x: 1 - x * x / 2, "0.6620", 0.65), (exp, lambda x: 1 + x, "0.1486", 0.1414), (lambda x: sqrt(1 + x), lambda x: 1 + x / 2, "0.3266", 0.2828), (lambda x: 1 / (1 + x), lambda x: 1 - x, "0.1000", 0.1), (lambda x: ln(1 + x), lambda x: x, "0.0201", 0.0198))
    a("example 2", all(rounds_to(_reach(t, s), v) and hand <= _reach(t, s) + 1e-9 for t, s, v, hand in forms) and _all([(deg(0.2437), "14.0"), (deg(_reach(sin, lambda x: x)), "13.99"), (sqrt(0.02 / 1.01), "0.1407"), (sqrt(0.06 / 1.01), "0.2437"), (0.65**4 / 24, "0.0074"), (0.01 * (1 - 0.65**2 / 2), "0.0079"), (0.66**4 / 24, "0.0079"), (0.01 * (1 - 0.66**2 / 2), "0.0078"), (0.02 / 1.01, "0.0198"), (sqrt(0.08), "0.2828")]) and deg(0.2437) > 13.9 and 8.0 < deg(0.1407) < 8.1 and 37 < deg(0.65) < 37.3, says="So x² ≤ 0.0594 and x ≤ 0.2437. That is 13.9°.")
    a("example 3", _all([(0.5 * 2500 * 0.0025, "3.1"), (exp(-2.5), "0.082"), (1000 * 1.5**4, "5063"), (1000 * 1.5**10, "57665"), (exp(-0.1), "0.905"), (exp(-0.5), "0.607"), (exp(-1), "0.368"), (exp(-2), "0.135")]), says="After half a second it is 57,665.")
    signed = [F(1, 2) ** k * (1 if k % 2 else -1) for k in (1, 0, 3, 2, 5, 4)]
    odd = [sum(signed[: k + 1]) for k in range(6)]
    a("wrong ideas", [float(v) for v in odd] == [0.5, -0.5, -0.375, -0.625, -0.59375, -0.65625] and F(2, 3) - F(4, 3) == F(-2, 3) and rounds_to(70**6 / 720 / 1e6, "163"), says="and the value is −0.667")

    a(1, 0.3**5 / 120 <= 0.0000203 and 0.5**4 / 24 <= 0.00261 and exp(0.2) <= 3**0.2 <= 1.25 and rounds_to(3**0.2, "1.246") and rounds_to(1.25 * 0.008 / 6, "0.00167") and rounds_to(0.008 / 6, "0.00133") and _all([(sin(0.3), "0.29552021"), (cos(0.5), "0.877583"), (exp(0.2), "1.221403"), (sqrt(26), "5.099020"), (sin(0.3) - 0.2955, "0.0000202"), (cos(0.5) - 0.875, "0.00258"), (exp(0.2) - 1.22, "0.00140"), (sqrt(26) - 5.1, "-0.00098")]), says="(a) at most 0.0000203, truth above. (b) At most 0.00261, above. (c) At most 0.00167, above. (d) At most 0.001, below.")
    fast = 2 * sum(0.2**k / k for k in (1, 3, 5, 7))
    a(2, 3 / fact(9) > 1e-6 > 3 / fact(10) and 1 / fact(8) > 1e-6 > 1 / fact(10) and 0.5**15 / 15 > 1e-6 > 0.5**16 / 16 and 2 * 0.2**7 / 7 > 1e-6 > 2 * 0.2**9 / 9 / 0.96 and _all([(3 / fact(9) * 1e6, "8.3"), (3 / fact(10) * 1e7, "8.3"), (2 * 0.2**7 / 7 * 1e6, "3.7"), (fast, "0.4054650"), (ln(1.5), "0.4054651")]), says="(a) the 9th. (b) The 8th. (c) The 15th. (d) The 7th, with four terms only.")
    a(3, close(3.2 + 0.5, 3 + 0.2 + 50 * 0.01), says="(a), (c), (d) and (f) follow. (b) and (e) do not.")
    briggs = 1024 * (10 ** (1 / 1024) - 1)
    a(4, _all([(exp(1) / 200, "0.01359"), (exp(1) - 1.01**100, "0.01347"), (ln(10) ** 2 / 2048, "0.00259"), (briggs, "2.305176"), (briggs - ln(10), "0.00259")]), says="(a) The logarithm is 1 − 1/(2n) + …, so e/(2n) is missing. (b) The error is ½(ln 10)² · h with h = 1/2ᵏ. For k = 10 it is 0.0026.")
    a(5, _all([(exp(0.1) - 1.1, "0.005"), (exp(0.1) - 1.1 - 0.01 / 3, "0.0018"), (0.01 / 6, "0.0017"), (exp(0.01) - 1.01, "0.00005")]) and all(abs(exp(h) - round(1 + h + h * h / 2, 6)) < 6e-7 for h in (0.001, 0.003, 0.005, 0.01)), says="(a) 1 Ada, 2 Cem, 3 Ben, 4 Dee. (b) The slope is 2 and should be 3. (c) 0.00005 at h = 0.01. (d) Rounding.")
    a(6, all(1 / cos(rad(d)) * (1 + 2 * math.tan(rad(d)) ** 2) <= 1.02 for d in (0, 2, 4, 5)) and 0.02556 < sqrt(1 / 1530) < 0.02557 and _all([(deg(0.02556), "1.46"), (rad(0.5), "0.0087266"), (1530 * 0.0087266**2, "0.117"), (1530 * rad(0.3) ** 2, "0.04"), (3000 * (1 / cos(rad(1.46)) - 1), "0.97")]), says="(a) 1 + δ²/2, always too large. (b) Up to 1.46°. (c) 0.12 mm. (d) The true reading is the least one, and near the least one the error is of second order.")
    a(7, _all([(0.008 / 3, "0.00267"), (0.95**2 / 2, "0.45"), (0.95 + 0.95**2 / 2, "1.40"), (-ln(0.05), "3.00"), (0.95**3 / 3, "0.286"), (0.95**3 / 3 / 0.05, "5.7"), (-ln(0.8), "0.22314")]) and 0.008 / 3 / 0.8 <= 0.0034 and 0.22 < -ln(0.8) < 0.2234, says="(a) Too little, by at most x²/2. (b) Up to x = 0.1. (c) 0.22, and at most 0.0034 is missing. (d) 1.40 instead of 3.00: it warns too weakly when the water is worst.")
    a(8, _all([(0.5 * 50 * 0.02**2, "0.01"), (deg(0.01), "0.573"), (rad(0.1), "0.0017453"), (deg(25 * 0.0083**2), "0.099"), (2000 * 0.02**3 / 6, "0.002667"), (deg(2000 * 0.02**3 / 6), "0.153"), (6 * rad(0.1) / 2000 * 1e6, "5.236"), ((6 * rad(0.1) / 2000) ** (1 / 3), "0.01736"), (deg(2000 * 0.0173**3 / 6), "0.099")]) and 0.00835 < sqrt(rad(0.1) / 25) < 0.00836, says="(a) 0.58°. (b) 8.3 ms. (c) 0.16°, and 17.3 ms. (d) No: the future push is not contained in the derivatives of now.")
    a(9, _all([(ln(0.5), "-0.6931"), (-0.5 - ln(0.5), "0.193"), (0.5**3 / 3, "0.0417"), (0.5**4 / 4, "0.0156"), (0.5 - ln(1.5), "0.0945")]) and 0.193 < 0.25 < 0.5 and close(0.5 * 4 * 0.25, 0.5) and close(0.125 / 0.5, 0.25), says="(a) 0.193; the derivative was taken at 0 and not at its worst place. (b) 0.5. (c) 0.25. (d) To the right the worst place is the start.")
    half = lambda u: exp(-0.5) * (1 - (u - 0.5) + (u - 0.5) ** 2 / 2)
    a(10, _all([(0.5 - exp(-1), "0.132"), (exp(-0.5), "0.6065"), (half(0), "0.9856"), (1 - half(0), "0.0144"), (half(1), "0.3791"), (half(1) - exp(-1), "0.0112"), (exp(-1), "0.3679")]) and max(abs(half(k / 100) - exp(-k / 100)) for k in range(101)) <= 1 / 48 <= 0.0209 and max(abs(1 - k / 100 + (k / 100) ** 2 / 2 - exp(-k / 100)) for k in range(101)) <= 1 / 6, says="(a) At most 0.167, at the end 0.132. (b) At most 0.0209. (c) Nothing. (d) 8, because h is halved and stands in the third power. With order 5 it is 64.")
    a(11, all(close((c + h) ** 3 - c**3 - 3 * c * c * h, 3 * (c + h / 3) * h * h) for c, h in ((1.0, 0.5), (2.0, -1.0))) and _all([(exp(1 / 3), "1.3956"), (2 + exp(1 / 3) / 2, "2.6978"), (2.5 + 1 / 6, "2.6667"), (10.2 - 2 / 101.333**1.5, "10.198039"), (sqrt(104), "10.198039")]) and abs(exp(1) - 2.6978) < abs(exp(1) - 2.6667), says="(a) a + h/3. (b) See above. (c) 2.6978, better than both 2.5 and 2.6667. (d) The next derivative after the sixth is 0 at the start.")
    small = 10 / 1024
    a(12, _all([(10**10 / fact(10), "2756"), (10**9 / fact(9), "2756"), (small, "0.0097656"), (small**5 / 120 * 1e13, "7.4"), (small**6 / 720 * 1e15, "1.2"), ((10 / exp(1)) ** 10 / 1000, "454.0"), (2 * exp(1), "5.4")]) and all(fact(n) > (n / exp(1)) ** n for n in range(1, 60)) and close(sum(small**k / fact(k) for k in range(6)) ** 1024, exp(10), 1e-10), says="(a) 2,756. (b) See above. (c) It grows like x, with about 5.4 · x as a safe number. (d) Up to the 5th power, then ten squarings.")
    b = math.sinh(1)
    c = (math.cosh(1) + b * (1 - ln(b))) / 2
    gap = max(abs(exp(-1 + k / 5000) - c - b * (-1 + k / 5000)) for k in range(10001))
    a(13, _all([(exp(1) - 2, "0.7183"), (b, "1.17520"), (ln(b), "0.16144"), (math.cosh(1), "1.54308"), (b * ln(b), "0.18972"), (math.cosh(1) + b * ln(b), "1.73280"), (math.cosh(1) + b * ln(b) - b, "0.55760"), (c, "1.26428"), (gap, "0.2788"), (exp(0.1) - 1.1, "0.0052"), (c + 0.1 * b - exp(0.1), "0.277"), (c - b, "0.08908"), (exp(-1), "0.36788")]), says="(a) 0.718. (b) 0.279 with 1.2643 + 1.1752x. (c) Two lines would cross twice. (d) For small steps around one point.")

    kernel = lambda z, r: exp(-z) * sum(z**k / fact(k) for k in range(r + 1))
    a("paper (a), (b)", _all([(sum(1 / fact(k) for k in range(5)), "2.70833"), (exp(-1), "0.367879"), (kernel(1, 4), "0.99634"), (1 - kernel(1, 4), "0.0037"), (1 / 120, "0.0083"), (sum(8**k / fact(k) for k in range(5)), "297"), (exp(-8), "0.00033546"), (kernel(8, 4), "0.0996"), (1 - kernel(8, 4), "0.90"), (8**5 / 120, "273")]), says="Two equal lists get the mark 0.10 instead of 1.")
    a("paper (c)", _all([(8**23 / fact(23), "0.0228"), (8**24 / fact(24), "0.0076"), (math.comb(62, 23) / 1e16, "6"), (max(8 ** (r + 1) / fact(r + 1) for r in range(25)), "416")]) and math.comb(42, 3) == 11480 and close(0.5 / 0.03125, 16) and 3.5 < 12.3 / 3.3 < 4, says="With lists of 39 numbers such a polynomial would have about 6 · 10¹⁶ terms.")


# ----- 11.8 stirling and asymptotic formulas -----


def _stir(n):
    """Stirling's formula for the factorial."""
    return math.sqrt(2 * math.pi * n) * (n / math.e) ** n


def _handbook(x, terms):
    """The sum 1 - 1/x + 2/x^2 - 6/x^3 + ... with so many terms, exactly."""
    return sum((-1) ** k * F(math.factorial(k)) / F(x) ** k for k in range(terms))


def _share(x):
    """The average of 1/(1 + t/x) for a waiting time t with the mean 1."""
    n, h = 12000, 1 / 200
    f = lambda t: math.exp(-t) / (1 + t / x)
    return h / 3 * math.fsum((1 if i in (0, n) else 4 if i % 2 else 2) * f(i * h) for i in range(n + 1))


def _coins(n):
    """The chance of n heads in 2n tosses."""
    return math.comb(2 * n, n) / 4**n


@page(S + "stirling-and-asymptotic-formulas/")
def _(a):
    ln, exp, sqrt, pi, fact, comb = math.log, math.exp, math.sqrt, math.pi, math.factorial, math.comb
    log2, log10 = math.log2, math.log10
    logfact = lambda n: math.lgamma(n + 1)
    true = {x: _share(x) for x in (2, 3, 5, 10, 20)}
    a("problem", _all([(float(_handbook(10, 5)), "0.9164"), (true[10], "0.9156"), (float(_handbook(10, 30)), "-65")]), says="$$F = -65$$")
    five = [float(_handbook(5, m)) for m in range(1, 13)]
    a("figure of the sums", _all([(true[5], "0.852"), (five[10], "1.10"), (five[11], "0.29")]) and min(range(12), key=lambda k: abs(five[k] - true[5])) == 4, says="With the fifth term they are nearest.")
    a("step 2", all(0 < (true[x] - float(_handbook(x, m))) * (-1) ** m < fact(m) / x**m for x in (2, 3, 5, 10) for m in range(1, 14)) and all(min(range(1, 40), key=lambda k: F(fact(k), x**k)) in (x - 1, x) for x in (3, 5, 10, 20)), says="The miss is smaller than the next term, and it has its sign.")
    a("step 3", _all([(fact(10) / 1e10, "0.00036"), (100 / math.e, "36.8"), (1 / 0.3989, "2.507"), (sqrt(2 * pi), "2.5066"), (exp(-0.5), "0.61"), (6 / 27, "0.22"), (120 / 3125, "0.038"), (fact(20) / 20**20 * 1e9, "23")]) and all(rounds_to(n * ln((n + sqrt(n)) / n) - sqrt(n) + 0.5, v) for n, v in ((400, "0.02"), (10000, "0.003"))), says="| 20 | 0.000000023 | seven |")
    mean = lambda p: math.fsum(math.cos(2 * pi * k / 500) ** p for k in range(500)) / 500
    a("step 4", all(close(mean(2 * n), _coins(n)) for n in (1, 2, 5, 50)) and _coins(1) == 0.5 and _coins(2) == 0.375 and all(close(_coins(n) ** 2 * (2 * n + 1) * math.prod(4 * k * k / (4 * k * k - 1) for k in range(1, n + 1)), 1) for n in (1, 2, 3, 40)), says="*A question about coins is a question about a circle.*")
    a("step 5", _all([(_stir(1), "0.9221"), (_stir(1) * exp(1 / 12), "1.0023"), (_stir(2), "1.9190"), (_stir(2) * exp(1 / 24), "2.0007"), (_stir(5), "118.019"), (_stir(5) * exp(1 / 60), "120.003"), (_stir(10), "3598696"), (_stir(10) * exp(1 / 120), "3628810"), (360360 / 691, "521.5"), (122400 / 3617, "33.8")]), says="| 10 | 3,628,800 | 3,598,696 | 3,628,810 |")
    n = 500
    size, parts = logfact(n) / ln(10), [n * log10(n), -n / ln(10), 0.5 * log10(n), 0.5 * log10(2 * pi)]
    a("step 6", _all([(size, "1134.09"), (parts[0], "1349.49"), (sum(parts[:2]), "1132.34"), (sum(parts[:3]), "1133.69"), (sum(parts), "1134.09"), (parts[0] - size, "215"), (10 ** (size - sum(parts[:2])), "56"), (10 ** (size - sum(parts[:3])), "2.5"), (100 * (10 ** (size - sum(parts)) - 1), "0.02"), (sqrt(1000 * pi), "56")]), says="| all four | 1,134.09 | right to 0.02 per cent |")
    y = lambda p: F(1, 2 * p + 1)
    a("proof", all(y(p) ** 2 / (1 - y(p) ** 2) / 3 == F(1, 12) * (F(1, p) - F(1, p + 1)) for p in range(1, 20)) and all(0 < logfact(k) - ln(_stir(k)) < 1 / (12 * k) for k in range(1, 60)), says="So from n on, ln uₙ can fall by less than 1/(12n) altogether.")

    tail = lambda b: 0.5 * math.erfc(b / sqrt(2))
    count = 10 * 86400 * 365.25 * 10
    a("example 1, the formula", _all([(1 / 16, "0.0625"), (3 / 256, "0.0117"), (15 / 4096, "0.0037"), (105 / 65536, "0.0016"), (1 - 1 / 16 + 3 / 256 - 15 / 4096, "0.9456"), (tail(4) * sqrt(2 * pi) * 4 * exp(8), "0.9466"), (count / 1e9, "3.156"), (ln(count), "21.872")]), says="The first four give 0.9456, and the true factor is 0.9466.")
    low, high = 5.0, 8.0
    for _ in range(60):
        low, high = ((low + high) / 2, high) if tail((low + high) / 2) * count > 1 else (low, (low + high) / 2)
    a("example 1, the mark", _all([(sqrt(2 * 21.872), "6.61"), (ln(2.5066 * 6.61), "2.808"), (sqrt(2 * 19.064), "6.175"), (ln(2.5066 * 6.175), "2.739"), (sqrt(2 * 19.133), "6.186"), (1 - 6.186**-2 + 3 * 6.186**-4, "0.976"), (ln(0.976), "-0.024"), (ln(2.5066 * 6.186), "2.741"), (21.872 - 2.741 - 0.024, "19.107"), (sqrt(2 * 19.107), "6.182"), (low, "6.1818"), (count * tail(6), "3"), (10 / (count * tail(6.5)), "79")]), says="A computer finds 6.1818.")
    p = 0.03
    main = 1000 * (p * log2(1 / p) + (1 - p) * log2(1 / (1 - p)))
    a("example 2", _all([(main, "194.4"), (0.5 * log2(2000 * pi * p * (1 - p)), "3.76"), (log2(comb(1000, 30)), "190.63"), (194.4 - 3.8, "190.6"), (30 * log2(1000 / 30), "151.8"), (151.8 + 43.2, "195.0"), (log2(fact(30)), "107.7"), (300 - 107.7 - 190.6, "1.7")]) and all(log2(comb(1000, k)) < 1000 * (k / 1000 * log2(1000 / k) + (1 - k / 1000) * log2(1000 / (1000 - k))) < k * log2(1000 / k) + k / ln(2) for k in range(1, 1000, 7)), says="194.4 − 3.8 = 190.6. (The exact value is 190.63.)")
    a("example 3", _all([(ln(comb(1000, 500)), "689.5"), (1000 * ln(2), "693.1"), (1 / sqrt(500 * pi), "0.02523"), (_coins(500), "0.025225"), (sqrt(500 * pi), "39.6")]), says="The exact chance is 0.025225.")
    a("wrong ideas", rounds_to(fact(10) - _stir(10), "30104") and 0.99e16 < fact(20) - _stir(20) < 1.02e16 and rounds_to(1 - _stir(2) / 2, "0.04") and rounds_to(1 / ln(10), "0.434"), says="At n = 10 Stirling's formula misses by 30,104.")

    whole = 365 * log10(365) - 0.4342945 * 365 + 0.5 * log10(730 * pi)
    a(1, len(str(fact(365))) == 779 and str(fact(365)).startswith("251041") and _all([(365 * log10(365), "935.23690"), (0.4342945 * 365, "158.51749"), (0.5 * log10(730 * pi), "1.68024"), (10**0.39965, "2.5099"), (2.5099 * (1 + 1 / 4380), "2.5105")]) and abs(whole - 778.39965) < 2e-5, says="(a) 365!, with 779 digits. (b) 2.5. (c) 2.510 · 10⁷⁷⁸.")
    a(2, fact(268) < 100**268 and fact(269) > 100**269 and all(fact(k) < 100**k for k in range(2, 269)) and _all([(100 * math.e, "271.8"), (0.5 * ln(2 * pi * 270), "3.72"), (271.8 * exp(-3.72 / 270), "268.1"), (fact(100) / 100**100 * 1e43, "9.3"), (float(F(fact(268), 100**268)), "0.917"), (float(F(fact(269), 100**269)), "2.47")]), says="(a) From 101 on, but it is not larger yet. (b) About 272. (c) 269. (d) By the factor 9.3 · 10⁻⁴³.")
    a(3, _all([(sqrt(160) - 10, "2.6491"), (sqrt(10600) - 100, "2.9563"), (3 - 0.45, "2.55"), (3 - 0.045, "2.9550"), (1 / 9, "0.11111"), (1 / 99, "0.010101"), (10 * ln(1.1), "0.9531"), (100 * ln(1.01), "0.995033")]), says="(a) 3 − 9/(2n). (b) 1/n + 1/n². (c) 1 − 1/(2n).")
    a(4, _all([(729 * exp(-6), "1.8070"), (sqrt(1.5), "1.2247"), (1.8070 * 1.2247 * 2.5066, "5.547"), (720 / 128, "5.625"), (1 - 5.547 / 5.625, "0.014"), (1 / 72, "0.014"), (_sum(lambda i: (i / 500) ** 6 * exp(-i / 250) / 500, 1, 15000), "5.625")]), says="(a) At 3, height 1.807. (b) 1.225. (c) 5.547 instead of 5.625.")
    least = lambda x: sqrt(2 * pi * x) * exp(-x)
    a(5, _handbook(20, 4) == F(95425, 100000) and _handbook(20, 5) == F(95440, 100000) and 0.95425 < true[20] < 0.95440 and next(m for m in range(1, 20) if fact(m) / 20**m < 1e-5) == 7 and rounds_to(float(_handbook(20, 7)), "0.954374") and least(14) > 5e-6 > least(15) and len(str(fact(59) // 2**59)) == 63 and 0.5 < true[2] < 1 and _all([(true[2], "0.7227"), (true[20], "0.954371"), (least(14) * 1e6, "7.8"), (least(15) * 1e6, "3.0")]), says="(a) Between 0.95425 and 0.95440. (b) Seven. (c) From x = 15. (d) Do not add up more, use another method.")
    exact = lambda n: exp(n * ln(n) - n - logfact(n))
    a(6, _all([(1 / sqrt(72 * pi), "0.0665"), (sqrt(72 * pi), "15.04"), (52 / 15.04, "3.5"), (0.0665 * (1 - 1 / 432), "0.0663"), (exact(36), "0.066337"), (1 / sqrt(288 * pi), "0.033")]) and close(sqrt(144 / 36), 2) and all(exact(36) >= exp(-36 + k * ln(36) - logfact(k)) - 1e-15 for k in range(100)), says="(a) 1/√(2πn). (b) 0.0665, three or four times a year. (c) With the factor 1 − 1/(12n). (d) Half as likely. (e) Height divided by area.")
    a(7, _all([(comb(100, 60) / comb(100, 50), "0.1362"), (exp(-2), "0.1353"), (sqrt(1e22) / 2 / 1e10, "5"), (2 * 25e36 / 1e22 / 1e15, "5"), (5e15 / ln(10) / 1e15, "2")]) and close(5e10 / 5e21, 1e-11), says="(c) 5 · 10¹⁰, one part in 10¹¹. (d) $$e^{-5 \\cdot 10^{15}}$$. (e) In one with a few hundred molecules.")
    even = lambda n, r: fact(r * n) / fact(n) ** r / r ** (r * n)
    a(8, _all([(even(10, 3), "0.02696"), (sqrt(3) / (20 * pi), "0.02757"), (sqrt(3) / (20 * pi) / even(10, 3) - 1, "0.022"), (2 / 90, "0.022"), (even(10, 4), "0.0039"), (2 / (20 * pi) ** 1.5, "0.0040")]) and F(1, 36) - F(3, 12) == F(-2, 9), says="(a) 0.02696. (b) √3/(2πn). (c) 2.2 per cent, from −2/(9n). (d) Like $$n^{-3/2}$$.")
    rows = lambda n: comb(2 * n, n) // (n + 1)
    a(9, rows(3) == 5 and rows(10) == 16796 and _all([(0.5 * log2(pi), "0.83"), (1.5 * log2(1000), "14.95"), (log2(rows(1000)), "1984.2"), (2000 - log2(rows(1000)), "16"), (sqrt(pi) * 1000**1.5 / 1000, "56"), (log2(rows(10)), "14.04"), (20 - 4.98 - 0.83, "14.19")]), says="(b) 2n − 1.5 log₂ n − 0.83. (c) 16 bits. (d) One in 56,000, and that is only 16 bits.")
    ten = math.radians(10)
    m = ln(2) / -ln(math.cos(ten))
    light = lambda w: _sum(lambda i: math.cos((i + 0.5) * w / 4000) ** m * w / 2000, 0, 3999)
    a(10, _all([(m, "45.3"), (-ln(math.cos(ten)), "0.015309"), (1 / sqrt(m), "0.1486"), (math.degrees(1 / sqrt(m)), "8.5"), (0.1486 * 2.5066, "0.3725"), (ten / 0.14861, "1.174"), (math.erf(1.174 / sqrt(2)), "0.760"), (light(pi / 2), "0.3705"), (light(ten) / light(pi / 2), "0.764"), (sqrt(2 * pi) / 2, "1.25"), (0.37252 / light(pi / 2) - 1, "0.0055"), (1 / (4 * m), "0.0055")]), says="(a) 45.3. (b) 0.149, or 8.5°. (c) 0.3725. (d) 76 per cent. (e) 2.51, because the hill is as wide as the range.")
    a(11, F(1, 24) - F(2, 12) == F(-1, 8) and _all([(1 / sqrt(50 * pi), "0.079788"), (0.079788 * (1 - 1 / 400), "0.079589"), (_coins(50), "0.0795892"), (1 / sqrt(5 * pi) * (1 - 1 / 40), "0.24601"), (252 / 1024, "0.24609"), (10000 / pi, "3183")]) and _coins(3183) > 0.00999 and _coins(3185) < 0.01 and all(exp(-1 / (6 * k)) < _coins(k) * sqrt(pi * k) < exp(1 / (24 * k)) for k in range(1, 200)), says="(b) 0.07979 and 0.07959. (c) From about 6,370 tosses. (d) Between $$e^{-1/(6n)}$$ and $$e^{1/(24n)}$$ times 1/√(πn).")
    h10 = float(_harm(10)) if callable(globals().get("_harm")) else math.fsum(1 / k for k in range(1, 11))
    a(12, _all([(h10, "2.928968254"), (ln(10), "2.302585093"), (2.928968254 - 2.302585093 - 0.05 + 0.000833333 - 0.000000833, "0.577215661"), (0.5772156649 * 1e9 - 577215661, "4"), (sqrt(1 / (12 * 4e-9)), "4564"), (1 / 252e6 * 1e9, "4")]), says="(a) 1/(6p³), together 1/(12n²). (c) 0.57721566. (d) About 4,600. (e) You stop long before the terms grow.")
    half = lambda x: float(_handbook(x, x) + F((-1) ** x * fact(x), 2 * x**x))
    a(13, _all([(float(_handbook(5, 5)), "0.8704"), (half(5), "0.8512"), (true[5], "0.852111"), (true[5] - half(5), "0.0009"), (0.8704 - true[5], "0.018"), (float(_handbook(10, 10)), "0.915456"), (half(10), "0.915638"), (true[10], "0.915633"), ((half(10) - true[10]) * 1e6, "4.4"), (true[10] - float(_handbook(10, 10)), "0.00018"), ((0.8704 - true[5]) / 0.0384, "0.476"), ((true[10] - float(_handbook(10, 10))) / 0.00036288, "0.488")]), says="(b) At t = x, and there it is ½. (c) Half of the next term. (d) 0.8512 and 0.915638.")

    r = lambda n: logfact(n) - ln(_stir(n))
    a("paper, both sides", all(1 / (12 * k + 1) < r(k) < 1 / (12 * k) and r(k) > 1 / (12 * k + 0.66) for k in range(1, 40)) and all(3 * (2 * p + 1) ** 2 - 1 == 12 * p * p + 12 * p + 2 and (p + F(1, 12)) * (p + F(13, 12)) * 12 == 12 * p * p + 14 * p + F(13, 12) for p in range(1, 9)), says="So the same proof even gives 1/(12n + 0.66).")
    a("paper, by hand", _all([(exp(1 / 121), "1.0082987"), (exp(1 / 120), "1.0083682"), (3598695.62 * exp(1 / 121), "3628560"), (3598695.62 * exp(1 / 120), "3628810"), (1 / (12000 * 12001) * 1e9, "7"), (1 / 1200 - 2 / 601, "-0.0024945"), (1 / 1201 - 2 / 600, "-0.0025007"), (0.07978846 * exp(-0.0024945), "0.0795897"), (_coins(50), "0.0795892"), (12 * 0.0546, "0.655"), (12 * 0.0546**2 + 36 * 0.0546, "2.00"), (exp(11 / 12), "2.501"), (exp(12 / 13), "2.517"), (r(10), "0.0083306"), (1 / 121, "0.0082645"), (1 / 120, "0.0083333")]) and 12 * 0.0545**2 + 36 * 0.0545 < 2 and 0.0795891 < 0.07978846 * exp(-0.0025007) < _coins(50), says="so a ≥ 0.0546. Then 12a = 0.655.")


# ----- Stage 11 mixed practice -----


@page(S + "mixed-practice/")
def _(a):
    ln, exp, sqrt, sin, cos, tan, pi, fact = math.log, math.exp, math.sqrt, math.sin, math.cos, math.tan, math.pi, math.factorial

    def strips(f, p, q, n=20000):
        h = (q - p) / n
        return h * math.fsum(f(p + (i + 0.5) * h) for i in range(n))

    # 1 six series
    a(1, sum(F(1, n * (n + 2)) for n in range(1, 40)) == F(1, 2) * (1 + F(1, 2) - F(1, 40) - F(1, 41)) and rounds_to(float(sum(F(1, n * (n + 2)) for n in range(1, 5))), "0.567") and rounds_to(0.5 * (1 / 5 + 1 / 6), "0.183") and rounds_to((1e5 / (1e5 + 1)) ** 1e5, "0.3679") and all((n + 1) ** 3 / (3 * n**3) < 0.67 for n in range(4, 50)), says="(a) No. (b) Yes. (c) Yes, conditionally. (d) No, the terms go to 1/e. (e) Yes. (f) Yes, ¾.")
    # 2 one coin
    a(2, F(1, 4) / (1 - F(1, 4)) == F(1, 3) and close(math.fsum(n * 0.75 * 0.25 ** (n - 1) for n in range(1, 60)), 4 / 3) and F(4, 3) * 2 == F(8, 3) and all(2**k % 3 for k in range(1, 60)), says="(a) Yes. (b) 0. (c) 8/3 tosses. (d) It gives ½, ¼, ¼, and no fixed number of tosses gives ⅓.")
    # 3 hiking app
    way = lambda s: sqrt(1 + s * s)
    a(3, all(0 < 1 + s * s / 2 - way(s) < s**4 / 8 for s in (0.05, 0.1, 0.25, 0.5, 0.9, 1)) and _all([(0.008**0.25, "0.299"), (math.degrees(math.atan(0.299)), "17"), (12000 * (way(0.25) - 1), "369"), (12000 * 0.25**4 / 8, "5.9"), (375 - 12000 * (way(0.25) - 1), "5.7"), (1.5 - sqrt(2), "0.086")]) and close(12000 * 0.0625 / 2, 375) and close((0.09 + 0.01) / 2, 0.05), says="(a) Too long, by at most s⁴/8. (b) 0.299. (c) 375 metres, right would be 369. (d) The mean of the squares counts, not the square of the mean.")
    # 4 limits
    x = 1e-2
    a(4, close((sqrt(1 + x) - 1 - x / 2) / x**2, -1 / 8, 0.01) and close((x - tan(x)) / x**3, -1 / 3, 0.001) and close(1e4 * (exp(x) - 1 - x), 0.5, 0.01) and _all([((cos(0.1) - exp(-0.005)) / 1e-4, "-0.0831"), (exp(1e6 * math.log1p(1e-3) - 1000), "0.6067"), (exp(-0.5), "0.607")]) and F(1, 24) - F(1, 8) == F(-1, 12), says="(a) −⅛. (b) −⅓. (c) ½. (d) −1/12. (e) 0.607, not 1.")
    # 5 cable
    field = lambda signs, r=0.5, d=0.003: 2 * sum(s / (r + k * d) for k, s in enumerate(signs))
    a(5, _all([(field((1,)), "4.0"), (field((1, -1)), "0.02386"), (2 * 0.003 / 0.25, "0.024"), (field((1, -1, -1, 1)), "0.00056"), (2 * 4 * 0.003**2 / 0.125, "0.00058"), (math.degrees(math.atan(4 / 20)), "11")]) and -1 - 2 + 3 == 0 and -1 - 4 + 9 == 4, says="(a) 4 microtesla. (b) 0.2 I d/r², 0.024. (c) 0.8 I d²/r³, 0.00058. (d) No, the two currents cancel in the ring.")
    # 6 true or false
    alt = math.fsum((-1) ** n / sqrt(n) for n in range(1, 40001))
    a(6, all(F(n, n + 1) < 1 for n in range(1, 50)) and abs(alt + 0.6049) < 0.003 and _harm(1000) > 7.4, says="(a) False. (b) False. (c) True. (d) False. (e) True. (f) False.")
    # 7 names in a hat
    good = lambda n: sum(1 for p in itertools.permutations(range(n)) if all(p[i] != i for i in range(n)))
    part = lambda n: sum(F((-1) ** k, fact(k)) for k in range(n + 1))
    a(7, all(F(good(n), fact(n)) == part(n) for n in range(2, 8)) and good(3) == 2 and part(4) == F(9, 24) and abs(float(part(10)) - exp(-1)) < 1 / fact(11) and _all([(exp(-1), "0.367879"), (float(part(10)), "0.3678795"), (1e9 / fact(11), "25")]), says="(b) 0.367879, within 0.000000025. (c) Neither, it is the same. (d) e times, about 2.7.")
    # 8 tower
    high = lambda n: math.fsum(1 / sqrt(k) for k in range(1, n + 1))
    a(8, _all([(high(32), "9.94"), (high(33), "10.12"), (11.46**2 / 4, "32.8"), (math.fsum(k**-1.5 for k in range(1, 11)), "1.99534"), (2 / sqrt(10.5), "0.61721"), (1.99534 + 0.61721, "2.61255"), (2 / sqrt(11) + 0.5 / 11**1.5, "0.61673"), (math.fsum(k**-1.5 for k in range(1, 20001)) + 2 / sqrt(20000.5), "2.61238"), (2 * 1000 - 1.46, "1998.54"), (high(12), "5.6")]), says="(a) No limit, 33 cubes for 10 metres. (b) No limit. (c) Between 2.6120 and 2.6126 cubic metres. (d) Both are right.")
    # 9 digits of a root
    a(9, F(49, 25) == 2 * F(49, 50) and F(49, 16) == 3 * F(49, 48) and close(1.4 * (1 + 0.01 + 0.00015 + 0.0000025 + 0.00000004375), 1.41421356125, 1e-13) and _all([(63 / 256 * 0.02**5 * 1e10, "7.9"), (1.4 * 7.9 / 0.98 * 0.1 + 0.05, "1.2"), (1.41421356125 + 1.4 * 7.875e-10, "1.4142135624"), (1.75 * (1 - 1 / 96 + 3 / 8 / 48**2 - 5 / 16 / 48**3), "1.7320507"), (sqrt(3), "1.7320508"), (1 - 1 / 96 + 3 / 8 / 48**2 - 5 / 16 / 48**3, "0.9897433")]) and 0 < sqrt(2) - 1.41421356125 < 1.2e-9, says="(b) 1.41421356125. (c) At most 1.2 · 10⁻⁹. (d) 1.7320507, and seven digits are right.")
    # 10 portrait
    g, at, u = lambda x: 2 * sin(x - 0.5), (2 * sin(0.5), 2 * cos(0.5)), 3
    two = at[0] + at[1] * u - at[0] / 2 * u**2
    a(10, _all([(at[0], "0.96"), (at[1], "1.76")]) and abs(two - at[1] / 6 * u**3 - g(4)) > abs(two - g(4)), says="(a) x = 1. (b) C 1, A 2, B 3. (c) +, +, −, −. (d) No, that far away the order promises nothing.")
    # 11 echo
    a(11, _all([(68 / 340, "0.2"), (pi**2 / 6, "1.645"), (1 / 0.01645, "60.8"), (100 * math.fsum(1 / n**2 for n in range(1, 61)) / (pi**2 / 6), "98.995"), (100 * math.fsum(1 / n**2 for n in range(1, 62)) / (pi**2 / 6), "99.012"), (-ln(0.1), "2.30"), (_harm(300), "6.28"), (exp(20 - 0.5772) / 1e8, "2.7"), (exp(20 - 0.5772) / 5 / 86400 / 365.25, "1.7"), (math.fsum(0.9**n / n for n in range(1, 400)), "2.3026")]), says="(a) Every 0.2 seconds. (b) 1.645. (c) After 61. (d) Only on paper, it grows like a logarithm. (e) 2.30.")
    # 12 radii
    away = lambda c, *bad: min(abs(c - b) for b in bad)
    a(12, away(0, 3j, -3j) == 3 and away(4, 3j, -3j) == 5 and away(2, -1) == 3 and away(1, 1 + 2j, 1 - 2j) == 2 and abs(cmath.exp(2j * pi) - 1) < 1e-12 and (1 + 2j) ** 2 - 2 * (1 + 2j) + 5 == 0, says="(a) 3. (b) 5. (c) π/2. (d) 3. (e) 2π. (f) 2.")
    # 13 arched roof
    arch = lambda w, h: 2 * strips(lambda s: sqrt(1 + (8 * h * s / w**2) ** 2), 0, w / 2)
    a(13, F(64, 24) == F(8, 3) and F(2 * 4096, 8 * 160) == F(32, 5) and _all([(16 * 8 / 3 / 64, "0.6667"), (16 * 32 / 5 / 8**4, "0.0250"), (16 * (1 + 8 / 3 / 64), "16.6667"), (16 * (1 + 8 / 3 / 64 - 32 / 5 / 8**4), "16.6417"), (arch(16, 2), "16.6437"), (sqrt(0.6), "0.77"), (arch(16, sqrt(0.6)), "16.099"), (sqrt(0.6) / 16, "0.048"), (16 * 6.4 * 0.0484**4, "0.0006")]), says="(c) Between 16.6417 and 16.6667 metres. (d) About 77 centimetres.")
    # 14 photons
    count = strips(lambda s: s * s / math.expm1(s), 0, 60)
    energy = strips(lambda s: s**3 / math.expm1(s), 0, 60)
    a(14, _all([(count, "2.404"), (energy, "6.494"), (pi**4 / 15, "6.494"), (energy / count, "2.70"), (1 / 1.202, "0.83"), (6 / 6.494, "0.92")]) and close(count, 2 * math.fsum(1 / n**3 for n in range(1, 3000)), 1e-6), says="(b) 2(1 + 1/8 + 1/27 + …). (c) 2.70 kT. (d) 83 and 92 per cent. It is the law for blue light.")
    # 15 the perfect die
    a(15, _all([(float(F(fact(600), fact(100) ** 6 * 6**600)) * 1e7, "2.46"), (sqrt(6) / (200 * pi) ** 2.5 * 1e7, "2.5"), (exp(-0.81), "0.44"), (float(F(fact(100) ** 2, fact(91) * fact(109))), "0.446"), (sqrt(600 * 5 / 36), "9")]), says="(a) 2.5 · 10⁻⁷. (b) 0.44 times as likely. (c) Because an invented table looks like this much more often than an honest one. (d) Deviations of about 9.")
    # 16 robot
    z = cmath.exp(1j * pi / 3)
    walk = sum(z**n / n for n in range(1, 1001))
    slow = -cmath.log(1 - cmath.exp(1j * math.radians(0.6)))
    a(16, abs(-cmath.log(1 - z) - 1j * pi / 3) < 1e-12 and close(abs(1 - z), 1) and abs(sum(z**n for n in range(1, 7))) < 1e-12 and abs(walk.real + 0.001) < 0.00001 and _all([(walk.imag, "1.047"), (pi / 3, "1.047"), (slow.real, "4.56"), (slow.imag, "1.57"), (abs(slow), "4.8"), (2 * sin(math.radians(0.3)), "0.01047"), (math.degrees(cmath.phase(1 - cmath.exp(1j * math.radians(0.6)))), "-89.7")]), says="(a) Endless. (b) Yes, by Dirichlet's rule. (c) 1.047 metres north of the start. (d) Yes, but 4.8 metres away, and only after long loops.")
    # 17 the dial
    mean = lambda p: ((2**p + 8**p) / 2) ** (1 / p)
    a(17, close(mean(1), 5) and close(mean(-1), 3.2) and close(mean(1e-6), 4, 1e-6) and _all([(mean(0.1), "4.0972"), (mean(-0.1), "3.905"), (ln(2) ** 2, "0.4805"), (4 * 1.024, "4.096")]) and mean(1e-17) == 1, says="(a) 5 and 3.2. (b) √(ab), here 4. (c) M ≈ 4(1 + 0.24p). (d) The digits of p are rounded away.")
    # 18 sled
    v, n = 0.0, 4000
    seen = {}
    for i in range(4 * n):
        t, h, rate = i / n, 1 / n, lambda t, v: t - v * v
        k1 = rate(t, v)
        k2 = rate(t + h / 2, v + h * k1 / 2)
        k3 = rate(t + h / 2, v + h * k2 / 2)
        k4 = rate(t + h, v + h * k3)
        v += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        seen[i + 1] = v
    c = [F(0)] * 16
    for k in range(15):
        c[k + 1] = (F(k == 1) - sum(c[i] * c[k - i] for i in range(k + 1))) / (k + 1)
    a(18, [c[k] for k in (2, 5, 8, 11, 14)] == [F(1, 2), F(-1, 20), F(1, 160), F(-7, 8800), F(1, 9856)] and 0.45545 < seen[n] < 0.45556 and _all([(seen[n], "0.455545"), (seen[4 * n], "1.931"), (8800 / 7 / 9856, "0.1276"), (7.84 ** (1 / 3), "1.99"), (7 / 8800, "0.00080"), (1 / 9856, "0.0001")]) and close(2 - 1 / 16, 1.9375), says="(a) t²/2 − t⁵/20. (b) About 0.4555. (c) √t − 1/(4t), at t = 4 about 1.94. (d) The radius is only about 2, because of a bad place at t = −1.99.")
    # 19 board game
    p = [F(1)]
    for k in range(1, 41):
        p.append(sum(p[max(0, k - 6) : k]) / 6)
    a(19, p[2] == F(7, 36) and all(p[k + 1] == p[k] * F(7, 6) for k in range(1, 6)) and max(p[1:]) == p[6] and _all([(float(p[1]), "0.167"), (float(p[2]), "0.194"), (float(p[3]), "0.227"), (float(p[6]), "0.360"), (float(p[7]), "0.254"), (float(p[20]), "0.2856"), (float(p[40]), "0.28571"), (2 / 7, "0.2857")]), says="(a) 0.167, 0.194, 0.227; field 6 with 0.360. (c) It goes to 2/7. (d) A mean roll is 3.5 fields.")
    # 20 counter
    y = 0.1
    low, high_ = 0.1, 3.5
    for _ in range(200):
        low, high_ = y * exp(low), ln(high_ / y)
    a(20, _all([(1e4 * (y + y * y), "1100"), (1e4 * (y + y * y + 1.5 * y**3), "1115"), (1e4 * low, "1118"), (1e4 * high_, "35772"), (1e4 / math.e, "3679"), (0.11183 * exp(-0.11183), "0.1000"), (3.5772 * exp(-3.5772), "0.1000"), (1 / math.e, "0.368")]) and F(3**2, fact(3)) == F(3, 2) and close((1 + 1 / 5000) ** 4999, math.e, 1e-3), says="(a) y + y² + (3/2)y³. (b) 1,000, 1,100, 1,115; exactly 1,118. (c) 1/e. (d) There the counter reaches its top. The same reading can also mean 35,772.")
    # 21 millionth prime
    q = 15e6
    steps = []
    for _ in range(6):
        q = 1e6 * (ln(q) - 1)
        steps.append(q)
    a(21, _all([(ln(15e6), "16.5236"), (steps[0] / 1e6, "15.524"), (steps[1] / 1e6, "15.558"), (steps[-1] / 1e6, "15.560"), (ln(1e6), "13.8155"), (ln(13.8155), "2.6258"), ((13.8155 + 2.6258 - 1), "15.441"), (steps[-1] / 15485863 - 1, "0.005"), (1 - 15.441e6 / 15485863, "0.003")]), says="(b) 15.56 million. (c) 15.44 million. (d) (c), but by luck.")
    # 22 x to the x
    six = [F((-1) ** (n - 1), n**n) for n in range(1, 7)]
    a(22, _all([(strips(lambda s: s**s, 0, 1, 100000), "0.783431"), (float(sum(six)), "0.78343"), (math.fsum(1 / n**n for n in range(1, 12)), "1.29129"), (strips(lambda s: s**-s, 0, 1, 100000), "1.29129"), (1e7 / 7**7, "12")]) and close(strips(lambda s: (s * ln(s)) ** 3, 0, 1, 100000), -6 / 4**4, 1e-4), says="(c) 1 − 1/2² + 1/3³ − … = 0.78343. (d) At most 1/e. (e) The same with plus signs, 1.29129.")
    # 23 a high power
    wave = lambda n: 2 * strips(lambda s: (sin(s) / s) ** n, 0, 200, 100000)
    a(23, F(1, 120) - F(1, 72) == F(-1, 180) and F(27, 180) == F(3, 20) and _all([(wave(10), "1.35220"), (sqrt(0.6 * pi), "1.3729"), (1.3729 * 0.985, "1.3523"), (sqrt(3 * pi), "3.0700"), (sqrt(3 * pi) * (1 - 3 / 40), "2.8397"), (wave(4), "2.0944"), (sqrt(1.5 * pi), "2.1708"), (sqrt(1.5 * pi) * (1 - 3 / 80), "2.0894"), (0.217**2, "0.047"), (-sin(4.4934) / 4.4934, "0.217")]), says="(a) −x²/6 − x⁴/180. (b) Width √(3/n), area √(6π/n). (c) 1.3729. (d) For n = 10 yes, for n = 2 no.")
    # 24 one wrong digit
    s50 = 4 * math.fsum((-1) ** k / (2 * k + 1) for k in range(50))
    many = 4 * math.fsum((-1) ** k / (2 * k + 1) for k in range(500000))
    a(24, f"{many:.15f}" == "3.141590653589793" and rounds_to(s50, "3.121594652591") and close(3.121594652591 + 0.02 - 1 / 500000, 3.141592652591, 1e-13) and abs(3.141592652591 + 5 / (16 * 50**5) - pi) < 2e-12 and close(500000**-3 / 4, 2e-18), says="(a) One wrong digit, then right ones again. (c) c = −¼. (d) 1/N is a single digit here, and the next term stands in the 18th place. (e) 3.14159265.")


# ----- Stage 11 paper lab -----


@page(S + "paper-lab/")
def _(a):
    ln, exp, sqrt, sin, cos, pi, fact = math.log, math.exp, math.sqrt, math.sin, math.cos, math.pi, math.factorial
    light = lambda b, c: (1 - b * c) / sqrt(1 - b * b)
    curly = lambda b: 1 / sqrt(1 - b * b) - 1

    def ladder(al, be, ga, de):
        p = al
        q = p * al - 2 * be
        r = q * al - p * be + 3 * ga
        return p, q, r, r * al - q * be + p * ga - 4 * de

    def factors(s, n):
        value = 1
        for k in range(1, n + 1):
            value *= 1 - (s / (k * pi)) ** 2
        return value

    # 1 one flash
    a(1, close(light(0.6, 1), 0.5) and close(light(0.6, -1), 2) and close(light(0.6, 0), 1.25) and close(light(0.3, -1), sqrt(1.3 / 0.7)) and close(light(0.6, 1 / 3), 1) and rounds_to(math.degrees(math.acos(1 / 3)), "70.5") and abs(light(0.01, 0.4) - (1 - 0.004 + 0.00005)) < 1e-6 and close((1 - sqrt(1 - 1e-4)) / 0.01, 0.005, 1e-3), says="(a) 0.5, 2 and 1.25. (b) The factor of the pitch, lesson 11.4. (c) 1 − b cos φ + b²/2; only the first order knows the direction. (d) 70.5°; for small b the cosine is about b/2.")
    # 2 two flashes
    a(2, close(light(0.6, 1) + light(0.6, -1), 2.5) and close(2 / 0.8, 2.5) and close(light(0.6, 0.37) + light(0.6, -0.37), 2.5), says="(a) It cancels. (b) 2.5 on both ways. (c) The body stays at rest. (d) L; the effect begins with the second order.")
    # 3 two books
    a(3, 137 - 2.5 == 134.5 and 134.5 - 98 == 36.5 and 187 - 100 == 87 and 184.5 - 98 == 86.5 and close(2 * curly(0.6), 0.5), says="(a) 98, 134.5; 37 and 36.5. (b) 187, 184.5; the difference 0.5 stays. (c) No. (d) K₀ − K₁ would no longer be known.")
    # 4 the bracket
    a(4, close(curly(0.2), 0.02 + 3 / 8 * 0.2**4 + 5 / 16 * 0.2**6, 1e-4) and _all([(0.75 * 0.0001**2 * 1e9, "7.5"), (0.75 * 0.01, "0.0075"), (sqrt(0.01 / 0.75), "0.115"), (0.115 * 300000 / 1000, "34"), (0.18 + 3 / 8 * 0.6**4, "0.2286"), (curly(0.1), "0.0050378")]) and close(curly(0.6), 0.25), says="(a) ½b² + ⅜b⁴ + (5/16)b⁶ + … (b) In v/V. (c) ¾b²; 7.5 · 10⁻⁹ and 0.75 per cent. (d) Up to 0.115 of the speed of light.")
    # 5 exact or not
    a(5, close(0.5 / curly(0.6), 2) and rounds_to(0.5 / 0.18, "2.78") and close(curly(1e-3) / (1e-6 / 2), 1, 1e-5), says="(a) m₀ − m₁ = L/V². (b) The mass is a limit for v → 0, so the result is exact. (c) The bracket cancels, nothing is neglected. (d) Because every reader trusted ½mv².")
    # 6 momentum
    a(6, close(light(0.6, -1) - light(0.6, 1), 1.5) and close(2 * 0.6 / 0.8, 1.5) and all(close((light(b, -1) - light(b, 1)) * sqrt(1 - b * b) / b, 2) for b in (0.01, 0.3, 0.9)), says="(a) (L/2)(1 ∓ b)/√(1 − b²); the backward one. (b) (L/V²)v/√(1 − b²), backwards. (c) The mass, by L/V². (d) The same, exactly. (e) Second order in the energy, first order in the momentum.")
    # 7 how much
    a(7, _all([(2.99792458**2, "8.98755"), (100 * (9 / 2.99792458**2 - 1), "0.14"), (15 * 3600 / 9e16 * 1e13, "6"), (1e-15 * 2000 / 6e-13, "3.3"), (4186 * 80 / 1000, "335"), (4186 * 80 / 9e16 * 1e12, "3.7"), (1 / 3.72e-12 / 1e9, "269"), (9e13 / 3.6e6 / 1e6, "25"), (25e6 / 3500, "7143"), (3.83e26 / 9e16 / 1e9, "4.3"), (1e10 * 3.156e7 / 1e17, "3.16"), (3.83e26 / 9e16 * 3.156e17 / 1e27, "1.3"), (100 * 1.343e27 / 2e30, "0.07")]), says="(a) It is V² in cm²/s²; 0.14 per cent too large. (b) 6 · 10⁻¹³ kilograms. (c) 3.7 · 10⁻¹² kilograms. (d) 25 million kilowatt-hours, about 7,000 households. (e) 4.3 million tonnes; 0.07 per cent.")
    # 8 radium
    a(8, 365.25 * 24 == 8766 and _all([(100 * 4.184e7 * 8766 / 1e13, "3.67"), (3.67e13 / 9e20 * 1e8, "4.1"), (1 / 0.041, "24"), (0.041 * 25, "1.0")]) and -1.4 - 4.4 < 0 < -1.4 + 4.4, says="(a) 4.1 · 10⁻⁸ grams. (b) About 25 years. (c) Lost gas, and the precision of the balance. (d) No deviation larger than a few parts in ten million; that is a strong test and no proof.")
    # 9 the tail
    ten = sum(F(1, k * k) for k in range(1, 11))
    corr = [F(1, 10), F(-1, 200), F(1, 6000), F(-1, 3 * 10**6), F(1, 42 * 10**7), F(-1, 30 * 10**9)]
    value = lambda n: float(ten + sum(corr[:n]))
    a(9, 1 + 2 * F(-1, 2) == 0 and 1 + 3 * F(-1, 2) + 3 * F(1, 6) == 0 and 1 + 4 * F(-1, 2) + 6 * F(1, 6) == 0 and 1 + 5 * F(-1, 2) + 10 * F(1, 6) + 5 * F(-1, 30) == 0 and rounds_to(float(ten), "1.549767731167") and abs(value(4) - 1.644934064501) < 2e-12 and abs(value(4) - pi**2 / 6) < 5e-9 and abs(value(6) - 1.644934066849) < 2e-12 and abs(value(6) - pi**2 / 6) < 1e-12 and close(sqrt(6 * 1.6449340668482264364), pi, 1e-15) and rounds_to(sqrt(6 * 1.644934066842264364), "3.141592653584") and "1.6449340668482264364".replace("066848", "06684", 1) == "1.644934066842264364", says="(a) One term more, 1/N². (b) a = −½, b = ⅙. (c) Behind the point seven digits with four corrections, eleven with six. (d) The translation, the 8 in the twelfth place. (e) It gets better, then worse; stop at the smallest term.")
    # 10 a polynomial
    al, be = F(1, 2) + F(1, 3) + F(1, 6), F(1, 6) + F(1, 12) + F(1, 18)
    a(10, al == 1 and be == F(11, 36) and al * al - 2 * be == F(7, 18) == F(1, 4) + F(1, 9) + F(1, 36) and ladder(4, 6, 4, 1) == (4, 4, 4, 4) and 16 - 24 + 16 + 4 == 12, says="(a) The sum is 1. (b) 7/18 on both ways. (c) It must be −4δ.")
    # 11 y = 1
    odd = sum(1 / (2 * k + 1) ** 2 for k in range(10))
    a(11, close(4 / pi * (pi / 4), 1) and close(2 * 4 / pi**2 * pi**2 / 8, 1) and _all([(odd, "1.2087"), (odd + 0.025, "1.2337"), (pi**2 / 8, "1.2337")]) and F(4, 3) * F(1, 8) == F(1, 6), says="(a) π/2 + 2πk; the curve touches there. (b) 1 − ⅓ + ⅕ − … = π/4. (c) 1 + 1/9 + 1/25 + … = π²/8. (d) π²/6.")
    # 12 another order
    new = math.fsum(1 / (8 * k + 1) + 1 / (8 * k + 5) - 1 / (4 * k + 3) for k in range(100000))
    a(12, _all([(new, "0.95868"), (pi / 4 + ln(2) / 4, "0.9587"), (4 / pi * 0.9587, "1.22"), (ln(2) / 4, "0.1733"), (pi / 4, "0.7854")]), says="(a) 0.9587, and the sum of the 1/A would be 1.22. (b) For windows that grow evenly on both sides. (c) No, that sum converges absolutely.")
    # 13 slips
    first = [sum((1 if k % 4 < 2 else -1) / (2 * k + 1) for k in range(n)) for n in range(13)]
    rows = [(1, 1), (2, 1), (4, -1), (5, -1), (7, 1), (8, 1), (10, -1), (11, -1), (13, 1), (14, 1), (16, -1), (17, -1)]
    second = lambda n: sum(sg / k for k, sg in rows[:n])
    four = sum(1 / (2 * k + 1) ** 4 for k in range(200))
    a(13, _all([(first[6], "1.1925"), (first[8], "1.0489"), (first[10], "1.1604"), (first[12], "1.0693"), (pi / (2 * sqrt(2)), "1.1107"), (2 * (1 / 9 + 1 / 11), "0.404"), (1.1107 - 0.404, "0.71"), (2 * pi / (3 * sqrt(3)), "1.2092"), (second(10), "1.2753"), (second(12), "1.1540"), (four, "1.0147"), (pi**4, "97.41"), (2 * four / pi**4, "0.0208"), ((pi / 2) ** 4, "6.088"), (2 * four / (pi / 2) ** 4, "0.3333")]) and all(close(sin(k * pi / 4), sqrt(0.5)) for k in (1, 3, -5, -7, 9, 11, -13, -15)), says="(a) 1 + ⅓ − ⅕ − 1/7 + 1/9 + 1/11 − …. (b) The signs of 1/9 and 1/11. (c) The sign of ⅛. (d) No; q instead of p.")
    # 14 the sine as a product
    p, q, r, _ = ladder(F(1, 6), F(1, 120), F(1, 5040), F(1, fact(9)))
    a(14, (p, q, r) == (F(1, 6), F(1, 90), F(1, 945)) and F(1, 540) - F(1, 720) + F(1, 1680) == F(1, 945) and _all([(pi**4 / 90, "1.0823"), (pi**6 / 945, "1.0173"), (1 + 1 / 16 + 1 / 81 + 1 / 256, "1.0788"), (1 / (3 * 4.5**3), "0.0037"), (1 - 0.0370 + 0.0080 - 0.0029 + 0.0014, "0.9695"), (pi**3 / 32, "0.9689")]), says="(a) π²/6. (b) 1/90, π⁴/90. (c) 1/945, π⁶/945. (d) The third powers cancel or alternate; the method is blind to this sum.")
    # 15 testing it
    a(15, F(3, 4) * F(15, 16) * F(35, 36) == F(175, 256) and _all([(2 / pi, "0.63662"), (175 / 256, "0.6836"), (factors(pi / 2, 10), "0.65195"), (100 * (0.6836 / 0.63662 - 1), "7"), (100 * (0.65195 / 0.63662 - 1), "2.4"), (exp(-0.25 / 10.5), "0.97647"), (0.65195 * 0.97647, "0.63661"), (factors(10, 10), "-0.145"), (sin(10) / 10, "-0.0544"), ((10 / pi) ** 2, "10.1"), (factors(10, 10) * exp(-0.965), "-0.0552"), (factors(10, 100) / (sin(10) / 10), "1.106"), (factors(10, 1000) / (sin(10) / 10), "1.010")]), says="(a) 2/π, Wallis' product. (b) 0.6836 and 0.65195; 7 and 2.4 per cent. (c) 0.63661. (d) The size of s²/π² counts; N must be much larger than it, about 100 for ten per cent.")
    # 16 complex zeros
    z = 0.7 + 1.3j
    a(16, abs(cmath.sin(z) - (sin(0.7) * math.cosh(1.3) + 1j * cos(0.7) * math.sinh(1.3))) < 1e-12 and close(abs(cmath.sin(z)) ** 2, sin(0.7) ** 2 + math.sinh(1.3) ** 2) and rounds_to(math.sinh(1), "1.175"), says="(a), (b) as shown. (c) Only at the multiples of π on the line. Yes.")
    # 17 the impostor
    sinc = math.sinh(pi) / pi
    a(17, F(-1, 6) + F(1, 12) == F(-1, 12) and _all([(math.sinh(pi), "11.549"), (sinc, "3.676"), (exp(-(pi**2) / 12), "0.4393"), (exp(-(pi**2) / 12) * sinc, "1.615"), (abs(factors(1j * pi, 10)), "3.3428"), (exp(1 / 10.5), "1.0999"), (3.3428 * 1.0999, "3.677"), (abs(factors(1j * pi, 100)) * exp(1 / 100.5), "3.67608"), (sinc, "3.67608")]), says="(a) The same zeros, and f(0) = 1. (b) π²/12. (c) A series can have a factor without zeros, a polynomial can't. (d) At s = iπ: 3.676 against 1.615; the product gives 3.677.")
    # 18 the second road
    area, coeff, good = F(1), F(1), True
    for n in range(1, 12):
        area, coeff = area * F(2 * n, 2 * n + 1), coeff * F(2 * n - 1, 2 * n)
        good = good and area * coeff / (2 * n + 1) == F(1, (2 * n + 1) ** 2)
    a(18, good and F(1, 2) * F(1, 3) * F(2, 3) == F(1, 9) and F(3, 8) * F(1, 5) * F(8, 15) == F(1, 25) and close(sum(1 / (2 * k + 1) ** 2 for k in range(20000)) + 1 / 80000, pi**2 / 8, 1e-8), says="(a) π²/8. (b) As shown. (c) 1/(2n + 1)², so the odd squares give π²/8. (d) Positive terms, bounded from both sides.")
    # 19 fractions
    row = [sum(math.gcd(i, j) == 1 for j in range(1, 11)) for i in range(1, 11)]
    a(19, row == [10, 5, 7, 5, 8, 3, 9, 5, 7, 4] and sum(row) == 63 and sum(math.gcd(i, j) == 1 for i in range(1, 101) for j in range(1, 101)) == 6087 and F(1, 4) * F(1, 81) == F(1, 18**2) and _all([(3 / 4 * 8 / 9 * 24 / 25 * 48 / 49, "0.627"), (6 / pi**2, "0.608")]), says="(a) 1/4, 1/r², 1 − 1/r². (b) 0.627 with four primes. (c) Every 1/n² exactly once. (d) 6/π² = 0.608. (e) 63 of 100.")
    # figures and code
    a("orchard", sum(math.gcd(i, j) == 1 for i in range(1, 21) for j in range(1, 21)) == 255, says="The filled dots are the trees that you can see")
    a("power station", rounds_to(3e9 * 3.156e7 / 9e16, "1.1"), says="The heat of a large power station weighs about a kilogram a year")
