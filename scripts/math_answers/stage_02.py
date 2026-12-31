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


def is_prime(n: int) -> bool:
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def proper_divisor_sum(n: int) -> int:
    return sum(d for d in range(1, n) if n % d == 0)


def squarefree(n: int) -> bool:
    return not any(n % (d * d) == 0 for d in range(2, math.isqrt(n) + 1))


@page(S + "definitions-theorems-proofs/")
def proofs_reading(a):
    a("globe", 3 * 90 == 270)
    values = [k * k + k + 41 for k in range(41)]
    a("step4", values[:10] == [41, 43, 47, 53, 61, 71, 83, 97, 113, 131] and all(is_prime(v) for v in values[:40]) and values[40] == 1681 == 41 * 41 and not is_prime(1681), says="1681 = 41 \\times 41")
    a("step5", all(((2 * k) ** 2) == 2 * (2 * k * k) for k in range(-50, 50)))
    a("E1", [proper_divisor_sum(n) for n in (6, 12, 28, 1, 7)] == [6, 16, 28, 0, 1] and not any(proper_divisor_sum(p) == p for p in range(2, 2000) if is_prime(p)), says="6 and 28 are perfect. 12, 1 and 7 are not.")
    a("E2", close(2.4**2, 5.76) and close(3.2**2, 10.24) and close(2.4**2 + 3.2**2, 16.0) and close(4.1**2, 16.81) and close(0.8 * 3, 2.4) and close(0.8 * 4, 3.2) and close(0.8 * 5, 4.0), says=["5.76 + 10.24 = 16.00", "4.1^2 = 16.81"])
    x = y = 3
    lines = [x == y, x * x == x * y, x * x - y * y == x * y - y * y, (x - y) * (x + y) == y * (x - y), x + y == y]
    a("E3", lines == [True, True, True, True, False] and (x - y) == 0 and (x * x, x * y, 0 * 6, 3 * 0, x + y) == (9, 9, 0, 0, 6), says="**Answer:** line 5")
    a(1, 0 == 2 * 0 and -7 == 2 * (-4) + 1 and 2 * (-3) + 1 == -5 and 10**6 + 1 == 2 * 500_000 + 1 and -10 == 2 * (-5), says="even, odd, odd, neither, even")
    a(2, [squarefree(n) for n in (10, 12, 30, 49, 1, 97)] == [True, False, True, False, True, True] and is_prime(97), says="10, 30, 1 and 97 are squarefree")
    a(3, F(1, -1) + F(-1, 1) == -2 and F(2, 3) + F(3, 2) == F(13, 6) and rounds_to(13 / 6, "2.17") and all(F(p, q) + F(q, p) >= 2 for p in range(1, 30) for q in range(1, 30)), says="\\frac{13}{6} \\approx 2.17")
    a.words(4)
    mersenne = [2**n - 1 for n in (2, 3, 5, 7, 11)]
    a(5, mersenne == [3, 7, 31, 127, 2047] and [is_prime(m) for m in mersenne] == [True, True, True, True, False] and 23 * 89 == 2047 and 23 * 90 - 23 == 2047, says="2047 = 23 \\times 89")
    a(6, [(p * p < q * q) for p, q in ((3, 5), (-5, 3), (-2, 3), (0.5, 0.6))] == [True, False, True, True] and close(0.5**2, 0.25) and close(0.6**2, 0.36), says="false in (b) and true in (c)")

    def search(items, target):
        lo, hi = 0, len(items) - 1
        while lo <= hi:
            mid = (lo + hi) // 2  # the left one of two middle elements
            if items[mid] == target:
                return mid + 1
            if target > items[mid]:
                lo = mid + 1
            else:
                hi = mid - 1
        return "absent"

    unsorted = [3, 9, 4, 12, 7]
    a(7, search(unsorted, 4) == 3 and search(unsorted, 9) == "absent" and unsorted.index(9) + 1 == 2 and sorted(unsorted) == [3, 4, 7, 9, 12] and search(sorted(unsorted), 9) == 4, says="(a) found, at position 3. (b) \"absent\", which is wrong")
    a(8, 80**2 + 200**2 == 46_400 and rounds_to(math.sqrt(46_400), "215.4"), says="\\sqrt{46{,}400} \\approx 215.4")
    a(9, [(k - 2) * 180 for k in (3, 4, 5)] == [180, 360, 540] and 4 * 90 == 360, says="(a) 360°, (b) 540°, (c) $$(n - 2) \\times 180°$$")
    half9 = F(9, 2)
    a(10, 16 - 36 == 25 - 45 == -20 and 16 - 36 + F(81, 4) == F(1, 4) == 25 - 45 + F(81, 4) and (4 - half9) ** 2 == (5 - half9) ** 2 == F(1, 4) and 4 - half9 == -F(1, 2) and 5 - half9 == F(1, 2), says="**Answer:** line 5")
    a(11, 2 * 2 * 3 == 12 == 1 * 2 * 2 * 3, says="2 \\times 2 \\times 3")
    a(12, math.sqrt((-3) ** 2) == 3 and F(1, -2) < F(1, 3) and F(1, 2) > F(1, 3) and -F(1, 3) > -F(1, 2), says="(a) $$x \\neq 0$$, (b) $$x \\ge 0$$, (c) a and b have the same sign")
    a(13, 0 == 5 * 0 and all(False for _ in []) is True, says="yes, yes, yes, no")
    a("paper", 180 - 50 - 60 == 70 and 180 - 70 == 110 == 50 + 60)
    fermat = [2 ** (2**k) + 1 for k in range(6)]
    first = next(k for k in range(1000) if not is_prime(k * k + k + 41))
    a("code", first == 40 and fermat[:5] == [3, 5, 17, 257, 65537] and all(is_prime(f) for f in fermat[:5]) and fermat[5] == 4294967297 == 641 * 6_700_417 and min(d for d in range(2, 1000) if fermat[5] % d == 0) == 641, says=["`40 1681`", "`5 4294967297 641`"])


def divides(p: int, q: int) -> bool:
    return q % p == 0


@page(S + "direct-proof-and-counterexample/")
def direct_proof(a):
    regions = [1 + math.comb(k, 2) + math.comb(k, 4) for k in range(1, 7)]
    a("circle", regions == [1, 2, 4, 8, 16, 31] and math.comb(6, 2) == 15 and 2**5 == 32)
    R = range(-40, 41)
    odd = [k for k in R if k % 2]
    a("step1", F(1, 2) ** 2 == F(1, 4) < F(1, 2) and all(F(k, 7) ** 2 >= F(k, 7) for k in range(7, 200)))
    a("step3", all((m + k) % 2 == 0 for m in odd for k in odd))
    a("step5", divides(3, 12) and not divides(5, 12) and close(12 / 5, 2.4) and divides(7, 0) and divides(4, 12) and divides(12, 600) and divides(4, 600) and all(divides(p, r) for p in range(1, 30) for q in range(1, 200) for r in range(q, 400, q) if divides(p, q)))
    a("step6", all((k * k + k) % 2 == 0 for k in R) and all((2 * k) ** 2 + 2 * k == 2 * (2 * k * k + k) and (2 * k + 1) ** 2 + 2 * k + 1 == 2 * (2 * k * k + 3 * k + 1) for k in R))
    a("step7", 6 * (-2) + 15 * 1 == 3 and not any(6 * x + 15 * y == 1 for x in R for y in R))
    a("why", 7 + 11 == 2 * (3 + 5 + 1) == 18)
    a("E1", 4187 * 2963 == 12_406_081 and (7 * 3) % 10 == 1 and 23 * 14 == 10 * (20 + 8 + 3) + 12 == 322 and all((m * k) % 10 == ((m % 10) * (k % 10)) % 10 for m in range(0, 300, 7) for k in range(0, 300, 11)), says=["4{,}187 \\times 2{,}963 = 12{,}406{,}081", "10\\,(10ab + as + br) + rs"])
    totals = sorted({6 * x + 15 * y for x in range(40) for y in range(20)})
    a("E2", all(divides(3, 6 * x + 15 * y) for x in R for y in R) and 200 == 3 * 66 + 2 and 200 not in totals and 6 * 31 + 15 == 201 and 9 not in totals and totals[:6] == [0, 6, 12, 15, 18, 21] and 6 * 4 + 15 * 2 == 54 == 3 * 18, says=["200 = 3 \\times 66 + 2", "186 = 6 \\times 31"])
    a("E3", 1 + 2 + 3 + 4 == 10 and all((4 * k + 6) % 4 == 2 for k in R) and -2 - 1 + 0 + 1 == -2 == 4 * (-1) + 2, says="always leaves the remainder 2 on division by 4")
    a(1, not 0 > 0 and not -2 > -1 and divides(4, 2 * 2) and not divides(4, 2) and -3 < 2 and not 9 < 4 and [k for k in range(1, 12) if not 2**k > k * k] == [2, 3, 4], says="(e) $$n = 2$$")
    a(2, all((m + k) % 2 == 1 for m in R if m % 2 == 0 for k in odd) and 2 * (5 + 3) + 1 == 17, says="2\\,(j + k) + 1")
    a(3, 700 - 21 == 679 == 7 * 97 and 100 - 3 == 97, says="679 = 7 \\times 97")
    a(4, 2 * 4 == 8 and math.isqrt(8) ** 2 != 8 and all(divides(4, m * k) for m in R if m % 2 == 0 for k in R if k % 2 == 0), says="divisible by 4")
    a(5, all((k * k + 5 * k + 1) % 2 == 1 for k in R) and 4 + 10 + 1 == 15 and 9 + 15 + 1 == 25 and 1 - 5 + 1 == -3, says="2\\,(2k^2 + 7k + 3) + 1")
    a(6, all(divides(5, 5 * k + 10) for k in R) and divides(4, 2 * 2) and not divides(4, 2) and all(divides(16, (4 * k) ** 2) for k in R) and all(k * k >= k for k in R) and 3 + 4 + 5 + 6 + 7 == 25 and 144 == 16 * 9, says="(a) true, (b) false with $$n = 2$$, (c) true, (d) depends on the domain")
    swaps = sorted({tuple(sorted((p, q))) for p in range(10) for q in range(10) if abs(9 * (p - q)) == 63})
    a(7, all((10 * p + q) - (10 * q + p) == 9 * (p - q) for p in range(10) for q in range(10)) and swaps == [(0, 7), (1, 8), (2, 9)] and 74 - 47 == 27 and 81 - 18 == 63, says="0 and 7, 1 and 8, or 2 and 9")
    a(8, all(divides(9, k - sum(map(int, str(k)))) for k in range(100, 1000)) and all(divides(3, k) == divides(3, sum(map(int, str(k)))) for k in range(100, 1000)) and 852 == 3 * 284 and 853 % 3 == 1, says="852 = 3 \\times 284")
    a(9, close(0.02 * 900 + 0.06 * 100, 24) and close(24 / 1000, 0.024) and close((0.02 * 500 + 0.06 * 500) / 1000, 0.04), says="which gives 2.4%")
    a(10, all(F(k, 7) + F(7, k) >= 2 for k in range(1, 100)) and close(4 + 1 / 4, 4.25) and -1 + 1 / -1 == -2, says="In the division by x")
    a(11, all((k * k + 1) % 3 != 0 for k in R) and [(k * k + 1) % 3 for k in (3, 4, 5)] == [1, 2, 2] and (17, 26, 37) == (3 * 5 + 2, 3 * 8 + 2, 3 * 12 + 1), says="the remainders are 1, 2 and 2")
    a(12, all((k * k) % 8 == 1 for k in odd) and 1_000_003 == 8 * 125_000 + 3 and math.isqrt(1_000_003) ** 2 != 1_000_003 and (49, 121, 25) == (8 * 6 + 1, 8 * 15 + 1, 8 * 3 + 1), says="8 \\times 125{,}000 + 3")
    a(13, 41**2 + 41 + 41 == 41 * 43 == 1763 and all(c * c + c + c == c * (c + 2) for c in range(2, 100)), says="41 \\times 43")
    powers = [27**5, 84**5, 110**5, 133**5]
    a(
        "paper",
        powers == [14_348_907, 4_182_119_424, 16_105_100_000, 41_615_795_893]
        and sum(powers) == 61_917_364_224 == 144**5
        and [d**5 for d in range(10)] == [0, 1, 32, 243, 1024, 3125, 7776, 16807, 32768, 59049]
        and all(d**5 % 10 == d for d in range(10))
        and 11**5 == 161_051
        and 95_800**4 + 217_519**4 + 414_560**4 == 422_481**4,
        says=["61{,}917{,}364{,}224 = 144^5", "95{,}800^4 + 217{,}519^4 + 414{,}560^4 = 422{,}481^4"],
    )
    a("code", all(k**5 % 10 == k % 10 for k in range(10_000)), says="`(27, 84, 110, 133, 144)`")


@page(S + "contradiction-and-contrapositive/")
def indirect(a):
    table_rows = [(7, 5), (17, 12), (99, 70), (577, 408)]
    a(
        "problem",
        [(p * p, 2 * q * q) for p, q in table_rows] == [(49, 50), (289, 288), (9801, 9800), (332929, 332928)]
        and close(7 / 5, 1.4)
        and close(49 / 25, 1.96)
        and rounds_to(17 / 12, "1.41667")
        and rounds_to(289 / 144, "2.00694")
        and rounds_to(99 / 70, "1.4142857")
        and rounds_to(9801 / 4900, "2.000204")
        and rounds_to(577 / 408, "1.4142157")
        and rounds_to(332929 / 166464, "2.000006")
        and abs(99 / 70 - math.sqrt(2)) * 1000 < 0.1
        and not any(math.isqrt(2 * q * q) ** 2 == 2 * q * q for q in range(1, 100_000)),
    )
    R = range(-40, 41)
    a("step1", all((k * k) % 2 == 1 for k in R if k % 2) and all(k % 2 == 0 for k in R if (k * k) % 2 == 0))
    lists = {(2, 3, 5): 31, (2, 3, 5, 7, 11, 13): 30031}
    a("step5", all(math.prod(ps) + 1 == v for ps, v in lists.items()) and is_prime(31) and 59 * 509 == 30031 and is_prime(59) and is_prime(509) and all(30031 % p == 1 for p in (2, 3, 5, 7, 11, 13)), says="30{,}031 = 59 \\times 509")
    a("E1", 7 * 10 == 70 and 0 + 0 + 3 + 41 + 22 + 6 + 4 == 76, says="has the total 76")
    a("E2", all((k * k) % 3 == 1 for k in R if k % 3) and (16, 25) == (3 * 5 + 1, 3 * 8 + 1) and not any(p * p == 3 * q * q for q in range(1, 3000) for p in [math.isqrt(3 * q * q)]), says="q^2 = 3r^2")
    a("E3", math.isqrt(4) == 2 and divides(4, 2 * 2) and not divides(4, 2), says="**Answer:** the line \"hence p is divisible by 4\"")
    a(1, 8 * 10 == 80 <= 100 and all((m * k) % 2 == 1 for m in R if m % 2 for k in R if k % 2), says="(d) If m is odd and n is odd, then $$mn$$ is odd.")
    a(2, all(k % 2 == 0 for k in R if (3 * k + 2) % 2 == 0) and 3 * 5 + 2 == 17 == 2 * (3 * 2 + 2) + 1, says="2\\,(3k + 2) + 1")
    a.words(3, 11)
    a(4, F(1, 1000) / 2 == F(1, 2000), says="Halving does not stay inside the integers")
    a(5, rounds_to(1 + math.sqrt(2), "2.41421"), says="\\sqrt{2} + (-\\sqrt{2}) = 0")
    pairs12 = [(u, v) for u in range(1, 13) for v in range(u, 13) if u * v == 12]
    a(
        6,
        4**2 - 2**2 == 12
        and pairs12 == [(1, 12), (2, 6), (3, 4)]
        and not any(x * x - y * y == 10 for x in range(60) for y in range(60))
        and [(u, v) for u in range(1, 11) for v in range(u, 11) if u * v == 10] == [(1, 10), (2, 5)],
        says="The case $$2 \\times 6$$ is missing",
    )
    a(7, 400 > 366 and 10_000 > 8_192 and 300 <= 366 and rounds_to(10_000 / 8_192, "1.22"), says="\\approx 1.22")
    a(8, close(12 * 84.5, 1014) and 12 * 80 == 960 and 11 * 84 + 90 == 1014, says="(i) and (iii) follow, (ii) does not")
    ring = {(ring_, i) for ring_ in "ab" for i in range(5)}
    cables = {frozenset({(r_, i), (r_, (i + 1) % 5)}) for r_ in "ab" for i in range(5)} | {frozenset({("a", i), ("b", i)}) for i in range(5)}
    a(9, 9 * 3 == 27 and 27 % 2 == 1 and len(cables) == 15 and all(sum(node in c for c in cables) == 3 for node in ring) and 10 * 3 == 30 == 2 * 15, says="15 cables")
    a(10, [math.prod(ps) + 1 for ps in ((2, 3), (2, 3, 5, 7), (3, 5), (2, 7))] == [7, 211, 16, 15] and is_prime(7) and is_prime(211) and 16 == 2**4 and 15 == 3 * 5 and 17**2 == 289 and 16 % 3 == 1 and 16 % 5 == 1, says="7, 211, 16 and 15")
    board = [(r_, c) for r_ in range(8) for c in range(8) if (r_, c) not in ((0, 0), (7, 7))]
    a(12, sum((r_ + c) % 2 == 1 for r_, c in board) == 32 and sum((r_ + c) % 2 == 0 for r_, c in board) == 30 and 32 + 30 == 62 == 2 * 31, says="32 of one and 30 of the other")
    r = math.sqrt(2) + math.sqrt(3)
    a(13, rounds_to(r, "3.14626") and rounds_to(r * r, "9.89898") and rounds_to(2 * r, "6.29253") and close((r * r - 1) / (2 * r), math.sqrt(2)) and rounds_to(8.89898 / 6.29253, "1.41421"), says="\\frac{r^2 - 1}{2r}")
    misses = [(p, q) for q in range(1, 1000) for p in (math.isqrt(2 * q * q), math.isqrt(2 * q * q) + 1) if abs(p * p - 2 * q * q) == 1]
    step = lambda pq: (pq[0] + 2 * pq[1], pq[0] + pq[1])  # noqa: E731
    a(
        "code",
        misses == [(1, 1), (3, 2), (7, 5), (17, 12), (41, 29), (99, 70), (239, 169), (577, 408), (1393, 985)]
        and all(step(u) == v for u, v in zip(misses, misses[1:]))
        and all((p + 2 * q) ** 2 - 2 * (p + q) ** 2 == -(p * p - 2 * q * q) for p in R for q in R),
        says="`[(1, 1), (3, 2), (7, 5), (17, 12), (41, 29), (99, 70), (239, 169), (577, 408), (1393, 985)]`",
    )


@page(S + "mixed-practice/")
def mixed(a):
    z = lambda count: (52.3 - 50) / (6 / math.sqrt(count))  # noqa: E731
    a(1, close(z(36), 2.3) and close(z(144), 4.6) and close(6 / 12, 0.5), says="z doubles, to 4.6")
    a.words(2, 14)
    a(3, 55 + 48 - 15 == 88 > 80 and [b for b in range(0, 81) if 55 + 48 - b <= 80 and b <= min(55, 48)] == list(range(23, 49)) and 103 - 23 == 80 and 103 - 48 == 55, says="Between 23 and 48 households")
    opens = {1: "AB", 2: "BCD", 3: "AD"}
    a(4, all(any(lock in opens[k] for k in opens) for lock in "ABCD") and not any(all(lock in opens[k] for lock in "ABCD") for k in opens) and {lock: [k for k in opens if lock in opens[k]] for lock in "ABCD"} == {"A": [1, 3], "B": [1, 2], "C": [2], "D": [2, 3]}, says="(a) true, (b) false")
    xs = [F(k, 2) for k in range(-12, 13)]
    a(5, abs(1 + -1) == 0 and abs(-2 - 5) == 7 and abs(3 - 5) == 2 and all((abs(p + q) == abs(p) + abs(q)) == (not (p > 0 > q or q > 0 > p)) for p in xs for q in xs) and all(abs(p + q) <= abs(p) + abs(q) for p in xs for q in xs), says="(a) false, for example with 1 and −1")
    closed = lambda s: all(p + q in s for p in s for q in s)  # noqa: E731
    a(6, not closed({-1, 0, 1}) and closed({0}) and closed(set()) and 1 + 1 == 2, says="(a), (c), (e) and (f) are closed under addition")
    a(7, all((k + 1) ** 2 - k * k == 2 * k + 1 == k + (k + 1) for k in range(-50, 50)) and 51**2 == 2500 + 101 == 2601 and 16 - 9 == 7, says="51^2 = 2601")
    a(8, close(5 * 5.2, 26) and 6 + 6 + 6 + 4 + 4 == 26, says="(b) and (c) do not follow")
    a(9, 6 % 2 == 0 and 6 % 4 and (-3) ** 2 > 0 and not is_prime(9) and is_prime(2), says="sufficient, necessary, both, neither")
    partial = [sum(F(1, k * (k + 1)) for k in range(1, m + 1)) for m in range(1, 6)]
    a(10, partial == [F(1, 2), F(2, 3), F(3, 4), F(4, 5), F(5, 6)] and F(30 + 10 + 5 + 3, 60) == F(4, 5) and F(1, 3) - F(1, 4) == F(1, 12), says="(a) $$\\frac{4}{5}$$")
    a(11, all((k * k) % 5 == 0 for k in range(-50, 51, 5)) and all(k % 5 for k in range(-50, 51) if (k * k) % 5), says="25k^2 = 5\\,(5k^2)")
    a(12, 9 % 3 == 0 and 9 % 6 != 0 and 0**2 == 0, says="only (c) is a valid refutation")
    inA = lambda x: abs(x - 3) <= 2  # noqa: E731
    inB = lambda x: x * x > 4  # noqa: E731
    grid = [F(k, 4) for k in range(-40, 41)]
    a(
        13,
        all(inA(x) == (1 <= x <= 5) for x in grid)
        and all(inB(x) == (x < -2 or x > 2) for x in grid)
        and all((inA(x) and inB(x)) == (2 < x <= 5) for x in grid)
        and all((inA(x) or inB(x)) == (x < -2 or x >= 1) for x in grid),
        says="$$A \\cap B = (2, 5]$$, $$A \\cup B = (-\\infty, -2) \\cup [1, \\infty)$$",
    )
    disc = lambda p, q, r: q * q - 4 * p * r  # noqa: E731
    a(15, (disc(2, -3, -5), disc(1, 2, 1), disc(1, 1, 1)) == (49, 0, -3) and F(3 + 7, 4) == F(5, 2) and F(3 - 7, 4) == -1 and 2 * 6.25 - 7.5 - 5 == 0 and 2 + 3 - 5 == 0, says="$$x = 2.5$$ and $$x = -1$$")
    a(16, [(d * d) % 10 for d in range(10)] == [0, 1, 4, 9, 6, 5, 6, 9, 4, 1] and 2175**2 == 4_730_625 and 2176**2 == 4_734_976 and 4_730_625 < 4_731_625 < 4_734_976 and 2175 + 2176 == 4351 and math.isqrt(4_728_367) ** 2 != 4_728_367, says="2175^2 = 4{,}730{,}625")
    a(17, (F(1, 3) + F(1, 2)) / 2 == F(5, 12) and F(1, 3) < F(5, 12) < F(1, 2), says="m = \\frac{5}{12}")
    a(18, 3 + 1 == 4 and 10 + 10 + 2 == 22, says="(a) 4 socks. (b) 22 socks.")
    a(19, close(math.sqrt(0.8 / 0.2) * 0.9, 1.8) and close(0.45 / 0.2, 2.25) and close(1.5 * 0.9, 1.35) and close((2.7 / 0.9) ** 2 * 0.2, 1.8), says="(a) 1.8 s, (b) 1.35 s, (c) 1.8 kg")
    free = lambda v, d, m: (v and d) or m  # noqa: E731
    a(
        20,
        [bool(free(80 > 50, False, False)), bool(free(30 > 50, True, True)), bool(free(50 > 50, True, False))] == [False, True, False]
        and same_truth_table(lambda v, d, m: not free(v, d, m), lambda v, d, m: (not v or not d) and not m, 3),
        says="Ana no, Ben yes, Chen no",
    )
    a(21, math.isqrt(16) == 4 and close(math.sqrt(2) * math.sqrt(8), 4) and rounds_to(math.sqrt(8), "2.82843") and close(math.sqrt(2) + (1 - math.sqrt(2)), 1), says="(a), (b) and (d) are rational")
    a(22, all(sum(2 * k - 1 for k in range(1, m + 1)) == m * m for m in range(1, 200)) and 16 + 9 == 25 and 25 + 11 == 36 and all(m * m - (m - 1) ** 2 == 2 * m - 1 for m in range(1, 200)), says="it gives 25 and 36")
    s_set = {x for x in range(-20, 21) if x * x < 20}
    t_set = {2 * k + 1 for k in range(0, 5)}
    a(23, sorted(s_set) == list(range(-4, 5)) and sorted(t_set) == [1, 3, 5, 7, 9] and s_set & t_set == {1, 3} and t_set - s_set == {5, 7, 9} and len(s_set | t_set) == 12 == 9 + 5 - 2, says="(c) 12 elements")
    A = lambda u: F(30) + F(1, 10) * u  # noqa: E731
    B = lambda u: F(12) + F(1, 4) * u  # noqa: E731
    a(24, A(0) == 30 and B(0) == 12 and F(18) / F(15, 100) == 120 and A(120) == B(120) == 42 and A(121) == F(421, 10) and B(121) == F(4225, 100) and A(100) == 40 and B(100) == 37 and all(A(u) < B(u) for u in range(121, 3000)), says="$$N = 120$$")


@page(S + "paper-lab/")
def lab(a):
    integers = [0] + [v for k in range(1, 40) for v in (k, -k)]
    a(1, 1000 // 2 == 500 and integers.index(7) + 1 == 14 and integers.index(-7) + 1 == 15 and all(integers.index(k) + 1 == 2 * k and integers.index(-k) + 1 == 2 * k + 1 for k in range(1, 30)), says="Positions 14 and 15")
    fractions = [(p, s - p) for s in range(2, 40) for p in range(1, s)]
    position = lambda p, q: (p + q - 2) * (p + q - 1) // 2 + p  # noqa: E731
    a(2, fractions[:10] == [(1, 1), (1, 2), (2, 1), (1, 3), (2, 2), (3, 1), (1, 4), (2, 3), (3, 2), (4, 1)] and fractions.index((2, 3)) + 1 == 8 and fractions.index((3, 7)) + 1 == 39 and all(position(p, q) == i + 1 for i, (p, q) in enumerate(fractions)), says="which is 39 for $$\\frac{3}{7}$$")
    rows = ["mmmmmm", "wwwwww", "mwmwmw", "wmmwmm", "mmwwmw", "wmwwwm"]
    flip = lambda rs: "".join("w" if r[i] == "m" else "m" for i, r in enumerate(rs))  # noqa: E731
    diag = "".join(r[i] for i, r in enumerate(rows))
    e0 = flip(rows)
    a(3, diag == "mwmwmm" and e0 == "wmwmww" and all(e0[i] != r[i] for i, r in enumerate(rows)), says="$$E_0$$ starts with w, m, w, m, w, w")
    a.words(4, 8, 10, 11, 12, 13)
    rows2 = [e0] + rows[:5]
    a(5, rows2 == ["wmwmww", "mmmmmm", "wwwwww", "mwmwmw", "wmmwmm", "mmwwmw"] and "".join(r[i] for i, r in enumerate(rows2)) == "wmwwmw" and flip(rows2) == "mwmmwm", says="(a) m, w, m, m, w, m")
    starts = ["".join(c) for length in range(1, 8) for c in itertools.product("mw", repeat=length)]
    padded = lambda i, k: starts[i][k] if k < len(starts[i]) else "m"  # noqa: E731
    a(6, starts[:8] == ["m", "w", "mm", "mw", "wm", "ww", "mmm", "mmw"] and starts.index("wmw") + 1 == 12 == 2 + 4 + 6 and all(padded(i, i) == "m" for i in range(len(starts))) and padded(11, 11) == "m", says="(a) position 12")
    a(7, F(45, 10) / 9 == F(1, 2) and F(4, 10) + F(1, 10) == F(5, 10), says="$$9x = 4.5$$, so $$x = 0.5$$")
    alpha = ["000000", "111111", "010101", "110110", "001001"]
    beta = [1 - int(alpha[i][i]) for i in range(5)]
    a(9, [int(alpha[i][i]) for i in range(5)] == [0, 1, 0, 1, 0] and beta == [1, 0, 1, 0, 1] and all(2 * f != 1 for f in (0, 1)) and beta[2] != int(alpha[2][2]), says="(b) 1, 0, 1, 0, 1")

    def fraction_at(k):
        s = 2
        while k > s - 1:
            k -= s - 1
            s += 1
        return k, s - k

    a("code", flip(rows) == "wmwmww" and flip(rows2) == "mwmmwm" and (position(2, 3), position(3, 7)) == (8, 39) and fraction_at(8) == (2, 3) and fraction_at(39) == (3, 7) and all(position(*fraction_at(k)) == k for k in range(1, 10_000)), says=["`wmwmww`", "`mwmmwm`", "`8 39`", "`(2, 3) (3, 7)`"])
