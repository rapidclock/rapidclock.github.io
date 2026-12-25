"""Stage 2, Reading and reasoning: the answers of every page, computed again."""

from __future__ import annotations

import itertools
import math

from . import F, close, page, rounds_to, sig  # noqa: F401

S = "/math/reading-and-reasoning/"


@page(S + "reading-a-formula-aloud/")
def reading(a):
    rods = [20.1, 19.8, 20.4, 20.0, 19.7]
    mean = sum(rods) / 5
    squares = sum((x - mean) ** 2 for x in rods)
    a("problem", close(mean, 20.0) and close(sum(abs(x - mean) for x in rods) / 5, 0.2) and rounds_to(math.sqrt(squares / 5), "0.245") and rounds_to(math.sqrt(squares / 4), "0.274"), says=["0.274 mm   fail", "0.245 mm   pass"])
    a("step6", sum(i * i for i in range(1, 5)) == 30 and 1 + 4 + 9 == 14 and (1 + 2 + 3) ** 2 == 36 and math.prod(range(1, 5)) == 24)
    a("step7", close(squares, 0.30) and close(squares / 4, 0.075) and rounds_to(math.sqrt(0.06), "0.245"))
    a("step8", rounds_to((math.pi - 3.14) / math.pi * 100, "0.05") and rounds_to((math.pi - 3) / math.pi * 100, "4.5"))
    drag = lambda v: 0.5 * 1.2 * v * v * 0.30 * 2.2  # noqa: E731
    a("E1", close(drag(30), 356.4) and close(drag(36), 513.216) and close(drag(36) / drag(30), 1.44) and rounds_to(1.2**3, "1.73") and rounds_to(356.4 / 9.81, "36"), says=["356.4 \\text{ N}", "513.2"])
    x1 = F(1, 2) * (3 + F(10, 3))
    x2 = F(1, 2) * (x1 + 10 / x1)
    a("E2", x1 == F(19, 6) and x2 == F(721, 228) and rounds_to(x2, "3.16228") and rounds_to(float(x2) ** 2, "10.00002") and rounds_to(math.sqrt(10), "3.162278"), says="\\frac{721}{228}")
    pv = 101_325 * 0.001
    count = pv / (1.381e-23 * 293)
    moles = pv / (8.314 * 293)
    a("E3", sig(1.381e-23 * 293, 4) == 4.046e-21 and sig(count, 3) == 2.50e22 and rounds_to(8.314 * 293, "2436") and rounds_to(moles, "0.0416") and sig(moles * 6.022e23, 3) == 2.50e22 and rounds_to(6.022e23 * 1.381e-23, "8.316"), says="2.50 \\times 10^{22}")
    a(1, True, says="is defined as")
    a(2, 5**3 == 125 and 2 ** (3 + 1) == 16 and 9 - 4 == 5, says="(a) 125, (c) 16, (f) 5 s")
    a(3, sum(k * k for k in range(1, 5)) == 30 and sum(2**i for i in range(4)) == 15 and math.prod(range(1, 5)) == 24 and sum(2 * j - 1 for j in range(2, 6)) == 24, says="(a) 30, (b) 15, (c) 24, (d) 24, (e) $$3c$$")
    a.words(4)
    a(5, F(5, 2) ** -2 == F(4, 25) == F(16, 100), says="16% of the signal strength")
    w, g = [6, 4, 4, 2], [72, 85, 64, 90]
    a(6, sum(p * q for p, q in zip(w, g)) == 1208 and sum(w) == 16 and F(1208, 16) == F(151, 2) and F(sum(g), 4) == F(311, 4) and F(311, 4) - F(151, 2) == F(9, 4), says="(b) 75.5, (c) 2.25 points below the plain mean of 77.75")
    lrate = lambda s: 512**-0.5 * min(s**-0.5, s * 4000**-1.5)  # noqa: E731
    a(
        7,
        rounds_to(512**-0.5, "0.04419")
        and sig(4000**-1.5, 4) == 3.953e-6
        and [sig(s**-0.5, 4) for s in (1000, 4000, 16000)] == [0.03162, 0.01581, 0.007906]
        and [sig(s * 4000**-1.5, 4) for s in (1000, 4000, 16000)] == [0.003953, 0.01581, 0.06325]
        and [sig(lrate(s), 3) for s in (1000, 4000, 16000)] == [1.75e-4, 6.99e-4, 3.49e-4],
        says="about 0.000175, 0.000699 and 0.000349",
    )
    b1 = 1.004 * 12000 - 250
    b2 = round(1.004 * b1, 2) - 250
    b3 = round(1.004 * b2, 2) - 250
    a(8, close(b1, 11798) and close(b2, 11595.19) and close(b3, 11391.57) and close(0.004 * 12000, 48) and rounds_to(b1 - b2, "202.81") and rounds_to(b2 - b3, "203.62"), says="11,798.00, then 11,595.19, then 11,391.57. (c) 48 a month")
    a(9, rounds_to(1.524**3, "3.540") and rounds_to(1.524**1.5, "1.881") and rounds_to(5.203**3, "140.85") and rounds_to(5.203**1.5, "11.87"), says="about 1.88 years for Mars and 11.9 years for Jupiter")
    off = lambda x: (1 + x) ** 5 - (1 + 5 * x)  # noqa: E731
    a(10, rounds_to(1.01**5, "1.05101") and rounds_to(1.1**5, "1.61051") and close(1.5**5, 7.59375) and rounds_to(off(0.01) / 1.01**5 * 100, "0.1") and rounds_to(off(0.1) / 1.1**5 * 100, "6.9") and rounds_to(off(0.5) / 1.5**5 * 100, "54"), says="0.1%, 6.9% and 54% off")
    a(11, 9 + 16 + 25 == 50 and rounds_to(math.sqrt(50 / 3), "4.08") and rounds_to(math.sqrt(144 / 3), "6.93"), says="**Answer:** 4.08")
    a(12, rounds_to(2 * 20 / 9.81, "4.077") and rounds_to(math.sqrt(40 / 9.81), "2.02") and rounds_to(math.sqrt(40) / 9.81, "0.64"), says="(a) reading A, (b) about 2.0 seconds")
    a(13, F(10, 4) * 6 == 15 and F(10, 4) == F(5, 2), says="(b) 15, (c) 2.5")
    m, rows = 0.0, []
    for t in (1, 2, 3):
        m = 0.9 * m + 0.1 * 2
        rows.append((round(m, 3), round(1 - 0.9**t, 3), round(m / (1 - 0.9**t), 9)))
    a("paper", rows == [(0.2, 0.1, 2.0), (0.38, 0.19, 2.0), (0.542, 0.271, 2.0)])
    x, rounds = 3.0, 0
    while True:
        nxt, rounds = 0.5 * (x + 10 / x), rounds + 1
        if abs(nxt - x) < 1e-12:
            break
        x = nxt
    a("code", rounds == 5 and repr(nxt) == "3.162277660168379", says="(3.162277660168379, 5)")


@page(S + "sets-and-intervals/")
def sets(a):
    a("problem", 200 - 90 - 70 == 40 and (90 - 40, 70 - 40) == (50, 30) and 50 + 40 + 30 == 120 == 90 + 70 - 40 and 200 - 120 == 80, says="90 + 70 - 40 = 120")
    A, B = {1, 2, 3, 4}, {3, 4, 5}
    a("step3", A | B == {1, 2, 3, 4, 5} and A & B == {3, 4} and A - B == {1, 2} and B - A == {5})
    a("step6", {x for x in range(-9, 10) if x * x < 4} == {-1, 0, 1} and [2 * k + 1 for k in (0, 1, -1)] == [1, 3, -1])
    a("step8", len(list(itertools.product([1, 2], "xyz"))) == 6)
    # Example 1, on a grid of quarter steps
    grid = [F(k, 4) for k in range(-16, 41)]
    inA = lambda x: -2 <= x < 5  # noqa: E731
    inB = lambda x: 3 < x <= 8  # noqa: E731
    a(
        "E1",
        all((inA(x) and inB(x)) == (3 < x < 5) for x in grid)
        and all((inA(x) or inB(x)) == (-2 <= x <= 8) for x in grid)
        and all((inA(x) and not inB(x)) == (-2 <= x <= 3) for x in grid)
        and all((inB(x) and not inA(x)) == (5 <= x <= 8) for x in grid),
        says=["A \\cap B = (3, 5)", "A \\setminus B = [-2, 3]", "B \\setminus A = [5, 8]"],
    )
    ok = lambda x: x - 2 >= 0 and x != 5  # noqa: E731
    a("E2", {n for n in range(11, 20) if n % 2} == {11, 13, 15, 17, 19} == {2 * k + 1 for k in range(5, 10)} and all(ok(x) == (2 <= x < 5 or x > 5) for x in grid), says="[2, 5) \\cup (5, \\infty)")
    a("E3", 70 + 60 - 100 == 30 and 130 - 70 == 60 and 130 - 85 == 45 and close(0.7 * 0.6, 0.42), says="somewhere between 30% and 60%")
    a(1, [x for x in range(-10, 11) if x * x <= 9] == [-3, -2, -1, 0, 1, 2, 3] and [n for n in range(1, 13) if 12 % n == 0] == [1, 2, 3, 4, 6, 12] and [2**k for k in range(4)] == [1, 2, 4, 8], says="(a) $$\\{-3, -2, -1, 0, 1, 2, 3\\}$$, (b) $$\\{1, 2, 3, 4, 6, 12\\}$$, (c) $$\\{1, 2, 4, 8\\}$$")
    s = {1, 2, 3}
    a(2, [3 in s, frozenset({3}) in s, {3} <= s, set() <= s, 0 in set(), {1, 2} == {2, 1, 1}, len({5, 5, 7}) == 3] == [True, False, True, True, False, True, False], says="true, false, true, true, false, true, false")
    A, B, C = set(range(1, 7)), set(range(4, 9)), {2, 4, 6, 8}
    a(3, A & B == {4, 5, 6} and A | C == {1, 2, 3, 4, 5, 6, 8} and A - B == {1, 2, 3} and (A & B) | C == {2, 4, 5, 6, 8} and B - (A | C) == {7} and len(A & C) == 3, says="(e) $$\\{7\\}$$")
    a(4, all((abs(x - 3) <= 2) == (1 <= x <= 5) for x in grid) and all((abs(x + 1) > 3) == (x < -4 or x > 2) for x in grid), says="(c) $$[1, 5]$$, (d) $$(-\\infty, -4) \\cup (2, \\infty)$$")
    a(
        5,
        all((x <= 4 and x > 1) == (1 < x <= 4) for x in grid)
        and [x for x in grid if 0 <= x <= 2 and 2 <= x <= 5] == [2]
        and not [x for x in grid if 0 <= x < 2 and 2 <= x <= 5]
        and all((0 < x < 3 or 2 <= x < 7) == (0 < x < 7) for x in grid),
        says="(a) $$(1, 4]$$, (b) $$\\{2\\}$$, (c) $$\\varnothing$$, (d) $$(0, 7)$$",
    )
    a(6, math.isqrt(16) == 4 and 2.5e3 == 2500 and -8 / 2 == -4, says="Z, Q, R, Q, N, R, Z, N, Z")
    a(7, 780 + 540 - 310 == 1010 and 1200 - 1010 == 190 and 780 - 310 == 470 and 470 + 310 + 230 + 190 == 1200, says="(a) 1,010, (b) 190, (c) 470 subscribers")
    temps = [F(k, 2) for k in range(-60, 141)]
    a(8, all((-20 <= t <= 60 and not 0 <= t <= 45) == (-20 <= t < 0 or 45 < t <= 60) for t in temps), says="(b) $$[-20, 0) \\cup (45, 60]$$")
    a(9, all((9 - x * x >= 0) == (-3 <= x <= 3) for x in grid) and {x for x in grid if x * x - 4 == 0} == {-2, 2} and all((x >= 0 and 4 - x >= 0) == (0 <= x <= 4) for x in grid), says="(a) $$[-3, 3]$$, (b) $$\\mathbb{R} \\setminus \\{-2, 2\\}$$, (c) $$[0, 4]$$")
    a.words(10)
    fr, ge, sp, fg, fs, gs, all3 = 22, 18, 15, 8, 6, 5, 3
    parts = [all3, fg - all3, fs - all3, gs - all3, fr - (fg - all3) - (fs - all3) - all3, ge - (fg - all3) - (gs - all3) - all3, sp - (fs - all3) - (gs - all3) - all3]
    a(11, parts == [3, 5, 3, 2, 11, 8, 7] and sum(parts) == 39 == fr + ge + sp - fg - fs - gs + all3, says="one student takes none")
    a(12, all((x * x > 4) == (x < -2 or x > 2) for x in grid) and (5 - 1) + (8 - 3) - (5 - 3) == 7 == 8 - 1, says="the length is 7")
    a(13, 20 + 15 - 30 == 5 and min(20, 15) == 15 and 20 + 15 - 26 == 9 and 11 + 9 + 6 + 4 == 30, says="(a) between 5 and 15, (b) exactly 9")
    subsets = [c for r in range(4) for c in itertools.combinations("abc", r)]
    a(14, len(subsets) == 8 == 2**3 and 2**10 == 1024, says="(c) 1,024")
    cough, fever = set(range(1, 91)), set(range(51, 121))
    a("code", (len(cough - fever), len(cough & fever), len(fever - cough), 200 - len(cough | fever)) == (50, 40, 30, 80) and len(set(range(0, 30, 2)) | set(range(0, 30, 3)) | set(range(0, 30, 5))) == 22, says="`22 22`")


def implies(p, q) -> bool:
    return (not p) or q


def table(letters: int):
    return list(itertools.product([True, False], repeat=letters))


def same_truth_table(f, g, letters: int) -> bool:
    return all(bool(f(*row)) == bool(g(*row)) for row in table(letters))


@page(S + "statements/")
def statements(a):
    vowel = lambda c: c in "AEIOU"  # noqa: E731
    even = lambda d: d % 2 == 0  # noqa: E731
    # a card can break the claim only if some hidden side makes "vowel and odd"
    can_break = {"E": any(not even(d) for d in range(10)), "K": False, "4": False, "7": any(vowel(c) for c in "AEIOUK")}
    a("cards", [face for face, hot in can_break.items() if hot] == ["E", "7"], says="The right answer is **E and 7**")
    a("de morgan", same_truth_table(lambda d, c: not (d and c), lambda d, c: (not d) or (not c), 2) and same_truth_table(lambda r, v: not (r or v), lambda r, v: (not r) and (not v), 2))
    a("implies", [implies(p, q) for p, q in table(2)] == [True, False, True, True])
    a("contrapositive", same_truth_table(implies, lambda p, q: implies(not q, not p), 2) and not same_truth_table(implies, lambda p, q: implies(q, p), 2) and same_truth_table(lambda p, q: not implies(p, q), lambda p, q: p and not q, 2))
    a("step7", [x for x in range(-10, 11) if x + 2 == x * x] == [-1, 2] and math.sqrt(2 + 2) == 2 and math.sqrt(-1 + 2) != -1)
    a("why", (8 % 4 == 0, 8 % 2 == 0, 6 % 4 == 0, 6 % 2 == 0, 7 % 4 == 0, 7 % 2 == 0) == (True, True, False, True, False, False) and all(implies(n % 4 == 0, n % 2 == 0) for n in range(-100, 100)))
    may = lambda o, ad, lock: (o or ad) and not lock  # noqa: E731
    refused = lambda o, ad, lock: ((not o) and (not ad)) or lock  # noqa: E731
    a("E1", same_truth_table(lambda *r: not may(*r), refused, 3) and len(table(3)) == 8 and (refused(True, False, True), refused(False, False, False), refused(False, True, False)) == (True, True, False))
    a("E2", all(implies(n % 10 == 0, n % 5 == 0) for n in range(1000)) and not implies(15 % 5 == 0, 15 % 10 == 0) and not implies((-3) ** 2 > 4, -3 > 2))
    P, Q, R = True, False, True
    a(2, [P and Q, P or Q, (not P) or Q, implies(P, Q), implies(Q, P), implies(P and R, Q), implies(not Q, R)] == [False, True, False, False, True, False, True], says="F, T, F, F, T, F, T")
    a(3, all((not (x > 3 and x < 7)) == (x <= 3 or x >= 7) for x in [F(k, 2) for k in range(0, 20)]) and all((not (n % 2 == 0 and n > 10)) == (n % 2 == 1 or n <= 10) for n in range(30)), says="(a) $$x \\le 3$$ or $$x \\ge 7$$")
    a(4, all(implies(n % 6 == 0, n % 3 == 0) for n in range(200)) and not implies(9 % 3 == 0, 9 % 6 == 0) and not implies(9 % 6 != 0, 9 % 3 != 0) and all(implies(n % 3 != 0, n % 6 != 0) for n in range(200)), says="with 9 as a counterexample")
    a.words(1, 5, 7, 8, 12, 13)
    xs = [F(k, 2) for k in range(-12, 13)]
    suff = lambda first, second, dom: all(implies(first(v), second(v)) for v in dom)  # noqa: E731
    pairs = [(a_, b_) for a_ in range(-3, 4) for b_ in range(-3, 4)]
    prime = lambda n: n > 1 and all(n % d for d in range(2, n))  # noqa: E731
    a(
        6,
        (suff(lambda x: x > 5, lambda x: x > 3, xs), suff(lambda x: x > 3, lambda x: x > 5, xs)) == (True, False)
        and (suff(lambda x: x * x == 4, lambda x: x == 2, xs), suff(lambda x: x == 2, lambda x: x * x == 4, xs)) == (False, True)
        and all((n % 10 in (0, 5)) == (n % 5 == 0) for n in range(500))
        and (suff(lambda x: x > 0, lambda x: x * x > 0, xs), suff(lambda x: x * x > 0, lambda x: x > 0, xs)) == (True, False)
        and (suff(lambda p: p[0] * p[1] == 0, lambda p: p[0] == 0, pairs), suff(lambda p: p[0] == 0, lambda p: p[0] * p[1] == 0, pairs)) == (False, True)
        and (suff(lambda n: n % 2 == 1, prime, range(1, 30)), suff(prime, lambda n: n % 2 == 1, range(1, 30))) == (False, False),
        says="(a) sufficient, (b) necessary, (c) both, (d) sufficient, (e) necessary, (f) neither",
    )
    accept = lambda stock, paid: stock > 0 and paid  # noqa: E731
    orders = [(3, True), (3, False), (0, True), (0, False)]
    a(9, all((not accept(s, p)) == (s <= 0 or not p) for s, p in orders) and [(not accept(s, p), s <= 0 and not p) for s, p in orders] == [(False, False), (True, False), (True, False), (True, True)], says="(a) `stock <= 0 or not paid`")
    a(10, [x for x in range(-10, 11) if 2 * x + 3 == x * x] == [-1, 3] and math.sqrt(2 * 3 + 3) == 3 and math.sqrt(2 * -1 + 3) != -1, says="the only solution is $$x = 3$$")
    a(11, same_truth_table(lambda p, q: (p or q) and not (p and q), lambda p, q: p == (not q), 2) and [(p or q) and not (p and q) for p, q in table(2)] == [False, True, True, False])
    # problem 12: who can say "we are both liars"
    worlds = [(ta, tb) for ta in (True, False) for tb in (True, False) if ((not ta) and (not tb)) == ta]
    a("liars", worlds == [(False, True)], says="A is a liar and B tells the truth")


@page(S + "quantifiers/")
def quantifiers(a):
    failed = {(1, "A"), (2, "B"), (3, "C"), (4, "A")}
    tests, machines = range(1, 5), "ABC"
    ana = all(any((t, m) in failed for m in machines) for t in tests)
    ben = any(all((t, m) in failed for t in tests) for m in machines)
    a("report", ana and not ben and (not ana) == any(all((t, m) not in failed for m in machines) for t in tests), says="Ana is right")
    D = range(1, 6)
    a(
        "E1",
        all(any(x + y == 6 for y in D) for x in D)
        and not any(all(x + y == 6 for x in D) for y in D)
        and all(1 * y <= 5 for y in D)
        and [x for x in D if not any(x * y == 6 for y in D)] == [1, 4, 5],
    )
    a("E3", [(50 * k + 600, k * k) for k in (10, 40, 60, 100)] == [(1100, 100), (2600, 1600), (3600, 3600), (5600, 10000)] and min(k for k in range(1, 500) if all(j * j > 50 * j + 600 for j in range(k, 2000))) == 61 and (50 * 61 + 600, 61**2, 50 * 59 + 600, 59**2) == (3650, 3721, 3550, 3481), says="For 61 records or more, method A is faster")
    half = F(1, 2)
    a(1, half**2 < half and all((2 * x) % 2 == 0 for x in range(-50, 50)) and 2 * F(7, 2) == 7 and all((k * k + k) % 2 == 0 for k in range(1, 500)) and all(abs(x) >= x for x in [F(k, 3) for k in range(-30, 31)]), says="F, F, T, T, T, T")
    a.words(2, 5, 12)
    xs = [F(k, 2) for k in range(-8, 9)]
    a(
        3,
        all(any(x + y == 0 for y in xs) for x in xs)
        and not any(all(x + y == 0 for x in xs) for y in xs)
        and all(0 * y == 0 for y in xs)
        and not any(0 * y == 1 for y in xs)
        and all(x * (1 / x) == 1 for x in xs if x != 0),
        says="T, F, T, F, T",
    )
    grid = ["1010", "0110", "1110", "0010"]
    R = range(4)
    tick = lambda r, c: grid[r][c] == "1"  # noqa: E731
    a(4, [all(any(tick(r, c) for c in R) for r in R), any(all(tick(r, c) for r in R) for c in R), any(all(tick(r, c) for c in R) for r in R), all(any(tick(r, c) for r in R) for c in R)] == [True, True, False, False], says="T, T, F, F")
    a(6, min(k for k in range(1, 1000) if F(1, k) < F(3, 1000)) == 334 and rounds_to(1 / 334, "0.002994") and rounds_to(1 / 333, "0.003003"), says="for example 334")
    flights = {"P": "X", "Q": "X", "R": "Y", "S": "XY", "T": "Y"}
    a(7, all(flights[c] for c in flights) and not any(all(h in flights[c] for c in flights) for h in "XY"), says="(a) true, (b) false")
    W = {"W1": {"bolts", "nuts", "washers"}, "W2": {"nuts", "paint", "brushes"}, "W3": {"bolts", "paint"}}
    orders = {"O1": {"bolts", "nuts"}, "O2": {"paint", "brushes"}, "O3": {"bolts", "paint"}, "O4": {"nuts", "paint", "bolts"}}
    a(8, {o: [w for w in W if orders[o] <= W[w]] for o in orders} == {"O1": ["W1"], "O2": ["W2"], "O3": ["W3"], "O4": []}, says="(b) false, because of order O4")
    a(9, all(x * x - 6 * x + 10 == (x - 3) ** 2 + 1 for x in xs) and rounds_to(5 ** (1 / 3), "1.71") and all((abs(M) + 1) ** 2 > M for M in (-5, 0, 3, 10**6)), says="all four are true")
    a(10, min(k for k in range(1, 200) if all(2 * j * j > 7 * j + 30 for j in range(k, 1000))) == 7 and (2 * 49, 7 * 7 + 30, 2 * 36, 7 * 6 + 30) == (98, 79, 72, 72), says="$$N = 7$$, and it is the smallest")
    strategy = {1: 2, 2: 1, 3: 3, 4: 2, 5: 1}
    a(
        11,
        all((x + strategy[x]) % 3 == 0 for x in D)
        and [y for y in D if all((x * y) % 2 == 0 for x in D)] == [2, 4]
        and not any(all((x + y) % 3 == 0 for x in D) for y in D)
        and all(any((x + y + z) % 5 == 0 for z in D) for x in D for y in D),
        says="T, T, F, T",
    )
    read = {"Ann": {"K"}, "Bo": {"L"}}
    a("p12", all(read[s] for s in read) and all({"K", "L"} - read[s] for s in read) and not any(not read[s] for s in read))
    a(13, all(False for _ in []) is True and any(True for _ in []) is False, says="(a) true, (b) false, (c) true and worthless")
    a("paper", all(5 * k + 20 <= 6 * k for k in range(20, 5000)) and not 5 * 19 + 20 <= 6 * 19 and all(5 * k + 20 <= 25 * k for k in range(1, 5000)) and all(max(n0, C + 1) ** 2 > C * max(n0, C + 1) for C in (1, 10, 1000) for n0 in (1, 50, 10**6)))
