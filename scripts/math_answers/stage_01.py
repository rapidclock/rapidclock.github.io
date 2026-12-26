"""Stage 1, Algebra refresher: the answers of every page, computed again."""

from __future__ import annotations

import math

from . import F, close, page, rounds_to, sig

S = "/math/algebra-refresher/"


@page(S + "fractions-ratios-percentages/")
def fractions(a):
    # The problem and the steps
    a("savings", 1000 * F(1, 2) * F(3, 2) == 750, says="1{,}000 \\times 0.75 = 750")
    a("step3", F(1, 2) + F(1, 3) == F(5, 6) and F(2, 5) < F(1, 2))
    a("step4", F(2, 3) * F(3, 4) == F(1, 2))
    a("step5", F(3, 4) / F(1, 8) == 6 and F(3, 4) / F(3, 8) == 2)
    a("points", F(5 - 4, 4) == F(25, 100))
    # Worked by hand
    a("E1", F(3, 4) - F(2, 5) * F(3, 4) == F(9, 20) == F(3, 5) * F(3, 4), says="\\frac{9}{20}")
    a("E1 wrong", F(3, 4) - F(2, 5) == F(7, 20))
    a("E2", close(1020 / 0.85, 1200) and close(1020 * 1.15, 1173) and close(1173 * 0.85, 997.05), says=["1{,}200", "997.05"])
    conc, water = F(800, 10), F(800, 10) * 9
    a("E3", water / 4 - conc == 100 and (conc + 100) / (800 + 100) == F(1, 5) and (conc + 80) / 880 == F(2, 11))
    a("wrong", close(1.2 * 0.8, 0.96) and close(1 / 1.25, 0.8))
    # Your turn
    a(1, F(84, 126) == F(2, 3), says="**Answer:** $$\\frac{2}{3}$$")
    a(2, F(5, 6) - F(3, 8) == F(11, 24), says="**Answer:** $$\\frac{11}{24}$$")
    a(3, F(3, 4) * F(10, 9) == F(5, 6), says="**Answer:** $$\\frac{5}{6}$$")
    a(4, F(7, 8) / F(21, 4) == F(1, 6), says="**Answer:** $$\\frac{1}{6}$$")
    a(5, F(58, 100) < F(7, 12) < F(6, 10) < F(5, 8), says="58%, then $$\\frac{7}{12}$$, then 0.6, then $$\\frac{5}{8}$$")
    part = F(9, 10) / 6
    a(6, (part, 2 * part, 3 * part) == (F(15, 100), F(30, 100), F(45, 100)), says="0.15 m³ of cement, 0.30 m³ of sand and 0.45 m³ of gravel")
    a(7, F(3, 4) / F(2, 3) == F(9, 8) and F(9, 8) * 60 == F(135, 2), says="1 hour 7.5 minutes")
    a(8, close(70.20 / 1.08, 65) and rounds_to(70.20 * 0.92, "64.58"), says="**Answer:** 65.00")
    a(9, 1 / F(6, 10) - 1 == F(2, 3), says="66\\tfrac{2}{3}\\%")
    a(10, 30_000_000 * F(1, 100) == 300_000 and F(15 - 12, 12) == F(1, 4), says="(a) 1 percentage point, (b) 25%, (c) 300,000 people")
    a(11, F(120, 60 // 30 + 60 // 60) == 40, says="**Answer:** 40 km/h")
    a(12, F(18 + 21, 20 + 30) == F(78, 100) and F(18 + 14, 40) == F(80, 100), says="(a) 78%")
    # In a paper, in code
    a("paper", rounds_to(26.2 - 15.3, "10.9") and rounds_to(10.9 / 26.2, "0.416") and rounds_to(84.7 / 73.8, "1.148"))
    a("code", close(1.1**3, 1.331))


@page(S + "powers-roots-scientific-notation/")
def powers(a):
    import math

    a("fold", 2**42 == 4_398_046_511_104 and close(0.1 * 2**42, 439_804_651_110.4) and close(0.1 * 2**10, 102.4) and close(0.1 * 2**30, 107_374_182.4))
    a("rules", 2**3 * 2**4 == 2**7 and (2**3) ** 4 == 2**12 and (2 + 3) ** 2 == 25 and 2**2 + 3**2 == 13 and 2**3 * 3**2 == 72)
    a("frac exp", close(8 ** (2 / 3), 4) and close(9**0.5, 3))
    a("sci", close(3e8 * 2e-5, 6e3) and close(3e5 + 2e3, 3.02e5) and abs(4e8 / (0.1e-3 * 2**42) - 1) < 0.10)
    x, y = 2, 3
    a("E1", F((2 * x**3 * y) ** 2, x**4) / F(4, y) == x**2 * y**3 == 108, says="x^2y^3")
    a("E2", close(1.5e11 / 3e8, 500), says="8 minutes and 20 seconds")
    a("E3", rounds_to(1.024**2, "1.048576") and rounds_to(1.024**4, "1.0995") and rounds_to(2e12 / 2**40, "1.819") and [round((1.024**k - 1) * 100, 1) for k in (1, 2, 3, 4)] == [2.4, 4.9, 7.4, 10.0])
    a(1, F(2**5 * 2**3, 2**6) == 4 and F((3**2) ** 3, 3**4) == 9 and 1 + F(1, 5) == F(6, 5), says="(a) 4, (b) 9, (c) $$\\frac{6}{5}$$")
    q = lambda p, b: F((3 * p * p * b) ** 3, 9 * p**4 * b**5)  # noqa: E731
    a(2, q(2, 1) == 12 == F(3 * 4, 1) and q(2, 2) == 3 == F(3 * 4, 4) and q(3, 5) == F(3 * 9, 25), says="\\frac{3a^2}{b^2}")
    a(3, close(27 ** (2 / 3), 9) and close(16 ** (-3 / 4), 1 / 8) and close(0.25**-0.5, 2), says="(a) 9, (b) $$\\frac{1}{8}$$, (c) 2")
    a(4, close(math.sqrt(72), 6 * math.sqrt(2)) and close(math.sqrt(50) + math.sqrt(18), 8 * math.sqrt(2)) and rounds_to(math.sqrt(68), "8.2"), says="(a) $$6\\sqrt{2}$$, (b) $$8\\sqrt{2}$$")
    a(5, close(0.0000453, 4.53e-5) and 6_020_000 == 6.02e6 and close(4e5 * 3e-2 / 6e7, 2e-4), says="(b) $$2 \\times 10^{-4}$$")
    a(6, 8 * 60 // 20 == 24 and 2**24 == 16_777_216, says="16{,}777{,}216")
    a(7, close(3.1e9 * 2 / 8 / 1e6, 775), says="about 775 MB")
    a(8, close(1.5e-2 / 7.5e-6, 2000), says="2,000 cells")
    a(9, rounds_to((40 / 28) ** 2, "2.04") and rounds_to((40 / 28) ** 2 / 1.8, "1.13"), says="about 13% more pizza")
    a(10, close(3.00e8 * 3.15e7, 9.45e15) and rounds_to(4.0e16 / 9.45e15, "4.2"), says="(a) $$9.45 \\times 10^{15}$$ m, (b) about 4.2 light-years")
    a(11, (2 * 2**3) ** 2 * F(1, 4) == 64 == 4 * 2**4 and 2 * 2**4 == 32 and 4 * 2**5 == 128, says="**Answer:** $$4x^4$$")
    a(12, 2**100 > 10**30 and len(str(2**100)) == 31 and str(2**100) == "1267650600228229401496703205376" and 1.024**10 < 1.05**5 < 1.28, says="(a) $$2^{100}$$, (b) 31 digits")
    a("paper", rounds_to((6.62607015 - 6.55) / 6.62607015 * 100, "1.1") and rounds_to((1.380649 - 1.346) / 1.380649 * 100, "2.5") and rounds_to(6.63e-34 * 5.5e14 / 1e-19, "3.6"))
    n = 1
    while 2**n <= 10**100:
        n += 1
    a("code", n == 333)


def same(left, right, letters=1) -> bool:
    """Two expressions, given as functions, agree at many whole numbers (not only at 0 and 1)."""
    import itertools

    return all(left(*v) == right(*v) for v in itertools.product((-7, -2, 2, 3, 5, 11), repeat=letters))


@page(S + "expressions/")
def expressions(a):
    a("garden", 35**2 - 30**2 == 325 == 2 * 150 + 25 and 7 * 103 == 721 and 47 * 53 == 2491 and 99**2 == 9801)
    a("steps", same(lambda x: -2 * (x - 3), lambda x: -2 * x + 6) and same(lambda x: 5 - (x - 3), lambda x: 8 - x) and same(lambda x: 6 * x * x + 9 * x, lambda x: 3 * x * (2 * x + 3)))
    a("E1", same(lambda x: (2 * x - 3) * (x + 4) - (x - 1) ** 2, lambda x: x * x + 7 * x - 13) and 4 + 6 - 11 == -1, says="x^2 + 7x - 13")
    a("E2", same(lambda x: 3 * x**3 - 12 * x, lambda x: 3 * x * (x - 2) * (x + 2)) and 3 * 27 - 36 == 45, says="3x(x - 2)(x + 2)")
    a("E3", same(lambda w: (20 + 2 * w) * (30 + 2 * w) - 600, lambda w: 100 * w + 4 * w * w) and 100 * 5 + 4 * 25 == 600 == 30 * 40 - 600, says="100w + 4w^2")
    a(1, 3 * (-2) ** 2 - 2 * (-2) + 1 == 17 and 12 - 4 + 1 == 9 and -12 + 4 + 1 == -7, says="**Answer:** 17")
    a(2, same(lambda p, b: 4 * p - 3 * b + 2 * p * p - p + 5 * b - p * p, lambda p, b: p * p + 3 * p + 2 * b, 2), says="$$a^2 + 3a + 2b$$")
    a(3, same(lambda x: -3 * (2 * x - 5), lambda x: -6 * x + 15) and same(lambda x: (x + 7) * (x - 2), lambda x: x * x + 5 * x - 14) and same(lambda x: (3 * x - 2) ** 2, lambda x: 9 * x * x - 12 * x + 4),
      says="(a) $$-6x + 15$$, (b) $$x^2 + 5x - 14$$, (c) $$9x^2 - 12x + 4$$")
    a(4, same(lambda x: 8 * x**3 - 12 * x * x, lambda x: 4 * x * x * (2 * x - 3)) and same(lambda x: x * x - 49, lambda x: (x - 7) * (x + 7)) and same(lambda x: x * x + 7 * x + 12, lambda x: (x + 3) * (x + 4))
      and same(lambda x: x * x - 2 * x - 15, lambda x: (x + 3) * (x - 5)), says="(a) $$4x^2(2x - 3)$$, (b) $$(x - 7)(x + 7)$$, (c) $$(x + 3)(x + 4)$$, (d) $$(x + 3)(x - 5)$$")
    a(5, 103 * 97 == 9991 and 51**2 == 2601, says="(a) 9,991, (b) 2,601")
    a(6, same(lambda k: (200 + 210 * k) - (350 + 180 * k), lambda k: 30 * k - 150) and 350 + 180 * 5 == 200 + 210 * 5 == 1250 and (530, 410) == (350 + 180, 200 + 210), says="$$0.30k - 1.50$$")
    a(7, same(lambda s: 2 * (s - 4) ** 2, lambda s: 2 * s * s - 16 * s + 32) and 2 * 6 * 6 == 72, says="72 cm³")
    a(8, all(close((1 + r) * (1 - r), 1 - r * r) for r in (0.2, 0.5, 0.01)) and close(1 - 0.2**2, 0.96) and close(1 - 0.5**2, 0.75), says="$$p(1 - r^2)$$")
    a(9, same(lambda n: n + (n + 1) + (n + 2), lambda n: 3 * (n + 1)) and same(lambda n: (2 * n - 1) * (2 * n + 1) + 1, lambda n: (2 * n) ** 2) and 5 * 7 + 1 == 36, says="$$(2n)^2$$")
    a(10, close(1.01**2, 1.0201) and close(1.1**2, 1.21), says="2.01% and 21%")
    a(11, same(lambda x: (x + 4) ** 2 - (x - 4) ** 2, lambda x: 16 * x), says="**Answer:** $$16x$$")
    a(12, same(lambda p, b, c, d: p * d + b * c, lambda p, b, c, d: (p + b) * (c + d) - p * c - b * d, 4) and 47 * 83 == 3901 == 3200 + 680 + 21 and 121 - 32 - 21 == 68 == 12 + 56, says="(c) 3,901")
    a("paper", close(0.9 * 2.0 + 0.1 * 5.0, 2.3) and close(2.0 + 0.1 * (5.0 - 2.0), 2.3))
    a("code", same(lambda p, b: (p + b) ** 3, lambda p, b: p**3 + 3 * p * p * b + 3 * p * b * b + b**3, 2))


def solve_linear(p, q, r, s):
    """The solution of p*x + q = r*x + s, or "none" or "all"."""
    p, q, r, s = F(p), F(q), F(r), F(s)
    if p != r:
        return (s - q) / (p - r)
    return "all" if q == s else "none"


@page(S + "equations-and-formulas/")
def equations(a):
    a("mugs", solve_linear("9.5", 0, "3.5", 2400) == 400 and rounds_to(2400 / 9.5, "253") and close(253 * 9.5, 2403.5) and close(2400 + 253 * 3.5, 3285.5) and close(2403.5 - 3285.5, -882)
      and (100 * 9.5, 2400 + 350) == (950, 2750) and (500 * 9.5, 2400 + 1750) == (4750, 4150))
    a("steps", solve_linear(3, 2, 0, 11) == 3 and solve_linear(3, 12, 0, 45) == 11 and 45 / 3 - 12 == 3 and 3 * 3 + 12 == 21
      and solve_linear(2, 2, 2, 5) == "none" and solve_linear(2, 2, 2, 2) == "all")
    a("E1", solve_linear(-6, 13, 4, -7) == 2 and 5 - 2 * (3 * 2 - 4) == 1 == 4 * 2 - 7, says="x &= 2")
    a("E2", close((1000 - 800) / (800 * 0.05), 5) and close(800 * (1 + 0.05 * 5), 1000), says="It takes 5 years")
    a("E3", solve_linear(15, 0, 20, -10) == 2 and 15 * 2 == 30 == 20 * 1.5 and solve_linear(15, 0, 15, F(-15, 2)) == "none", says=["11:00", "30$$ km from the depot"])
    a("wrong", F(11, 2) + 3 == F(17, 2))
    a(1, solve_linear(7, -5, 3, 19) == 6, says="**Answer:** $$x = 6$$")
    a(2, solve_linear(5, -7, 2, 8) == 5 and 3 * (2 * 5 - 1) - (5 + 4) == 18 == 2 * (5 + 4), says="**Answer:** $$x = 5$$")
    a(3, F(13 + 3, 4) - F(13 - 1, 6) == 2, says="**Answer:** $$x = 13$$")
    a(4, solve_linear(4, -8, 4, -8) == "all" and solve_linear(4, -8, 4, 8) == "none" and solve_linear(4, -8, 2, -8) == 0, says="(a) every number, (b) none, (c) exactly one, $$x = 0$$")
    a(5, F(1, 2) * (3 + 5) * 4 == 16 and F(2 * 16, 4) - 3 == 5, says="(a) $$t = \\frac{v - u}{a}$$, (b) $$b = \\frac{2A}{h} - a$$, (c) $$m = \\frac{2E}{v^2}$$")
    a(6, solve_linear(1, 0, "1.8", 32) == -40 and solve_linear(2, 0, "1.8", 32) == 160, says="(a) at −40 degrees, (b) at 160 °C, which is 320 °F")
    a(7, 24 * 52 == 1248 and rounds_to(52000 / 1248, "41.7") and 1248 * 40 == 49920 and 52000 - 49920 == 2080 and rounds_to(1248 * 41.67, "52004"), says="about 41.7 hours a week")
    a(8, 72 + 85 + 78 == 235 and 320 - 235 == 85 and 72 + 85 + 78 + 90 == 325 and F(510 - 325, 2) == F(185, 2), says="(a) 85, (b) 92.5")
    a(9, 1 / (F(1, 6) + F(1, 3)) == 2, says="**Answer:** 2 hours")
    a(10, F(25**2, 2 * 50) == F(625, 100) == F(25, 4), says="6.25 m/s²")
    a.words(11)
    inv = lambda y: (2 * y + 3) / (1 - y)  # noqa: E731
    a(12, all(inv(F(x - 3, x + 2)) == x for x in (1, 3, 5, -7, 10)), says="x = \\dfrac{2y + 3}{1 - y}")
    h = 4.14e-15
    a("paper", rounds_to(h * 7.5e14, "3.1") and rounds_to(3.10 - 2.28, "0.82") and rounds_to(2.28 / h / 1e14, "5.5"))


def same_truth(original, solution, lo=-30, hi=30, step=F(1, 8)) -> bool:
    """Do a statement about x and its claimed solution agree at every test point? Points without a value are skipped."""
    x = F(lo)
    while x <= hi:
        try:
            if bool(original(x)) != bool(solution(x)):
                return False
        except ZeroDivisionError:
            pass
        x += step
    return True


@page(S + "inequalities-and-absolute-value/")
def inequalities(a):
    a("account", same_truth(lambda w: 500 - 35 * w > 150, lambda w: w < 10) and not same_truth(lambda w: 500 - 35 * w > 150, lambda w: w > 10)
      and 500 - 35 * 12 == 80 and 500 - 70 == 430 and 500 - 350 == 150)
    a("chain", same_truth(lambda x: -3 <= 2 * x + 1 < 7, lambda x: -2 <= x < 3))
    a("distance", abs(7 - 4) == abs(4 - 7) == 3 and (250 - F(1, 2), 250 + F(1, 2)) == (F("249.5"), F("250.5")) and abs(3 + (-5)) == 2)
    a("E1", same_truth(lambda x: 7 - 3 * x <= 2 * (x - 4), lambda x: x >= 3) and 7 - 9 == -2 == 2 * (3 - 4) and 7 - 12 == -5, says="x \\ge 3")
    c = lambda t: F("1.8") * F(t) + 32  # noqa: E731
    a("E2", c("19.5") == F("67.1") and c("22.5") == F("72.5") and c(21) == F("69.8") and F("1.8") * F("1.5") == F("2.7") and F("1.8") * F("19.5") == F("35.1") and F("1.8") * F("22.5") == F("40.5"),
      says="67.1 \\le F \\le 72.5")
    a("E3", same_truth(lambda x: 6 / x < 3, lambda x: x < 0 or x > 2) and not same_truth(lambda x: 6 / x < 3, lambda x: x > 2), says="$$x < 0$$ or $$x > 2$$")
    a(1, same_truth(lambda x: 4 * x - 7 < 2 * x + 5, lambda x: x < 6) and 4 * 6 - 7 == 17 == 2 * 6 + 5, says="**Answer:** $$x < 6$$")
    a(2, same_truth(lambda x: -3 * (x - 2) >= 12, lambda x: x <= -2) and -3 * (-5 - 2) == 21, says="**Answer:** $$x \\le -2$$")
    a(3, same_truth(lambda x: -5 < 3 - 2 * x <= 9, lambda x: -3 <= x < 4), says="**Answer:** $$-3 \\le x < 4$$")
    a(4, abs(-7) + abs(3 - 8) - abs(-2) * abs(4) == 4, says="**Answer:** 4")
    a(5, same_truth(lambda x: abs(x - 4) == 6, lambda x: x in (-2, 10)) and same_truth(lambda x: abs(2 * x + 1) <= 7, lambda x: -4 <= x <= 3)
      and same_truth(lambda x: abs(x + 2) > 5, lambda x: x < -7 or x > 3), says="(a) $$x = -2$$ or $$x = 10$$, (b) $$-4 \\le x \\le 3$$, (c) $$x < -7$$ or $$x > 3$$")
    k = (40 - 3.5) / 1.8
    a(6, 20.27 < k < 20.28 and rounds_to(1.8 * 20.27, "36.49") and close(3.5 + 1.8 * 21, 41.3) and 3.5 + 1.8 * 20.3 > 40 > 3.5 + 1.8 * 20.2, says="at most about 20.2 km")
    a(7, 88 + 79 + 91 == 258 and 340 - 258 == 82 and 70 + 75 + 80 == 225 and 340 - 225 == 115, says="(a) at least 82, (b) it is impossible")
    dist = [abs(F(d) - 8) for d in ("7.96", "8.04", "8.06", "7.949")]
    a(8, dist == [F("0.04"), F("0.04"), F("0.06"), F("0.051")] and [d <= F("0.05") for d in dist] == [True, True, False, False], says="the first two pass")
    a(9, same_truth(lambda t: 30 < 90 - 4 * t < 50, lambda t: 10 < t < 15) and 90 - 4 * 12 == 42 and 90 - 4 * 5 == 70, says="between minute 10 and minute 15")
    a(10, rounds_to(68 / 1.02, "66.67") and rounds_to(68 / 0.98, "69.39") and close(68 * 0.98, 66.64) and close(68 * 1.02, 69.36), says="between about 66.67 kg and 69.39 kg")
    a(11, same_truth(lambda x: 5 - x > 2 * x - 4, lambda x: x < 3), says="Correct: $$x < 3$$")
    a(12, same_truth(lambda x: 4 / (x - 1) >= 2, lambda x: 1 < x <= 3), says="**Answer:** $$1 < x \\le 3$$")
    total = lambda x: abs(x - 1) + abs(x - 5)  # noqa: E731
    a(13, same_truth(lambda x: total(x) == 4, lambda x: 1 <= x <= 5) and same_truth(lambda x: total(x) == 10, lambda x: x in (-2, 8)) and same_truth(lambda x: total(x) == 2, lambda x: False),
      says="(a) every x with $$1 \\le x \\le 5$$, (b) $$x = -2$$ or $$x = 8$$, (c) no x")
    smooth = lambda x: 0.5 * x * x if abs(x) < 1 else abs(x) - 0.5  # noqa: E731
    a("paper", smooth(0.5) == 0.125 and smooth(3) == smooth(-3) == 2.5 and 0.5 * 9 == 4.5 and 0.5 * 100 == 50 and smooth(10) == 9.5 and 0.5 * 1 == 1 - 0.5)


def line_through(p, q):
    """Slope and y-intercept of the line through two points, as fractions."""
    m = F(q[1] - p[1]) / F(q[0] - p[0])
    return m, F(p[1]) - m * F(p[0])


@page(S + "lines/")
def lines(a):
    m, b = line_through((200, 1900), (500, 3100))
    a("shop", (m, b) == (4, 1100) and m * 800 + b == 4300 and close(3100 / 500, 6.2) and close(800 * 6.2, 4960) and close(200 * 6.2, 1240) and close(1900 / 200, 9.5)
      and 800 * 9.5 == 7600 and 7600 - 4960 == 2640)
    a("slider", line_through((0, -2), (4, 0)) == (F(1, 2), -2), says="y = 0.5x - 2")
    a("distance", math.dist((1, 2), (5, 5)) == 5 and (F(1 + 5, 2), F(2 + 5, 2)) == (3, F(7, 2)))
    a("E1", line_through((-2, 7), (4, -5)) == (-2, 3) and F(3, 2) * -2 + 3 == 0, says="y &= -2x + 3")
    m, b = line_through((10, 340), (25, 250))
    a("E2", (m, b) == (-6, 400) and -b / m == F(200, 3) and F(2, 3) * 60 == 40 and m * 70 + b == -20, says=["V = -6t + 400", "66 minutes and 40 seconds"])
    table = [(20, 12), (30, 23), (40, 36), (50, 53), (60, 73), (70, 96)]
    m, b = line_through(table[0], table[1])
    slopes = [line_through(p, q)[0] for p, q in zip(table, table[1:])]
    a("E3", (m, b) == (F(11, 10), -10) and m * 70 + b == 67 and 96 - 67 == 29 and m * 40 + b == 34 and slopes == [F(11, 10), F(13, 10), F(17, 10), 2, F(23, 10)]
      and [q[1] - p[1] for p, q in zip(table, table[1:])] == [11, 13, 17, 20, 23], says="| Slope (m per mph) | 1.1 | 1.3 | 1.7 | 2.0 | 2.3 |")
    a(1, line_through((1, 2), (4, 11))[0] == 3 and line_through((-3, 5), (2, -5))[0] == -2 and line_through((2, 7), (9, 7))[0] == 0, says="(a) 3, (b) −2, (c) 0, (d) no slope")
    a(2, F(3, 4) * 8 - 7 == -1 and F(3, 4) * 12 - 7 == 2, says="**Answer:** $$y = \\frac{3}{4}x - 7$$")
    a(3, line_through((-1, 4), (3, -2)) == (F(-3, 2), F(5, 2)) and F(-3, 2) * F(5, 3) + F(5, 2) == 0, says="y = -\\frac{3}{2}x + \\frac{5}{2}")
    a(4, line_through((0, -6), (4, 0)) == (F(3, 2), -6) and 3 * 4 - 2 * 0 == 12 == 3 * 0 - 2 * -6, says="slope $$\\frac{3}{2}$$, y-intercept −6, x-intercept 4")
    a(5, 2 * 3 - 2 == 4 == F(-1, 2) * 3 + F(11, 2), says="(a) $$y = 2x - 2$$, (b) $$y = -\\frac{1}{2}x + \\frac{11}{2}$$")
    m, b = line_through((600, 14), (2100, F("4.25")))
    a(6, m == F(-65, 10000) and 14 + m * 2400 == F("-1.6") and rounds_to(14 / 0.0065, "2154") and rounds_to(600 + 14 / 0.0065, "2754") and 14 + m * 1500 == F("4.25"),
      says="(a) 0.65 °C per 100 m, (b) about −1.6 °C, (c) at about 2,750 m")
    m, b = line_through((0, 48000), (4, 30000))
    a(7, (m, b) == (-4500, 48000) and m * 7 + b == 16500 and (12000 - b) / m == 8 and -b / m == F(32, 3) and F(2, 3) * 12 == 8, says="(a) 16,500, (b) after 8 years, (c) after 10 years and 8 months")
    a(8, close(2.38 * 45, 107.1) and close(2.38 * 45 + 61.4, 168.5) and close(2.38 * 3, 7.14), says="(b) about 168.5 cm, (c) 7.14 cm")
    a(9, math.dist((2, -1), (10, 5)) == 10 and ((2 + 10) / 2, (-1 + 5) / 2) == (6, 2) and F(6, 8) == F(3, 4) and math.dist((2, -1), (6, 2)) == 5, says="(a) 10 km, (b) at $$(6, 2)$$, (c) 0.75 km north per km east")
    a(10, [100 - 12 * k for k in range(4)] == [100, 88, 76, 64] and all(close(100 * 0.9**k, v) for k, v in enumerate((100, 90, 81, 72.9))) and (100 - 50) / 0.4 == 125 and 100 / 0.4 == 250
      and line_through((0, 100), (30, 90))[0] * 300 + 100 == 0, says="(b) at 125 minutes and at 250 minutes")
    a(11, line_through((2, 5), (6, -3)) == (-2, 9) and 2 * 6 + 1 == 13 and 2 * 2 + 1 == 5, says="the line is $$y = -2x + 9$$")
    A, B, C = (1, 1), (7, 4), (5, 8)
    sq = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2  # noqa: E731
    a(12, line_through(A, B)[0] * line_through(B, C)[0] == -1 and line_through(A, C)[0] == F(7, 4) and (sq(A, B), sq(B, C), sq(A, C)) == (45, 20, 65) and 45 * 20 == 900 == 30**2, says="(c) the area is 15 square units")
    a("paper", 1 / 0.02 == 50 and 0.5 * 50 == 25 and close(-0.02 / 0.5, -0.04) and close(-1 / 25, -0.04))


def solve2(a, b, e, c, d, f):
    """Solve a*x + b*y = e and c*x + d*y = f: (x, y), or "none", or "all"."""
    a, b, e, c, d, f = (F(str(v)) for v in (a, b, e, c, d, f))
    det = a * d - b * c
    if det != 0:
        return (e * d - b * f) / det, (a * f - e * c) / det
    return "all" if a * f == c * e and b * f == d * e else "none"


@page(S + "systems-of-linear-equations/")
def systems(a):
    a("blend", solve2(1, 1, 50, 12, 20, 750) == (F("31.25"), F("18.75")) and 30 * 12 + 20 * 20 == 760 and 32 * 12 + 18 * 20 == 744 and 12 * F("31.25") == 375 == 20 * F("18.75"))
    a("steps", solve2(3, 2, 16, 5, -2, 8) == (3, F(7, 2)) and solve2(2, 3, 12, 5, -4, 7) == (3, 2) and solve2(1, 2, 4, 2, 4, 13) == "none")
    x, y = solve2(2, 3, 8, 3, 1, 5)
    a("three", (x, y) == (1, 2) and 1 + 2 + 3 == 6 and 2 - 2 + 3 == 3 and 1 + 4 - 3 == 2)
    a("E1", solve2(1, 1, 420, 16, 9, 5460) == (240, 180) and 9 * 420 == 3780 and 5460 - 3780 == 1680 == 7 * 240 and 16 * 240 == 3840 and 9 * 180 == 1620, says="240 adult tickets and 180 child tickets")
    a("E2", solve2(1, -1, 12, 1, 1, 18) == (15, 3) and 36 / 3 == 12 and 36 / 2 == 18, says="15 km/h in still water, and the current runs at 3 km/h")
    a("E3", solve2(2, 3, 13, 4, 6, 26) == "all" and solve2(2, 3, 13, 4, 6, 24) == "none" and solve2(2, 3, 13, 1, 3, 11) == (2, 3) and 2 * 5 + 3 * 1 == 13 == 2 * F("3.5") + 3 * 2,
      says="cannot be worked out from these two bundles")
    a(1, solve2(-2, 1, -1, 3, 2, 19) == (3, 5), says="**Answer:** $$x = 3$$, $$y = 5$$")
    a(2, solve2(4, 3, 10, 2, -3, 14) == (4, -2), says="**Answer:** $$x = 4$$, $$y = -2$$")
    a(3, solve2(3, 4, 5, 5, 6, 7) == (-1, 2), says="**Answer:** $$x = -1$$, $$y = 2$$")
    a(4, solve2(2, -1, 3, 4, -2, 6) == "all" and solve2(2, -1, 3, 4, -2, 10) == "none" and solve2(2, -1, 3, 1, 2, 4) == (2, 1) and 2 * 2 - (-1) * 1 == 5,
      says="(a) infinitely many, (b) none, (c) exactly one")
    a(5, solve2(-3, 1, -4, 1, 1, 8) == (3, 5), says="at $$(3, 5)$$")
    a(6, solve2(1, 1, 600, "0.1", "0.4", 180) == (200, 400) and 0.3 * 600 == 180, says="200 mL of the 10% solution and 400 mL of the 40% solution")
    a(7, solve2("-0.2", 1, 45, "-0.35", 1, 30) == (100, 65) and 45 + 0.2 * 200 == 85 and 30 + 0.35 * 200 == 100 and 45 + 0.2 * 50 == 55 and 30 + 0.35 * 50 == 47.5, says="for more than 100 km in the day")
    a(8, solve2(1, 1, 35, 2, 4, 94) == (23, 12) and 94 - 70 == 24, says="23 chickens and 12 rabbits")
    a(9, solve2(40, 1, 1200, -60, 1, -300) == (15, 600) and 1200 - 40 * 12 == 720 and 60 * 12 - 300 == 420, says="(a) at a price of 15, with 600 units, (b) a shortage of 300 units")
    a(10, F(60, 40) == F(3, 2) and 60 * (F(3, 2) - F(1, 2)) == 60, says="the charger adds 1.5 points per minute, and use drains 0.5 points per minute")
    a(11, solve2(1, 2, 7, 3, -1, 7) == (3, 2) and 1 * -1 - 2 * 3 == -7, says="exactly one solution, $$x = 3$$ and $$y = 2$$")
    a(12, solve2(1, 1, 10, 1, "1.01", "10.1") == (0, 10) and solve2(1, 1, 10, 1, "1.01", "10.2") == (-10, 20), says="(a) $$x = 0$$, $$y = 10$$, (b) $$x = -10$$, $$y = 20$$")
    a(13, 4 + 8 + 8 == 20 and 8 == 2 * 4 and 4 + 8 - 4 == 8 and 6 * 4 == 24, says="**Answer:** 4, 8 and 8")
    a(14, (2 + 2 * -1 + 4, 3 * 2 + 1 + 2 * 4, 2 * 2 + 3 * -1 - 4) == (4, 15, -3) and 3 * 2 + 5 * -1 == 1 and 7 * 2 + 5 * -1 == 9, says="$$x = 2$$, $$y = -1$$, $$z = 4$$")
    pts = [(1, 2), (2, 3), (3, 5)]
    sums = (len(pts), sum(p[0] for p in pts), sum(p[1] for p in pts), sum(p[0] ** 2 for p in pts), sum(p[0] * p[1] for p in pts))
    fit = solve2(sums[0], sums[1], sums[2], sums[1], sums[3], sums[4])
    a("paper", sums == (3, 6, 10, 14, 23) and fit == (F(1, 3), F(3, 2)) and [rounds_to(fit[0] + fit[1] * k, v) for k, v in ((1, "1.83"), (2, "3.33"), (3, "4.83"))] == [True] * 3 and 3 * 14 - 6 * 6 == 6)
    pts.append((4, 4))
    sums = (len(pts), sum(p[0] for p in pts), sum(p[1] for p in pts), sum(p[0] ** 2 for p in pts), sum(p[0] * p[1] for p in pts))
    a("code", solve2(sums[0], sums[1], sums[2], sums[1], sums[3], sums[4]) == (F(3, 2), F(4, 5)), says="slope of 4/5")


def quadratic(a, b, c):
    """The real solutions of a*x^2 + b*x + c = 0, smallest first, as floats."""
    disc = b * b - 4 * a * c
    if disc < 0:
        return []
    r = math.sqrt(disc)
    return sorted({(-b - r) / (2 * a), (-b + r) / (2 * a)})


def roots_are(a, b, c, *expected) -> bool:
    found = quadratic(a, b, c)
    return len(found) == len(expected) and all(close(x, y, 1e-9, 1e-9) for x, y in zip(found, sorted(expected)))


@page(S + "quadratics/")
def quadratics(a):
    d = lambda v: 0.3 * v + 0.015 * v * v  # noqa: E731
    lo, hi = quadratic(1, 20, -4000)
    a("car", close(d(70), 94.5) and 20**2 + 16000 == 16400 and rounds_to(math.sqrt(16400), "128.06") and rounds_to(hi, "54.0") and rounds_to(lo, "−74.0")
      and close(0.3 * 54, 16.2) and rounds_to(0.015 * 54**2, "43.7") and rounds_to(d(54), "59.9") and close(60 / 0.015, 4000) and close(0.3 / 0.015, 20))
    a("steps", roots_are(1, -4, -5, 5, -1) and roots_are(1, -7, 10, 2, 5) and roots_are(1, 10, -39, 3, -13) and 39 + 25 == 64 and 169 - 130 == 39 and rounds_to(math.sqrt(7), "2.646"))
    a("parabola", roots_are(1, -2, -3, -1, 3) and 1 - 2 - 3 == -4 and all((x - 1) ** 2 - 4 == x * x - 2 * x - 3 for x in range(-5, 6)))
    a("E1", roots_are(2, -7, 3, 3, 0.5) and 49 - 24 == 25, says="The solutions are 3 and $$\\frac{1}{2}$$")
    lo, hi = quadratic(5, -15, -2)
    a("E2", 225 + 40 == 265 and rounds_to(math.sqrt(265), "16.28") and rounds_to(hi, "3.13") and rounds_to(lo, "−0.13") and 2 + 15 * 1.5 - 5 * 1.5**2 == 13.25 and rounds_to(hi - 1.5, "1.63"),
      says="reaches 13.25 m after 1.5 s and lands after about 3.13 s")
    a("E3", roots_are(1, -50, 600, 20, 30) and quadratic(1, -50, 700) == [] and 2500 - 2800 == -300 and all(x * (50 - x) == 625 - (x - 25) ** 2 for x in range(0, 51)),
      says="the largest possible area is 625 m²")
    a(1, roots_are(1, 0, -49, 7, -7) and roots_are(1, -6, -7, 7, -1) and quadratic(1, 0, 4) == [], says="(a) 7 and −7, (b) 7 and −1, (c) no solution")
    a(2, roots_are(1, -7, 10, 2, 5) and roots_are(1, 4, -21, -7, 3) and roots_are(3, -12, 0, 0, 4), says="(a) 2 and 5, (b) −7 and 3, (c) 0 and 4")
    a(3, roots_are(1, 8, -9, 1, -9) and roots_are(1, -6, 2, 3 + math.sqrt(7), 3 - math.sqrt(7)) and rounds_to(3 + math.sqrt(7), "5.646") and rounds_to(3 - math.sqrt(7), "0.354"),
      says="(a) 1 and −9, (b) $$3 + \\sqrt{7}$$ and $$3 - \\sqrt{7}$$")
    a(4, roots_are(3, -5, -2, 2, -1 / 3) and roots_are(2, 4, 1, -1 + math.sqrt(2) / 2, -1 - math.sqrt(2) / 2) and rounds_to(-1 + math.sqrt(2) / 2, "−0.293") and rounds_to(-1 - math.sqrt(2) / 2, "−1.707"),
      says="(a) 2 and $$-\\frac{1}{3}$$")
    a(5, len(quadratic(1, -6, 9)) == 1 and quadratic(2, 3, 5) == [] and len(quadratic(1, -1, -1)) == 2 and 9 - 40 == -31, says="(a) one, (b) none, (c) two")
    a(6, roots_are(4, 100, -600, 5, -30) and 30 * 40 - 600 == 600, says="**Answer:** 5 cm")
    takings = lambda n: (10 + 0.5 * n) * (300 - 10 * n)  # noqa: E731
    a(7, all(takings(n) == 3000 + 50 * n - 5 * n * n for n in range(-3, 12)) and takings(5) == 3125 == 12.5 * 250 and takings(4) == takings(6) == 3120 and max(range(0, 30), key=takings) == 5,
      says="a price of 12.50, with takings of 3,125")
    a(8, roots_are(1, 1, -12, 3, -4) and 3**2 + 4**2 == 5**2, says="4 m up the wall")
    a(9, close(1.05**2, 1.1025) and close(1000 * 1.05, 1050) and close(1050 * 1.05, 1102.5) and close(-1.05 - 1, -2.05), says="5% a year")
    a(10, roots_are(1, 2, -323, 17, -19) and 17 * 19 == 323 == (-19) * (-17) and 18**2 == 324, says="17 and 19, or −19 and −17")
    a(11, roots_are(1, 1, -6, 2, -3) and (5 - 1) * (5 + 2) == 28 and (2 - 1) * (2 + 2) == 4, says="the solutions are 2 and −3")
    a(12, len(quadratic(1, 6, 9)) == 1 == len(quadratic(1, -6, 9)) and quadratic(1, 0, 9) == [] and quadratic(1, 5.9, 9) == [] and roots_are(1, 10, 9, -1, -9) and len(quadratic(1, 6.1, 9)) == 2,
      says="(a) $$k = \\pm 6$$, (b) $$-6 < k < 6$$, (c) $$k < -6$$ or $$k > 6$$")
    phi = (1 + math.sqrt(5)) / 2
    a(13, roots_are(1, -1, -1, phi, 1 - phi) and rounds_to(phi, "1.618") and rounds_to(1 - phi, "−0.618") and close(1 / (phi - 1), phi) and close(phi * phi, phi + 1), says="\\approx 1.618")
    hardy = lambda p, q, r: ((p + q) ** 2, (p + q) * (q + r), (q + r) ** 2)  # noqa: E731
    q = math.sqrt(1 / 2500)
    a("paper", all(q1 * q1 == p1 * r1 for p1, q1, r1 in (hardy(*t) for t in ((1, 2, 3), (5, 1, 7), (F(1, 3), F(1, 4), F(1, 6))))) and close(q, 0.02) and close(2 * 0.98 * 0.02, 0.0392) and rounds_to(0.0392, "0.04") and round(0.0392 / (1 / 2500)) == 98, says="almost 4%")
    small, large = quadratic(1, -1_000_000, 1)
    a("code", abs(small * large - 1) > 1e-6 and f"{small * large:.7f}" == "1.0000076" and f"{small:.14f}" == "0.00000100000761")


def same_fraction(left, right, skip=()) -> bool:
    """Two expressions with letters agree at every test value that is not excluded."""
    values = [F(v) for v in (-7, -5, -3, -2, -1, 0, 1, 2, 3, 4, 5, 9, F(1, 2), F(-7, 3))]
    return all(left(x) == right(x) for x in values if x not in skip)


@page(S + "algebraic-fractions-and-roots/")
def algebraic_fractions(a):
    avg = lambda p, q: F(2 * p * q, p + q)  # noqa: E731
    a("trip", 120 / 40 == 3 and 120 / 60 == 2 and 240 / 5 == 48 and avg(40, 60) == 48 and avg(40, 120) == 60 and 240 / (3 + 1) == 60)
    a("steps", same_fraction(lambda x: (x * x - 9) / (x * x + 3 * x), lambda x: (x - 3) / x, skip=(0, -3)) and F(4, 6) != F(3, 5)
      and same_fraction(lambda x: x / (x + 1) * (x * x - 1) / (x * x), lambda x: (x - 1) / x, skip=(0, -1)))
    a("roots", close(math.sqrt(50), 5 * math.sqrt(2)) and close(math.sqrt(12) + math.sqrt(27), 5 * math.sqrt(3)) and math.sqrt(9 + 16) == 5 and close(1 / math.sqrt(2), math.sqrt(2) / 2)
      and close(1 / (math.sqrt(5) - 2), math.sqrt(5) + 2) and math.sqrt(2 * 12 + 1) == 5)
    a("E1", same_fraction(lambda x: 3 / (x - 2) - 2 / (x + 1), lambda x: (x + 7) / ((x - 2) * (x + 1)), skip=(2, -1)) and F(3, 1) - F(2, 4) == F(5, 2) == F(10, 4), says="\\frac{x + 7}{(x - 2)(x + 1)}")
    a("E2", roots_are(1, 5, -300, 15, -20) and 60 / 15 - 60 / 20 == 1, says="She rode out at 15 km/h")
    a("E3", roots_are(1, -7, 6, 1, 6) and math.sqrt(6 + 3) == 6 - 3 and math.sqrt(1 + 3) == 2 and 1 - 3 == -2, says="exactly one solution, $$x = 6$$")
    a(1, same_fraction(lambda x: 6 * x * x / (9 * x), lambda x: 2 * x / 3, skip=(0,)) and same_fraction(lambda x: (x * x - 16) / (x * x + 4 * x), lambda x: (x - 4) / x, skip=(0, -4))
      and same_fraction(lambda x: (x * x + 5 * x + 6) / (x * x - 4), lambda x: (x + 3) / (x - 2), skip=(2, -2)), says="(b) $$\\frac{x - 4}{x}$$ without 0 and −4")
    a(2, same_fraction(lambda x: (x + 2) / (x * x) * 3 * x / (x * x - 4), lambda x: 3 / (x * (x - 2)), skip=(0, 2, -2)) and same_fraction(lambda x: (x - 2) / 6 / ((x * x - 4) / 3), lambda x: 1 / (2 * (x + 2)), skip=(2, -2)),
      says="(a) $$\\frac{3}{x(x - 2)}$$, (b) $$\\frac{1}{2(x + 2)}$$")
    a(3, same_fraction(lambda x: 2 / x + 3 / (x + 1), lambda x: (5 * x + 2) / (x * (x + 1)), skip=(0, -1)) and same_fraction(lambda x: 1 / (x - 1) - 1 / (x + 1), lambda x: 2 / (x * x - 1), skip=(1, -1)),
      says="(a) $$\\frac{5x + 2}{x(x + 1)}$$, (b) $$\\frac{2}{x^2 - 1}$$")
    a(4, close(math.sqrt(72), 6 * math.sqrt(2)) and close(6 / math.sqrt(3), 2 * math.sqrt(3)) and rounds_to(math.sqrt(72), "8.485") and rounds_to(2 * math.sqrt(3), "3.464") and close(math.sqrt(75) - math.sqrt(12), 3 * math.sqrt(3)) and rounds_to(3 * math.sqrt(3), "5.196")
      and close(4 / (math.sqrt(7) - math.sqrt(3)), math.sqrt(7) + math.sqrt(3)) and rounds_to(math.sqrt(7) + math.sqrt(3), "4.378") and rounds_to(math.sqrt(7) - math.sqrt(3), "0.9137"),
      says="(a) $$6\\sqrt{2}$$, (b) $$3\\sqrt{3}$$, (c) $$2\\sqrt{3}$$, (d) $$\\sqrt{7} + \\sqrt{3}$$")
    a(5, F(3, 2) + F(1, 2) == 2 and math.sqrt(3 * 6 - 2) == 4 and math.sqrt(10 - 1) == 3, says="(a) $$x = 2$$, (b) $$x = 6$$, (c) no solution")
    a(6, all(avg(6, v) < 12 for v in (7, 12, 60, 1000, 10**6)) and rounds_to(12 / 1.1, "10.9"), says="it is impossible, at any speed")
    a(7, 1 / (F(1, 4) - F(1, 6)) == 12 and F(6 * 12, 6 + 12) == 4, says="(b) 12 ohms")
    a(8, rounds_to(3.57 * math.sqrt(1.7), "4.65") and rounds_to(math.sqrt(1.7), "1.304") and rounds_to(30 / 3.57, "8.403") and rounds_to((30 / 3.57) ** 2, "70.6") and rounds_to(3.57 * math.sqrt(70.6), "30.0")
      and rounds_to(3.57 * math.sqrt(6.8), "9.31"), says="(a) about 4.65 km, (b) about 70.6 m, (c) four times the height")
    a(9, roots_are(1, -2, -120, 12, -10) and 360 / 12 == 30 and 360 / 10 == 36, says="**Answer:** 12 friends")
    a(10, 0.3 * 200 == 60 and 60 / 0.12 == 500 and 500 - 200 == 300 and 30 / 12 == 2.5, says="300 mL of water")
    a(11, same_fraction(lambda x: x / (x - 3) - 3 / (x - 3), lambda x: F(1), skip=(3,)), says="**Answer:** no solution")
    gap = lambda n: math.sqrt(n + 1) - math.sqrt(n)  # noqa: E731
    a(12, all(close(gap(n), 1 / (math.sqrt(n + 1) + math.sqrt(n))) for n in (1, 2, 50, 10000)) and rounds_to(math.sqrt(10001), "100.0049999") and rounds_to(gap(1), "0.41") and rounds_to(gap(100), "0.05")
      and 0.0049 < gap(10000) < 0.005, says="(b) just under 0.005")
    a(13, all(F(p + q, 2) - avg(p, q) == F((p - q) ** 2, 2 * (p + q)) for p, q in ((40, 60), (3, 7), (5, 5), (1, 100))) and F(20**2, 200) == 2, says="\\dfrac{(a - b)^2}{2(a + b)}")
    lor = lambda r: 1 / math.sqrt(1 - r * r)  # noqa: E731
    sat = 3874 / 299_792_458
    a("paper", close(lor(0.6), 1.25) and rounds_to(lor(0.99), "7.09") and close(lor(math.sqrt(3) / 2), 2) and rounds_to(math.sqrt(3) / 2, "0.866") and rounds_to(sat, "0.000013")
      and 8e-11 < lor(sat) - 1 < 9e-11 and 7e-6 < (lor(sat) - 1) * 86400 < 7.5e-6 and 2000 < 7.2e-6 * 299_792_458 < 2300)


@page(S + "units-estimates-and-checks/")
def units(a):
    a("gimli", rounds_to(7682 * 1.77, "13597") and rounds_to(22300 - 13597, "8703") and int(8703 / 1.77) == 4916 and rounds_to(7682 * 0.803, "6169") and 22300 - 6169 == 16131
      and int(16131 / 0.803) == 20088 and 10000 < (7682 + 4916) * 0.803 < 10200 and (7682 + 4916) * 0.803 < 22300 / 2 and rounds_to((22300 - 7682 * 0.803) / 0.803, "20089"))
    a("steps", 90 * 1000 / 3600 == 25 and 100**2 == 10_000 and 100**3 == 10**6 and rounds_to(4870 * 0.0312 / 19.6, "7.75") and 5000 * 0.03 / 20 == 7.5 and 7 * 6 * 2 * 4 * 8 == 2688
      and 2.5e9 < 70 * 60 * 24 * 365 * 80 < 3.5e9 and rounds_to(3.57 * math.sqrt(1.7), "4.654710517") and rounds_to(3.57 * math.sqrt(1.65), "4.59") and rounds_to(3.57 * math.sqrt(1.75), "4.72"))
    a("E1", 8 * 4 * 1.5 == 48 and 48_000 / 15 == 3200 and rounds_to(3200 / 60, "53.3") and 15 * 60 == 900, says="about 53 hours")
    a("E2", close(2e12 * 8, 1.6e13) and close(1.6e13 / 1e8, 1.6e5) and rounds_to(1.6e5 / 3600, "44") and rounds_to(2e12 / 1e8 / 3600, "5.6"), says="The copy takes about 44 hours")
    avg = lambda p, q: 2 * p * q / (p + q)  # noqa: E731
    a("E3", avg(40, 60) == 48 and (40 + 60) / 2 == 50 and rounds_to(math.sqrt(40 * 60), "49.0") and avg(40, 0) == 0 and close(avg(40, 1e12), 80, 1e-6) and math.sqrt(40 * 1e12) > 1e6, says="Formula (2) is the only one that survives")
    a(1, 72 / 3.6 == 20 and 2.5 * 100**2 == 25_000 and 24 * 60 * 60 == 86_400 and 0.3 * 1000 == 300, says="(a) 20 m/s, (b) 25,000 cm², (c) 86,400 s, (d) 300 cm³")
    a(2, rounds_to(487 * 0.0312, "15.19") and 313_800 <= 6120 / 0.0195 < 313_900 and rounds_to(19.2**2 * 3.14, "1158") and 500 * 0.03 == 15 and 6000 / 0.02 == 300_000 and 20**2 * 3 == 1200,
      says="(a) about 15, (b) about 300,000, (c) about 1,200")
    a.words(3)
    a(4, close(4.2 * 3.1, 13.02) and rounds_to(4.15 * 3.05, "12.66") and rounds_to(4.25 * 3.15, "13.39"), says="(c) 13 m²")
    a(5, (2 - 1) ** 2 == 1 and 2**2 - 1**2 == 3, says="(c) $$\\pi(R^2 - r^2)$$")
    a(6, close(44 / 2.2, 20) and 20 * 15 == 300 and 300 / 3 == 100 and 100 * 5 / 100 == 5 and close(44 * 15 / 3 * 5 / 100, 11), says="**Answer:** 5 mL per dose")
    a(7, close(4.7e9 * 8, 3.76e10) and rounds_to(3.76e10 / 600 / 1e7, "6.27") and round(62.7 / 8) == 8 and 8 * 60 * 10 == 4800, says="about 63 megabits per second")
    kml = 30 * 1.609 / 3.785
    a(8, rounds_to(kml, "12.75") and rounds_to(100 / kml, "7.84") and rounds_to(100 / (2 * kml), "3.92"), says="(a) about 7.84 litres per 100 km, (b) half as large, about 3.92")
    a(9, rounds_to(1.2e12 / 6.7e7, "17900") or 17_850 < 1.2e12 / 6.7e7 < 17_950, says="about 17,900 per citizen")
    a(10, close(2 * 3 / 60, 0.1) and close(0.1 * 0.30, 0.03) and 24 * 365 == 8760 and close(5 * 8760 / 1000, 43.8) and close(43.8 * 0.30, 13.14) and 2000 / 5 == 400 and round(8760 / 0.05 / 400) == 438,
      says="(a) 0.03, (b) about 13.14 a year")
    a(11, close(3.5 * 4.2, 14.7) and rounds_to(147_000 / 900, "163.3") and math.ceil(147_000 / 900) == 164 and rounds_to(350 / 30, "11.7") and 420 / 30 == 14, says="**Answer:** at least 164 tiles, and 168 if")
    a(12, close(9.81 * 4000, 39_240) and rounds_to(math.sqrt(39_240), "198") and rounds_to(math.sqrt(39_240) * 3.6, "713"), says="about 198 m/s, which is about 713 km/h")
    energy = 1.25 * 185**5 / 0.062**2
    a("paper", rounds_to(185**5 / 1e11, "2.17") and rounds_to(0.062**2 * 1e3, "3.84") and rounds_to(energy / 1e13, "7.0") and round(energy / 4.2e12) == 17 and close(1.25 * 3.2e11 / 4e-3, 1e14))
    a("code", rounds_to(7682 * 0.803, "6169") and rounds_to((22300 - 7682 * 0.803) / 0.803, "20089") and 48_000 / 15 == 3200)


@page(S + "self-test/")
def self_test(a):
    a(1, (F(3, 4) - F(2, 5)) / F(7, 10) == F(1, 2) and F(3, 4) - F(2, 5) == F(7, 20) and close(0.35 / 0.7, 0.5), says="**Answer:** $$\\frac{1}{2}$$")
    a(2, close(0.8 * 1.2, 0.96) and 100 * 0.8 == 80 and 80 * 0.2 == 16, says="It ends 4% below the starting price")
    a(3, all((F(2) * x**3 / y) ** 2 / (4 * F(x) ** -2 * y) == F(x) ** 8 / F(y) ** 3 for x in (2, 3, -5) for y in (2, 7, -3)) and close(8 ** (5 / 3), 32) and close(81 ** (-3 / 4), 1 / 27)
      and (16 / 2) ** 2 / (4 * 0.25 * 2) == 32 == 256 / 8, says="(a) $$\\frac{x^8}{y^3}$$, (b) 32 and $$\\frac{1}{27}$$")
    a(4, rounds_to(0.25 / 3.0e-26 / 1e24, "8.3") and rounds_to(8.3e24 * 3.0e-26, "0.249"), says="about $$8.3 \\times 10^{24}$$ molecules")
    a(5, same(lambda x: (3 * x + 2) * (x - 5) - (x + 3) ** 2, lambda x: 2 * x * x - 19 * x - 19) and 8 * -3 - 25 == -49 == 8 - 38 - 19, says="**Answer:** $$2x^2 - 19x - 19$$")
    a(6, same(lambda x: 2 * x**3 - 18 * x, lambda x: 2 * x * (x - 3) * (x + 3)) and same(lambda x: x * x - 5 * x - 14, lambda x: (x - 7) * (x + 2)),
      says="(a) $$2x(x - 3)(x + 3)$$, (b) $$(x - 7)(x + 2)$$")
    x = F(22, 5)
    a(7, (2 * x - 1) / 3 - (x + 2) / 4 == 1 and close((8.8 - 1) / 3, 2.6) and close(6.4 / 4, 1.6), says="**Answer:** $$x = \\frac{22}{5}$$")
    h = (300 - 2 * math.pi * 16) / (2 * math.pi * 4)
    a(8, rounds_to(2 * math.pi * 16, "100.5") and rounds_to(8 * math.pi, "25.13") and rounds_to(h, "7.94") and close(2 * math.pi * 16 + 2 * math.pi * 4 * h, 300), says="(b) about 7.9 cm")
    a(9, same_truth(lambda x: 7 - 3 * x <= 2 * (x + 6), lambda x: x >= -1), says="**Answer:** $$x \\ge -1$$")
    a(10, same_truth(lambda x: abs(2 * x - 5) > 3, lambda x: x < 1 or x > 4), says="**Answer:** $$x < 1$$ or $$x > 4$$")
    a(11, line_through((-2, 5), (4, -1)) == (-1, 3), says="$$y = -x + 3$$, crossing the x-axis at $$(3, 0)$$")
    a(12, F(-2, 3) * F(3, 2) == -1 and F(3, 2) * 4 - 5 == 1 and 2 * 3 + 3 * 0 == 6, says="**Answer:** $$y = \\frac{3}{2}x - 5$$")
    a(13, solve2(3, 2, 4, 5, -4, 14) == (2, -1), says="**Answer:** $$x = 2$$, $$y = -1$$")
    a(14, solve2(1, 1, 100, 4, -1, 285) == (77, 23) and 77 * 4 - 23 == 285, says="**Answer:** 77 right, 23 wrong")
    a(15, roots_are(2, -5, -3, 3, -0.5) and quadratic(1, 4, 7) == [] and 16 - 28 == -12 and all((x + 2) ** 2 + 3 == x * x + 4 * x + 7 for x in range(-6, 7)),
      says="(a) $$x = 3$$ or $$x = -\\frac{1}{2}$$, (b) none")
    a(16, roots_are(1, 3, -40, 5, -8) and 5 * 8 == 40, says="**Answer:** 5 dm by 8 dm")
    a(17, same_fraction(lambda x: (x * x - 25) / (x * x - 5 * x), lambda x: (x + 5) / x, skip=(0, 5))
      and same_fraction(lambda x: 2 / (x - 2) - 1 / (x + 3), lambda x: (x + 8) / ((x - 2) * (x + 3)), skip=(2, -3)), says="(b) $$\\dfrac{x + 8}{(x - 2)(x + 3)}$$")
    a(18, roots_are(1, -2, -3, 3, -1) and math.sqrt(2 * 3 + 3) == 3 and math.sqrt(2 * -1 + 3) != -1, says="**Answer:** $$x = 3$$")
    a(19, 200 * 100 * 0.5 == 10_000 and close(10_000 * 7.85 / 1000, 78.5) and close(2 * 1 * 0.005 * 7850, 78.5) and close(7.85 * 100**3 / 1000, 7850), says="**Answer:** 78.5 kg")
    a(20, rounds_to(40 / 9.81, "4.08") and rounds_to(math.sqrt(40 / 9.81), "2.02"), says="(c) about 2.0 s")


@page(S + "mixed-practice/")
def mixed_practice(a):
    a(1, close(357 / 0.85, 420) and close(420 * 0.15, 63) and close(357 * 1.15, 410.55) and rounds_to(410.55 * 0.85, "348.97"), says="The bicycle cost 420")
    a(2, 128 * 3.75 == 480 and 8 / 128 == 0.0625 and 480 / 120 == 4 and rounds_to(0.25 / 3.75 * 100, "6.67") and F(120, 128) == F(15, 16),
      says="(a) 480 beats, (b) 6.25%, (c) 4 minutes, which is 6.67% longer")
    a(3, 200 / 80 == 2.5 and 150 / 1.5 == 100 and 50 * 2.5 == 125 and (50 + 110) / 2 == 80 and rounds_to(150 / 110, "1.36") and rounds_to(200 / (1 + 150 / 110), "84.6"),
      says="(a) 100 km/h, (b) less than 125 km")
    a(4, sig(26**8, 3) == 2.09e11 and rounds_to(26**8 / 1e9, "209") and rounds_to(209 / 60, "3.5") and 62**2 == 3844 and sig(62**4, 4) == 1.478e7 and sig(62**12, 3) == 3.23e21
      and rounds_to(62**12 / 1e9 / 3.15e7 / 1e5, "1.0"), says="(a) about 3.5 minutes, (b) about 100,000 years")
    a(5, all((2 * n + 1) ** 2 - (2 * n - 1) ** 2 == 8 * n for n in range(-50, 51)) and 49 - 25 == 24 and 121 - 81 == 40, says="The difference is always 8n")
    k = 55 / math.sqrt(337)
    a(6, 256 + 81 == 337 and 55**2 == 3025 and rounds_to(3025 / 337, "8.976") and rounds_to(k, "2.996") and rounds_to(16 * k, "47.9") and rounds_to(9 * k, "27.0")
      and rounds_to(16 * k * 2.54, "121.8") and rounds_to(9 * k * 2.54, "68.5") and rounds_to(47.94**2, "2298") and rounds_to(26.96**2, "727"),
      says="about 47.9 by 27.0 inches, which is about 121.8 cm by 68.5 cm")
    m, b = line_through((3, F("14.2")), (11, F("12.6")))
    a(7, m == F(-1, 5) and m * 24 + b == 10 and close(12.6 - 0.2 * 13, 10), says="(a) on day 24")
    a(8, F(1, 12) - F(1, 18) == F(1, 36) and 36 / 12 - 36 / 18 == 1, says="Yes, after 36 minutes")
    a(9, same_truth(lambda T: abs(T - 5) <= 3, lambda T: 2 <= T <= 8) and 4 + 0.25 * 16 == 8 and abs(4 + 0.25 * 17 - 5) == 3.25, says="(b) just after 10:16")
    a(10, solve2(3, 2, 14, 6, 4, 27) == "none" and solve2(3, 2, 14, 6, 4, 28) == "all" and 3 * 4 + 2 * 1 == 14 == 3 * 2 + 2 * 4, says="The two receipts contradict each other")
    a(11, close(2e18 / 1e6, 2e12) and rounds_to(2e12 / 1.7e8 / 1e4, "1.18"), says="about 12,000 libraries")
    a(12, math.sqrt(2 * 240_000 / 1200) == 20 and 20 * 3.6 == 72 and 0.5 * 1200 * 40**2 == 960_000 and rounds_to(math.sqrt(0.4), "0.63"), says="(b) 72 km/h, (c) 960 kJ")
    P = lambda x: -x * x + 70 * x - 600  # noqa: E731
    a(13, same_truth(lambda x: P(x) > 0, lambda x: 10 < x < 60, lo=-10, hi=90) and (P(20), P(5), P(70), P(35)) == (400, -275, -600, 625), says="for more than 10 and fewer than 60 cups")
    a(14, close(6.4 * 25_000 / 100_000, 1.6) and close(3.2 * 25_000**2 / 1e10, 0.2) and close(3.2 * 0.25**2, 0.2) and close(3.2 * 25_000 / 1e4, 8), says="(a) 1.6 km, (b) 0.2 km²")
    a(15, close(1.1**3, 1.331) and rounds_to(1.1**7, "1.95") and rounds_to(1.1**8, "2.14"), says="The rise is 33.1%, not 30%. The rent doubles in the eighth year")
    a(16, close(math.sqrt(98) - math.sqrt(32) + math.sqrt(8), 5 * math.sqrt(2)) and close(12 / (math.sqrt(5) + 1), 3 * math.sqrt(5) - 3) and rounds_to(5 * math.sqrt(2), "7.071")
      and rounds_to(12 / (math.sqrt(5) + 1), "3.708"), says="(a) $$5\\sqrt{2}$$, (b) $$3\\sqrt{5} - 3$$")
    a(17, math.dist((2, 1), (10, 7)) == 10 and F(-4, 3) * F(3, 4) == -1 and F(-4, 3) * 6 + 12 == 4 and F(-4, 3) * 9 + 12 == 0 and close(math.dist((9, 0), (2, 1)), math.dist((9, 0), (10, 7))),
      says="(a) 10 km, (b) at $$(6, 4)$$, (c) $$y = -\\frac{4}{3}x + 12$$")
    a(18, 400 / 2**4 == 25 and 400 / 2**5 == 12.5 and 400 / 2**6 == 6.25 and rounds_to(6 * math.log2(40), "32"), says="(a) 25 mg, (b) between 30 and 36 hours")
    a(19, math.floor(545 / 24) == 22 and rounds_to(545 / 24, "22.7") and 85 + 22 * 24 == 613 and 85 + 23 * 24 == 637, says="**Answer:** 22 boxes")
    a(20, close(1000 * 19.3 / 1000, 19.3) and 19_300 * 75 == 1_447_500 and close(2 * 19.3, 38.6), says="(a) 19.3 kg, worth about 1.45 million")
    a(21, roots_are(1, 1, -6, 2, -3) and F(-3, -5) + F(1, -3) == F(4, 15) == F(4, (-3) * (-5)), says="**Answer:** $$x = -3$$, and only that")
    a(22, roots_are(1, 10, -3000, 50, -60) and 300 / 50 - 300 / 60 == 1, says="**Answer:** 50 km/h")
    fuel = lambda v: 0.005 * v * v - 0.8 * v + 50  # noqa: E731
    a(23, all(close(fuel(v), 0.005 * (v - 80) ** 2 + 18) for v in range(40, 121)) and close(fuel(80), 18) and close(fuel(60), 20) and close(fuel(100), 20)
      and same_truth(lambda v: F("0.005") * v * v - F("0.8") * v + 50 < 20, lambda v: 60 < v < 100, lo=40, hi=120), says="(a) 80 km/h, with 18 litres per 100 km, (b) between 60 and 100 km/h")
    a(24, 6 * 10 == 60 and 60 / 4 == 15 and (60 - 6 * 4) / 4 == 9, says="(a) 15 days, (b) 13 days")
    a(25, same_truth(lambda x: x < 13 and 9 < 4 + x and 4 < 9 + x, lambda x: 5 < x < 13, lo=F(1, 8), hi=20), says="$$5 < x < 13$$")
    a(26, 10_000 // 100 == 100 and 0.9 * 100 == 90 and round(0.05 * 9900) == 495 and rounds_to(90 / 585, "0.154") and F(90, 585) == F(2, 13) and 90 + 10 + 495 + 9405 == 10_000,
      says="about 15%, or 2 in 13")
    a(27, (150 + 170 + 160) / 2 == 240 and (240 - 170, 240 - 160, 240 - 150) == (70, 80, 90), says="70 kg, 80 kg and 90 kg")
    a(28, close(4.20 / 0.75, 5.60) and close(6.60 / 1.2, 5.50) and rounds_to(6.20 / 1.2, "5.17") and close(3.10 / 0.4, 7.75), says="C, at about 5.17 per kg, then B at 5.50, then A at 5.60")
    a(29, math.sqrt(9 + 7) - math.sqrt(9) == 1, says="**Answer:** $$x = 9$$")
    a(30, all((n**3 - n) % 6 == 0 and n**3 - n == (n - 1) * n * (n + 1) for n in range(-200, 201)) and 64 - 4 == 60 and 343 - 7 == 336 == 6 * 56, says="three numbers in a row always include a multiple of 3")


def amdahl(s, n):
    """Speedup of a job of fixed size: the fraction s is in order, the rest is shared among n processors."""
    return 1 / (s + (1 - s) / n)


def gustafson(s_par, n):
    """Scaled speedup: s_par is the fraction in order of the run on n processors."""
    return n + (1 - n) * s_par


@page(S + "paper-lab/")
def paper_lab(a):
    a(1, (40 + 60 / 2, 40 + 60 / 3, 40 + 60 / 6) == (70, 60, 50) and rounds_to(100 / 70, "1.43") and rounds_to(100 / 60, "1.67") and 100 / 50 == 2,
      says="70, 60 and 50 units of time, with speedups of about 1.43, 1.67 and 2")
    a(2, 100 / 40 == 2.5 and rounds_to(100 / (40 + 60 / 1000), "2.496") and 100 / (40 + 60 / 1e6) < 2.5, says="(b) the speedup stays below 2.5")
    a(3, close(1 / 0.2, 5) and close(1 / (F(4, 10) / 3), 7.5) and close(3 / 0.4, 7.5) and rounds_to(40 / 3, "13.3"), says="$$\\dfrac{1}{0.2} = 5$$ and $$\\dfrac{1}{0.133} = 7.5$$")
    table = {1: "1", 2: "1.67", 4: "2.5", 8: "3.33", 16: "4", 64: "4.71", 1024: "4.98"}
    a(4, all(rounds_to(amdahl(0.2, n), shown) for n, shown in table.items()) and amdahl(0.3, 1) == 1 and close(amdahl(0, 7), 7) and amdahl(1, 9) == 1 and close(amdahl(0.4, 6), 2),
      says="| S | 1 | 1.67 | 2.5 | 3.33 | 4 | 4.71 | 4.98 |")
    need = lambda S, s: S * (1 - s) / (1 - s * S)  # noqa: E731
    a(5, close(need(4, 0.2), 16) and close(need(4.5, 0.2), 36) and close(need(6, 0.2), -24) and close(amdahl(0.2, 36), 4.5) and close(1 - 0.2 * 5, 0) and rounds_to(0.2 + 0.8 / 36, "0.2222"),
      says="(a) 16, (b) 36, (c) and (d) impossible")
    serial = lambda S, n: F(n - S, S * (n - 1))  # noqa: E731
    a(6, serial(1000, 1024) == F(24, 1_023_000) and rounds_to(float(serial(1000, 1024)), "0.0000235") and serial(512, 1024) == F(1, 1023) and rounds_to(1 / 1023, "0.00098")
      and close(amdahl(float(serial(1000, 1024)), 1024), 1000) and close(amdahl(1 / 1023, 1024), 512) and serial(1024, 1024) == 0 and serial(1, 1024) == 1,
      says="(b) about 0.002%, (c) about 0.1%")
    a(7, rounds_to(amdahl(0.004, 1024), "201") and round(amdahl(0.008, 1024), 1) == 111.5 and rounds_to(0.996 / 1024, "0.00097") and rounds_to(0.992 / 1024, "0.00097")
      and rounds_to(0.004 + 0.996 / 1024, "0.00497") and rounds_to(0.008 + 0.992 / 1024, "0.00897") and 5 < 1016 / amdahl(0.004, 1024) and 1021 / amdahl(0.008, 1024) < 9.2,
      says="about 201 and about 111")
    a(8, all(close(sp + (1 - sp) * n, gustafson(sp, n)) for sp in (0, 0.004, 0.25, 0.9, 1) for n in (1, 4, 1024)) and gustafson(0.25, 4) == 3.25 and 0.25 + 4 * 0.75 == 3.25)
    back = lambda S, n: (n - S) / (n - 1)  # noqa: E731
    a(9, rounds_to(gustafson(0.004, 1024), "1019.9") and rounds_to(gustafson(0.008, 1024), "1015.8") and rounds_to(1023 * 0.004, "4.09") and rounds_to(1023 * 0.008, "8.18")
      and [round(100 * back(S, 1024), 2) for S in (1021, 1020, 1016)] == [0.29, 0.39, 0.78] and gustafson(0.01, 1024) > 1013,
      says="(a) 1019.9 and 1015.8, (b) about 0.29%, 0.39% and 0.78%")
    a(10, [round(amdahl(s, 1024)) for s in (0, 0.001, 0.01)] == [1024, 506, 91] and rounds_to(amdahl(0.1, 1024), "9.9") and [round(gustafson(s, 1024)) for s in (0, 0.001, 0.01, 0.1)] == [1024, 1023, 1014, 922],
      says="still above 900 at 10%")
    T = 0.004 + 0.996 * 1024
    a(11, rounds_to(T, "1019.9") and rounds_to(0.004 / T, "0.0000039") and rounds_to(amdahl(0.004 / T, 1024), "1019.9") and rounds_to(1 / 0.0009805, "1019.9") and rounds_to(0.9999961 / 1024, "0.0009766")
      and all(close(amdahl(sp / (sp + (1 - sp) * n), n), gustafson(sp, n)) for sp in (0.001, 0.004, 0.25, 0.9) for n in (2, 4, 1024)),
      says="(a) about 0.0004%, (b) about 1019.9")
    a(12, close(2 * 2 / (1 + 1.25), 16 / 9) and rounds_to(16 / 9, "1.78") and rounds_to(1.8 / 2.2, "0.82") and 2**2 / 2 == 2,
      says="(a) $$\\dfrac{16}{9} \\approx 1.78$$, (b) $$\\dfrac{1.8}{2.2} \\approx 0.82$$")
    a(13, 100 - 25 - 10 == 65 and close(0.75 * 0.9, 0.675) and rounds_to(amdahl(0.35, 32), "2.70") and rounds_to(amdahl(0.325, 32), "2.89")
      and rounds_to(0.35 + 0.65 / 32, "0.3703") and rounds_to(0.325 + 0.675 / 32, "0.3461") and rounds_to(1 / 0.35, "2.86") and rounds_to(1 / 0.325, "3.08"),
      says="(b) 67.5%, (c) about 2.70 and about 2.89")
    printed = {0.01: "91.2", 0.02: "47.7", 0.03: "32.3", 0.04: "24.4", 0.00001: "1013.63"}
    a(14, all(rounds_to(amdahl(s, 1024), shown) for s, shown in printed.items()) and [round(amdahl(s, 1024)) for s in (0.0025, 0.005, 0.015)] == [288, 167, 63]
      and [rounds_to(float(serial(S, 1024)), shown) for S, shown in ((288, "0.0025"), (167, "0.0050"), (63, "0.0149"), (100, "0.0090"))] == [True] * 4
      and round((amdahl(0.00001, 1024) - 1024) / 0.00001, -3) == -1_037_000 and 1024**2 == 1_048_576,
      says="(c) at most 0.9%, (d) about −1,037,000 against −1,048,576")
    a(15, 2 + 8 / 4 == 4 and 10 / 4 == 2.5 and 10 / 2 == 5 and close(need(4, 0.2), 16) and 2 + 8 / 16 == 2.5 and 2 + 4 * 8 == 34 and close(gustafson(0.2, 4), 3.4) and close(amdahl(0.2, 4), 2.5),
      says="(a) 4 hours, 2.5 times as fast, (b) 5 times, (c) 16 people, (d) 34 hours of work, a scaled speedup of 3.4")
    a(16, rounds_to(amdahl(0.05, 100), "16.8") and rounds_to(0.05 + 0.95 / 100, "0.0595") and close(need(19, 0.05), 361) and close(1 / 0.05, 20) and close(gustafson(0.05, 100), 95.05),
      says="about 16.8 times faster, with a limit of 20. A speedup of 19 needs 361 processors")
    a("code", close(amdahl(1 / 65535, 65536), 32768) and rounds_to(100 / 65535, "0.0015"))
