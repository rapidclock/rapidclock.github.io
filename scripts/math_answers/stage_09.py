"""Answer checks of Stage 9, Differential calculus."""

from __future__ import annotations

import itertools
import math
import random

from . import F, close, page, rounds_to

S = "/math/differential-calculus/"


def _all(pairs):
    """True when every (value, shown) pair rounds as shown."""
    return all(rounds_to(value, shown) for value, shown in pairs)


def _quotient(f, a, h):
    """The difference quotient of f at a with the step h."""
    return (f(a + h) - f(a)) / h


def _slope(f, a, h=1e-6):
    """A symmetric quotient with a small step: the derivative to about nine digits."""
    return (f(a + h) - f(a - h)) / (2 * h)


# ----- 9.1 the derivative at a point -----


def _bill_a(p):
    """Fuel bill of station A in dollars an hour at p megawatts."""
    return 900 + 16 * p + F(6, 100) * p * p


def _bill_b(p):
    return 3600 + 22 * p + F(2, 100) * p * p


def _logistic3(x):
    """Three rounds of v -> 4v(1 - v)."""
    for _ in range(3):
        x = 4 * x * (1 - x)
    return x


def _logistic3_slope(x):
    """The derivative of _logistic3, carried along with the value."""
    v, dv = x, 1
    for _ in range(3):
        v, dv = 4 * v * (1 - v), 4 * dv - 8 * v * dv
    return dv


@page(S + "the-derivative-at-a-point/")
def _(a):
    A, B = _bill_a, _bill_b
    a("opening, the two bills", A(200) == 6500 and B(400) == 15600 and F(6500, 200) == F(65, 2) and F(15600, 400) == 39, says="C_B(400) &= 3600 + 8800 + 3200 = 15600")
    a("opening, twenty megawatts more", A(220) - A(200) == 824 and B(420) - B(400) == 768 and F(824, 20) == F(412, 10) and F(768, 20) == F(384, 10) and 824 - 768 == 56 and 824 - 650 == 174, says="C_B(420) - C_B(400) &= 16368 - 15600 = 768")
    a("opening, one megawatt more", A(201) - A(200) == F(4006, 100) and (A(F(2001, 10)) - 6500) * 10 == F(40006, 1000) and (6500 - A(F(1999, 10))) * 10 == F(39994, 1000) and B(401) - B(400) == F(3802, 100) and (B(F(4001, 10)) - B(400)) * 10 == F(38002, 1000), says="$$C_A(201) - C_A(200) = 6540.06 - 6500 = 40.06$$")
    q = lambda h: (A(200 + h) - A(200)) / h
    a("step 1, the table", [q(F(h)) for h in (20, 1, F(1, 10), F(-1, 10), -1, -20)] == [F(412, 10), F(4006, 100), F(40006, 1000), F(39994, 1000), F(3994, 100), F(388, 10)], says="| −0.1 | 39.994 |")
    a("step 1, the quotient", all(q(F(h)) == 40 + F(6, 100) * h for h in (F(1, 7), -3, 50, F(-9, 4))), says="$$\\frac{C_A(200 + h) - C_A(200)}{h} = 40 + 0.06h$$")
    a("step 2, the tangent line", all(A(200 + h) - (6500 + 40 * h) == F(6, 100) * h * h for h in (1, 20, 100, -7)), says="y = 6500 + 40(P − 200)")
    a("step 2, the error of the rule", A(201) - 6500 == F(4006, 100) and A(220) - 6500 == 824 and A(300) - 6500 == 4600 and rounds_to(0.06 / 40.06 * 100, "0.15") and rounds_to(24 / 824 * 100, "3") and rounds_to(600 / 4600 * 100, "13"), says="| 100 | 4,600 | 4,000 | 600 |")
    pts = [(F(3), F(1, 5)), (F(-2), F(7, 3)), (F(1, 2), F(-1, 8))]
    a("step 3, the cube", all(((x + h) ** 3 - x**3) / h == 3 * x * x + 3 * x * h + h * h for x, h in pts), says="$$\\frac{(a + h)^3 - a^3}{h} = \\frac{3a^2h + 3ah^2 + h^3}{h} = 3a^2 + 3ah + h^2 \\longrightarrow 3a^2$$")
    a("step 3, the root", all(close((math.sqrt(x + h) - math.sqrt(x)) / h, 1 / (math.sqrt(x + h) + math.sqrt(x))) for x, h in ((4.0, 0.3), (9.0, -0.5), (2.0, 1e-3))) and close(_slope(math.sqrt, 9.0), 1 / 6, rel=1e-7), says="\\longrightarrow \\frac{1}{2\\sqrt{a}} \\end{aligned}$$")
    a("step 3, the gantries", rounds_to(7200 / 72**2, "1.39") and rounds_to(1 / 1.39, "0.72") and close(_slope(lambda t: 7200 / t, 72.0), -7200 / 72**2, rel=1e-7), says="$$-\\tfrac{7200}{72^2} = -1.39$$")
    burner = lambda p: A(p) + (12 * (p - 250) if p > 250 else 0)
    a("step 4, the extra burner", 16 + F(12, 100) * 250 == 46 and all((burner(250 - h) - burner(250)) / -h == 46 - F(6, 100) * h and (burner(250 + h) - burner(250)) / h == 58 + F(6, 100) * h for h in (F(1), F(1, 100))), says="Just below 250 the incremental cost is 16 + 0.12 · 250 = 46. Just above, it is 58.")
    L = lambda t: 100 - 2000 / (t + 25)
    a("step 5, the display", _all(((L(0), "20.00"), (L(5), "33.33"), (L(10), "42.86"), (L(15), "50.00"), (L(20), "55.56"))), says="| charge in per cent | 20.00 | 33.33 | 42.86 | 50.00 | 55.56 |")
    a("step 5, three estimates", _all((((50.00 - 42.86) / 5, "1.43"), ((42.86 - 33.33) / 5, "1.91"), ((50.00 - 33.33) / 10, "1.67"), (2000 / 35**2, "1.633"), ((50.00 - 42.86) / 5, "1.428"), ((42.86 - 33.33) / 5, "1.906"), ((50.00 - 33.33) / 10, "1.667"), (1.633 - 1.428, "0.205"), (1.906 - 1.633, "0.273"), (1.667 - 1.633, "0.034"))) and close(_slope(L, 10.0), 2000 / 35**2, rel=1e-7), says="$$\\tfrac{2000}{35^2} = 1.633$$")
    a("step 5, readings twice as often", _all((((L(12.5) - L(10)) / 2.5, "1.52"), ((L(12.5) - L(7.5)) / 5, "1.641"), (1.633 - 1.52, "0.11"), (1.641 - 1.633, "0.008"))) and 0.5 < 0.11 / 0.205 < 0.56 and 0.2 < 0.008 / 0.034 < 0.27, says="With readings every 2.5 minutes the forward estimate would be 1.52")
    T = lambda v: 90 / v
    a("example 1, at 90", close(_slope(T, 90.0), -1 / 90, rel=1e-7) and close(3600 / 90, 40) and _all(((10 / 90 * 60, "6.67"), ((T(90) - T(100)) * 60, "6.00"))), says="$$T'(90) = -\\tfrac{1}{90}$$")
    a("example 1, at 130", _all(((90 / 130**2, "0.005325"), (0.005325 * 60, "0.320"), (0.005325 * 3600, "19.2"), (90 / 130, "0.69231"), (90 / 140, "0.64286"), ((0.69231 - 0.64286) * 60, "2.97"))), says="$$T'(130) = -\\tfrac{90}{130^2} = -\\tfrac{90}{16900} = -0.005325$$")
    v = lambda d: math.sqrt(13.734 * d)
    a("example 2, the speed", close(2 * 0.7 * 9.81, 13.734) and _all(((13.734 * 30, "412.02"), (v(30), "20.298"), (20.298 * 3.6, "73.07"))), says="(a) $$v(30) = \\sqrt{13.734 \\cdot 30} = \\sqrt{412.02} = 20.298$$ metres a second. Times 3.6: 73.07 kilometres an hour.")
    a("example 2, the derivative", _all(((13.734 / (2 * 20.298), "0.3383"), (0.3383 * 3.6, "1.218"), (1.218 * 0.5, "0.61"), (v(29.5), "20.128"), (20.128 * 3.6, "72.46"), (v(30.5), "20.467"), (20.467 * 3.6, "73.68"), (73.07 - 0.61, "72.46"), (73.07 + 0.61, "73.68"), (3.07 / 1.218, "2.5"))) and close(_slope(v, 30.0), 13.734 / (2 * v(30)), rel=1e-7), says="$$v'(30) = \\frac{13.734}{2 \\cdot 20.298} = 0.3383$$")
    a("example 2, at 60 metres", _all(((13.734 * 60, "824.04"), (v(60), "28.706"), (28.706 * 3.6, "103.3"), (13.734 / 57.412, "0.2392"), (0.2392 * 3.6, "0.861"), (1.218 / 1.414, "0.861"))), says="$$v'(60) = \\tfrac{13.734}{57.412} = 0.2392$$")
    a("example 2, through the time", _all(((0.7 * 9.81, "6.867"), (20.298 / 6.867, "2.956"), (20.298 / 2, "10.149"), (10.149 * 2.956, "30.0"))), says="so losing 20.298 takes 2.956 seconds")
    g = (160, 158, 152, 143, 132, 119)
    back = [(119 - g[4 - k]) / (5 * (k + 1)) for k in range(5)]
    a("example 3, the quotients", _all(((back[0], "−2.60"), (back[1], "−2.40"), (back[2], "−2.20"), (back[3], "−1.95"), (back[4], "−1.64"))), says="| 25 | −1.64 | 0.32 |")
    a("example 3, the doubts", _all(tuple((8 / (5 * (k + 1)), s) for k, s in enumerate(("1.60", "0.80", "0.53", "0.40", "0.32")))) and rounds_to(-2.6 + 1.6, "−1.0") and rounds_to(-2.6 - 1.6, "−4.2"), says="| 15 | −2.20 | 0.53 |")
    a("example 3, the forecast", 119 - 44 == 75 and round(119 - 2.7 * 20) == 65 and round(119 - 1.7 * 20) == 85 and _all(((49 / 2.2, "22"), (49 / 2.7, "18"), (49 / 1.7, "29"))), says="between 18 and 29 minutes")
    f1 = lambda x: 3 * x * x - 5 * x
    a(1, f1(2) == 2 and all((f1(2 + h) - 2) / h == 7 + 3 * h for h in (F(1, 3), F(-2), F(1, 100))) and 7 * F(21, 10) - 12 == F(27, 10) and f1(F(21, 10)) == F(273, 100) and 6 * F(5, 6) - 5 == 0 and f1(F(5, 6)) == F(-25, 12) and all(f1(F(5, 6) + d) > f1(F(5, 6)) for d in (F(1, 9), F(-1, 9))), says="(a) $$f'(2) = 7$$. (b) y = 7x − 12; the estimate is 2.70, the exact value 2.73. (c) At $$a = \\tfrac56$$, the lowest point of the parabola.")
    a(2, _all((((6 / 3.01 - 2) / 0.01, "−0.664"), (math.sqrt(9.02), "3.003331"), ((math.sqrt(9.02) - 3) / 0.01, "0.3331"), ((1.01**3 - 1.01) / 0.01, "2.0301"))) and close(_slope(lambda x: 6 / x, 3.0), -2 / 3, rel=1e-7) and close(_slope(lambda x: math.sqrt(2 * x + 1), 4.0), 1 / 3, rel=1e-7) and close(_slope(lambda x: x**3 - x, 1.0), 2, rel=1e-7) and _quotient(lambda x: 7 - 4 * x, F(3), F(1, 7)) == -4, says="(a) $$-\\tfrac23$$, by a common denominator. (b) $$\\tfrac13$$, by the partner. (c) 2, by factoring. (d) −4 at every place: a line has its own slope.")
    a(3, 4300 + 28 * 7 == 4496 and close(10 * 4.20, 42) and 10 * 6 == 60 and 60 - 42 == 18 and close(795 - 0.10 * 50, 790) and close(795 - 0.10 * 3000, 495) and 540 - 495 == 45, says="(a) About 4,496 grams; nothing about six months. (b) Yes: about 42 euros of extra cost against 60. (c) About 790; she followed the tangent line 3,000 metres beyond its neighbourhood. (d) No: the count stood still for a moment, at whatever level it had.")
    D = lambda t: F(5, 100) * (24 - t) ** 2
    a(4, D(2) == F(242, 10) and D(4) == 20 and D(6) == F(162, 10) and F(0 - 28, 14) == -2 and _quotient(D, F(4), F(2)) == F(-19, 10) and _quotient(D, F(4), F(-2)) == F(-21, 10) and (D(6) - D(2)) / 4 == -2 and all(_quotient(D, F(4), h) == -2 + F(5, 100) * h for h in (F(1, 3), F(-5))) and 4 + F(20, 2) == 14 and D(24) == 0 and 28 - 2 * 4 == 20, says="(a) −2 metres a second: the stone is closing at 2 metres a second. (b) −1.9, −2.1 and −2.0; the symmetric one agrees. (c) The backward quotient, an average speed over the two seconds before. (d) At t = 14; the stone keeps slowing, and the forecast along the tangent line holds only for a short while.")
    C5 = lambda n: 6000 + 120 * n - F(4, 100) * n * n
    a(5, C5(500) == 56000 and F(56000, 500) == 112 and all(_quotient(C5, F(500), h) == 80 - F(4, 100) * h for h in (F(1), F(20), F(-3, 2))) and C5(520) - C5(500) == 1584 and 20 * 95 - 1584 == 316 and F(1584, 20) == F(792, 10) and 95 * 520 == 49400 and C5(520) == 57584 and C5(501) - C5(500) == F(7996, 100), says="(a) The average cost, 56,000 divided by 500. (b) $$C'(500) = 80$$ euros a bench. (c) They cost 1,584 and bring 1,900: a gain of 316. (d) 79.20 euros. (e) For the price that all benches together must reach on average.")
    P6 = lambda r: 52900 / r
    a(6, 230**2 == 52900 and close(52.9**2, 2798.41) and _all(((52900 / 2798.41, "18.90"), (0.05 * 52.9, "2.645"), (18.90 * 2.645, "50"), (P6(55.545), "952.4"), (P6(50.255), "1052.6"), (1000 - 952.4, "47.6"), (1052.6 - 1000, "52.6"), (10 / 18.90, "0.53"), (0.53 / 52.9 * 100, "1.0"), (P6(53.9), "981.45"), (1000 - 981.45, "18.55"))) and close(P6(52.9), 1000) and close(_slope(P6, 52.9), -52900 / 52.9**2, rel=1e-7), says="(a) $$P'(52.9) = -18.90$$ watts for each ohm. (b) About 50 watts either way; exactly 47.6 below and 52.6 above. (c) About 0.53 ohms, which is 1 per cent. (d) The per cents are equal and opposite, because P goes like one over R.")
    a(7, 401**2 - 400**2 == 801 and _all(((2 * math.pi * 400, "2513"), (math.pi * 801, "2516"), (math.pi * 801, "2516.4"), (math.pi * 28**2, "2463"), (math.sqrt(801), "28.3"))) and all(_quotient(lambda r: 4 * r * r, F(3), h) == 8 * 3 + 4 * h for h in (F(1, 2), F(-1, 5))), says="(a) $$A'(r) = 2\\pi r$$. (b) About 2,513 square metres, exactly 2,516, as much as the first 28 metres water together. (c) The circumference: the field grows by a ring along its boundary. (d) A square measured by its side grows on two sides only. Measured from its centre to a side, the derivative of 4r² is 8r, the whole boundary.")
    F8 = lambda x: 20 * x if x <= 60 else 1200 + 70 * (x - 60)
    a(8, F8(60) == 1200 and F8(65) - F8(60) == 350 and F8(55) - F8(60) == -100 and F8(70) == 1900 and rounds_to(1900 / 70, "27.1") and F8(61) == 1270 and F8(59) == 1180 and (F8(61) - F8(59)) / 2 == 45 and (F8(F(601, 10)) - F8(F(599, 10))) / F(2, 10) == 45 and _quotient(F8, F(40), F(1, 3)) == 20 and _quotient(F8, F(70), F(-1, 3)) == 70 and all(_quotient(F8, F(60), -h) == 20 and _quotient(F8, F(60), h) == 70 for h in (F(1), F(1, 1000))), says="(a) Yes. (b) 20 and 70 newtons a millimetre; at 60 there is no derivative, only 20 from the left and 70 from the right. (c) Up by 350 newtons, down by 100. (d) 27.1, the average over the whole travel, and not the stiffness at 70. (e) The average of the two one-sided slopes, which is the slope of nothing at the corner.")
    f9 = lambda x: 1 / x**2
    a(9, _all(((_quotient(f9, 1, 0.01), "−1.970"), (-2 - 0.01, "−2.01"), (1 / 2.01**2, "0.247519"), ((0.247519 - 0.25) / 0.01, "−0.248"))) and all(_quotient(f9, F(1), h) == (-2 - h) / (1 + h) ** 2 and _quotient(f9, F(2), h) == (-4 - h) / (4 * (2 + h) ** 2) for h in (F(1, 3), F(-1, 7))) and all((4 - (2 + h) ** 2) / h == -4 - h and (1 - (1 + h) ** 2) / h == -2 - h for h in (F(1, 3), F(-2, 5))) and close(_slope(f9, 2.0), -0.25, rel=1e-7), says="(a) The common denominator (1 + h)² was dropped. (b) The dropped factor goes to 1 at a = 1, so the limit survived by luck. (c) $$f'(2) = -\\tfrac14$$.")
    tan10 = lambda s, x: 2 * s * x - s * s
    a(10, tan10(1, 2) == 3 and tan10(3, 2) == 3 and [s for s in range(-10, 11) if tan10(s, 2) == 3] == [1, 3] and (-2) ** 2 - 4 * 2 == -4 and all(x * x - tan10(s, x) == (x - s) ** 2 for s in (F(1), F(-3, 2)) for x in (F(0), F(5, 2), F(-4))) and all(tan10(F(s, 10), 1) < 2 for s in range(-100, 101)) and 2 > 1**2 and 3 < 2**2, says="(a) y = 2ax − a². (b) At (1, 1) and at (3, 9); for a car driving towards growing x the dangerous point is (1, 1). (c) a² − 2a + 2 = 0 has no solution. (d) The road minus its tangent line is (x − a)², which is never negative. The barriers belong on the outside of the bend.")
    g11 = lambda x: x * x * math.sin(math.pi / x)
    f11 = lambda x: x * math.sin(math.pi / x)
    a(11, all(abs(g11(h) / h) <= abs(h) + 1e-15 for h in (0.013, -0.0007, 1e-5, 0.3)) and all(abs(g11(1 / k)) < 1e-12 for k in (101, 250, 1000)) and all(abs(f11(1 / k) * k) < 1e-9 for k in (3, 10, 57)) and all(close(f11(2 / (4 * k + 1)) / (2 / (4 * k + 1)), 1, rel=1e-9) for k in (1, 5, 40)), says="(a) The quotient $$h \\sin\\tfrac{\\pi}{h}$$ is trapped between $$-\\lvert h \\rvert$$ and $$\\lvert h \\rvert$$. (b) Infinitely often, at every $$x = \\tfrac1k$$ with k above 100. (c) $$h = \\tfrac1k$$ gives 0, and $$h = \\tfrac{2}{4k + 1}$$ gives 1. (d) No: the wobbles shrink faster than the window.")
    quad = lambda x: 3 * x * x - 7 * x + 2
    sym = lambda fn, x, h: (fn(x + h) - fn(x - h)) / (2 * h)
    s12 = lambda t: F(49, 10) * t * t
    cube = lambda x: x**3
    a(12, all(sym(quad, x, h) == 6 * x - 7 for x in (F(2), F(-1, 3)) for h in (F(5), F(1, 100))) and s12(F(14, 10)) == F(9604, 1000) and (s12(F(14, 10)) - s12(1)) / F(4, 10) == F(1176, 100) and F(98, 10) * F(12, 10) == F(1176, 100) and _quotient(cube, F(2), F(1, 10)) == F(1261, 100) and sym(cube, F(2), F(1, 10)) == F(1201, 100) and all(sym(cube, x, h) == 3 * x * x + h * h for x, h in pts) and sym(abs, 0, F(1, 3)) == 0 and sym(lambda x: x * x, F(3), F(2)) == 6, says="(a) The quotient is 2pa + q for every h. (b) 11.76 metres a second, the speed at t = 1.2 exactly. (c) Forward 3a² + 3ah + h², symmetric 3a² + h²; at a = 2 and h = 0.1 they are 12.61 and 12.01 against 12. (d) $$\\lvert x \\rvert$$ is no parabola across 0, and there is no derivative there to be found.")
    avg = lambda p: A(p) / p
    best = math.sqrt(15000)
    a(13, [avg(p) for p in (100, 150, 200)] == [31, 31, F(65, 2)] and [16 + F(12, 100) * p for p in (100, 150, 200)] == [28, 34, 40] and F(900 * 6, 100) == 54 and _all(((best, "122.47"), (math.sqrt(54), "7.348"), (16 + 2 * math.sqrt(54), "30.70"), (16 + 0.12 * 122.47, "30.70"), (900 / 122.47, "7.349"), (0.06 * 122.47, "7.348"))) and all(avg(F(p)) > 16 + 2 * math.sqrt(54) for p in (60, 120, 122, 123, 125, 250)) and all((avg(F(p)) > avg(F(p + 1))) == (16 + F(12, 100) * p < avg(F(p))) for p in (50, 100, 121, 124, 150, 290)), says="(a) Average 31.0, 31.0, 32.5 and incremental 28.0, 34.0, 40.0. (b) At 122.47 megawatts the average is lowest, 30.70, and the incremental cost is 30.70 too. (c) $$C' - A = 0.06P - \\tfrac{900}{P}$$ is negative exactly below 122.47, and there the average falls. (d) It is the tangent line: the lowest line from the origin touches the curve. (e) A newcomer below the average pulls the average down.")
    x0 = F(2, 10)
    a("paper, the value", [_logistic3(x0)] == [F(28901376, 10**8)] and 4 * x0 * (1 - x0) == F(64, 100) and 4 * F(64, 100) * F(36, 100) == F(9216, 10000), says="0.2 → 0.64 → 0.9216 → 0.28901376")
    x, b1, b2, b3, b4 = x0, 1 - x0, 1 - 2 * x0, 1 - 8 * x0 + 8 * x0 * x0, -8 + 16 * x0
    four = [128 * x * b1 * b4 * b2**2 * b3, 64 * b1 * b2**2 * b3**2, -64 * x * b2**2 * b3**2, -256 * x * b1 * b2 * b3**2]
    a("paper, the exact derivative", (b1, b2, b3, b4) == (F(8, 10), F(6, 10), F(-28, 100), F(-48, 10)) and sorted(four) == sorted([F(99090432, 10**7), F(14450688, 10**7), F(-3612672, 10**7), F(-19267584, 10**7)]) and sum(four) == F(90660864, 10**7) and _logistic3_slope(x0) == F(90660864, 10**7), says="Their sum is 9.0660864.")
    a("paper, the carried pair", (4 - 8 * x0, 4 * F(24, 10) - 8 * F(64, 100) * F(24, 10)) == (F(24, 10), F(-2688, 1000)), says="From (0.2, 1) it gives (0.64, 2.4), then (0.9216, −2.688), then (0.28901376, 9.0660864).")
    fl = lambda s: float(_logistic3(F(s)))
    a("paper, the forward quotients", _all(((fl("0.21"), "0.38239212"), (fl("0.201"), "0.29811289"), ((0.38239212 - 0.28901376) / 0.01, "9.337836"), ((0.29811289 - 0.28901376) / 0.001, "9.09913"), (9.337836 - 9.0660864, "0.2717"), (9.09913 - 9.0660864, "0.0330"))), says="| 0.001 | $$\\tfrac{0.29811289 - 0.28901376}{0.001} = 9.09913$$ | 0.0330 |")
    a("paper, the symmetric quotients", _all(((fl("0.19"), "0.20238468"), (fl("0.199"), "0.27998203"), ((0.38239212 - 0.20238468) / 0.02, "9.000372"), ((0.29811289 - 0.27998203) / 0.002, "9.06543"), (9.000372 - 9.0660864, "−0.0657"), (9.06543 - 9.0660864, "−0.00066"))), says="| 0.001 | $$\\tfrac{0.29811289 - 0.27998203}{0.002} = 9.06543$$ | −0.00066 |")
    mf = lambda h: (float(_logistic3(0.2 + h)) - float(_logistic3(0.2))) / h
    a("paper, the machine", mf(1e-17) == 0 and rounds_to(mf(1e-6), "9.066120") and 1e-7 < abs(mf(1e-8) - 9.0660864) < 1e-6 and abs(mf(1e-12) - 9.0660864) > 1e-5, says="gives 9.066120 with the forward quotient")


# ----- 9.2 the derivative as a function -----


_TOWER = ((0, 400), (5, 380), (7, 300), (8, 320), (11, 440), (16, 340), (17, 300), (19, 340), (21, 340), (24, 430))  # hour, level in centimetres


def _ease(u):
    return 3 * u * u - 2 * u**3


def _metro(t):
    """Speed of the underground train in metres a second, t seconds after the start."""
    if t <= 25:
        return 20 * _ease(t / 25)
    return 20.0 if t <= 55 else 20 * _ease((80 - t) / 25)


def _kiln(t):
    """The reaction curve behind the kiln's readings: three equal lags of 1.5 minutes, final rise 3 inches."""
    u = t / 1.5
    return 3 * (1 - math.exp(-u) * (1 + u + u * u / 2))


def _sign_changes(f, xs):
    """How often f changes sign along the places xs."""
    vals = [f(x) for x in xs]
    return sum(1 for u, v in zip(vals, vals[1:]) if u * v < 0)


@page(S + "the-derivative-as-a-function/")
def _(a):
    # slopes of the level record in centimetres an hour, flows in cubic metres an hour on a floor of 50 square metres
    sl = [F(q[1] - p[1], q[0] - p[0]) for p, q in zip(_TOWER, _TOWER[1:])]
    flows = [s * 50 / 100 for s in sl]
    a("opening, slopes and flows", sl == [-4, -40, 20, 40, -20, -40, 20, 0, 30] and flows == [-2, -20, 10, 20, -10, -20, 10, 0, 15] and F(40, 100) * 50 == 20, says="| 21 to 24 | +0.30 | +15 |")
    a("opening, the leak and the pump", 2 * 24 == 48 and sl[2] - sl[1] == 60 and sl[3] - sl[4] == 60 and sl[6] - sl[5] == 60 and F(60, 100) * 50 == 30 and flows[7] == 0 and 40 - 30 == 10, says="So the jump of the slope, 0.60 metres an hour, is the pump alone, and 0.60 · 50 = 30 cubic metres an hour.")
    pts = [(F(3), F(1, 5)), (F(-2), F(7, 3)), (F(1, 2), F(-1, 8))]
    f = lambda x: x**3 - 3 * x
    a("step 1, the cubic", all((f(x + h) - f(x)) / h == 3 * x * x + 3 * x * h + h * h - 3 for x, h in pts) and [f(x) for x in range(-2, 3)] == [-2, 2, 0, -2, 2] and [3 * x * x - 3 for x in range(-2, 3)] == [9, 0, -3, 0, 9], says="| $$f'(x) = 3x^2 - 3$$ | 9 | 0 | −3 | 0 | 9 |")
    a("step 2, the train", _metro(12.5) == 10 and close(_slope(_metro, 12.5), 1.2, rel=1e-6) and rounds_to(_slope(_metro, 5.0), "0.8") and close(_slope(_metro, 67.5), -1.2, rel=1e-6) and _metro(40) == 20 and close(_slope(_metro, 40.0), 0, abs_=1e-9) and F(12, 10) == F(120, 100), says="$$\\frac{12 \\text{ m/s}}{10 \\text{ s}} = 1.2 \\text{ metres a second, per second}$$")
    g = lambda x: x * x
    a("step 4, the squeeze", all(close(_slope(lambda x: g(3 * x), x), 18 * x, rel=1e-6) and close(3 * _slope(g, 3 * x), 18 * x, rel=1e-6) for x in (0.7, 2.0, -1.3)), says="$$3 \\cdot f'(3x) = 3 \\cdot 6x = 18x$$")
    a("step 4, a change of unit", F(40, 100) * 100 == 40 and rounds_to(0.40 / 60, "0.0067"), says="0.40 metres an hour is 0.0067 metres a minute")
    a("step 5, the glued function", 1**2 == 1 and 2 * 1 == 2 and 2 * 1 - 1**2 == 1, says="The graph has a jump of 1 there.")
    a("step 6, rebuilding the record", [400 + sum(int(s * (q[0] - p[0])) for s, p, q in list(zip(sl, _TOWER, _TOWER[1:]))[:k]) for k in range(10)] == [h for _, h in _TOWER], says="$$4.00 \\;\\xrightarrow{\\;5 \\text{ h at } -0.04\\;}\\; 3.80 \\;\\xrightarrow{\\;2 \\text{ h at } -0.40\\;}\\; 3.00 \\;\\xrightarrow{\\;1 \\text{ h at } +0.20\\;}\\; 3.20 \\;\\longrightarrow\\; \\dots$$")
    cube = lambda x: x**3
    a("derivation, the combined rule", all(close(_slope(lambda x: cube(k * x + c), x), k * 3 * (k * x + c) ** 2, rel=1e-6) for k, c, x in ((2.0, 1.0, 0.5), (-1.0, 3.0, 1.2), (0.5, -2.0, 3.0))), says="$$\\frac{d}{dx} f(kx + c) = k \\cdot f'(kx + c)$$")
    C = lambda t: 20 * t / (t * t + 4)
    dC = lambda t: 20 * (4 - t * t) / (t * t + 4) ** 2
    a("example 1, the derivative", all(close(_slope(C, t), dC(t), rel=1e-6) for t in (0.5, 1.0, 2.5, 4.0, 7.0)) and all((C(t + h) - C(t)) / h == 20 * (4 - t * t - t * h) / (((t + h) ** 2 + 4) * (t * t + 4)) for t, h in ((F(1), F(1, 10)), (F(3), F(-1, 4)))), says="$$C'(t) = \\frac{20\\,(4 - t^2)}{(t^2 + 4)^2}$$")
    a("example 1, three rates", C(2) == 5 and dC(2) == 0 and dC(0) == 5 and dC(1) == 2.4 and close(dC(4), -0.6), says="$$C'(4) = \\tfrac{20 \\cdot (-12)}{400} = -0.6$$")
    a("example 1, the window", C(F(2, 3)) == 3 and C(6) == 3 and 400 - 144 == 16**2 and dC(F(2, 3)) == F(36, 10) and dC(F(6)) == F(-4, 10) and rounds_to(0.2 / 3.6, "0.056") and 0.2 / 0.4 == 0.5 and 3 < 0.056 * 60 < 4 and F(36, 4) == 9, says="$$t = \\frac{20 \\pm \\sqrt{400 - 144}}{6} = \\frac{20 \\pm 16}{6}$$")
    a("example 1, the fastest fall", _all(((dC(3), "−0.592"), (dC(3.5), "−0.625"), (dC(4), "−0.600"), (dC(5), "−0.499"), (dC(6), "−0.400"))) and 3.4 < 2 * math.sqrt(3) < 3.5, says="| 3.5 | −0.625 |")
    a("example 1, the checks", _all(((20.2 / 5.0201, "4.02382"), ((4.02382 - 4) / 0.01, "2.38"), ((20 + math.sqrt(236.16)) / 6.4, "5.53"), (6 - 5.53, "0.47"))) and close(20**2 - 4 * 3.2 * 12.8, 236.16) and close(C(5.53), 3.2, rel=1e-3), says="$$C(1.01) = \\tfrac{20.2}{5.0201} = 4.02382$$")
    H = lambda x: 400 + 9 * x * x - F(3, 10) * x**3
    dH = lambda x: F(9, 10) * x * (20 - x)
    a("example 2, the gradient", all((H(x + h) - H(x)) / h == 18 * x + 9 * h - F(9, 10) * x * x - F(9, 10) * x * h - F(3, 10) * h * h for x, h in pts) and dH(5) == F(135, 2) and F(270, 4) == F(135, 2) and dH(10) == 90 and dH(0) == 0 and dH(20) == 0 and dH(24) == F(-864, 10) and rounds_to(math.degrees(math.atan(0.0675)), "3.9") and rounds_to(math.degrees(math.atan(0.675)), "34"), says="$$H'(x) = 18x - 0.9x^2 = 0.9x\\,(20 - x)$$")
    a("example 2, the average and the rider", (H(20) - H(0)) / 20 == 60 and _all(((200 / 3, "66.67"), (100 - 66.67, "33.33"), (math.sqrt(33.33), "5.77"), (10 - 5.77, "4.23"), (10 + 5.77, "15.77"), (1200 / 67.5, "17.8"), (1200 / 90, "13.3"))) and close(float(dH(F(423, 100))), 60, rel=2e-3), says="(e) At kilometres 4.23 and 15.77. (f) 17.8 and 13.3 kilometres an hour.")
    cash = [520]
    for n in range(1, 7):
        cash.append(cash[-1] - (130 - 10 * n))
    run = lambda cut: sum(range(120, 0, -cut))
    left15 = 520 - sum(120 - 15 * k for k in range(6))
    a("example 3, the runway", cash == [520, 400, 290, 190, 100, 20, -50] and rounds_to(20 / 70 * 30, "9") and 10 * 12 * 13 // 2 == 780 == run(10) and 780 - 520 == 260 and run(20) == 420 and 520 - 420 == 100 and run(15) == 540 == 15 * 8 * 9 // 2 and left15 == 25 and 120 - 15 * 6 == 30 > left15, says="$$120 + 110 + \\dots + 10 = 10 \\cdot \\frac{12 \\cdot 13}{2} = 780$$")

    # 1 four derivatives from the definition
    a(1, all(close(_slope(lambda x: x * x - 4 * x + 1, x), 2 * x - 4, rel=1e-6, abs_=1e-8) and close(_slope(lambda x: 1 / (x + 2), x), -1 / (x + 2) ** 2, rel=1e-6) and close(_slope(lambda x: math.sqrt(x - 1), x), 1 / (2 * math.sqrt(x - 1)), rel=1e-6) and close(_slope(lambda x: 5 - x**3, x), -3 * x * x, rel=1e-6) for x in (1.5, 3.0, 7.25)) and rounds_to(3.01**2 - 4 * 3.01 + 1, "−1.9799") and rounds_to((-1.9799 + 2) / 0.01, "2.01") and 1 / (-3 + 2) == -1 and 1 / (0 + 2) == 0.5, says="(a) 2x − 4, for all x; negative below 2, zero at 2, positive above. (b) $$-\\tfrac{1}{(x + 2)^2}$$ for x ≠ −2; always negative. (c) $$\\tfrac{1}{2\\sqrt{x - 1}}$$ for x > 1; always positive. (d) −3x², for all x; zero at 0 and negative elsewhere.")
    # 2 matching functions and derivatives
    tops = (lambda x: 0.5 * x * x - 2, lambda x: x**3 / 3 - x, lambda x: abs(x) - 1, lambda x: 2 * x / math.sqrt(1 + x * x))
    bottoms = {1: lambda x: 2 / (1 + x * x) ** 1.5, 2: lambda x: -1.0 if x < 0 else 1.0, 3: lambda x: x * x - 1, 4: lambda x: x}
    a(2, all(close(_slope(tops[i], x), bottoms[k](x), rel=1e-6, abs_=1e-8) for i, k in enumerate((4, 3, 2, 1)) for x in (-2.0, -0.7, 0.4, 1.9)) and bottoms[3](0) == -1, says="(a) A with 4, B with 3, C with 2, D with 1. (b) Graph 2, at the corner of C. (c) D rises more and more slowly towards a level line, so its slope is positive and goes to 0.")
    # 3 notation and units
    V = lambda r: 4 / 3 * math.pi * r**3
    a(3, 0.062 * 100 == 6.2 and _all(((V(10), "4188.79"), (V(10.01), "4201.37"), ((4201.37 - 4188.79) / 0.01, "1258"), (4 * math.pi * 100, "1256.6"))) and 3 * 2**2 - 3 == 9 and 2 * 3 == 6 and F(9, 3) == 3, says="(a) The tank loses 0.062 litres for each kilometre: 6.2 litres per 100 kilometres. (b) Kilowatts; it is the power. (c) $$\\tfrac{dV}{dr} = 4\\pi r^2$$, the surface of the ball. (d) $$f'(2) = 9$$, or $$\\tfrac{dy}{dx} = 9$$ at x = 2. (e) It gives 3 where 6 is right; it is right for lines through the origin.")
    # 4 a table of f and f'
    f4 = lambda x: 2 * x * x - x + 1
    d4 = lambda x: 4 * x - 1
    a(4, [f4(x) for x in (-1, 0, 1, 2)] == [4, 1, 2, 7] and [d4(x) for x in (-1, 0, 1, 2)] == [-5, -1, 3, 7] and [d4(1), 5 * d4(1), d4(0), d4(2), 2 * d4(2), -d4(-1), 2 * d4(1)] == [3, 15, -1, 7, 14, 5, 6] and all(close(_slope(fn, 1.0), v, rel=1e-6) for fn, v in ((lambda x: f4(2 * x), 14), (lambda x: f4(-x), 5), (lambda x: f4(2 * x - 1), 6), (lambda x: f4(x - 1), -1))) and close(1.8 * 6, 10.8) and close(10.8 / 60, 0.18), says="(a) 3, 15, −1, 7, 14, 5 and 6. (b) 0.18 degrees Fahrenheit a minute.")
    # 5 a meter read at uneven times
    read = ((0, F(481240, 100)), (15, F(481250, 100)), (20, F(481270, 100)), (30, F(481280, 100)), (90, F(481540, 100)), (96, F(481546, 100)))
    power = [(q[1] - p[1]) / F(q[0] - p[0], 60) for p, q in zip(read, read[1:])]
    a(5, power == [F(4, 10), F(24, 10), F(6, 10), F(26, 10), F(6, 10)] and F(26, 10) / F(4, 10) == F(65, 10) and F(260, 10) / 10 / F(1, 10) == 26 and rounds_to(2.1 / 3.3, "0.64") and close(0.5 + 3.3, 3.8) and close(3.8 + 2, 5.8) and 5.8 > 4.6 and read[-1][1] - read[0][1] == F(306, 100), says="(a) 0.4, 2.4, 0.6, 2.6 and 0.6 kilowatts. (b) Differences were read as rates although the intervals differ in length: the true ratio is 6.5, and the last interval was not a quiet one. (c) Yes, 2.4 is the base plus 2. (d) An average of 2.6 kilowatts, so the element was on for about two thirds of the hour; when, and how high the power went, it cannot say. (e) The bill is about the function, the limit about the derivative; the kettle is not safe, because with the element on the flat draws about 3.8 and not 2.6.")
    # 6 a road over a crest
    road = lambda x: 100 + F(4, 100) * x - F(1, 10000) * x * x
    grad = lambda x: F(4, 100) - F(2, 10000) * x
    def meet(aa, bb, cc, x1, x2):
        t = lambda p: (2 * aa * p + bb, -aa * p * p + cc)
        (m1, n1), (m2, n2) = t(x1), t(x2)
        return (n2 - n1) / (m1 - m2)
    a(6, grad(0) == F(4, 100) and grad(300) == F(-2, 100) and grad(200) == 0 and road(200) == 104 and road(300) == 103 and 100 + F(4, 100) * 150 == 106 == 109 - F(2, 100) * 150 and road(150) == F(10375, 100) and 106 - road(150) == F(225, 100) and 25 * F(4, 100) == 1 and 25 * F(-2, 100) == F(-1, 2) and F(300, 25) == 12 and F(15, 10) / 12 == F(125, 1000) and all(meet(F(aa), F(bb), F(cc), F(x1), F(x2)) == F(x1 + x2, 2) for aa, bb, cc, x1, x2 in ((1, 0, 0, -1, 3), (-2, 5, 1, 0, 7), (F(1, 3), -4, 9, 2, 11))), says="(a) a = −0.0001 and b = 0.04. (b) $$H'(x) = 0.04 - 0.0002x$$; the top is at x = 200, 104 metres high. (c) They meet at x = 150 at 106 metres, 2.25 metres above the road. (d) A step against a ramp; the vertical speed of the car changes by 1.5 metres a second at once, or over 12 seconds. (e) The tangent lines at x₁ and x₂ meet at the middle, for every parabola.")
    # 7 two cams
    camB = lambda t: t * t / 225 if t <= 30 else 8 - (60 - t) ** 2 / 225
    a(7, F(2, 15) * 30 == 4 and F(2, 15) * 60 == 8 and F(900, 225) == 4 and camB(60) == 8 and close(_slope(camB, 12.0), 2 * 12 / 225, rel=1e-6) and close(_slope(camB, 47.0), 2 * 13 / 225, rel=1e-6) and _all(((2 / 15, "0.133"), (60 / 225, "0.267"), (60 / 225, "0.2667"))) and 9000 * F(60, 225) == 2400 and F(60, 9000) == F(1, 150) and F(60, 225) == 2 * F(2, 15), says="(a) Both do. (b) A: 0.133 between 0 and 60. B: $$\\tfrac{2\\theta}{225}$$, then $$\\tfrac{2\\,(60 - \\theta)}{225}$$. Outside, 0. (c) A has corners at 0 and 60; B is differentiable everywhere. (d) In A the valve must jump from rest to full speed, which is a blow; B avoids it and pays with twice the top speed. (e) 2.4 metres a second.")
    # 8 which curve a headline is about
    index = [F(v, 10) for v in (1000, 1008, 1015, 1021, 1026, 1030)]
    steps = [q - p for p, q in zip(index, index[1:])]
    a(8, steps == [F(8, 10), F(7, 10), F(6, 10), F(5, 10), F(4, 10)] and all(q - p == F(-1, 10) for p, q in zip(steps, steps[1:])) and sum(steps) == 3 and index[-1] + F(3, 10) + F(2, 10) + F(1, 10) == F(1036, 10) and 70 // 2 == 35, says="(a) Change of the rate of the price level; the conclusion is false, prices still rise by 5 per cent a year. (b) Change of the rate of the length; correct. (c) The rate of the population is smaller and still positive; the conclusion does not follow. (d) The rate fell and is still positive; unemployment keeps rising. (e) A level and a rate; right as long as the rate holds. (f) Changes 0.8, 0.7, 0.6, 0.5, 0.4, each 0.1 less. Prices are rising, inflation is falling, prices are not falling; they would rise for three more months and then stand still at 103.6.")
    # 9 the skate ramp
    a(9, 0.5 * 2**2 == 2 and 2 * 2 == 4 and 2 + 2 * (3 - 2) == 2 * 3 - 2 and close(0.5 * 2.1**2, 2.205) and close(2 * 2.1 - 2, 2.2) and close(2.205 - 2.2, 0.5 * 0.1**2), says="(a) A step of two metres: the board is at 4 where the curve ends at 2. (b) She matched the slopes and not the values. (c) y = 2x − 2, the tangent line at x = 2. (d) Values 2 and 2, slopes 2 and 2. (e) The derivative is x up to 2 and then 2: continuous, with a corner at 2.")
    # 10 activation functions in pieces
    acts = (lambda x: max(0.0, x), lambda x: max(0.1 * x, x), lambda x: max(-1.0, min(1.0, x)), lambda x: max(0.0, min(6.0, x)))
    table = [[round(_slope(fn, x), 6) for x in (-3.0, -0.5, 0.2, 2.0, 7.0)] for fn in acts]
    a(10, table == [[0, 0, 1, 1, 1], [0.1, 0.1, 1, 1, 1], [0, 1, 1, 0, 0], [0, 0, 1, 1, 0]] and close(_slope(lambda x: acts[0](2 * x), 1.7), 2, rel=1e-6), says="(a) $$R'$$: 0 then 1, gap at 0. $$L'$$: 0.1 then 1, gap at 0. $$H'$$: 1 between −1 and 1 and 0 outside, gaps at −1 and 1. $$S'$$: 1 between 0 and 6 and 0 outside, gaps at 0 and 6. (b) The table above. (c) Its derivative is 0 for every example, so it gets no correction as long as that lasts; L keeps a slope of 0.1 on that side and so lets a tenth of a negative input through. (d) No: the place is hit rarely, and any value from 0 to 1 is a fair convention. (e) 2, both as the slope of the line 2x and as $$2 R'(2x)$$.")
    # 11 symmetry and the derivative
    odd = lambda x: x**3 - 3 * x
    hours = [q[0] - p[0] for p, q in zip(_TOWER, _TOWER[1:])]
    a(11, all(close(_slope(odd, x), _slope(odd, -x), rel=1e-6) for x in (0.3, 1.7, 2.2)) and [fl * h for fl, h in zip(flows, hours)] == [-10, -40, 10, 60, -50, -20, 20, 0, 45] and sum(fl * h for fl, h in zip(flows, hours)) == 15 and F(15, 50) == F(30, 100) and 7 * F(30, 100) == F(210, 100) and _TOWER[-1][1] - _TOWER[0][1] == 30, says="(a) Differentiating f(−x) = −f(x) gives $$f'(-x) = f'(x)$$. (b) f(x + p) and f(x) are the same function, so their derivatives agree. (c) No: f(x) = x. (d) f(x + p) − f(x) has the derivative 0, so it is constant, and the constant is f(p) − f(0) = 0. (e) It would rise by 0.30 metres a day, 2.10 in a week, so the flows cannot repeat: the pump must run less.")
    # 12 glued functions
    q12 = lambda x: -x * x + 4 * x - 2
    a(12, all(close(_slope(lambda x: x * abs(x), x), 2 * abs(x), rel=1e-6, abs_=1e-5) for x in (-2.0, -0.4, 0.0, 0.9, 3.0)) and 6 * 3 - 9 == 3**2 and 2 * 3 == 6 and q12(1) == 1 and q12(3) == 1 and close(_slope(q12, 1.0), 2, rel=1e-6) and all(q12(x) == 1 + 2 * (x - 1) - (x - 1) ** 2 for x in (0, 2, 5)), says="(a) $$f'(x) = 2\\,\\lvert x \\rvert$$ for every x. (b) No: $$f'$$ has a corner at 0. (c) a = 6 and b = −9. (d) q(x) = −x² + 4x − 2.")
    # 13 back from the derivative
    f13 = lambda x: x**3 - 12 * x + 5
    k13 = lambda x: -1 / x + (3 if x < 0 else 0)
    a(13, f13(0) == 5 and all(close(_slope(f13, x), 3 * x * x - 12, rel=1e-6, abs_=1e-6) for x in (-3.0, 0.5, 2.0)) and f13(-2) == 21 and f13(2) == -11 and f13(-4) == -11 and f13(4) == 21 and f13(1) == -6 and f13(0.5) == -0.875 and _sign_changes(f13, [k / 100 for k in range(-600, 601)]) == 3 and f13(0.42) > 0 > f13(0.43) and k13(1) == -1 and k13(-1) == 4 and all(close(_slope(k13, x), 1 / (x * x), rel=1e-6) for x in (-2.0, -0.5, 0.7, 3.0)), says="(a) f(x) = x³ − 12x + 5. (b) Rising below −2 and above 2, falling between; hilltop 21 at −2, valley −11 at 2. (c) Three, one on each stretch. (d) k(x) = $$-\\tfrac1x$$ for x > 0 and $$-\\tfrac1x + 3$$ for x < 0; the domain is not an interval, so each part has its own constant.")

    # In a paper
    a("paper, their curve", close(1.7 * 0.2, 0.34) and close(1.7 / 0.34, 5) and 1.7 / 1.7 == 1 and close(2 / (1 * 0.2), 10) and close(4 * 0.2, 0.8) and close(0.5 * 0.2, 0.1), says="$$S = \\frac{1.7}{0.34} = 5 \\text{ psi for each inch}$$")
    reads = [round(_kiln(k / 2), 2) for k in range(13)]
    rates = [round((q - p) / 0.5, 2) for p, q in zip(reads, reads[1:])]
    a("paper, the kiln's readings", reads == [0, 0.01, 0.09, 0.24, 0.45, 0.70, 0.97, 1.24, 1.49, 1.73, 1.94, 2.13, 2.29] and rounds_to(_kiln(10), "2.89") and rates[:10] == [0.02, 0.16, 0.30, 0.42, 0.50, 0.54, 0.54, 0.50, 0.48, 0.42] and close((1.24 - 0.70) / 1, 0.54), says="| 3 | 0.97 | 10 | 2.89 |")
    a("paper, the kiln's settings", _all(((0.97 / 0.54, "1.8"), (3 - 0.97 / 0.54, "1.2"), (0.54 * 1.2, "0.65"), (2 / 0.65, "3.1"), (3 - 0.97 / 0.52, "1.13"), (3 - 0.97 / 0.56, "1.27"))) and close(0.5 * 1.2, 0.6) and close(4 * 1.2, 4.8) and close(2 * 3.1, 6.2) and close(0.01 / 0.5, 0.02) and close(_slope(_kiln, 3.0), 0.5413, rel=1e-3), says="$$S = \\frac{\\Delta F}{R \\cdot L} = \\frac{2}{0.65} = 3.1 \\text{ psi for each inch}$$")
    a("code, the meter that reads too high", F(5, 10) / 50 == F(1, 100) and F(1, 100) * 5 == F(5, 100) and F(1, 100) * 24 == F(24, 100) and F(430, 100) + F(24, 100) == F(454, 100), says="0.05 after 5 hours and 0.24 after a day, and the rebuilt level ends at 4.54")


# ----- 9.3 powers, multiples and sums -----


def _same_slopes(f, df, xs, rel=1e-6):
    """The formula df agrees with the measured slope of f at every place of xs."""
    return all(close(_slope(f, x), df(x), rel=rel, abs_=1e-8) for x in xs)


def _descent(k, steps, slope, start=0.0):
    """The search of Widrow and Hoff: change h by k times the slope."""
    h, path = start, []
    for _ in range(steps):
        h = h + k * slope(h)
        path.append(h)
    return path


@page(S + "powers-multiples-and-sums/")
def _(a):
    P = lambda v: 81 / v + 0.0016 * v**3
    E = lambda v: 81 / v**2 + 0.0016 * v * v
    dP = lambda v: -81 / v**2 + 0.0048 * v * v
    dE = lambda v: -162 / v**3 + 0.0032 * v
    speeds = (8.0, 10.0, 11.4, 12.0, 14.0, 15.0, 18.0)
    a("opening, the power table", _all(zip((P(v) for v in speeds), ("10.94", "9.70", "9.48", "9.51", "10.18", "10.80", "13.83"))) and min(speeds, key=P) == 11.4, says="| 11.4 | 9.48 |")
    a("opening, the energy table", _all(zip((E(v) for v in (10.0, 11.4, 12.0, 14.0, 15.0, 16.0, 18.0)), ("0.970", "0.831", "0.793", "0.727", "0.720", "0.726", "0.768"))) and all(E(15) <= E(v) for v in (10.0, 11.4, 12.0, 14.0, 16.0, 18.0)), says="| 15 | 0.720 |")
    a("opening, the price of the wrong speed", 1.15 < 0.831 / 0.720 < 1.16 and 9525 <= 11000 * 0.720 / 0.831 <= 9535 and 1400 < 11000 - 9530 < 1550 and 8.4 < 11_000_000 / 15 / 86400 < 8.6, says="The fat that carries her 11,000 kilometres at 15 metres a second carries her 9,530 kilometres at 11.4.")
    a("opening, the two derivatives", _same_slopes(P, dP, speeds) and _same_slopes(E, dE, speeds), says="$$P'(v) = -\\frac{81}{v^2} + 0.0048\\,v^2 \\qquad\\qquad E'(v) = -\\frac{162}{v^3} + 0.0032\\,v$$")
    p = lambda x: 4 * x**3 - 5 * x * x + 7 * x - 2
    a("step 1, a polynomial at sight", all((p(x + h) - p(x)) / h - (12 * x * x - 10 * x + 7) == h * (12 * x + 4 * h - 5) for x, h in ((F(3), F(1, 5)), (F(-2), F(7, 3)), (F(1, 2), F(-1, 8)))) and p(1) == 4 and 12 - 10 + 7 == 9 and _all(((p(1.001), "4.009007"), ((4.009007 - 4) / 0.001, "9.007"))), says="$$p'(x) = 12x^2 - 10x + 7$$")
    a("step 2, rates in balance and costs not", _all(((81 / 11.4, "7.1"), (0.0016 * 11.4**3, "2.4"))) and close(81 / 11.4**2, 0.0048 * 11.4**2, rel=2e-3), says="at 11.4 metres a second staying up costs 7.1 watts and the drag 2.4")
    a("step 3, the per cent rule", rounds_to(1.01**3, "1.0303") and rounds_to((1.1**3 - 1) * 100, "33.1") and 2**3 - 1 == 7 and all(close(_slope(lambda x, n=n: x**n, 1.0), n, rel=1e-6) for n in (1, 2, 3, 4)), says="For 1 per cent it is nearly exact: 1.01³ = 1.0303.")
    xs = (0.5, 1.0, 2.5, 7.0)
    a("step 4, rewrite first", _same_slopes(lambda x: 5 / x**3, lambda x: -15 / x**4, xs) and _same_slopes(lambda x: 1 / math.sqrt(x), lambda x: -1 / (2 * x * math.sqrt(x)), xs) and _same_slopes(lambda x: x * x * math.sqrt(x), lambda x: 2.5 * x * math.sqrt(x), xs) and _same_slopes(lambda x: x ** (1 / 3), lambda x: 1 / (3 * (x * x) ** (1 / 3)), xs) and _same_slopes(lambda x: (x * x + 2) / x, lambda x: 1 - 2 / (x * x), xs) and _same_slopes(lambda x: 1 / (2 * x * x), lambda x: -1 / x**3, xs), says="$$\\tfrac{1}{3\\sqrt[3]{x^2}}$$")
    a("step 4, the two best speeds", rounds_to(162 / 0.0032, "50625") and 225**2 == 50625 and 15**2 == 225 and _all(((-162 / 14**3, "−0.0590"), (0.0032 * 14, "0.0448"), (dE(14), "−0.0142"), (-162 / 16**3, "−0.0396"), (0.0032 * 16, "0.0512"), (-0.0396 + 0.0512, "0.0116"), (81 / 225, "0.36"), (0.0016 * 225, "0.36"), (E(15), "0.72"), (81 / 0.0048, "16875"), (16875**0.25, "11.40"), (81 / 11.40, "7.11"), (0.0016 * 11.40**3, "2.37"))), says="$$0.0032\\,v = \\frac{162}{v^3} \\quad\\Longrightarrow\\quad v^4 = \\frac{162}{0.0032} = 50625 \\quad\\Longrightarrow\\quad v = 15$$")
    q = lambda x: 2 * x**3 - 3 * x * x - 12 * x + 5
    a("step 5, a cubic read off a quadratic", all(6 * x * x - 6 * x - 12 == 6 * (x - 2) * (x + 1) for x in range(-4, 5)) and _same_slopes(q, lambda x: 6 * x * x - 6 * x - 12, (-2.0, 0.3, 1.7, 3.1)) and q(-1) == 12 and q(2) == -15 and 100 - 336 < 0 and 10**2 - 4 * 12 * 7 == -236, says="$$\\begin{aligned} q(x) &= 2x^3 - 3x^2 - 12x + 5 \\\\[4pt] q'(x) &= 6x^2 - 6x - 12 = 6\\,(x - 2)(x + 1) \\end{aligned}$$")
    best = lambda A, B, time: (A / (3 * B)) ** 0.25 if time else (A / B) ** 0.25
    a("step 6, the ratio of the two speeds", all(close(best(A, B, False) / best(A, B, True), 3**0.25) and close(-A / best(A, B, True) ** 2 + 3 * B * best(A, B, True) ** 2, 0, abs_=1e-9) and close(-2 * A / best(A, B, False) ** 3 + 2 * B * best(A, B, False), 0, abs_=1e-9) for A, B in ((81, 0.0016), (30, 0.01), (500, 0.0004))) and _all(((3**0.25, "1.316"), (0.8**2, "0.64"), (0.64**0.25, "0.894"), (15 * 0.894, "13.4"))), says="$$\\frac{v_{\\text{distance}}}{v_{\\text{time}}} = \\sqrt[4]{3} = 1.316$$")
    cube = lambda x: (x * x + 1) ** 3
    a("step 7, where the rules stop", all(F(x) ** 6 + 3 * F(x) ** 4 + 3 * F(x) ** 2 + 1 == (F(x) ** 2 + 1) ** 3 and 6 * x**5 + 12 * x**3 + 6 * x == 6 * x * (x * x + 1) ** 2 for x in range(-3, 4)) and _same_slopes(cube, lambda x: 6 * x * (x * x + 1) ** 2, (-1.2, 0.4, 1.0, 2.0)) and cube(1) == 8 and _all(((cube(1.001), "8.024036"), ((8.024036 - 8) / 0.001, "24.04"), ((2**0.001 - 1) / 0.001, "0.693"))) and 3 * 2**2 == 12 and 6 * 1 * 2**2 == 24 and _same_slopes(lambda x: (2 * x + 1) ** 3, lambda x: 6 * (2 * x + 1) ** 2, (-1.0, 0.5, 2.0)), says="For (x² + 1)³ at x = 1: the value is 8, and at 1.001 it is 8.024036.")
    a("derivation, negative powers and roots", all(_same_slopes(lambda x, n=n: x**-n, lambda x, n=n: -n * x ** (-n - 1), xs) and _same_slopes(lambda x, n=n: x ** (1 / n), lambda x, n=n: x ** (1 / n - 1) / n, xs) for n in (1, 2, 3, 5)) and _all((((2.001**-3 - 2**-3) / 0.001, "−0.1873"), (-3 / 16, "−0.1875"), ((8.03 ** (1 / 3) - 2) / 0.03, "0.08323"), (1 / 12, "0.08333"))), says="$$\\frac{d}{dx}\\,\\sqrt[n]{x} = \\frac{1}{n\\,w^{n-1}} = \\frac1n\\,x^{-\\frac{n-1}{n}} = \\frac1n\\,x^{\\frac1n - 1}$$")
    cases = ((81, 0.0016, 1, 3), (81, 0.0016, 2, 2), (5.0, 2.0, 12, 6), (1e6, 1.0, 1, 1))
    a("derivation, the ratio of the terms", all(close(al * A * ((al * A / (be * B)) ** (1 / (al + be))) ** -al, be * B * ((al * A / (be * B)) ** (1 / (al + be))) ** be) for A, B, al, be in cases), says="$$a \\cdot \\bigl(A\\,v^{-a}\\bigr) = b \\cdot \\bigl(B\\,v^{b}\\bigr)$$")
    sag = lambda x: 13.14 * (x**4 - 1.6 * x**3 + 0.512 * x)
    dsag = lambda x: 13.14 * (4 * x**3 - 4.8 * x * x + 0.512)
    a("example 1, the slope of the board", _same_slopes(sag, dsag, (0.1, 0.2, 0.35, 0.6, 0.75)) and _all(((13.14 * 0.512, "6.73"), (math.degrees(math.atan(0.00673)), "0.39"), (sag(0.2), "1.20"), (dsag(0.2), "4.63"), (sag(0.4), "1.68"), (sag(0.6), "1.20"), (dsag(0.6), "−4.63"), (dsag(0.8), "−6.73"), (sag(0.201), "1.202984"), (sag(0.199), "1.193733"), (1.202984 - 1.193733, "0.009251"), (0.009251 / 0.002, "4.63"))) and close(dsag(0.4), 0, abs_=1e-12) and close(sag(0.8), 0, abs_=1e-12), says="| 0.2 | 1.20 | 4.63 |")
    a("example 1, the level places", all(4 * x**3 - F(48, 10) * x * x + F(512, 1000) == (x - F(4, 10)) * (4 * x * x - F(32, 10) * x - F(128, 100)) for x in (F(1, 3), F(-2), F(7, 5))) and _all(((3.2**2, "10.24"), (4 * 4 * 1.28, "20.48"), (math.sqrt(30.72), "5.543"), ((3.2 + 5.543) / 8, "1.093"), ((3.2 - 5.543) / 8, "−0.293"), (0.4**4, "0.0256"), (1.6 * 0.4**3, "0.1024"), (0.512 * 0.4, "0.2048"), (13.14 * 0.128, "1.68"))) and close(0.0256 - 0.1024 + 0.2048, 0.128), says="$$4x^3 - 4.8\\,x^2 + 0.512 = (x - 0.4)\\,\\bigl(4x^2 - 3.2\\,x - 1.28\\bigr)$$")
    a("example 1, the span and the thickness", F(1, 16) - F(2, 8) + F(1, 2) == F(5, 16) and close(5 / 16 * 13.14 * 0.8**4, sag(0.4)) and 800 / 400 == 2 and 1000 / 400 == 2.5 and _all(((1.25**4, "2.44"), (5 / 16 * 13.14, "4.11"), (2 * 1.68, "3.4"), ((1.25**4 - 1) * 100, "144"), (1.0125**4, "1.0509"), ((18 / 22) ** 3, "0.548"), (4.11 * 0.548, "2.25"))) and 1.68 < 2 and 4.11 > 2.5 > 2.25, says="$$y\\!\\left(\\tfrac{L}{2}\\right) = k\\left(\\tfrac{L^4}{16} - \\tfrac{2L^4}{8} + \\tfrac{L^4}{2}\\right) = \\tfrac{5}{16}\\,k\\,L^4$$")
    R = lambda T: 100 * (1 + 0.0039083 * T - 0.0000005775 * T * T)
    dR = lambda T: 0.39083 - 0.0001155 * T
    a("example 2, the sensitivity", _same_slopes(R, dR, (0.0, 100.0, 400.0, 800.0), rel=1e-5) and close(2 * 0.0000005775 * 100, 0.0001155) and _all(((dR(0), "0.39083"), (dR(100), "0.37928"), (dR(400), "0.34463"), ((1 - 0.34463 / 0.39083) * 100, "12"), (0.01 / 0.39083, "0.0256"), (0.01 / 0.34463, "0.0290"))), says="$$\\frac{dR}{dT} = 100\\,\\bigl(0.0039083 - 2 \\cdot 0.0000005775\\,T\\bigr) = 0.39083 - 0.0001155\\,T$$")
    a("example 2, the straight line", _all(((0.0039083 * 100, "0.39083"), (0.0000005775 * 100**2, "0.005775"), (R(100), "138.51"), (0.0039083 * 400, "1.56332"), (0.0000005775 * 400**2, "0.0924"), (R(400), "247.09"), (38.51 / 0.385, "100.0"), (147.09 / 0.385, "382.1"), (400 - 382.1, "18"), ((138.51 - 100) / 100, "0.385"), ((0.39083 - 0.385) / 0.0001155, "50.5"), (dR(400), "0.345"))), says="$$\\begin{aligned} R(100) &= 100\\,(1 + 0.39083 - 0.005775) = 138.51 \\\\[4pt] R(400) &= 100\\,(1 + 1.56332 - 0.0924) = 247.09 \\end{aligned}$$")
    a("example 2, a coil that is slightly off", _all(((100.04 / 100, "1.0004"), (0.04 / 0.39083, "0.10"), (0.0004 * 247.09, "0.099"), (0.099 / 0.34463, "0.29"), (R(101), "138.8847"), (R(100), "138.5055"), (138.8847 - 138.5055, "0.3792"), (dR(101), "0.37916"))) and 2.5 < 0.29 / 0.10 < 3, says="$$\\Delta T = \\frac{0.099}{0.34463} = 0.29 \\text{ degrees}$$")
    fare = lambda t: 2 + F(2, 10) * t
    rides = lambda t: 16 - F(8, 10) * t
    Rev = lambda t: fare(t) * rides(t)
    a("example 3, two rates multiplied", all(Rev(t) == 32 + F(16, 10) * t - F(16, 100) * t * t for t in (F(0), F(1), F(5, 2), F(7))) and [Rev(t) for t in (0, 1, 2)] == [32, F(3344, 100), F(3456, 100)] and F(2, 10) * F(-8, 10) == F(-16, 100) and Rev(1) - Rev(0) == F(144, 100) and F(16, 10) - F(32, 100) * 5 == 0 and Rev(5) == 36 == 32 + 8 - 4 and fare(5) == 3 and 16 * F(2, 10) == F(32, 10) and 2 * F(-8, 10) == F(-16, 10) and F(2, 10) / 2 == F(1, 10) and F(8, 10) / 16 == F(1, 20) and F(32, 10) - F(16, 10) - F(8, 10) * F(2, 10) == F(144, 100) and F(152, 10) * F(2, 10) == F(304, 100), says="$$\\begin{aligned} R(t) &= (2 + 0.2t)(16 - 0.8t) = 32 - 1.6t + 3.2t - 0.16t^2 \\\\[4pt] &= 32 + 1.6t - 0.16t^2 \\end{aligned}$$")

    # 1 at sight
    f1c = lambda x: 0.5 * x**6 - x**5 / 5 + x
    a(1, _same_slopes(lambda x: x**7, lambda x: 7 * x**6, xs) and _same_slopes(lambda x: 3 * x**4 - 2 * x + 9, lambda x: 12 * x**3 - 2, xs) and _same_slopes(f1c, lambda x: 3 * x**5 - x**4 + 1, xs) and _same_slopes(lambda x: 6 / x**2, lambda x: -12 / x**3, xs) and _same_slopes(lambda x: 4 * math.sqrt(x), lambda x: 2 / math.sqrt(x), xs) and _same_slopes(lambda x: x**3 - 1 / x**3, lambda x: 3 * x * x + 3 / x**4, xs) and 96 - 16 + 1 == 81 and _all(((f1c(2), "27.6"), (f1c(2.0001), "27.608101"), ((27.608101 - 27.6) / 0.0001, "81.01"))), says="(a) 7x⁶. (b) 12x³ − 2. (c) $$3x^5 - x^4 + 1$$. (d) $$-\\tfrac{12}{x^3}$$. (e) $$\\tfrac{2}{\\sqrt{x}}$$. (f) $$3x^2 + \\tfrac{3}{x^4}$$.")
    # 2 rewrite first
    f2c = lambda x: (x**4 + 3 * x * x - 2) / (x * x)
    f2d = lambda x: math.sqrt(x) * (x - 1)
    a(2, _same_slopes(lambda x: (2 * x - 3) ** 2, lambda x: 8 * x - 12, xs) and _same_slopes(lambda x: x * (x * x + 4), lambda x: 3 * x * x + 4, xs) and _same_slopes(f2c, lambda x: 2 * x + 4 / x**3, xs) and _same_slopes(f2d, lambda x: 1.5 * math.sqrt(x) - 1 / (2 * math.sqrt(x)), xs) and _same_slopes(lambda x: (x + 1) / math.sqrt(x), lambda x: 1 / (2 * math.sqrt(x)) - 1 / (2 * x * math.sqrt(x)), xs) and _same_slopes(lambda x: 1 / (4 * x**3), lambda x: -3 / (4 * x**4), xs) and f2c(2) == 6.5 and _all(((f2c(2.0001), "6.50045"), ((6.50045 - 6.5) / 0.0001, "4.5"), ((f2d(4.0001) - f2d(4)) / 0.0001, "2.75002"))) and 3 - 0.25 == 2.75, says="(a) 8x − 12. (b) 3x² + 4. (c) $$2x + \\tfrac{4}{x^3}$$. (d) $$\\tfrac32\\sqrt{x} - \\tfrac{1}{2\\sqrt{x}}$$. (e) $$\\tfrac{1}{2\\sqrt{x}} - \\tfrac{1}{2x\\sqrt{x}}$$. (f) $$-\\tfrac{3}{4x^4}$$.")
    # 3 a cubic with a hilltop and a valley
    f3 = lambda x: x**3 - 3 * x * x - 9 * x + 7
    d3 = lambda x: 3 * x * x - 6 * x - 9
    a(3, all(d3(x) == 3 * (x - 3) * (x + 1) for x in range(-4, 6)) and _same_slopes(f3, d3, (-2.0, 0.0, 1.0, 3.5)) and (f3(-1), f3(3), f3(1), d3(1)) == (12, -20, -4, -12) and all(-4 - 12 * (x - 1) == -12 * x + 8 for x in range(-3, 4)) and d3(-2) == 15 == d3(4) and (f3(-2), f3(4)) == (5, -13) and min(range(-1, 4), key=d3) == 1 and (12 + -20) / 2 == -4 and _all(((1.001**3, "1.003003"), (3 * 1.001**2, "3.006003"), (f3(1.001), "−4.012000"), ((-4.012 + 4) / 0.001, "−12.00"))), says="(a) Hilltop at (−1, 12), valley at (3, −20). (b) y = −12x + 8. (c) At x = −2 and x = 4. (d) At x = 1, exactly midway, with the slope −12.")
    # 4 which letter
    a(4, _all(((2 * math.pi * 4 * 10, "251.3"), (16 * math.pi, "50.3"), (25.13 / 5.03, "5.0"), (math.pi * 4.1**2 * 10 - math.pi * 4**2 * 10, "25.4"), (math.pi * 8.1, "25.4"), (math.pi * 16 * 0.1, "5.03"))) and 2 * 10 / 4 == 5 and close(4.1**2 - 16, 0.81) and all(close(_slope(lambda r: 6.0 * 2.0 / r**2, r), -2 * (12.0 / r**2) / r, rel=1e-6) for r in (0.5, 3.0)) and all(close(_slope(lambda m, k=k: 2 * math.pi * math.sqrt(m / k), m), 2 * math.pi * math.sqrt(m / k) / (2 * m), rel=1e-6) and close(_slope(lambda kk, m=m: 2 * math.pi * math.sqrt(m / kk), k), -2 * math.pi * math.sqrt(m / k) / (2 * k), rel=1e-6) for m, k in ((0.5, 20.0), (2.0, 150.0))) and all(close(_slope(lambda t, u=u, acc=acc: u * t + 0.5 * acc * t * t, t), u + acc * t, rel=1e-6) for u, acc, t in ((3.0, 2.0, 4.0), (10.0, -1.5, 2.0))), says="(a) $$\\tfrac{dV}{dr} = 2\\pi r h$$ and $$\\tfrac{dV}{dh} = \\pi r^2$$. A millimetre of radius adds 25.1 cubic centimetres and a millimetre of height 5.0, a factor of 5. (b) u + at, then t, then $$\\tfrac12 t^2$$. (c) $$-\\tfrac{2F}{r}$$. (d) $$\\tfrac{T}{2m}$$ and $$-\\tfrac{T}{2k}$$.")
    # 5 find the mistake
    a(5, _all(((((3 * 1.001) ** 2 - 9) / 0.001, "18.01"), ((5 / 1.001**2 - 5) / 0.001, "−9.99"), ((1.001**3 - 1) / 0.001, "3.003"), (3 + 3 * math.pi**2, "32.6"), ((3**1.001 - 3) / 0.001, "3.30"), ((1.001**2 + 3) * 0.001 / 0.001, "4.002"), ((math.sqrt(9 * 1.001) - 3) / 0.001, "1.4996"), (3.003**2 - 9, "0.018009"), (5 / 1.001**2 - 5, "−0.009985"))) and 18 * 1 == 18 and -10 / 1**3 == -10 and 3 - 2 + 3 == 4 and all((F(x) ** 2 + 3) * (F(x) - 1) == F(x) ** 3 - F(x) ** 2 + 3 * F(x) - 3 for x in range(-3, 4)) and _same_slopes(lambda x: math.sqrt(9 * x), lambda x: 3 / (2 * math.sqrt(x)), xs), says="(a) Wrong: 18x. (b) Wrong: $$-\\tfrac{10}{x^3}$$. (c) Wrong: 3x². (d) Wrong, and not a case for the power rule at all. (e) Wrong: 3x² − 2x + 3. (f) Right.")
    # 6 skip pointers
    C6 = lambda b: 1_000_000 / b + b
    C6b = lambda b: 5_000_000 / b + b
    a(6, C6(1000) == 2000 and C6(500) == 2500 == C6(2000) and 2500 / 2000 == 1.25 and _same_slopes(C6, lambda b: 1 - 1_000_000 / b**2, (250.0, 1000.0, 3000.0)) and 1 - 1_000_000 / 250**2 == -15 and _all(((C6(1024), "2000.6"), (math.sqrt(5_000_000), "2236"), (5_000_000 / 2236, "2236"), (C6b(2236), "4472"), ((6000 / 4472 - 1) * 100, "34"), (1_000_000 / 999, "1001.001"), (1_000_000 / 1001, "999.001"), (C6(999), "2000.001"), (C6(1001), "2000.001"))) and C6b(1000) == 6000 and all(C6(b) > 2000 for b in (990, 999, 1001, 1010)), says="(a) $$\\tfrac{dC}{db} = 1 - \\tfrac{n}{b^2}$$; best b = 1,000, cost 2,000. (b) 2,500 each, 25 per cent worse; at the best point the derivative is zero, so small errors in b cost almost nothing. (c) b = 2,236, cost 4,472; b = 1,000 would cost 6,000. (d) Equal in both cases, because the exponents are −1 and 1.")
    # 7 two argon atoms
    eps, sig = 0.0104, 0.340
    U = lambda r: 4 * eps * ((sig / r) ** 12 - (sig / r) ** 6)
    Fo = lambda r: 24 * eps / r * (2 * (sig / r) ** 12 - (sig / r) ** 6)
    dFo = lambda r: -624 * eps * sig**12 * r**-14 + 168 * eps * sig**6 * r**-8
    a(7, all(close(_slope(U, r, 1e-7), -Fo(r), rel=1e-5) and close(_slope(Fo, r, 1e-7), dFo(r), rel=1e-5) for r in (0.33, 0.36, 0.40, 0.45, 0.6)) and 4 * 12 == 48 and 4 * 6 == 24 and 48 * 13 == 624 and 24 * 7 == 168 and F(624, 168) == F(26, 7) and _all(((24 * 0.0104 / 0.340, "0.734"), (2 ** (1 / 6), "1.1225"), (1.1225 * 0.340, "0.382"), ((26 / 7) ** (1 / 6), "1.2445"), (1.2445 * 0.340, "0.423"), (7 / 26, "0.2692"), ((7 / 26) ** 2, "0.0725"), (24 * 0.0104 / 0.423, "0.590"), (2 * 0.0725 - 0.2692, "−0.1242"), (0.590 * -0.1242, "−0.0733"), (0.0733 * 1.602e-10 * 1e12, "12"), ((U(0.4001) - U(0.4)) / 0.0001, "0.0579"), (0.85**12, "0.14224"), (0.85**6, "0.37715"), (0.2496 / 0.40 * (2 * 0.14224 - 0.37715), "−0.0578"))) and close(U(2 ** (1 / 6) * sig), -eps) and close(U(sig), 0, abs_=1e-15) and 24 * 0.0104 == 0.2496 and 0.34 / 0.40 == 0.85 and close(4 * eps * (0.25 - 0.5), -eps) and close(Fo((26 / 7) ** (1 / 6) * sig), min(Fo(0.36 + i / 10000) for i in range(2000)), rel=1e-6), says="(a) $$F(r) = \\tfrac{24\\varepsilon}{r}\\left[2\\left(\\tfrac{\\sigma}{r}\\right)^{12} - \\left(\\tfrac{\\sigma}{r}\\right)^{6}\\right]$$. (b) No: 0.734 electronvolts a nanometre, pushing apart. (c) At $$r_0 = \\sqrt[6]{2}\\,\\sigma = 0.382$$ nanometres, where U = −0.0104 electronvolts. (d) At 0.423 nanometres, with 0.0733 electronvolts a nanometre; a larger force separates the pair.")
    # 8 a furnace seen through a window
    a(8, all(close(_slope(lambda Pw: 3.0 * Pw**0.25, Pw), 3.0 * Pw**0.25 / (4 * Pw), rel=1e-6) for Pw in (0.5, 2.0, 40.0)) and _all(((0.005 * 1500, "7.5"), (0.125 * 1500, "187.5"), (0.5**0.25, "0.8409"), (1500 * 0.8409, "1261"), (1500 - 1261, "239"), (1.01**4, "1.0406"), (0.98**0.25, "0.99496"), (1500 * (1 - 0.99496), "7.56"))) and 15 / 1500 == 0.01 and 2 / 4 == 0.5 and 50 / 4 == 12.5, says="(a) $$\\tfrac{dT}{dP} = \\tfrac{T}{4P}$$; the reading is 7.5 kelvin too low. (b) The rule says 187.5 kelvin too low, and the truth is 239 kelvin. (c) By 4 per cent. (d) The exponent 4 multiplies relative changes by 4 on the way from T to P, and the exponent one quarter divides them by 4 on the way back.")
    # 9 least squares through the origin
    data = ((1, F(3)), (2, F(36, 10)), (4, F(84, 10)))
    S9 = lambda w: sum((y - w * x) ** 2 for x, y in data)
    w9 = F(876, 10) / 42
    a(9, all(S9(w) == F(9252, 100) - F(876, 10) * w + 21 * w * w for w in (F(0), F(1), F(23, 10), F(-2))) and sum(x * y for x, y in data) == F(438, 10) and sum(x * x for x, _ in data) == 21 and F(438, 10) / 21 == w9 and sum(x * (y - w9 * x) for x, y in data) == 0 and (9 + F(1296, 100) + F(7056, 100), 6 + F(144, 10) + F(672, 10)) == (F(9252, 100), F(876, 10)) and _all(((w9, "2.086"), (87.6**2 / 84, "91.354"), (S9(w9), "1.166"), (87.6 * 2.3, "201.48"), (21 * 2.3**2, "111.09"), (S9(F(23, 10)), "2.13"), (F(73, 35), "2.086"))) and w9 == F(73, 35) and [y - w9 * x for x, y in data] == [F(32, 35), F(-20, 35), F(2, 35)] and (2 * F(73, 35), 4 * F(73, 35)) == (F(146, 35), F(292, 35)) and 32 - 2 * 20 + 4 * 2 == 0 and (3 + F(18, 10) + F(21, 10)) / 3 == F(23, 10) and all(S9(w9) < S9(w9 + d) for d in (F(1, 100), F(-1, 100))), says="(a) S(w) = 92.52 − 87.6w + 21w², best w = 2.086, smallest S = 1.166. (b) w = 2.3 with S = 2.13. (c) The data are constants and w is the variable: $$w = \\tfrac{\\sum x_i y_i}{\\sum x_i^2}$$. (d) No. They are best for different measures of the miss, and the noise decides which measure fits.")
    # 10 a camera on a cable
    s10 = lambda t: F(1, 2) * t**3 - F(9, 2) * t * t + 12 * t
    v10 = lambda t: F(3, 2) * t * t - 9 * t + 12
    a(10, all(v10(t) == F(3, 2) * (t - 2) * (t - 4) for t in range(-1, 7)) and _same_slopes(lambda t: float(s10(F(t).limit_denominator(10**6))), lambda t: float(v10(F(t).limit_denominator(10**6))), (0.5, 1.0, 3.0, 4.5), rel=1e-4) and [s10(t) for t in (0, 2, 4, 5)] == [0, 10, 8, 10] and v10(3) == F(-3, 2) and 10 + 2 + 2 == 14 and F(10, 5) == 2 and F(14, 5) == F(28, 10) and s10(1) == 8 and v10(1) == F(9, 2) and _all(((float(s10(F(1001, 1000))), "8.0044970"), ((8.0044970 - 8) / 0.001, "4.497"))) and (F(125, 2), F(225, 2)) == (F(1, 2) * 125, F(9, 2) * 25), says="(a) $$v(t) = 1.5\\,(t - 2)(t - 4)$$; at rest at 2 and at 4 seconds. (b) Between 2 and 4 seconds, with at most 1.5 metres a second, at t = 3. (c) 10 metres beyond the line, after travelling 14 metres. (d) Only as an average velocity. The average speed is 2.8 metres a second.")
    # 11 double zeros
    p11 = lambda x: x**3 - 3 * x + 2
    a(11, all(p11(x) == (x - 1) ** 2 * (x + 2) for x in range(-4, 5)) and p11(1) == 0 and p11(-1) == 4 and 3 * 1 - 3 == 0 and all(x**3 - 3 * al * al * x + 2 * al**3 == (x - al) ** 2 * (x + 2 * al) and al**3 + 3 * al * al * (x - al) == 3 * al * al * x - 2 * al**3 for al in (F(1), F(-2), F(3, 2)) for x in (F(0), F(5), F(-7, 3))) and all(3 * (-2 * al) ** 2 == 4 * 3 * al * al for al in (1, -2, 5)) and 3 * -2 - 2 == -8 == (-2) ** 3, says="(a) The quotient at r is h · q(r + h), which goes to 0. (b) p = (x − r)g with $$g(r) = p'(r) = 0$$, so g has the factor x − r as well. (c) Yes, at 1: (x − 1)²(x + 2). (d) The point (−2a, −8a³).")
    # 12 coefficients from derivatives
    p12 = lambda x: 2 - 5 * x + 4 * x * x + x**3
    a(12, _same_slopes(p12, lambda x: -5 + 8 * x + 3 * x * x, (-1.0, 0.0, 1.0, 2.5)) and _same_slopes(lambda x: -5 + 8 * x + 3 * x * x, lambda x: 8 + 6 * x, (-1.0, 0.0, 1.0, 2.5)) and (p12(0), -5, 8 / 2, 6 / 6) == (2, -5, 4, 1) and (p12(1), -5 + 8 + 3, 8 + 6) == (2, 6, 14) and all(p12(x) == 2 + 6 * (x - 1) + 7 * (x - 1) ** 2 + (x - 1) ** 3 for x in (F(-3), F(0), F(11, 10), F(4))) and p12(F(11, 10)) == F(2671, 1000) and close(2 + 0.6, 2.6) and close(2.6 + 0.07, 2.67) and (5 * 1.1, 4 * 1.21) == (5.5, 4.84) and rounds_to(1.1**3, "1.331"), says="(a) 2, −5, 8 and 6; the coefficient of xᵏ is the k-th derivative at 0 divided by k!. (b) p(x) = 2 + 6(x − 1) + 7(x − 1)² + (x − 1)³. (c) 2.6, then 2.67, against the exact 2.671. (d) Its terms get smaller one after the other near 1, so it can be cut off where the accuracy is enough.")
    # 13 the godwit with a fixed cost
    F13 = lambda v: 0.0032 * v**4 - 3 * v - 162
    E13 = lambda v: 81 / v**2 + 0.0016 * v * v + 3 / v
    dE13 = lambda v: -162 / v**3 + 0.0032 * v - 3 / v**2
    a(13, _same_slopes(E13, dE13, (8.0, 12.0, 16.0, 19.0)) and all(close(dE13(v) * v**3, F13(v)) for v in (9.0, 16.0, 20.0)) and _all(((3 / 0.0128, "234.4"), (234.4 ** (1 / 3), "6.17"), (F13(15), "−45.0"), (F13(16), "−0.28"), (F13(17), "54.3"), (F13(16.1), "4.71"), (F13(16.05), "2.20"), (11_000_000 / (16 * 86_400), "7.96"), (11_000_000 / (15 * 86_400), "8.49"), (81 / 256, "0.316"), (0.0016 * 256, "0.410"), (3 / 16, "0.188"), (0.316 + 0.410 + 0.188, "0.914"), (E13(15), "0.920"), (-162 / 4096, "−0.03955"), (0.0032 * 16, "0.05120"), (-3 / 256, "−0.01172"), (-0.03955 + 0.05120 - 0.01172, "−0.00007"))) and F13(16.0) < 0 < F13(16.05) and all(F13(v) < 0 for v in (0.5, 3.0, 6.17, 12.0)) and close(0.36 + 0.36 + 0.20, 0.92), says="(a) No, it stays at 11.40 metres a second. (b) $$E(v) = \\tfrac{81}{v^2} + 0.0016v^2 + \\tfrac3v$$ and $$E'(v) = -\\tfrac{162}{v^3} + 0.0032v - \\tfrac{3}{v^2}$$. (c) F falls until 6.17 and rises after it, starting from −162, so it has one positive zero: v = 16.0. (d) From 15 to 16.0 metres a second, and from 8.49 to 7.96 days. A cost for each second is spread over more metres at a higher speed.")

    # the paper
    err = lambda h: 4 * h * h - 6 * h + 4
    a("paper, one knob", all(err(h) == 4 * (h - F(3, 4)) ** 2 + F(7, 4) for h in (F(0), F(1), F(-5, 3))) and err(F(3, 4)) == F(7, 4) and 4 * 0.5625 - 4.5 + 4 == 1.75 and 0.75**2 == 0.5625 and err(0) == 4 and all(close(_slope(err, h), 8 * h - 6, rel=1e-6, abs_=1e-8) for h in (-1.0, 0.75, 2.0)), says="The best predictor with one knob guesses three quarters of the last number, and its mean square error is 4 · 0.5625 − 4.5 + 4 = 1.75.")
    err2 = lambda h1, h2: 4 * h1 * h1 + 4 * h2 * h2 - 6 * h1 - 3 * h2 + 6 * h1 * h2 + 4
    h1, h2 = F(15, 14), (3 - 6 * F(15, 14)) / 8
    a("paper, two knobs", 8 * h1 + 6 * h2 == 6 and 6 * h1 + 8 * h2 == 3 and 4 * 6 - 3 * 3 == 15 and 4 * 8 - 3 * 6 == 14 and 4 * 6 - 3 * 8 == 0 and _all(((h1, "1.071"), (h2, "−0.429"), (err2(h1, h2), "1.429"))) and all(err2(h1, h2) < err2(h1 + d, h2 + e) for d, e in ((F(1, 50), 0), (0, F(1, 50)), (F(-1, 50), F(1, 50)), (F(1, 50), F(1, 50)))), says="$$h_1 = \\tfrac{15}{14} = 1.071 \\qquad h_2 = \\tfrac{3 - 6h_1}{8} = -0.429$$")
    sigl = [F(v) for v in (3, -1, 4, 1, -5, 9, 2, -6, 5, 3, -5, 8)]
    n = len(sigl)
    phi = lambda j: sum(sigl[m] * sigl[(m - j) % n] for m in range(n)) / n
    mse = lambda g1, g2: sum((sigl[m] - g1 * sigl[(m - 1) % n] - g2 * sigl[(m - 2) % n]) ** 2 for m in range(n)) / n
    a("paper, equation (1) rebuilt on a signal", all(mse(g1, g2) == phi(0) * g1 * g1 + phi(0) * g2 * g2 - 2 * phi(1) * g1 - 2 * phi(2) * g2 + 2 * phi(1) * g1 * g2 + phi(0) for g1, g2 in ((F(0), F(0)), (F(3, 4), F(0)), (F(1), F(-1, 2)), (F(-2, 3), F(5, 7)))) and any(mse(g1, g2) != phi(0) * g1 * g1 + phi(0) * g1 * g1 - 2 * phi(1) * g1 - 2 * phi(2) * g2 + 2 * phi(1) * g1 * g2 + phi(0) for g1, g2 in ((F(1), F(-1, 2)), (F(-2, 3), F(5, 7)))), says="$$\\varepsilon(m) = f(m) - h_1\\,f(m-1) - h_2\\,f(m-2)$$")
    slope1 = lambda h: 8 * h - 6
    a("paper, the search", all(close(h - 0.75, (1 + 8 * k) ** (i + 1) * (0 - 0.75)) for k in (-0.05, -0.125, -0.2, -0.3) for i, h in enumerate(_descent(k, 6, slope1))) and _all(zip(_descent(-0.05, 4, slope1), ("0.3", "0.48", "0.588", "0.653"))) and _all(zip(_descent(-0.2, 4, slope1), ("1.2", "0.48", "0.912", "0.653"))) and _all(zip(_descent(-0.3, 4, slope1), ("1.8", "−0.72", "2.808", "−2.131"))) and all(close(h, 0.75) for h in _descent(-0.125, 4, slope1)) and -1 / 4 == -0.25 and -1 / (2 * 4) == -0.125 and all(abs(1 + 8 * k) < 1 for k in (-0.249, -0.2, -0.001)) and all(abs(1 + 8 * k) >= 1 for k in (-0.25, -0.3, 0.01)), says="| −0.3 | −1.4 | 1.8, −0.72, 2.808, −2.131 |")
    g = lambda u1, u2: (8 * u1 + 6 * u2 - 6, 8 * u2 + 6 * u1 - 3)
    a("code, the sum and the difference", all(sum(g(u1, u2)) == 14 * (u1 + u2) - 9 and g(u1, u2)[0] - g(u1, u2)[1] == 2 * (u1 - u2) - 3 for u1, u2 in ((F(0), F(0)), (F(1), F(-2)), (F(7, 3), F(1, 5)))) and (F(9, 14) + F(3, 2)) / 2 == h1 and (F(9, 14) - F(3, 2)) / 2 == h2 and [(1 + 14 * k, 1 + 2 * k) for k in (F(-2, 100), F(-1, 10), F(-14, 100), F(-15, 100))] == [(F(72, 100), F(96, 100)), (F(-4, 10), F(8, 10)), (F(-96, 100), F(72, 100)), (F(-11, 10), F(7, 10))] and rounds_to(-1 / 7, "−0.143") and rounds_to(0.96**160, "0.0015") and -(1 + 14 * F(-1, 8)) == 1 + 2 * F(-1, 8) == F(3, 4), says="| −0.14 | −0.96 | 0.72 |")


# ----- 9.4 products and quotients -----


def _second(f, x, h=1e-3):
    """The second derivative of f at x, from three values."""
    return (f(x + h) - 2 * f(x) + f(x - h)) / (h * h)


def _landing(a):
    """Speed, runway ahead and countdown of the airliner t seconds after touchdown."""
    v = lambda t: 60 - a * t
    g = lambda t: 1500 - 60 * t + a * t * t / 2
    return v, g, lambda t: g(t) / v(t)


def _lack(P, R, alpha):
    """Van Rijsbergen's E."""
    return 1 - 1 / (alpha / P + (1 - alpha) / R)


def _f_beta(P, R, beta):
    return (beta * beta + 1) * P * R / (beta * beta * P + R)


@page(S + "products-and-quotients/")
def _(a):
    brakings = (1.0, 1.2, 1.5)
    first = [((1500 - 60 + b / 2) / (60 - b), shown, lost) for b, shown, lost in zip(brakings, ("24.415", "24.500", "24.628"), ("−0.585", "−0.500", "−0.372"))]
    a("opening, one second later", all(rounds_to(T, shown) and rounds_to(float(shown) - 25, lost) for T, shown, lost in first) and close(1500 - 60 + 0.5, 1440.5) and close(1500 - 60 + 0.6, 1440.6) and close(1500 - 60 + 0.75, 1440.75), says="| 1.0 | 59.0 | 1,440.5 | 24.415 | −0.585 |")
    a("opening, how the landings end", 3600 / (2 * 1.0) == 1800 > 1500 and close(3600 / (2 * 1.2), 1500) and 3600 / (2 * 1.5) == 1200 == 1500 - 300 and rounds_to(math.sqrt(3600 - 2 * 1.0 * 1500), "24.5") and rounds_to(24.5 * 3.6, "88") and 60 * 3.6 == 216 and 1500 / 60 == 25, says="| 1.0 | leaves the end of the runway at 24.5 m/s, which is 88 km/h |")
    a("opening, the quotient of the rates", close(-60 / -1.2, 50) and close(60 / 1.2, 50), says="The quotient of the rates is 50.")
    pieces = lambda h: (((2 + h) ** 2 + 1 - 5) * 4, 5 * 3 * h, ((2 + h) ** 2 + 1 - 5) * 3 * h)
    a("step 1, the rectangle in numbers", pieces(F(1, 10)) == (F(164, 100), F(15, 10), F(123, 1000)) and sum(pieces(F(1, 10))) * 10 == F(3263, 100) and pieces(F(1, 100)) == (F(1604, 10000), F(15, 100), F(1203, 1000000)) and sum(pieces(F(1, 100))) * 100 == F(311603, 10000) and 4 * 4 + 5 * 3 == 31 and _all(((0.123 / 0.1, "1.23"), (0.001203 / 0.01, "0.12"))), says="| 0.01 | 0.1604 | 0.15 | 0.001203 | 31.1603 |")
    xs = (-1.5, 0.4, 1.0, 2.0, 3.7)
    a("step 1, a formula for every x", all(2 * x * (3 * x - 2) + (x * x + 1) * 3 == 9 * x * x - 4 * x + 3 and (x * x + 1) * (3 * x - 2) == 3 * x**3 - 2 * x * x + 3 * x - 2 for x in range(-4, 5)) and _same_slopes(lambda x: (x * x + 1) * (3 * x - 2), lambda x: 9 * x * x - 4 * x + 3, xs) and 36 - 8 + 3 == 31 and all(2 * x * x**3 + x * x * 3 * x * x == 5 * x**4 for x in range(-3, 4)), says="$$\\bigl((x^2 + 1)(3x - 2)\\bigr)' = 2x\\,(3x - 2) + (x^2 + 1) \\cdot 3 = 9x^2 - 4x + 3$$")
    a("step 1, the publisher", 20000 * 12 == 240000 and 23000 * 11 == 253000 and 3000 * 12 - 1 * 20000 - 1 * 3000 == 253000 - 240000 == 13000 and 3000 / 20000 == 0.15 and 0.08 < 1 / 12 < 0.085, says="| the lower price on the new copies | −1 · 3,000 | −3,000 |")
    a("step 2, the wage bill", 5 * 40000 + 250 * 1200 == 500000 and 250 * 40000 == 10_000_000 and 5 / 250 == 0.02 and 1200 / 40000 == 0.03 and 500000 / 10_000_000 == 0.05, says="That is 5 per cent of 10 million: 2 plus 3.")
    u3, v3, w3 = (lambda x: x * x + 1), (lambda x: 3 * x - 2), (lambda x: x**3 + x)
    a("step 2, three factors", _same_slopes(lambda x: u3(x) * v3(x) * w3(x), lambda x: 2 * x * v3(x) * w3(x) + u3(x) * 3 * w3(x) + u3(x) * v3(x) * (3 * x * x + 1), xs) and 2 * 12 == 24 and 3 * 12 == 36, says="$$(uvw)' = (uv)'\\,w + (uv)\\,w' = u'vw + u\\,v'w + uv\\,w'$$")
    rec = lambda x: 1 / (x * x + 1)
    a("step 3, the reciprocal", _same_slopes(rec, lambda x: -2 * x / (x * x + 1) ** 2, xs) and -2 / 4 == -0.5 and rounds_to((rec(1.001) - rec(1)) / 0.001, "−0.49975") and rounds_to(1 / 51, "0.0196") and rounds_to((1 / 51 - 1 / 50) / (1 / 50) * 100, "−1.96") and _same_slopes(lambda v: 90 / v, lambda v: -90 / (v * v), (60.0, 90.0, 130.0)), says="A difference quotient with the step 0.001 gives −0.49975.")
    q = lambda x: (3 * x + 1) / (x * x + 2)
    a("step 4, a quotient", _same_slopes(q, lambda x: (-3 * x * x - 2 * x + 6) / (x * x + 2) ** 2, xs) and all(3 * (x * x + 2) - (3 * x + 1) * 2 * x == -3 * x * x - 2 * x + 6 for x in range(-4, 5)) and _all(((1 / 9, "0.1111"), (q(1.001) - q(0.999), "0.00022222"), (0.00022222 / 0.002, "0.1111"))), says="The values q(0.999) and q(1.001) differ by 0.00022222, and divided by 0.002 that is 0.1111.")
    quads = ((F(7), F(3), F(2), F(5)), (F(480), F(24), F(30), F(1)), (F(-2, 3), F(5, 4), F(1, 7), F(-3)))
    a("step 4, the second reading", all((dv / v) * (du / dv - u / v) == (du * v - u * dv) / (v * v) and (du * v - u * dv) / (v * v) / (u / v) == du / u - dv / v for u, v, du, dv in quads), says="$$\\left(\\frac{u}{v}\\right)' = \\frac{v'}{v}\\left(\\frac{u'}{v'} - \\frac{u}{v}\\right)$$")
    rates = [(-1 + 1500 * b / 3600, shown, back) for b, shown, back in zip(brakings, ("−0.583", "−0.500", "−0.375"), ("0.417", "0.500", "0.625"))]
    stops = all(((v * v / (2 * b) <= g) == (-1 + g * b / (v * v) >= -0.5)) for b in (0.5, 1.0, 1.3, 2.0) for v in (20.0, 45.0, 60.0) for g in (300.0, 800.0, 1500.0, 2600.0))
    a("step 4, the landing", all(rounds_to(r, shown) and rounds_to(r + 1, back) for r, shown, back in rates) and all(close(_slope(_landing(b)[2], 0.0), -1 + 1500 * b / 3600, rel=1e-5) for b in brakings) and stops and 60 / 1500 == 0.04 and close(1.2 / 60, 0.02) and close((0.04 - 0.02) * 25, 0.5), says="| 1.0 | −1 + 0.417 = −0.583 |")
    tablet = lambda t: 20 * t / (t * t + 4)
    lane = lambda v: v / (5 + v + 0.08 * v * v)
    a("step 5, the tablet and the lane", _same_slopes(tablet, lambda t: 20 * (4 - t * t) / (t * t + 4) ** 2, (0.5, 1.0, 2.0, 4.0, 7.0), rel=1e-5) and tablet(2) == 5 and 1 / 2 == 4 / 8 and _same_slopes(lane, lambda v: (5 - 0.08 * v * v) / (5 + v + 0.08 * v * v) ** 2, (2.0, 7.906, 15.0, 30.0), rel=1e-4) and rounds_to(math.sqrt(5 / 0.08), "7.906") and rounds_to(7.906 * 3.6, "28") and all(lane(math.sqrt(62.5)) >= lane(v) for v in (2.0, 5.0, 7.5, 8.3, 12.0, 30.0)), says="The flow is largest where 0.08 v² = 5, at v = 7.906 metres a second, which is 28 kilometres an hour.")
    bird = lambda v: 81 / v + 0.0016 * v**3
    a("step 5, the line from the origin", close(bird(15), 10.8) and close(10.8 / 15, 0.72) and close(-81 / 225, -0.36) and close(0.0048 * 225, 1.08) and close(-0.36 + 1.08, 0.72) and all(bird(v) / v >= 0.72 - 1e-12 for v in (5.0, 8.0, 11.4, 14.0, 15.0, 16.0, 20.0)) and _same_slopes(lambda x: bird(x) / x, lambda x: ((-81 / (x * x) + 0.0048 * x * x) - bird(x) / x) / x, (6.0, 11.4, 15.0, 19.0)), says="there P is 10.8 watts, the line from the origin has the slope 10.8 ÷ 15 = 0.72")
    pos = (0.5, 1.0, 2.5, 7.0)
    a("step 6, the cheaper roads", _same_slopes(lambda x: (x * x + 2) / x, lambda x: 1 - 2 / (x * x), pos) and _same_slopes(lambda x: (3 * x - 2) * (x + 4), lambda x: 6 * x + 10, pos) and _same_slopes(lambda x: 7 / (x * x + 1), lambda x: -14 * x / (x * x + 1) ** 2, pos) and _same_slopes(lambda x: (2 * x + 1) / (x - 3), lambda x: -7 / (x - 3) ** 2, pos) and _same_slopes(lambda x: x * math.sqrt(x), lambda x: 1.5 * math.sqrt(x), pos) and all(2 * (x - 3) + 7 == 2 * x + 1 and (3 * x - 2) * (x + 4) == 3 * x * x + 10 * x - 8 for x in range(-5, 6)), says="| $$\\tfrac{2x + 1}{x - 3}$$ | $$2 + \\tfrac{7}{x - 3}$$ | $$-\\tfrac{7}{(x - 3)^2}$$ |")
    a("step 7, a bracket to a power and a silent rule", _same_slopes(lambda x: (x * x + 1) ** 2, lambda x: 2 * (x * x + 1) * 2 * x, xs) and _same_slopes(lambda x: (x * x + 1) ** 3, lambda x: 3 * (x * x + 1) ** 2 * 2 * x, xs) and all(close((h * abs(h) - 0) / h, abs(h)) for h in (0.1, -0.1, 1e-4, -1e-4)), says="$$(u^n)' = n\\,u^{n-1} \\cdot u'$$")
    steps = ((F(5), F(4), F(41, 100), F(3, 10)), (F(480), F(24), F(30), F(1)), (F(1), F(1), F(8, 10), F(6, 10)), (F(-3), F(2, 7), F(1, 2), F(-1, 9)))
    exact = all((u + du) * (v + dv) - u * v == du * v + u * dv + du * dv and 1 / (v + dv) - 1 / v == -dv / (v * (v + dv)) and (u + du) / (v + dv) - u / v == (du * v - u * dv) / (v * (v + dv)) for u, v, du, dv in steps)
    a("derivation, the rules before the limit", exact, says="All three are exact, and each is one line of algebra.")
    a("derivation, whole exponents of a bracket", all(_same_slopes(lambda x, n=n: (x * x + 1) ** n, lambda x, n=n: n * (x * x + 1) ** (n - 1) * 2 * x, xs) for n in (-3, -2, -1, 1, 2, 3, 4)), says="$$(u^n)' = n\\,u^{n-1}\\,u'$$")
    wire = lambda x: 96 * x / (2 * x + 1) ** 2
    a("example 1, the power", _same_slopes(wire, lambda x: 96 * (1 - 2 * x) / (2 * x + 1) ** 3, (0.1, 0.25, 0.5, 1.0, 2.0)) and wire(0.5) == 12 and 6 * 0.5 == 3 and all(close((12 / (6 * x + 3)) ** 2 * 6 * x, wire(x)) for x in (0.2, 0.5, 1.3)) and _all(((-96 / 27, "−3.556"), (wire(0.999), "10.670222"), (wire(1.001), "10.663111"), ((10.663111 - 10.670222) / 0.002, "−3.556"))), says="The values are P(0.999) = 10.670222 and P(1.001) = 10.663111.")
    share = lambda x: 2 * x / (2 * x + 1)
    heat = lambda x: 96 / (2 * x + 1) ** 2
    rows = ((0.25, "10.67", "0.33", "42.7"), (0.5, "12.00", "0.50", "24.0"), (1, "10.67", "0.67", "10.7"), (2, "7.68", "0.80", "3.8"))
    a("example 1, the share and the watts on each metre", _same_slopes(share, lambda x: 2 / (2 * x + 1) ** 2, (0.1, 0.5, 1.0, 2.0)) and _same_slopes(heat, lambda x: -384 / (2 * x + 1) ** 3, (0.1, 0.5, 1.0, 2.0)) and all(rounds_to(wire(x), p) and rounds_to(share(x), s) and rounds_to(heat(x), w) and close(heat(x), wire(x) / x) for x, p, s, w in rows), says="| 0.25 | 10.67 | 0.33 | 42.7 |")
    a("example 1, the widest bow and the level top", close(96 / 20, 4.8) and _all(((math.sqrt(4.8), "2.1909"), ((2.1909 - 1) / 2, "0.595"), (wire(0.4), "11.85"), (wire(0.6), "11.90"), (heat(0.4), "29.6"), (heat(0.6), "19.8"))) and 0.32 < (29.6 - 19.8) / 29.6 < 0.34 and (12 - 11.85) / 12 < 0.013 and close(heat(0.595), 20, rel=1e-3), says="$$\\frac{96}{(2x + 1)^2} = 20 \\qquad (2x + 1)^2 = 4.8 \\qquad 2x + 1 = 2.1909 \\qquad x = 0.595$$")
    a("example 1, the rule behind it", all(_same_slopes(lambda R, r=r: 144 * R / (R + r) ** 2, lambda R, r=r: 144 * (r - R) / (R + r) ** 3, (0.5, r, 2 * r, 9.0)) for r in (1.0, 3.0, 4.5)), says="$$\\tfrac{144\\,(r - R)}{(R + r)^3}$$")
    conc = lambda t: 12000 / (600 - 30 * t)
    a("example 2, a product that stands still", 20 * 600 == 12000 and 20 * 30 / 600 == 1 and 30 / 600 == 0.05 and 12000 / 50 == 240 and 240 * 30 / 50 == 144 and _all(((12000 / 870, "13.793"), (870 * 30 / 13.793, "1892"), (1892 / 60, "31.5"), (0.5 / 13.793 * 100, "3.6"))), says="$$c' = \\frac{870 \\cdot 30}{13.793} = 1{,}892 \\text{ grams a litre in each hour}$$")
    a("example 2, the square and the loss", _same_slopes(conc, lambda t: 360000 / (600 - 30 * t) ** 2, (0.0, 10.0, 18.0, 19.5), rel=1e-4) and 360000 / 600**2 == 1 and 360000 / 50**2 == 144 and _all(((360000 / 13.793**2, "1892"), (600 / 13.793, "43.5"), (43.5**2, "1892"), ((600 - 13.793) / 30, "19.54"))) and all(close(360000 / (12000 / c) ** 2, c * c / 400) for c in (20.0, 240.0, 870.0)) and 120 * 50 + 240 * (-30) == -1200 and conc(1) - 20 < 1.1 and 870 - 12000 / (13.793 + 0.5) > 30, says="&= 6{,}000 - 7{,}200 = -1{,}200 \\text{ grams an hour} \\end{aligned}$$")
    miss = lambda p, b: (p - b) - (p - b) / (1 + b)
    a("example 3, per cents that do not subtract", close(1.8 / 1.6, 1.125) and close(20 / 1.6, 12.5) and all(miss(p, b) == (p - b) * b / (1 + b) for p, b in ((F(8, 10), F(6, 10)), (F(4, 100), F(3, 100)), (F(1, 3), F(1, 7)))) and miss(F(8, 10), F(6, 10)) == F(75, 1000) and rounds_to(0.01 / 1.03, "0.0097") and close(1.2 * 0.8, 0.96) and close(0.2 * 0.2, 0.04), says="$$\\frac{1.8}{1.6} = 1.125$$")

    # 1 products
    r = math.sqrt
    a(1, _same_slopes(lambda x: (x * x + 1) * (x**3 - 2), lambda x: 5 * x**4 + 3 * x * x - 4 * x, pos) and _same_slopes(lambda x: (3 * x - 4) * (2 * x + 5), lambda x: 12 * x + 7, pos) and _same_slopes(lambda x: x * x * r(x), lambda x: 2.5 * x * r(x), pos) and _same_slopes(lambda x: (x + 1 / x) * (x - 1 / x), lambda x: 2 * x + 2 / x**3, pos) and _same_slopes(lambda t: (2 * t - 1) * (t * t + t + 1), lambda t: 6 * t * t + 2 * t + 1, pos) and _same_slopes(lambda x: x * (x - 1) * (x - 2), lambda x: 3 * x * x - 6 * x + 2, pos) and all((3 * x - 4) * (2 * x + 5) == 6 * x * x + 7 * x - 20 and (2 * x - 1) * (x * x + x + 1) == 2 * x**3 + x * x + x - 1 for x in range(-4, 5)) and _all((((1.001**2 + 1) * (1.001**3 - 2), "−1.995989"), ((-1.995989 + 2) / 0.001, "4.011"))) and 5 + 3 - 4 == 4 and 3 - 6 + 2 == -1, says="(a) $$5x^4 + 3x^2 - 4x$$. (b) 12x + 7. (c) $$\\tfrac52\\,x^{3/2}$$. (d) $$2x + \\tfrac{2}{x^3}$$. (e) 6t² + 2t + 1. (f) 3x² − 6x + 2.")
    # 2 quotients
    a(2, _same_slopes(lambda x: x / (x + 1), lambda x: 1 / (x + 1) ** 2, pos) and _same_slopes(lambda x: (2 * x - 1) / (x * x + 3), lambda x: (-2 * x * x + 2 * x + 6) / (x * x + 3) ** 2, pos) and _same_slopes(lambda x: 5 / (4 - x), lambda x: 5 / (4 - x) ** 2, (0.5, 1.0, 2.5, 7.0)) and _same_slopes(lambda x: x * x / (x - 2), lambda x: x * (x - 4) / (x - 2) ** 2, (0.5, 1.0, 2.5, 7.0)) and _same_slopes(lambda t: (t * t - 1) / (t * t + 1), lambda t: 4 * t / (t * t + 1) ** 2, pos) and _same_slopes(lambda x: r(x) / (x + 1), lambda x: (1 - x) / (2 * r(x) * (x + 1) ** 2), pos) and 6 / 16 == 0.375 and _all((((2.002 - 1) / (1.001**2 + 3), "0.250375"), ((0.250375 - 0.25) / 0.001, "0.375"))), says="(a) $$\\tfrac{1}{(x + 1)^2}$$. (b) $$\\tfrac{-2x^2 + 2x + 6}{(x^2 + 3)^2}$$. (c) $$\\tfrac{5}{(4 - x)^2}$$. (d) $$\\tfrac{x\\,(x - 4)}{(x - 2)^2}$$. (e) $$\\tfrac{4t}{(t^2 + 1)^2}$$. (f) $$\\tfrac{1 - x}{2\\sqrt{x}\\,(x + 1)^2}$$.")
    # 3 the shortest road
    a(3, _same_slopes(lambda x: (x**3 - 4 * x) / (x * x), lambda x: 1 + 4 / (x * x), pos) and _same_slopes(lambda x: (x + 2) ** 2, lambda x: 2 * x + 4, pos) and _same_slopes(lambda x: (4 * x + 3) / (2 * x - 1), lambda x: -10 / (2 * x - 1) ** 2, (1.0, 2.5, 7.0, -1.0)) and _same_slopes(lambda x: 3 / x**4, lambda x: -12 / x**5, pos) and _same_slopes(lambda x: (x * x - 9) / (x - 3), lambda x: 1.0, (0.5, 1.0, 2.5, 7.0)) and _same_slopes(lambda x: (x - 1) * (x + 1) * (x * x + 1), lambda x: 4 * x**3, pos) and all(2 * (2 * x - 1) + 5 == 4 * x + 3 and 4 * (2 * x - 1) - (4 * x + 3) * 2 == -10 for x in range(-4, 5)), says="(a) $$1 + \\tfrac{4}{x^2}$$. (b) 2x + 4. (c) $$-\\tfrac{10}{(2x - 1)^2}$$. (d) $$-\\tfrac{12}{x^5}$$. (e) 1, for x not 3. (f) 4x³.")
    # 4 a hill below a valley
    f4 = lambda x: (x * x + 3) / (x - 1)
    d4 = lambda x: (x - 3) * (x + 1) / (x - 1) ** 2
    a(4, _same_slopes(f4, d4, (-3.0, -1.0, 0.0, 2.0, 3.0, 5.0)) and d4(-1) == 0 == d4(3) and d4(-2) > 0 > d4(0) and d4(2) < 0 < d4(4) and f4(-1) == -2 and f4(3) == 6 and f4(0) == -3 and f4(2) == 7 and d4(0) == -3 == d4(2) and all((x + 1) * (x - 1) + 4 == x * x + 3 and 2 * x * (x - 1) - (x * x + 3) == (x - 3) * (x + 1) for x in range(-5, 6)) and _same_slopes(f4, lambda x: 1 - 4 / (x - 1) ** 2, (-3.0, 0.0, 2.0, 5.0)), says="(a) $$f'(x) = \\tfrac{(x - 3)(x + 1)}{(x - 1)^2}$$, level at −1 and 3. (b) A hilltop at −1, a valley at 3. (c) f(−1) = −2 and f(3) = 6: the valley is higher, because the two lie on different branches. (d) f(0) = −3 and f(2) = 7. The sign of the derivative says nothing across a place where the function does not exist.")
    # 5 six derivatives handed in
    a(5, _same_slopes(lambda x: x * x * (x + 3), lambda x: 3 * x * x + 6 * x, pos) and _same_slopes(lambda x: x / (x * x + 1), lambda x: (1 - x * x) / (x * x + 1) ** 2, pos) and _same_slopes(lambda x: 1 / (x * x + 4), lambda x: -2 * x / (x * x + 4) ** 2, pos) and _same_slopes(lambda x: (2 * x + 1) * (x - 5), lambda x: 4 * x - 9, pos) and _same_slopes(lambda x: (x + 1) / (x - 1), lambda x: -2 / (x - 1) ** 2, (0.5, 2.0, 3.0, 7.0)) and _same_slopes(lambda x: 3 * x * x / (x + 2), lambda x: (3 * x * x + 12 * x) / (x + 2) ** 2, pos) and _all(((1.001**2 * 4.001, "4.009006"), ((4.009006 - 4) / 0.001, "9"), (4.001 / 2.001, "1.999500"), ((1.9995 - 2) / 0.001, "−0.5"), (3 * 1.001**2 / 3.001, "1.001667"), ((1.001667 - 1) / 0.001, "1.667"), (15 / 9, "1.667"))) and -2 / (2 - 1) == -2 / (2 - 1) ** 2 and -2 / 4 == -0.5, says="Only (d) is right. (a) $$3x^2 + 6x$$. (b) $$\\tfrac{1 - x^2}{(x^2 + 1)^2}$$. (c) $$-\\tfrac{2x}{(x^2 + 4)^2}$$. (e) $$-\\tfrac{2}{(x - 1)^2}$$. (f) $$\\tfrac{3x^2 + 12x}{(x + 2)^2}$$.")
    # 6 a steel tank and its diesel
    a(6, 2.0 * 1.5 * 1.0 == 3.0 and close(3 * 12e-6, 36e-6) and close(30 * 0.000036, 0.00108) and close(0.00108 * 3000, 3.24) and close(1 + 30 * 0.000012, 1.00036) and _all(((1.00036**3, "1.00108039"), (0.00108039 * 3000, "3.2412"), (3.2412 - 3.24, "0.0012"), (72 - 3.24, "69"), (0.0008 / 0.000036, "22"))) and close(30 * 0.0008, 0.024) and close(0.024 * 3000, 72) and close(2.0 * 0.00036, 0.00072) and close(0.00072 * 1.5 * 1000, 1.08) and close(3 * 1.08, 3.24), says="(a) $$\\tfrac{V'}{V} = \\tfrac{L'}{L} + \\tfrac{W'}{W} + \\tfrac{H'}{H}$$, which is 36 millionths for each degree. (b) 3.24 litres. (c) The exact factor is 1.00108039, and the rule misses by about a millilitre. (d) The diesel grows by 72 litres and the tank by 3.24, so about 69 litres overflow.")
    # 7 ladybirds and aphids
    eat = lambda n: 60 * n / (n + 200)
    a(7, _same_slopes(eat, lambda n: 12000 / (n + 200) ** 2, (50.0, 100.0, 200.0, 800.0)) and [eat(n) for n in (100, 200, 800)] == [20, 30, 48] and _all(((12000 / 300**2, "0.133"), (12000 / 400**2, "0.075"), (12000 / 1000**2, "0.012"))) and close(eat(100) / 100, 0.20) and close(eat(800) / 800, 0.06) and _same_slopes(lambda n: eat(n) / n, lambda n: -60 / (n + 200) ** 2, (50.0, 100.0, 800.0)) and all(close(12000 / (n + 200) ** 2 - 60 / (n + 200), -60 * n / (n + 200) ** 2) for n in (30.0, 100.0, 650.0)) and [round(0.1 * n - eat(n), 9) for n in (100, 400, 800)] == [-10, 0, 32] and all((0.1 * n - eat(n) < 0) == (n < 400) for n in (50, 399, 401, 2000)) and 75 < 1 / 0.012 < 90, says="(a) $$f'(N) = \\tfrac{12{,}000}{(N + 200)^2}$$: 0.133, 0.075 and 0.012. (b) $$r = \\tfrac{60}{N + 200}$$ and $$r' = -\\tfrac{60}{(N + 200)^2}$$: the risk of each aphid falls as the colony grows. (c) $$f' - \\tfrac{f}{N} = -\\tfrac{60N}{(N + 200)^2}$$, negative. (d) The colony shrinks below 400 aphids and grows above.")
    # 8 a transformer and a motorway
    eta = lambda x: x / (x + 0.18 + 0.000288 * x * x)
    a(8, _same_slopes(eta, lambda x: (0.18 - 0.000288 * x * x) / (x + 0.18 + 0.000288 * x * x) ** 2, (5.0, 12.5, 25.0, 50.0), rel=1e-4) and close(0.18 / 0.000288, 625) and close(0.000288 * 625, 0.18) and close(2 * 0.000288, 0.000576) and _all(((25 / 25.36, "0.9858"), (eta(5), "0.9639"), (5 / 5.1872, "0.9639"), (eta(12.5), "0.9823"), (eta(50), "0.9823"), ((1 - eta(5)) * 100, "3.6"), ((1 - eta(25)) * 100, "1.4"))) and close(0.000288 * 25, 0.0072) and close(0.18 / 0.0072, 25) and close(0.18 + 0.0072, 0.1872) and close(0.000288 * 12.5**2, 0.045) and close(0.000288 * 2500, 0.72) and close(0.225 / 12.5, 0.018) and close(0.9 / 50, 0.018) and close(0.08 * 62.5, 5) and all(eta(25) > eta(x) for x in (5, 12.5, 24, 26, 50)) and all(close(_slope(lambda x, c=c, b=b: x / (x + c + b * x * x), math.sqrt(c / b)), 0, abs_=1e-7) for c, b in ((5, 0.08), (0.18, 0.000288), (2.0, 0.5))), says="(a) $$\\eta'(x) = \\tfrac{0.18 - 0.000288\\,x^2}{(x + 0.18 + 0.000288\\,x^2)^2}$$. (b) At 25 kilowatts, with η = 0.9858, where both losses are 0.18 kilowatts. (c) The top of the derivative is a − bx²: the best place is where the fixed loss equals the square loss, and for the lane that is where the braking distance equals the length of a car. (d) 0.9639, and the iron loss is to blame.")
    # 9 pupils and teachers
    a(9, F(30 * 24 - 480 * 1, 24 * 24) == F(240, 576) == F(1, 24) * (30 - 20) and rounds_to(240 / 576, "0.4167") and 480 / 24 == 20 and _all(((30 / 480 * 100, "6.25"), (1 / 24 * 100, "4.1667"), (6.25 - 4.1667, "2.0833"), (0.020833 * 20, "0.4167"))) and 30 / 20 == 1.5 and 510 / 25 == 20.4 and F(240, 24 * 25) == F(4, 10) and 30 * 24 - 480 * 1.5 == 0, says="(a) and (b) 0.4167 pupils for each teacher in a year, three times. (c) 1.5 teachers a year. (d) The ratio next year is 20.4, a change of 0.4, because the exact change has 24 · 25 in the bottom where the rate has 24².")
    # 10 how an eye reads the countdown
    a(10, all(_same_slopes(lambda t, w=w, v=v, g0=g0: w / (g0 - v * t), lambda t, w=w, v=v, g0=g0: w * v / (g0 - v * t) ** 2, (0.0, 0.1 * g0 / v, 0.5 * g0 / v), rel=1e-4) and close((w / g0) / (w * v / g0**2), g0 / v) for w, v, g0 in ((30.0, 60.0, 1500.0), (0.072, 30.0, 10.0), (2.0, 5.0, 80.0))) and 30 / 1500 == 0.02 and close(30 * 60 / 1500**2, 0.0008) and close(0.02 / 0.0008, 25) and close(0.072 * 30 / 10**2, 0.0216) and close(0.072 * 30 / 5**2, 0.0864) and close(0.0864 / 0.0216, 4) and close(0.072 / 10, 0.0072) and close(0.072 / 5, 0.0144) and rounds_to(0.0072 / 0.0216, "0.333") and rounds_to(10 / 30, "0.333") and 1 < math.degrees(0.02) < 1.2, says="(a) $$\\theta' = \\tfrac{w\\,v}{g^2}$$. (b) $$\\tfrac{\\theta}{\\theta'} = \\tfrac{g}{v} = T$$, and nothing about the thing needs to be known. (c) 0.02 radians, 0.0008 radians a second, 25 seconds. (d) 0.0216 and 0.0864 radians a second: four times as fast at half the distance, because the rate goes with $$\\tfrac{1}{g^2}$$.")
    # 11 the corner comes back
    uu, du, ddu = (lambda x: x**3 + 2 * x), (lambda x: 3 * x * x + 2), (lambda x: 6 * x)
    vv, dv, ddv = (lambda x: x * x - 5), (lambda x: 2 * x), (lambda x: 2.0)
    a(11, all(close(_second(lambda x: uu(x) * vv(x), x), ddu(x) * vv(x) + 2 * du(x) * dv(x) + uu(x) * ddv(x), rel=1e-4, abs_=1e-4) for x in (-1.3, 0.4, 2.0)) and all(2 * x**3 + 2 * 2 * x * 3 * x * x + x * x * 6 * x == 20 * x**3 and 0 + 3 * 2 * 3 * x * x + 3 * 2 * x * 6 * x + x * x * 6 == 60 * x * x for x in range(-3, 4)) and 2 * F(2, 10) * F(-8, 10) == F(-32, 100) and F(2, 10) * F(-8, 10) == F(-16, 100) and all((2 + F(2, 10) * t) * (16 - F(8, 10) * t) == 32 + F(16, 10) * t - F(16, 100) * t * t for t in range(0, 6)) and (1, 2, 1) == (1, 1 + 1, 1) and (1, 3, 3, 1) == (1, 1 + 2, 2 + 1, 1), says="(a) $$(uv)'' = u''v + 2\\,u'v' + u\\,v''$$. (b) 20x³ both ways. (c) $$R'' = 2\\,p'n' = -0.32$$: twice the product of the rates. (d) $$(uv)''' = u'''v + 3\\,u''v' + 3\\,u'v'' + u\\,v'''$$, with the binomial coefficients.")
    # 12 a polynomial from its zeros
    poly = lambda x: (x - 1) * (x - 2) * (x - 4)
    dpoly = lambda x: (x - 2) * (x - 4) + (x - 1) * (x - 4) + (x - 1) * (x - 2)
    a(12, [dpoly(x) for x in (1, 2, 4)] == [3, -2, 6] and all(poly(x) == x**3 - 7 * x * x + 14 * x - 8 and dpoly(x) == 3 * x * x - 14 * x + 14 for x in range(-4, 8)) and _same_slopes(poly, dpoly, (0.0, 1.5, 3.0, 5.0)) and all(dpoly(x) / poly(x) == 1 / (x - 1) + 1 / (x - 2) + 1 / (x - 4) and 1 / poly(x) == F(1, 3) / (x - 1) - F(1, 2) / (x - 2) + F(1, 6) / (x - 4) for x in (F(0), F(3), F(7, 2), F(-5))) and F(1, (1 - 2) * (1 - 4)) == F(1, 3) and F(1, (2 - 1) * (2 - 4)) == F(-1, 2) and F(1, (4 - 1) * (4 - 2)) == F(1, 6) and -F(1, 3) + F(1, 4) - F(1, 24) == F(-3, 24) == F(-1, 8), says="(a) 3, −2 and 6. (b) $$p'(r_1) = (r_1 - r_2)(r_1 - r_3)$$ and so on, with alternating signs: the graph crosses the axis up, down, up. (c) $$\\tfrac{p'}{p} = \\tfrac{1}{x - 1} + \\tfrac{1}{x - 2} + \\tfrac{1}{x - 4}$$. (d) $$A = \\tfrac13$$, $$B = -\\tfrac12$$, $$C = \\tfrac16$$, which are one over the three derivatives.")
    # 13 the opening, finished
    v12, g12, T12 = _landing(1.2)
    v15, g15, T15 = _landing(1.5)
    v10, g10, T10 = _landing(1.0)
    kk = lambda b: (lambda t: b * _landing(b)[1](t) / _landing(b)[0](t) ** 2)
    a(13, all(close(_slope(_landing(b)[1], t), -_landing(b)[0](t), rel=1e-5) and close(_slope(_landing(b)[2], t), -1 + kk(b)(t), rel=1e-4, abs_=1e-6) and close(_slope(kk(b), t), b / _landing(b)[0](t) * (2 * kk(b)(t) - 1), rel=1e-4, abs_=1e-7) for b in brakings for t in (0.0, 10.0, 20.0, 30.0)) and all(close(T12(t), (50 - t) / 2) and close(g12(t), 0.6 * (t - 50) ** 2) and close(v12(t), 1.2 * (50 - t)) for t in (0.0, 1.0, 17.0, 49.0)) and v15(40) == 0 and g15(40) == 300 and 1500 - 2400 + 1200 == 300 and 20 * 20 - 80 * 20 + 1200 == 0 == 60 * 60 - 80 * 60 + 1200 and close(1.125 / 1.125, 1) and close(90 / 1.125, 80) and close(1350 / 1.125, 1200) and (v15(20), g15(20), T15(20)) == (30, 600, 20) and T15(30) == 25 and T15(35) == 42.5 and all(T15(20) <= T15(t) for t in (5.0, 15.0, 19.0, 21.0, 30.0)) and _all(((60 - math.sqrt(600), "35.5"), (60 - 35.5, "24.5"), (math.sqrt(600), "24.5"), (975 / 45, "21.67"), (-1 + 1.5 * 975 / 45**2, "−0.278"))) and close(g10(60 - math.sqrt(600)), 0, abs_=1e-9) and (v15(10), g15(10)) == (45, 975) and close(60 / 1500, 0.04) and (50 - 1) / 2 == 24.5, says="(a) $$g' = -v$$. (b) $$T = \\tfrac{50 - t}{2}$$: the landing takes 50 seconds, twice the 25 that the display showed. (c) It stops after 40 seconds with 300 metres left. The display is lowest at t = 20, showing 20 seconds, and then grows without bound. (d) After 35.5 seconds, at 24.5 metres a second, with $$T' = -1$$. (e) $$k' = \\tfrac{a}{v}(2k - 1)$$: the rate of T moves away from $$-\\tfrac12$$ on both sides, so the verdict never flips. (f) Show $$\\tfrac{v}{g}$$.")

    a("paper, the two numbers", 30 / 40 == 0.75 and 30 / 120 == 0.25 and _lack(1, 1, 0.3) == 0, says="Then P = 0.75 and R = 0.25.")
    dEP = lambda P, R, al: -al / (P * P * (al / P + (1 - al) / R) ** 2)
    dER = lambda P, R, al: -(1 - al) / (R * R * (al / P + (1 - al) / R) ** 2)
    grid = ((0.3, 0.6), (0.6, 0.3), (0.75, 0.25), (0.5, 0.9))
    slopes_ok = all(close(_slope(lambda P: _lack(P, R, al), P), dEP(P, R, al), rel=1e-5) and close(_slope(lambda R_: _lack(P, R_, al), R), dER(P, R, al), rel=1e-5) for P, R in grid for al in (0.2, 0.5, 0.8))
    a("paper, the two derivatives", slopes_ok and close(1 / (2 * 2 + 1), 0.2) and _all(((dEP(0.3, 0.6, 0.2), "−0.556"), (dER(0.3, 0.6, 0.2), "−0.556"), (dEP(0.6, 0.3, 0.2), "−0.062"), (dER(0.6, 0.3, 0.2), "−0.988"))) and close(dER(0.6, 0.3, 0.2) / dEP(0.6, 0.3, 0.2), 16), says="| 0.6 | 0.3 | −0.062 | −0.988 |")
    alpha = lambda be: 1 / (be * be + 1)
    a("paper, where they are equal", all(close(dEP(P, be * P, alpha(be)), dER(P, be * P, alpha(be))) and close((1 - alpha(be)) / alpha(be), be * be) for be in (0.5, 1.0, 2.0, 3.0) for P in (0.1, 0.2, 0.3)) and all(not close(dEP(be * R, R, alpha(be)), dER(be * R, R, alpha(be)), rel=0.2) for be in (0.5, 2.0, 3.0) for R in (0.1, 0.2, 0.3)), says="The two derivatives are equal where R ÷ P = β.")
    dFP = lambda P, R, be: (be * be + 1) * R * R / (be * be * P + R) ** 2
    dFR = lambda P, R, be: (be * be + 1) * be * be * P * P / (be * be * P + R) ** 2
    today = all(close(_f_beta(P, R, be), 1 - _lack(P, R, alpha(be))) and close(_slope(lambda P_: _f_beta(P_, R, be), P), dFP(P, R, be), rel=1e-5) and close(_slope(lambda R_: _f_beta(P, R_, be), R), dFR(P, R, be), rel=1e-5) and close(dFR(P, R, be) / dFP(P, R, be), be * be * P * P / (R * R)) for P, R in grid for be in (0.5, 1.0, 2.0))
    a("paper, the form in today's papers", today and close(_f_beta(0.75, 0.25, 1), 0.375) and rounds_to(_f_beta(0.75, 0.25, 2), "0.288") and close(5 * 0.1875, 0.9375) and close(4 * 0.75 + 0.25, 3.25) and close(dFP(0.75, 0.25, 1), 0.125) and close(dFR(0.75, 0.25, 1), 1.125) and close(1.125 / 0.125, 9) and close((0.75 / 0.25) ** 2, 9), says="A point of recall is worth nine points of precision to this system, and nine is the square of P ÷ R.")
    pairs = ((F(1, 5), F(1)), (F(16, 25), F(12, 5)), (F(-3, 7), F(2, 9)))
    a("code, the rule of lesson 9.1", all(4 * d * (1 - v) + 4 * v * (-d) == 4 * d - 8 * v * d for v, d in pairs), says="which is 4dv − 8v·dv")


# ----- 9.5 the chain rule -----


def _chain(links, x):
    """Run x through (function, derivative) pairs: the values on the way and the rate of each link at the value that arrives."""
    values, rates = [x], []
    for f, df in links:
        rates.append(df(values[-1]))
        values.append(f(values[-1]))
    return values, rates


def _prod(numbers):
    out = 1
    for v in numbers:
        out *= v
    return out


def _copier(x):
    return 3 * x * x - 2 * x**3


def _copier_rate(x):
    return 6 * x * (1 - x)


def _squash_unit(x, steps, w=2.0):
    """The paper section's unit x -> w x / sqrt(1 + x^2): rows (arrives, rate, leaves, product so far)."""
    rows, product = [], 1.0
    for _ in range(steps):
        rate = w / (1 + x * x) ** 1.5
        nxt = w * x / math.sqrt(1 + x * x)
        product *= rate
        rows.append((x, rate, nxt, product))
        x = nxt
    return rows


def _undo(f, y, lo, hi):
    """The x between lo and hi with f(x) = y, for a rising f."""
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < y else (lo, mid)
    return (lo + hi) / 2


@page(S + "the-chain-rule/")
def _(a):
    ring = lambda r, w: math.pi * (r * r - (r - w) ** 2)
    a("opening, the two rings", round(2 * math.pi * 120) == 754 and round(2 * math.pi * 600) == 3770 and round(ring(120, 4)) == 2966 and round(ring(600, 1)) == 3767 and 754 * 4 == 3016 and rounds_to(3767 / 2966, "1.27"), says="| area of the ring | 2,966 mm² | 3,767 mm² |")
    a("opening, the corner of the strip", 3016 - 2966 == 50 == round(math.pi * 16), says="The difference for the young oak is π · 4², about 50 square millimetres")
    cube_chain = lambda x: (x * x + 1) ** 3
    rows = []
    for h, shown in ((F(1, 10), ("2.1", "13.3041", "27.9386")), (F(1, 100), ("2.01", "12.1210", "24.3632")), (F(1, 1000), ("2.001", "12.0120", "24.0360"))):
        du, dy = (1 + h) ** 2 + 1 - 2, cube_chain(1 + h) - 8
        rows.append(_all(((du / h, shown[0]), (dy / du, shown[1]), (dy / h, shown[2]))) and (dy / du) * (du / h) == dy / h)
    a("step 1, real steps", all(rows) and 2 * 1 == 2 and 3 * 2**2 == 12 and 6 * 1 * 2**2 == 24 and close(_slope(cube_chain, 1.0), 24, rel=1e-6) and 3 * 1**2 * 2 == 6, says="| 0.01 | 2.01 | 12.1210 | 24.3632 |")
    a("step 2, the units of two earlier chains", rounds_to(1200 / 67.5, "17.8") and close(5 * (-0.0065) * 0.6, -0.0195), says="1,200 ÷ 67.5 = 17.8")
    xs = (-1.5, 0.4, 1.0, 2.0, 3.7)
    pos = (0.5, 1.0, 2.5, 7.0)
    root = lambda x: math.sqrt(x * x + 1)
    a("step 3, a power, a root and a bottom", _same_slopes(cube_chain, lambda x: 6 * x * (x * x + 1) ** 2, xs) and _same_slopes(lambda x: (x * x + 1) ** 30, lambda x: 60 * x * (x * x + 1) ** 29, (-0.3, 0.2, 0.5), rel=1e-5) and _same_slopes(root, lambda x: x / root(x), xs) and math.sqrt(1.5625) == 1.25 and 0.75 / 1.25 == 0.6 and rounds_to(_quotient(root, 0.75, 0.001), "0.60026") and _same_slopes(lambda x: (3 * x + 2) ** -4, lambda x: -12 / (3 * x + 2) ** 5, pos), says="A difference quotient with the step 0.001 gives 0.60026.")
    fractions = all(_same_slopes(lambda x, r=r: x**r, lambda x, r=r: r * x ** (r - 1), pos) for r in (1.5, -0.4, 2 / 3, -7 / 5, 2.5))
    a("step 3, the power rule for fractions", fractions and all(close(3 * math.sqrt(x) ** 2 / (2 * math.sqrt(x)), 1.5 * math.sqrt(x)) for x in pos), says="$$\\Bigl(\\bigl(\\sqrt{x}\\bigr)^3\\Bigr)' = 3\\,\\bigl(\\sqrt{x}\\bigr)^2 \\cdot \\frac{1}{2\\sqrt{x}} = \\frac32\\,\\sqrt{x}$$")
    four = ((lambda x: 2 * x + 1, lambda x: 2), (lambda x: x**3, lambda x: 3 * x * x), (lambda x: x + 1, lambda x: 1), (math.sqrt, lambda x: 1 / (2 * math.sqrt(x))))
    values, rates = _chain(four, 0.5)
    whole = lambda x: math.sqrt(1 + (2 * x + 1) ** 3)
    a("step 4, four links", values == [0.5, 2, 8, 9, 3] and rates[:3] == [2, 12, 1] and close(rates[3], 1 / 6) and close(_prod(rates), 4) and close(3 * 4 / 3, 4) and _same_slopes(whole, lambda x: 3 * (2 * x + 1) ** 2 / whole(x), pos) and rounds_to(_quotient(whole, 0.5, 0.001), "4.0013"), says="A difference quotient with the step 0.001 gives 4.0013.")
    a("step 4, a product and a quotient with a chain inside", _same_slopes(lambda x: x * (2 * x + 1) ** 4, lambda x: (2 * x + 1) ** 3 * (10 * x + 1), xs) and _same_slopes(lambda x: x / root(x), lambda x: (x * x + 1) ** -1.5, xs) and all((x * x + 1) - x * x == 1 for x in range(-3, 4)), says="$$\\left(\\frac{x}{\\sqrt{x^2 + 1}}\\right)' = \\frac{1}{(x^2 + 1)^{3/2}}$$")
    one = (lambda v: 4 * v * (1 - v), lambda v: 4 - 8 * v)
    values, rates = _chain((one,) * 3, F(1, 5))
    a("step 4, three rounds of one rule", values[1:] == [F(64, 100), F(9216, 10000), F(28901376, 100000000)] and rates == [F(24, 10), F(-112, 100), F(-33728, 10000)] and _prod(rates) == F(90660864, 10000000) == _logistic3_slope(F(1, 5)) and all((4 - 8 * v) * dv == 4 * dv - 8 * v * dv for v, dv in ((F(1, 5), F(1)), (F(64, 100), F(24, 10)))), says="$$2.4 \\cdot (-1.12) \\cdot (-3.3728) = 9.0660864$$")
    mass = lambda d: 0.1 * d**2.5
    young, old = (24, 0.8), (120, 0.2)
    kilos = [mass(d) * 2.5 * grow / d for d, grow in (young, old)]
    a("step 5, the oaks in kilograms", round(mass(24)) == 282 and round(mass(120)) == 15774 and _all(((0.8 / 24 * 100, "3.33"), (0.2 / 120 * 100, "0.167"), (2.5 * 0.8 / 24 * 100, "8.33"), (2.5 * 0.2 / 120 * 100, "0.417"), (kilos[0], "23.5"), (kilos[1], "65.7"), (0.25 * 24**1.5, "29.4"), (0.25 * 120**1.5, "328.6"), (29.4 * 0.8, "23.5"), (328.6 * 0.2, "65.7"))) and close(8.33 / 0.417, 20, rel=0.01) and 2.7 < kilos[1] / kilos[0] < 3, says="| which is | 23.5 kg a year | 65.7 kg a year |")
    a("step 5, the rower", close((1 / 3) * (-1), -1 / 3) and 400 * 0.01 == 4 and rounds_to(1.1 ** (-1 / 3), "0.9687") and rounds_to((1 - 1.1 ** (-1 / 3)) * 100, "3.13"), says="It gives the factor $$1.1^{-1/3} = 0.9687$$, which is 3.13 per cent.")
    dist = lambda x: math.sqrt(x * x - 4 * x + 13)
    a("step 6, what a chain inherits", _same_slopes(dist, lambda x: (2 * x - 4) / (2 * dist(x)), xs) and dist(2) == 3 and 4 - 8 + 13 == 9 and all(dist(x) > 3 for x in (-1.0, 1.9, 2.1, 5.0)) and _same_slopes(lambda x: (x * x - 1) ** 2, lambda x: 2 * (x * x - 1) * 2 * x, xs) and all(2 * (x * x - 1) * 2 * x == 0 for x in (-1, 0, 1)), says="The root has its lowest value, 3, where the bracket has its lowest value, 9.")
    a("step 6, a long chain", rounds_to(0.9**50, "0.0052") and round(1.1**50) == 117, says="$$0.9^{50} = 0.0052$$")
    corner = lambda x: abs(x * x - 1)
    a("step 7, a corner and two smooth chains", close(_quotient(corner, 1.0, 1e-7), 2, rel=1e-5) and close(_quotient(corner, 1.0, -1e-7), -2, rel=1e-5) and all(abs(x * x) == x * x for x in xs) and all(close(math.copysign(abs(x) ** (1 / 3), x) ** 3, x) for x in xs), says="its slope is −2 from the left and 2 from the right")
    wobble = lambda x: x * x * math.sin(math.pi / x)
    a("derivation, an inner function that returns to its value", all(abs(wobble(1 / k)) < 1e-12 for k in (1, 2, 3, 4, 10)), says="For each of these steps Δu is 0.")
    gap = lambda k: (((2 + k) ** 3 - 8) / k - 12) if k else 0
    a("derivation, the repair", all((2 + k) ** 3 - 8 == (12 + gap(k)) * k for k in (F(1, 2), F(-1, 3), F(1, 1000), F(0), F(-2))) and abs(gap(F(1, 10**6))) < F(1, 10**5), says="$$f(u + k) - f(u) = \\bigl(f'(u) + E(k)\\bigr) \\cdot k$$")
    a("derivation, a power of a bracket for every fraction", all(_same_slopes(lambda x, r=r: (x * x + 1) ** r, lambda x, r=r: r * (x * x + 1) ** (r - 1) * 2 * x, xs) for r in (1 / 3, 1.5, -2.5, 0.5)), says="$$(u^r)' = r\\,u^{r-1} \\cdot u'$$")
    d = lambda t: math.sqrt(400 + 625 * t * t)
    dd = lambda t: 625 * t / d(t)
    heard = lambda t: 700 * 340 / (340 + dd(t))
    siren = all(_all(((d(t), dist_shown), (dd(t), rate_shown), (heard(t), hz))) for t, dist_shown, rate_shown, hz in ((-4, "101.98", "−24.51", "754"), (-1, "32.02", "−19.52", "743"), (0, "20.00", "0", "700"), (1, "32.02", "19.52", "662"), (4, "101.98", "24.51", "653")))
    a("example 1, the table", siren and _same_slopes(d, dd, (-4.0, -1.0, 0.3, 1.0, 4.0)) and _all(((340 - 24.51, "315.49"), (700 * 340 / 315.49, "754"), (340 + 24.51, "364.51"), (700 * 340 / 364.51, "653"))), says="| −4 | −100 | 101.98 | −24.51 | 754 |")
    a("example 1, the check and the reading", _all(((d(0.999), "31.996103"), (d(1.001), "32.035147"), ((32.035147 - 31.996103) / 0.002, "19.52"), (1 / math.sqrt(2) * 100, "71"), (25 / math.sqrt(2), "17.68"), (700 * 340 / (340 - 17.68), "738"), (700 * 340 / (340 + 17.68), "665"), ((1 - 100 / d(4)) * 100, "2"))) and 40 / 25 == 1.6 and 10 / 25 == 0.4 and 160 / 25 == 6.4 and all(close(dd(x / 25), 25 * x / math.sqrt(400 + x * x)) for x in (-100.0, -20.0, 5.0, 60.0)), says="At z = −1 and z = 1 it stands at 71 per cent of its full height.")
    a("example 2, the acceleration", 150000 / 2000 == 75 and all(_all(((kmh / 3.6, ms), (75 / (kmh / 3.6), acc))) for kmh, ms, acc in ((50, "13.89", "5.40"), (100, "27.78", "2.70"), (150, "41.67", "1.80"))) and rounds_to(75 / 8, "9.4") and rounds_to(75 / 8 * 3.6, "34") and 200 / 2 == 100 and 200 / 10 == 20, says="| 100 km/h | 27.78 | 2.70 m/s² |")
    a("example 2, the brakes", 144 / 3.6 == 40 and 2000 * 40 * 8 == 640000 and 2000 * 20 * 8 == 320000 and 640 / 150 > 4 and 1000 * 40**2 == 1600000 and 1000 * 32**2 == 1024000 and 1600000 - 1024000 == 576000 == (640000 + 2000 * 32 * 8) / 2, says="a loss of 576,000 joules in one second")
    values, rates = _chain(((_copier, _copier_rate),) * 3, 0.3)
    a("example 3, three copies", _all(((rates[0], "1.26"), (rates[1], "1.0161"), (rates[2], "0.6327"), (values[1], "0.216"), (values[2], "0.1198"), (values[3], "0.0396"), (_prod(rates), "0.81"), (1.26 * 1.0161 * 0.6327, "0.81"), (1.26**3, "2.0"), (2.0 / 0.81, "2.5"))) and _same_slopes(_copier, _copier_rate, (0.1, 0.3, 0.5, 0.8)), says="$$1.26 \\cdot 1.0161 \\cdot 0.6327 = 0.81$$")
    light, dark = _chain(((_copier, _copier_rate),) * 3, 0.31)[0], values
    a("example 3, the two patches", _all(((light[1], "0.22872"), (light[2], "0.13301"), (light[3], "0.04837"), (dark[1], "0.21600"), (dark[2], "0.11981"), (dark[3], "0.03963"), (0.22872 - 0.21600, "0.01272"), (0.13301 - 0.11981, "0.01320"), (0.04837 - 0.03963, "0.00874"), (0.00874 / 0.01, "0.87"))) and rounds_to((_chain(((_copier, _copier_rate),) * 3, 0.301)[0][3] - dark[3]) / 0.001, "0.816"), says="| copy 3 | 0.04837 | 0.03963 | 0.00874 |")
    five = _prod(_chain(((_copier, _copier_rate),) * 5, 0.3)[1])
    mid = _chain(((_copier, _copier_rate),) * 3, 0.51)[0][3]
    a("example 3, mid grey", _copier(0.5) == 0.5 and 1.5**3 == 3.375 and rounds_to(mid - 0.5, "0.0337") and 0 < five < 0.01, says="Patches at 0.50 and 0.51 are 0.0337 apart on the third copy.")
    a(1, _same_slopes(lambda x: (2 * x + 5) ** 7, lambda x: 14 * (2 * x + 5) ** 6, (-2.0, 0.1, 0.5), rel=1e-5) and _same_slopes(lambda x: (x * x - 3 * x) ** 4, lambda x: 4 * (x * x - 3 * x) ** 3 * (2 * x - 3), xs) and _same_slopes(lambda x: math.sqrt(4 * x + 1), lambda x: 2 / math.sqrt(4 * x + 1), pos) and _same_slopes(lambda x: 1 / (x * x + 1) ** 3, lambda x: -6 * x / (x * x + 1) ** 4, xs) and _same_slopes(lambda x: (x * x + 7) ** (1 / 3), lambda x: 2 * x / (3 * (x * x + 7) ** (2 / 3)), xs) and _same_slopes(lambda x: ((x - 1) / (x + 1)) ** 3, lambda x: 6 * (x - 1) ** 2 / (x + 1) ** 4, pos) and _all(((2 / 12, "0.1667"), ((1.001**2 + 7) ** (1 / 3), "2.00016674"), (0.00016674 / 0.001, "0.1667"))), says="(a) $$14\\,(2x + 5)^6$$. (b) $$4\\,(x^2 - 3x)^3\\,(2x - 3)$$. (c) $$\\tfrac{2}{\\sqrt{4x + 1}}$$. (d) $$-\\tfrac{6x}{(x^2 + 1)^4}$$. (e) $$\\tfrac{2x}{3\\,(x^2 + 7)^{2/3}}$$. (f) $$\\tfrac{6\\,(x - 1)^2}{(x + 1)^4}$$.")
    a(2, _same_slopes(lambda x: x * x * (3 * x - 1) ** 5, lambda x: x * (3 * x - 1) ** 4 * (21 * x - 2), xs, rel=1e-5) and _same_slopes(lambda x: math.sqrt(1 + math.sqrt(x)), lambda x: 1 / (4 * math.sqrt(x) * math.sqrt(1 + math.sqrt(x))), pos) and _same_slopes(lambda x: ((x * x + 1) ** 3 + 1) ** 2, lambda x: 12 * x * (x * x + 1) ** 2 * ((x * x + 1) ** 3 + 1), (-1.0, 0.4, 1.0), rel=1e-5) and _same_slopes(lambda x: x * math.sqrt(4 - x * x), lambda x: (4 - 2 * x * x) / math.sqrt(4 - x * x), (-1.5, 0.4, 1.0, 1.8)) and _same_slopes(lambda x: (3 * x - 2) ** 4 * (x + 1) ** 3, lambda x: 3 * (3 * x - 2) ** 3 * (x + 1) ** 2 * (7 * x + 2), (-0.5, 0.4, 1.0, 2.0), rel=1e-5) and _same_slopes(lambda x: (x / (x + 1)) ** 2, lambda x: 2 * x / (x + 1) ** 3, pos) and 2 * 12 * 1 * 18 == 432 == 12 * 4 * 9 and _all(((1 / 24, "0.04167"), (math.sqrt(1 + math.sqrt(9.001)), "2.00004167"))), says="(a) $$x\\,(3x - 1)^4\\,(21x - 2)$$. (b) $$\\tfrac{1}{4\\sqrt{x}\\,\\sqrt{1 + \\sqrt{x}}}$$. (c) $$12x\\,(x^2 + 1)^2\\,\\bigl((x^2 + 1)^3 + 1\\bigr)$$. (d) $$\\tfrac{4 - 2x^2}{\\sqrt{4 - x^2}}$$. (e) $$3\\,(3x - 2)^3\\,(x + 1)^2\\,(7x + 2)$$. (f) $$\\tfrac{2x}{(x + 1)^3}$$.")
    f, df, g, dg = {1: 3, 2: 1, 3: 2}, {1: -2, 2: 4, 3: 0.5}, {1: 2, 2: 3, 3: 1}, {1: 5, 2: -1, 3: 3}
    a(3, df[g[1]] * dg[1] == 20 and dg[f[1]] * df[1] == -6 and df[f[2]] * df[2] == -8 and dg[1] * dg[g[1]] * dg[g[g[1]]] == -15 and 2 * f[3] * df[3] == 2 and rounds_to(dg[2] / (2 * math.sqrt(g[2])), "−0.289") and df[1] * dg[1] == -10, says="(a) 20. (b) −6. (c) −8. (d) −15. (e) 2. (f) −0.289.")
    a(4, close(2.5 * 4**1.5, 20) and close(-0.4 * 32 ** (-7 / 5), -0.003125) and 0.4 / 128 == 0.003125 and _all(((24**1.5, "117.58"), (0.25 * 24**1.5, "29.39"), (mass(24), "282.18"), (mass(25), "312.50"), (mass(25) - mass(24), "30.32"), (((0.751**2 + 1) ** 1.5 - (0.749**2 + 1) ** 1.5) / 0.002, "2.8125"))) and 3 * 0.75 * 1.25 == 2.8125 and _same_slopes(lambda x: (x * x + 1) ** 1.5, lambda x: 3 * x * root(x), xs) and _same_slopes(lambda x: x ** (1 / 3), lambda x: x ** (-2 / 3) / 3, pos), says="(a) $$\\tfrac52\\,x^{3/2}$$, which is 20 at x = 4. (b) $$-\\tfrac25\\,x^{-7/5}$$, which is −0.003125 at x = 32. (c) 29.39 kilograms for each centimetre; the estimate is 29.4 kilograms and the rule gives 30.32. (d) $$3x\\,\\sqrt{x^2 + 1}$$, which is 2.8125. (e) $$w' = \\tfrac13\\,x^{-2/3}$$; at 0 the equation has no solution, and the cube root has no derivative there.")
    a(5, _all(((1.003**5, "1.015090"), ((1.003**5 - 1) / 0.001, "15.09"), (math.sqrt(4.001**2 + 9), "5.000800"), (2.002001**4, "16.064128"), ((2.002001**4 - 16) / 0.001, "64.13"), (1 / 1.002**2, "0.996012"), ((1 / 1.002**2 - 1) / 0.001, "−3.99"), ((1.001**3 + 2) ** 2, "9.018027"), (((1.001**3 + 2) ** 2 - 9) / 0.001, "18.03"), (1.001 * 2.001**3, "8.020018"), ((1.001 * 2.001**3 - 8) / 0.001, "20.02"))) and _same_slopes(lambda x: (3 * x + 1) ** 5, lambda x: 15 * (3 * x + 1) ** 4, pos, rel=1e-5) and _same_slopes(lambda x: math.sqrt(x * x + 9), lambda x: x / math.sqrt(x * x + 9), xs) and _same_slopes(lambda x: (x * x + 1) ** 4, lambda x: 8 * x * (x * x + 1) ** 3, xs, rel=1e-5) and _same_slopes(lambda x: 1 / (2 * x - 1) ** 2, lambda x: -4 / (2 * x - 1) ** 3, (1.0, 2.5, 7.0)) and _same_slopes(lambda x: x * (x + 1) ** 3, lambda x: (x + 1) ** 2 * (4 * x + 1), xs) and 2 * 3 * 3 == 18, says="(b) and (d) are right. (a) $$15\\,(3x + 1)^4$$: the inner rate was missing. (c) $$8x\\,(x^2 + 1)^3$$: the inside was differentiated in place. (e) 18: the outer rate was taken at the wrong place. (f) $$(x + 1)^2\\,(4x + 1)$$: the product rule was skipped.")
    bond = lambda r, n=10: 1000 / (1 + r) ** n
    a(6, _all(((1.03**10, "1.343916"), (bond(0.03), "744.09"), (-10 / 1.03 * 744.09, "−7,224"), (10 / 1.03, "9.71"), (1.04**10, "1.480244"), (bond(0.04), "675.56"), (744.09 - 675.56, "68.53"), (68.53 / 744.09 * 100, "9.21"), (1.02**10, "1.218994"), (bond(0.02), "820.35"), (820.35 - 744.09, "76.26"), (76.26 / 744.09 * 100, "10.25"), (1.03**30, "2.427262"), (bond(0.03, 30), "411.99"), (30 / 1.03, "29.1"), (1.04**30, "3.243398"), (bond(0.04, 30), "308.32"), ((411.99 - 308.32) / 411.99 * 100, "25.2"), (0.01 / 1.03 * 100, "0.971"))) and _same_slopes(bond, lambda r: -10 / (1 + r) * bond(r), (0.02, 0.03, 0.05)), says="(a) 744.09 euros. (b) $$P' = -\\tfrac{10}{1 + r}\\,P$$: about 72.24 euros, or 9.71 per cent, for one point. (c) 675.56 and 820.35: a fall of 9.21 per cent and a rise of 10.25, because the curve bends away from its tangent. (d) 29.1 per cent for each point by the derivative, 25.2 per cent exactly. The longer the bond, the harder a rise of the interest rate hits it.")
    leaky = lambda z: z if z >= 0 else 0.1 * z
    leaky_rate = lambda z: 1 if z > 0 else 0.1
    err = lambda w: (leaky(2 * w) - 3) ** 2
    slope_w = lambda w: 2 * (leaky(2 * w) - 3) * leaky_rate(2 * w) * 2
    two = lambda w1: (leaky(-0.5 * leaky(2 * w1)) - 3) ** 2
    a(7, slope_w(1) == -4 and err(1) == 1 and close(1 - 0.1 * -4, 1.4) and close(err(1.4), 0.04) and close(leaky(-2), -0.2) and close(err(-1), 10.24) and close(slope_w(-1), -1.28) and close(-1 + 0.128, -0.872) and rounds_to(err(-0.872), "10.08") and close(_slope(err, 1.0), -4, rel=1e-6) and close(_slope(err, -1.0), -1.28, rel=1e-6) and close(2 * 1 * -0.5 * 0.1 * -6.2, 0.62) and close(_slope(two, 1.0), 0.62, rel=1e-6) and rounds_to(two(1.001), "9.61062") and close(two(1.0), 9.61), says="(a) $$\\tfrac{dE}{dw} = 4\\,(y - 3) \\cdot L'(2w)$$. (b) y = 2, E = 1, derivative −4; the new weight 1.4 has the error 0.04. (c) y = −0.2, E = 10.24, derivative −1.28; the new weight is −0.872 and the error still 10.08. (d) 0: the unit cannot learn from this input. (e) 0.62.")
    conc = lambda t: 8 * t / (t + 2)
    conc_rate = lambda t: 16 / (t + 2) ** 2
    effect_rate = lambda c: 32 * c / (c * c + 16) ** 2
    drip = lambda t: effect_rate(conc(t)) * conc_rate(t)
    a(8, _same_slopes(conc, conc_rate, (0.5, 2.0, 14.0)) and _same_slopes(lambda c: c * c / (c * c + 16), effect_rate, (1.6, 4.0, 7.0)) and _all(((conc(0.5), "1.6"), (conc_rate(0.5), "2.56"), (effect_rate(1.6), "0.1486"), (drip(0.5), "0.380"), (effect_rate(4), "0.125"), (drip(2), "0.125"), (conc(14), "7"), (conc_rate(14), "0.0625"), (effect_rate(7), "0.0530"), (drip(14), "0.0033"), (drip(0.25), "0.319"), (drip(0.75), "0.343"), (drip(1), "0.284"), (0.125 * 0.0625, "0.0078"), (0.125 * 0.0625 / drip(14), "2.4"))) and drip(0) == 0 and conc_rate(0) == 4 and all(close(drip(t), 16 * t * (t + 2) / (5 * t * t + 4 * t + 4) ** 2) for t in (0.25, 0.5, 2.0, 14.0)) and 16 * 2 * 4 / 32**2 == 0.125, says="(a) $$C' = \\tfrac{16}{(t + 2)^2}$$ and $$E' = \\tfrac{32\\,C}{(C^2 + 16)^2}$$. (b) 0.380, 0.125 and 0.0033 of the full effect an hour. (c) 0, because the outer link is level at C = 0; the effect rises fastest near half an hour. (d) 2.4 times too large: the rate 0.125 belongs to C = 4 and not to C = 7.")
    hover = lambda rho: 620 / math.sqrt(rho)
    a(9, _all(((math.sqrt(1.225), "1.1068"), (hover(1.225), "560.2"), (6000 / hover(1.225), "10.71"), (math.sqrt(1.007), "1.0035"), (hover(1.007), "617.8"), (6000 / hover(1.007), "9.71"), (1.007 * 1.0035, "1.0105"), (-310 / 1.0105, "−306.8"), ((0.909 - 1.112) / 2000, "−0.0001015"), (306.8 * 0.0001015, "0.0311"), (hover(1.112), "587.9"), (hover(0.909), "650.3"), ((650.3 - 587.9) / 2000, "0.0312"), (0.0001015 / 1.007 * 100 * 100, "1.008"), (0.00504 * 617.8, "3.11"), (0.00504 * 9.71, "0.049"), (0.049 * 60, "3"))) and _same_slopes(hover, lambda rho: -310 * rho**-1.5, (0.9, 1.007, 1.2)) and close(-1.008 * -0.5 * -1, -0.504), says="(a) 560.2 watts and 10.71 minutes; 617.8 watts and 9.71 minutes. (b) −306.8 watts for each kilogram per cubic metre. (c) −0.0001015 kilograms per cubic metre for each metre. (d) 3.1 watts for each 100 metres. (e) The density falls by 1.008 per cent, the power rises by 0.504 per cent and the hover time falls by 0.504 per cent, about 3 seconds, for each 100 metres.")
    visitors = lambda m: 400 * math.sqrt(m)
    left = lambda m: visitors(m) * 0.03 * 25 - m
    a(10, close(200 * 0.03 * 25, 150) and 150 / 100 == 1.5 and 150 / 200 == 0.75 and 150**2 == 22500 and visitors(22500) == 60000 and close(60000 * 0.03, 1800) and close(1800 * 25, 45000) and close(left(22500), 22500) and close(left(10000), 20000) and close(left(40000), 20000) and all(left(m) < left(22500) for m in (20000.0, 22000.0, 23000.0, 30000.0)) and _all(((60000 / 22500, "2.67"), (200 / 150, "1.33"), (visitors(22501), "60,001.33"))) and close(200 / 150 * 0.75, 1), says="(a) $$\\tfrac{150}{\\sqrt{a}}$$ euros of margin for each euro: 1.50 at 10,000. (b) 0.75 at 40,000. (c) 22,500 euros a day, which leaves 22,500. (d) The average, 2.67 visitors for each euro. The rate is 1.33, half of it.")
    cubic = lambda x: x**3 + x
    a(11, cubic(1) == 2 and cubic(2) == 10 and close(_slope(lambda y: _undo(cubic, y, 0, 3), 2.0, 1e-4), 1 / 4, rel=1e-5) and close(_slope(lambda y: _undo(cubic, y, 0, 3), 10.0, 1e-4), 1 / 13, rel=1e-5) and _all(((1.025**3 + 1.025, "2.1019"), (_undo(cubic, 2.1, 0, 3), "1.0245"), (_undo(cubic, 10.5, 0, 3), "2.0378"), (0.0378 / 0.5, "0.076"), (1 / 13, "0.077"))) and close(0.01 / 5, 0.002) and close(0.01 / 0.02, 0.5), says="(a) $$g'(f(x)) = \\tfrac{1}{f'(x)}$$: the slopes are reciprocals, each at its own place. (b) ¼ and $$\\tfrac{1}{13}$$. (c) About 1.025; the true solution is 1.0245. (d) $$\\tfrac13\\,y^{-2/3}$$, and no derivative at 0. (e) 0.002 and 0.5: on the flat part of its curve an instrument magnifies the errors of the reading.")
    logistic = lambda r: (lambda x: r * x * (1 - x))

    def orbit(r, x, rounds):
        out = []
        for _ in range(rounds):
            x = logistic(r)(x)
            out.append(x)
        return out

    low, high = orbit(2.8, 0.652857, 5), orbit(3.3, 0.706970, 4)
    gaps = [0.01] + [v - 0.642857 for v in low]
    swings = [b / c for b, c in zip(gaps[1:], gaps)]
    a(12, _all(tuple(zip(low, ("0.634577", "0.649289", "0.637596", "0.646989", "0.639504")))) and _all(tuple(zip(high, ("0.683639", "0.713713", "0.674279", "0.724769")))) and _all(((1 - 1 / 2.8, "0.642857"), (1 - 1 / 3.3, "0.696970"), (0.01 * -0.8, "−0.0080"), (0.01 * 0.64, "0.0064"), (0.01 * (-0.8) ** 5, "−0.0033"), (0.634577 - 0.642857, "−0.0083"), (0.649289 - 0.642857, "0.0064"), (0.639504 - 0.642857, "−0.0034"), (0.01 * -1.3, "−0.0130"), (0.01 * 1.69, "0.0169"), (0.01 * -2.197, "−0.0220"), (0.01 * 1.3**4, "0.0286"), (0.683639 - 0.696970, "−0.0133"), (0.713713 - 0.696970, "0.0167"), (0.674279 - 0.696970, "−0.0227"), (0.724769 - 0.696970, "0.0278"), (_copier(0.04), "0.00467"), (_copier(_copier(0.04)), "0.000065"), (2.8 * 0.642857 * 0.357143, "0.642857"))) and all(close(_slope(logistic(r), 1 - 1 / r), 2 - r, rel=1e-6) for r in (1.5, 2.8, 3.3)) and [_copier_rate(x) for x in (0, 0.5, 1)] == [0, 1.5, 0] and _all(tuple(zip(swings, ("−0.83", "−0.78", "−0.82", "−0.79", "−0.81")))), says="(a) $$x^* = 1 - \\tfrac1a$$, with the slope 2 − a. (b) $$(2 - a)^n$$, because the value never leaves the fixed point. (c) −0.0080, 0.0064 and −0.0033, close to the true gaps. (d) The gap grows by the factor −1.3 in each round. (e) For a between 1 and 3. (f) 0, 1.5 and 0: a slope of 0 squares a small gap, here 0.04, then 0.0047, then 0.000065.")
    bump = lambda x: 0.1 * (1 - x * x) ** 2
    bump1 = lambda x: -0.4 * x + 0.4 * x**3
    bump2 = lambda x: -0.4 + 1.2 * x * x
    table = all(close(bump2(1) * (kmh / 3.6) ** 2, foot) and close(bump2(0) * (kmh / 3.6) ** 2, top) for kmh, foot, top in ((9, 5, -2.5), (18, 20, -10), (36, 80, -40)))
    a(13, _same_slopes(bump, bump1, (-0.9, -0.3, 0.2, 0.7)) and _same_slopes(bump1, bump2, (-0.9, -0.3, 0.2, 0.7)) and close(bump2(0), -0.4) and close(bump2(1), 0.8) and all(abs(bump1(x)) < 1e-12 for x in (-1, 0, 1)) and table and close(_second(lambda t: bump(5 * t), 0.0, 1e-3), -10, rel=1e-3) and _all(((bump(0.05), "0.0995006"), (0.1 - 0.0995006, "0.0004994"), (0.0004994 / 0.01, "0.04994"), (-2 * 0.04994 / 0.01, "−9.99"))) and 49 < (36 / 5) ** 2 < 53, says="(a) $$y' = v \\cdot H'(vt)$$, the slope times the speed. (b) $$y'' = v^2 \\cdot H''(vt)$$. (c) $$H' = -0.4x + 0.4x^3$$ and $$H'' = -0.4 + 1.2x^2$$: −0.4 at the top and 0.8 at the foot. (d) At the foot 5, 20 and 80 metres a second squared, and at the top −2.5, −10 and −40. (e) The jolt goes with the square of the speed. (f) $$y'' = H''(x)\\,x'^{\\,2} + H'(x)\\,x''$$, by the product rule with a chain inside.")
    rows = _squash_unit(0.5, 50)
    shown = (("0.5000", "1.4311", "0.8944", "1.431"), ("0.8944", "0.8282", "1.3333", "1.185"), ("1.3333", "0.4320", "1.6000", "0.512"), ("1.6000", "0.2978", "1.6960", "0.152"), ("1.6960", "0.2621", "1.7228", "0.040"))
    by_hand = _all(((2 / 1.3975, "1.4311"), (1.25**1.5, "1.3975"), (1 / 1.11803, "0.8944"), (1.431 * 0.8282, "1.185"), (1.185 * 0.4320, "0.512"), (0.512 * 0.2978, "0.152"), (0.152 * 0.2621, "0.040")))
    a("paper, the unit from 0.5", all(_all(tuple(zip(row, texts))) for row, texts in zip(rows, shown)) and by_hand and rounds_to(rows[9][3], "0.00004") and 2.5e-29 < rows[49][3] < 3.5e-29 and close(rows[49][2], math.sqrt(3)) and rounds_to(math.sqrt(3), "1.7321") and 2 / 4**1.5 == 0.25, says="| 5 | 1.6960 | 0.2621 | 1.7228 | 0.040 |")
    rows = _squash_unit(0.001, 20)
    wall = (("2", "0.004", "4.00"), ("4", "0.016", "16.0"), ("6", "0.064", "63.9"), ("8", "0.253", "248"), ("10", "0.881", "653"), ("12", "1.595", "242"), ("14", "1.722", "19.0"), ("16", "1.731", "1.21"), ("20", "1.732", "0.0047"))
    a("paper, the unit from 0.001", all(rounds_to(rows[int(n) - 1][2], state) and rounds_to(rows[int(n) - 1][3], product) for n, state, product in wall) and max(range(20), key=lambda i: rows[i][3]) == 9 and rounds_to(2 * math.sqrt(3), "3.46") and 2**10 == 1024 and 1e15 < 2**50 < 1.2e15, says="| 10 | 0.881 | 653 |")
    a("paper, two conditions for one unit", all(2 / (1 + x * x) ** 1.5 <= 2 for x in (0.0, 0.3, 1.0, 5.0)) and all(_squash_unit(x, 50, 0.9)[49][3] <= 0.9**50 + 1e-15 for x in (0.0, 0.5, 2.0)) and _same_slopes(lambda x: 2 * x / math.sqrt(1 + x * x), lambda x: 2 / (1 + x * x) ** 1.5, xs), says="So $$\\lvert w \\rvert < 1 \\div \\gamma$$ is sufficient for vanishing.")
    a("paper, the linear case", _all(((0.5 * 0.9**50, "0.0026"), (25 * 0.9**49, "0.143"), (1225 * 0.9**48, "7.8"), (0.5 * 1.1**50, "58.7"), (25 * 1.1**49, "2,668"), (1.1**49, "106.72"), (25 * 106.72, "2,668"))) and round(1225 * 1.1**48, -2) == 118800, says="| 1.1 | 58.7 | 2,668 | 118,800 |")
    a("paper, the tangent test", _all(((0.5 * 1.11**50, "92.28"), (0.5 * 1.1**50, "58.70"), (92.28 - 58.70, "33.6"), (2668 * 0.01, "26.7"), (2668 * 0.001, "2.67"), (0.5 * 1.101**50 - 0.5 * 1.1**50, "2.73"))) and 1.2 < 33.6 / 26.7 < 1.3, says="The true change is 33.6.")


# ----- 9.6 exponentials and logarithms -----


def _pot96(t, floor=0.0):
    """Pressure in the vacuum pot in millibars: a decay from 1,000 towards floor with the time constant 20 s."""
    return floor + (1000 - floor) * math.exp(-t / 20)


def _sig96(x):
    return 1 / (1 + math.exp(-x))


def _pumpkin(t):
    """Weight of the pumpkin in kilograms on day t."""
    return 600 * _sig96((t - 45) / 8)


def _tablet96(t, slow=0.15, front=8.0):
    return front * (math.exp(-slow * t) - math.exp(-1.2 * t))


def _tablet96_rate(t, slow=0.15, front=8.0):
    return front * (-slow * math.exp(-slow * t) + 1.2 * math.exp(-1.2 * t))


def _gompertz(t):
    """Death rate, share alive and deaths in a year of age, t years after the age of 30."""
    b = math.log(2) / 8
    h = 0.001 * 2 ** (t / 8)
    s = math.exp(-0.001 / b * (math.exp(b * t) - 1))
    return h, s, h * s


def _floor_from_three(p1, p2, p3):
    return (p1 * p3 - p2 * p2) / (p1 + p3 - 2 * p2)


@page(S + "exponentials-and-logarithms/")
def _(a):
    ln, exp = math.log, math.exp
    p = _pot96
    lost = lambda t: p(t) - p(t + 1)
    record = ((0, "1000", "48.8"), (10, "607", "29.6"), (20, "368", "17.9"), (40, "135", "6.6"), (70, "30.2", "1.47"))
    a("opening, the record", all(rounds_to(p(t), shown) and rounds_to(lost(t), gone) and rounds_to(float(gone) / float(shown), "0.049") for t, shown, gone in record) and F(15, 10) / 30 == F(1, 20), says="| 10 s | 607 | 29.6 | 0.049 |")
    a("opening, the friend's forecast", 1000 - 607 == 393 and 607 - 30 == 577 and round(577 / 39.3) == 15 and rounds_to(p(25), "287") and round(10 + 577 / 39.3) == 25 and round(20 * ln(1000 / 30)) == 70, says="Fifteen seconds later the gauge shows 287. It reaches 30 after 70 seconds.")
    a("opening, the rates", close(_slope(p, 0.0), -50, rel=1e-6) and rounds_to(p(10) / 20, "30.3") and 30 / 20 == 1.5 and 20 / 1000 == 0.02 and rounds_to(20 / 30, "0.67") and 20 / 1 == 20 and 20 / 0.02 == 1000, says="At 1,000 millibars a millibar is gone in 0.02 seconds. At 30 it takes 0.67 seconds. At 1 millibar it would take 20 seconds at the rate of that moment")
    a("step 1, a check at 2", _all(((exp(2), "7.389056"), (exp(2.001), "7.396449"), (7.396449 - 7.389056, "0.007393"), (0.007393 / 0.001, "7.393"), ((exp(2.001) - exp(1.999)) / 0.002, "7.38906"))), says="The difference is 0.007393, and divided by 0.001 that is 7.393.")
    a("step 1, a small change of the exponent", rounds_to((1 - exp(-0.02)) * 100, "2") and rounds_to((exp(0.01) - 1) * 100, "1") and _same_slopes(lambda x: 5 * exp(x), lambda x: 5 * exp(x), (-2.0, 0.0, 1.5)), says="A loss that falls by 0.02 is a perplexity that falls by about 2 per cent")
    a("step 2, the pot", _same_slopes(p, lambda t: -p(t) / 20, (0.0, 10.0, 40.0, 70.0)) and rounds_to(p(10) / 20, "30.3") and rounds_to(p(70) / 20, "1.51") and all(close(p(t) / (p(t) / 20), 20) for t in (0, 20, 40)), says="At t = 10 it gives −30.3 millibars a second, and at t = 70 it gives −1.51.")
    a("step 2, a constant and a factor", _all(((exp(-0.05), "0.9512"), (ln(0.95), "-0.0513"), ((1 - exp(-0.05)) * 100, "4.88"))), says="The factor for one second is $$e^{-0.05} = 0.9512$$.")
    bases = ((0.5, "-0.693"), (2, "0.693"), (math.e, "1"), (3, "1.099"), (10, "2.303"))
    a("step 2, any base", all(rounds_to(ln(b), shown) and _same_slopes(lambda x, b=b: b**x, lambda x, b=b: ln(b) * b**x, (-1.0, 0.0, 1.0, 2.5)) for b, shown in bases) and rounds_to(ln(3) * 3, "3.296") and rounds_to(_slope(lambda x: 2**x, 0.0), "0.693"), says="| ln b | −0.693 | 0.693 | 1 | 1.099 | 2.303 |")
    xs = (0.3, 1.0, 2.0)
    inside = _same_slopes(lambda x: exp(3 * x + 1), lambda x: 3 * exp(3 * x + 1), xs) and _same_slopes(lambda x: exp(-x * x / 2), lambda x: -x * exp(-x * x / 2), xs) and _same_slopes(lambda x: exp(math.sqrt(x)), lambda x: exp(math.sqrt(x)) / (2 * math.sqrt(x)), xs) and _same_slopes(lambda x: 2 ** (x * x), lambda x: 2 * x * ln(2) * 2 ** (x * x), xs)
    a("step 2, a function in the exponent", inside and 0 * 5 ** (0 - 1) == 0 and _slope(lambda x: 5**x, 0.0) > 1.6, says="$$2^{x^2}$$ is $$e^{x^2 \\ln 2}$$ and has the derivative $$2x \\ln 2 \\cdot 2^{x^2}$$.")
    a("step 3, the slope of the logarithm", _same_slopes(ln, lambda x: 1 / x, (0.5, 1.0, 2.0, 4.0, 10.0)) and 4.001 / 4 == 1.00025 and rounds_to(ln(1.00025), "0.00024997") and rounds_to(0.00024997 / 0.001, "0.24997") and _same_slopes(lambda q: 20 * ln(1000 / q), lambda q: -20 / q, (1.0, 30.0, 607.0)) and _same_slopes(lambda x: ln(7 * x), lambda x: 1 / x, xs) and _same_slopes(lambda x: ln(-x), lambda x: 1 / x, (-3.0, -0.4)), says="*Check at x = 4.* ln 4.001 − ln 4 is ln 1.00025, which is 0.00024997. Divided by the step 0.001: 0.24997. ✓")
    a("step 3, other bases", _all(((1 / ln(10), "0.4343"), (1 / ln(2), "1.4427"), (10 / ln(10), "4.343"), (4.343 * 0.01, "0.043"), (10 * math.log10(1.01), "0.043"), (1.4427 * 1000 / 1e6, "0.0014"), (ln(1.01), "0.00995"))), says="one per cent more power is 0.043 decibels more")
    a("step 3, seconds for a millibar", _all(((20 / 1000, "0.02"), (20 / 100, "0.2"), (20 / 30, "0.67"), (20 / 1, "20"), (20 * ln(1000 / 30), "70"), (20 * ln(30), "68"))) and 30 - 1 == 29, says="| seconds for a millibar, at the rate of the moment | 0.02 | 0.2 | 0.67 | 20 |")
    days = (20, 30, 40, 50, 60, 70)
    weights = ("25.3", "79.8", "209.2", "390.8", "520.2", "574.7")
    gains = ("54.5", "129.4", "181.6", "129.4", "54.5")
    logs = ("1.149", "0.964", "0.625", "0.286", "0.100")
    w = [float(v) for v in weights]
    record_ok = all(rounds_to(_pumpkin(d), shown) for d, shown in zip(days, weights)) and all(rounds_to(w[i + 1] - w[i], gains[i]) and rounds_to(ln(w[i + 1] / w[i]), logs[i]) for i in range(5))
    a("step 4, the pumpkin's record", record_ok and [round(float(v) * 10, 2) for v in logs] == [11.49, 9.64, 6.25, 2.86, 1.0], says="| 40 | 209.2 kg | 129.4 | 0.964 |")
    a("step 4, 215 per cent in ten days", rounds_to((79.8 / 25.3 - 1) * 100, "215") and rounds_to(1.149 / 10, "0.115") and rounds_to((exp(0.115) - 1) * 100, "12.2"), says="Counted from each day to the next, the same growth is $$e^{0.115} - 1$$, which is 12.2 per cent.")
    a("step 4, changes that add", _all(((ln(1.8), "0.5878"), (ln(1.6), "0.4700"), (0.5878 - 0.4700, "0.1178"), (ln(1.125), "0.1178"), (ln(1.25), "0.2231"), (ln(0.8), "-0.2231"), (ln(1.03), "0.0296"), (100 * ln(1.8), "58.8"))) and F(18, 16) == F(1125, 1000) and F(125, 100) * F(8, 10) == 1, says="$$\\ln 1.8 - \\ln 1.6 = 0.5878 - 0.4700 = 0.1178 = \\ln 1.125$$")
    cubic = lambda x: x * x * (1 + x)
    a("step 4, the slope on log-log paper", all(close(x * _slope(cubic, x) / cubic(x), 2 + x / (1 + x), rel=1e-6) for x in (0.01, 0.5, 3.0, 200.0)) and 2 + 0.01 / 1.01 < 2.01 and 2 + 200 / 201 > 2.99, says="$$\\frac{x\\,y'}{y} = x\\left(\\frac2x + \\frac{1}{1 + x}\\right) = 2 + \\frac{x}{1 + x}$$")
    r2 = math.sqrt(2)
    powers = all(_same_slopes(lambda x, e=e: x**e, lambda x, e=e: e * x ** (e - 1), (0.5, 1.0, 4.0)) for e in (r2, math.pi, -0.3, 2.5))
    a("step 5, an exponent that is no fraction", powers and _all(((r2, "1.41421"), (4 ** (r2 - 1), "1.77575"), (1.41421 * 1.77575, "2.5113"), (r2 * 4 ** (r2 - 1), "2.5113"), (4**r2, "7.102993"), (4.001**r2, "7.105505"), ((7.105505 - 7.102993) / 0.001, "2.512"))), says="From the values $$4^{\\sqrt2} = 7.102993$$ and $$4.001^{\\sqrt2} = 7.105505$$ the quotient is 2.512. ✓")
    xx = lambda x: x**x
    a("step 5, x to the power x", _same_slopes(xx, lambda x: xx(x) * (ln(x) + 1), (0.2, 1.0, 2.0, 3.0)) and _all(((ln(2) + 1, "1.69315"), (4 * 1.69315, "6.7726"), (_quotient(xx, 1.999, 0.002), "6.7726"), (1 / math.e, "0.368"), (xx(1 / math.e), "0.692"))) and xx(0.3) > xx(1 / math.e) < xx(0.45), says="*Check at x = 2.* The formula gives 4 · 1.69315 = 6.7726.")
    y6 = lambda x: x**3 * math.sqrt(x + 1) / (2 * x - 1) ** 2
    rate6 = lambda x: 3 / x + 1 / (2 * (x + 1)) - 4 / (2 * x - 1)
    a("step 6, the logarithm first", _same_slopes(y6, lambda x: y6(x) * rate6(x), (1.0, 3.0, 5.5)) and close(rate6(3), 0.325) and close(y6(3), 2.16) and F(27 * 2, 25) == F(216, 100) and _all(((2.16 * 0.325, "0.702"), (y6(3.001), "2.160702"), ((2.160702 - 2.16) / 0.001, "0.702"))) and close(1 + 0.125 - 0.8, 0.325), says="*Check.* y(3.001) = 2.160702, and the quotient is 0.702. ✓")
    a("step 6, the river engineer", 1 / 0.025 == 40 and close(math.sqrt(0.0009), 0.03) and _all(((0.8 ** (5 / 3), "0.6894"), (40 * 20 * 0.6894 * 0.03, "16.5"), (5 / 3 * 2, "3.3"), (16.546 * 0.0333, "0.55"), (1.5 * 3 / 5, "0.9"), (0.009 * 800, "7"))), says="$$40 \\cdot 20 \\cdot 0.6894 \\cdot 0.03 = 16.5$$")
    a("step 6, the best place", all(close(_slope(lambda x, n=n: x**n * exp(-x), n), 0, abs_=1e-7) and (n - 0.1) ** n * exp(-(n - 0.1)) < n**n * exp(-n) > (n + 0.1) ** n * exp(-(n + 0.1)) for n in (1, 2, 3.5)), says="$$\\tfrac{n}{x} - 1 = 0$$, so x = n")
    pulse = lambda x: x * exp(-x)
    a("step 7, the bell and the pulse", _same_slopes(pulse, lambda x: (1 - x) * exp(-x), (0.2, 1.0, 3.0)) and rounds_to(pulse(1), "0.368") and 1 / 0.2 == 5 and close(_slope(lambda t: 0.2 * t * exp(-0.2 * t), 5.0), 0, abs_=1e-8) and _same_slopes(lambda t: 3 + 9 * exp(-t / 4), lambda t: -(3 + 9 * exp(-t / 4) - 3) / 4, (0.0, 2.0, 9.0)), says="The top is at x = 1 with the height $$\\tfrac1e = 0.368$$.")
    sg = _sig96
    a("step 7, the sigmoid", _same_slopes(sg, lambda x: sg(x) * (1 - sg(x)), (-4.0, -1.0, 0.0, 2.0, 6.0)) and close(0.9 * 0.1, 0.09) and sg(0) * (1 - sg(0)) == 0.25 and all(sg(x) * (1 - sg(x)) < 0.25 for x in (-3, -0.1, 0.1, 5)) and rounds_to(sg(4) * (1 - sg(4)), "0.018") and rounds_to(sg(6) * (1 - sg(6)), "0.0025"), says="the slope is 0.018 at x = 4 and 0.0025 at x = 6")
    a("step 7, the pumpkin's formula", _same_slopes(_pumpkin, lambda t: _pumpkin(t) * (1 - _pumpkin(t) / 600) / 8, (20.0, 45.0, 70.0)) and F(600, 4 * 8) == F(1875, 100) and F(1, 8) == F(125, 1000) and _pumpkin(45) == 300, says="$$\\tfrac{600}{4 \\cdot 8} = 18.75$$")
    soft = lambda x: ln(1 + exp(x))
    a("step 7, the softplus and the loss of lesson 8.9", _same_slopes(soft, sg, (-5.0, 0.0, 3.0)) and _same_slopes(lambda v: ln(1 + exp(-v)), lambda v: -1 / (1 + exp(v)), (-2.0, 0.0, 1.5, 6.0)) and all(-1 / (1 + exp(v)) < 0 for v in (-50, 0, 50)), says="$$L'(w) = -\\frac{1}{1 + e^{w}}$$")
    try:
        exp(710)
        overflow = False
    except OverflowError:
        overflow = exp(709) > 1e307
    a("step 8, where the rules stop", close(1 / 0.1, 10) and close(1 / 1e-6, 1e6) and close(10 * 0.01, 0.1) and close(30 * 0.01, 0.3) and _all(((exp(0.3), "1.35"), (ln(1.05), "0.0488"), (ln(1.5), "0.405"), (ln(2), "0.693"))) and overflow and all(close(soft(x), x + ln(1 + exp(-x))) for x in (-3.0, 0.5, 40.0, 700.0)), says="ln 1.05 = 0.0488, but ln 1.5 = 0.405")
    cage = all(h / (x + h) <= ln(x + h) - ln(x) <= h / x for x in (0.2, 1.0, 7.0) for h in (0.001, 0.1, 3.0))
    q = lambda x: 4 * exp(0.7 * x) * exp(-0.7 * x)
    a("derivation, the cage for the logarithm", cage and _all(((0.1 / 1.1, "0.0909"), (ln(1.1), "0.0953"))) and close(_slope(q, 1.3), 0, abs_=1e-8) and all(close((b**1e-7 - 1) / 1e-7, ln(b), rel=1e-5) for b in (0.5, 2, 3, 10)), says="For x = 1 and h = 0.1 this reads 0.0909 < ln 1.1 < 0.1, and ln 1.1 is 0.0953.")
    C, dC = _tablet96, _tablet96_rate
    top = ln(8) / 1.05
    a("example 1, the top", _same_slopes(C, dC, (0.5, 2.0, 12.0)) and close(dC(top), 0, abs_=1e-12) and close(7 * 1.2 / 1.05, 8) and _all(((ln(8), "2.0794"), (2.0794 / 1.05, "1.98"), (0.15 * top, "0.2971"), (exp(-0.2971), "0.7430"), (0.7430 / 8, "0.0929"), (8 * (0.7430 - 0.0929), "5.20"), (C(top), "5.20"), (dC(1.9), "0.080"), (dC(2.1), "-0.103"), (8 * 1.2 * 0.0929, "0.89"), (8 * 0.15 * 0.7430, "0.89"))), says="$$t = \\frac{\\ln 8}{1.05} = \\frac{2.0794}{1.05} = 1.98 \\text{ hours}$$")
    a("example 1, twelve hours and four", exp(-14.4) < 1e-6 and _all(((exp(-1.8), "0.1653"), (8 * 0.1653, "1.322"), (-0.15 * 1.322, "-0.198"), (dC(12), "-0.198"), (exp(-0.6), "0.5488"), (exp(-4.8), "0.0082"), (8 * 0.5406, "4.325"), (C(4), "4.325"), (-0.15 * exp(-0.6), "-0.08232"), (1.2 * exp(-4.8), "0.00988"), (8 * (-0.08232 + 0.00988), "-0.580"), (dC(4), "-0.580"), (-0.580 / 4.325, "-0.134"), (0.693 / 0.15, "4.6"))) and close(0.5488 - 0.0082, 0.5406), says="$$C(12) = 8 \\cdot 0.1653 = 1.322 \\qquad\\qquad C'(12) = -0.15 \\cdot 1.322 = -0.198$$")
    top2 = ln(16) / 1.125
    a("example 1, the next tablet and the second patient", close(1.2 / 0.075, 16) and close(dC(top2, 0.075, 7.467), 0, abs_=1e-12) and _all(((ln(10), "2.3026"), (2.3026 / 0.15, "15.35"), (7 * 1.2 / 1.125, "7.467"), (ln(16), "2.7726"), (2.7726 / 1.125, "2.46"), (exp(-0.075 * top2), "0.8312"), (0.8312 / 16, "0.0520"), (7.467 * 0.7792, "5.82"), (C(top2, 0.075, 7.467), "5.82"), (7.467 / 0.8, "9.33"), (ln(9.33), "2.233"), (2.233 / 0.075, "29.8"), (0.075 * 15.35, "1.151"), (7.467 * exp(-1.151), "2.36"), (5.82 / 5.20, "1.12"))) and close(0.8312 - 0.0520, 0.7792) and round((2.46 - 1.98) * 60) == 29, says="at $$t = \\tfrac{2.7726}{1.125} = 2.46$$ hours")
    a("example 1, the close", _all(((C(1.9), "5.1978"), (C(1.98), "5.2010"), (C(2.1), "5.1946"), (20 * 24 / (24**2 + 4), "0.83"), (8 * exp(-3.6), "0.22"))), says="C(1.9) = 5.1978, C(1.98) = 5.2010 and C(2.1) = 5.1946")
    lives = (310, 520, 880, 1240, 2050)
    lnL = lambda lam, n=5, hours=5000: n * ln(lam) - hours * lam
    table = (("0.0008", "-35.654", "4", "-39.654"), ("0.001", "-34.539", "5", "-39.539"), ("0.0012", "-33.627", "6", "-39.627"))
    a("example 2, five lamps", sum(lives) == 5000 and F(5, 5000) == F(1, 1000) and sum(lives) / 5 == 1000 and all(rounds_to(5 * ln(float(lam)), first) and close(5000 * float(lam), float(second)) and rounds_to(lnL(float(lam)), total) for lam, first, second, total in table) and 6e-18 < exp(-39.539) < 8e-18 and close(_slope(lnL, 0.001, 1e-9), 0, abs_=1e-3) and _same_slopes(lambda v: v**5 * exp(-5000 * v), lambda v: v**4 * exp(-5000 * v) * (5 - 5000 * v), (0.0005, 0.001, 0.002), rel=1e-4) and 200 * (-39.539 / 5) < ln(5e-324), says="| ln L | −39.654 | −39.539 | −39.627 |")
    a("example 2, a lamp that has not failed", sum(lives[:4]) == 2950 and 2950 + 1500 == 4450 and rounds_to(4 / 4450, "0.00090") and 4450 / 4 == 1112.5 and 2950 / 4 == 737.5 and 4450 / 5 == 890 and close(_slope(lambda v: lnL(v, 4, 4450), 4 / 4450, 1e-9), 0, abs_=1e-3), says="$$\\lambda = \\frac{4}{4450} = 0.00090 \\text{ per hour}$$")
    times = (0, 40, 80, 120, 160, 200)
    shown = ("1000", "139", "22.2", "6.47", "4.33", "4.05")
    logs3 = ("6.908", "4.934", "3.100", "1.867", "1.466", "1.399")
    slopes3 = ("-0.049", "-0.046", "-0.031", "-0.010", "-0.002")
    readings = [float(v) for v in shown]
    stall = all(rounds_to(p(t, 4.0), s) for t, s in zip(times, shown)) and all(rounds_to(ln(v), s) for v, s in zip(readings, logs3)) and all(rounds_to((float(logs3[i + 1]) - float(logs3[i])) / 40, slopes3[i]) for i in range(5))
    a("example 3, the record and its logarithm", stall, says="| 80 | 22.2 | 3.100 |")
    above = ("996", "135", "18.2", "2.47", "0.33", "0.05")
    logs4 = ("6.904", "4.905", "2.901", "0.904", "-1.109", "-3.0")
    slopes4 = ("-0.0500", "-0.0501", "-0.0499", "-0.0503")
    lifted = all(rounds_to(v - 4, s) for v, s in zip(readings, above)) and all(rounds_to(ln(float(v)), s) for v, s in zip(above, logs4)) and all(rounds_to((float(logs4[i + 1]) - float(logs4[i])) / 40, slopes4[i]) for i in range(4)) and rounds_to((-3.0 + 1.109) / 40, "-0.047")
    a("example 3, the level subtracted", lifted and _same_slopes(lambda t: p(t, 4.0), lambda t: -p(t, 4.0) / 20 + 0.2, (0.0, 80.0, 200.0)) and close(996 / 20 * 4 / 996, 0.2) and close(0.2 * 20, 4) and close(0.2 * 60, 12) and 4 + 12 == 16 and rounds_to(4 + 996 * exp(-4), "22.24"), says="| 160 | 0.33 | −1.109 |")
    a("what people get wrong", _all(((1.215**10, "7.0"), (ln(3.15), "1.15"), (ln(1.05), "0.0488"), (ln(10), "2.3"), (1 / ln(2), "1.44"), (ln(2), "0.69"), (math.log10(2), "0.30"), (_slope(lambda x: 2**x, 0.0), "0.693"))) and ln(1 + 1) > 0 == ln(1) + ln(1), says="Ten days at 21.5 per cent a day is $$1.215^{10} = 7.0$$, a rise of 600 per cent.")
    f1 = ((lambda x: 4 * exp(-3 * x), lambda x: -12 * exp(-3 * x), 0.5, "-2.678"), (lambda x: 5 * 2**x, lambda x: 5 * ln(2) * 2**x, 3.0, "27.73"), (lambda x: ln(7 * x), lambda x: 1 / x, 2.0, "0.5"), (lambda x: x * x * exp(-x), lambda x: (2 * x - x * x) * exp(-x), 1.0, "0.368"), (lambda x: ln(x * x + 4), lambda x: 2 * x / (x * x + 4), 2.0, "0.5"), (lambda x: exp(math.sqrt(x)), lambda x: exp(math.sqrt(x)) / (2 * math.sqrt(x)), 4.0, "1.847"))
    a(1, all(_same_slopes(f, df, (x0, x0 + 0.7)) and rounds_to(df(x0), shown) for f, df, x0, shown in f1) and (2 * 2 - 2 * 2) * exp(-2) == 0 and _all(((exp(-1.5), "0.22313"), (-12 * 0.22313, "-2.678"), (ln(2), "0.69315"), (5 * 0.69315 * 8, "27.73"), (5 * 2**3.001, "40.02774"), ((40.02774 - 40) / 0.001, "27.74"))), says="(a) $$-12e^{-3x}$$, −2.678. (b) $$5 \\ln 2 \\cdot 2^x$$, 27.73. (c) $$\\tfrac1x$$, 0.5. (d) $$(2x - x^2)\\,e^{-x}$$, 0.368 and 0. (e) $$\\tfrac{2x}{x^2 + 4}$$, 0.5. (f) $$\\tfrac{e^{\\sqrt{x}}}{2\\sqrt{x}}$$, 1.847.")
    pw = lambda x: 2.5**x
    a(2, 2.5 * 4**1.5 == 20 and 2.5**4 == 39.0625 and 4 * 2.5**3 == 62.5 and 4 * 4**3 == 256 == 4**4 and _all(((ln(2.5), "0.9163"), (0.9163 * 39.0625, "35.79"), (2.5**2.5, "9.88"), (ln(4) + 1, "2.3863"), (256 * 2.3863, "610.9"), (_quotient(pw, 4, 0.001), "35.81"), (256 * ln(4), "354.9"), (256 + 354.9, "610.9"))), says="(a) 20. (b) 35.79. (c) 0. (d) 610.9. (e) 62.5 from the wrong rule. The quotient gives 35.81.")
    doubling = lambda r: ln(2) / ln(1 + r / 100)
    better = lambda r: abs(72 / r - doubling(r)) < abs(69.3 / r - doubling(r))
    a(3, _all(((exp(0.03), "1.0305"), (exp(-0.2), "0.8187"), (ln(1.02), "0.0198"), (ln(0.97), "-0.0305"), (ln(1.5), "0.4055"), (doubling(2), "35.00"), (doubling(8), "9.01"), (doubling(20), "3.80"), (69.3 / 2, "34.65"), (69.3 / 8, "8.66"), (69.3 / 20 + 1e-9, "3.47"), (1.08**9, "1.999"))) and 72 / 2 == 36 and 72 / 8 == 9 and 72 / 20 == 3.6 and not better(3.5) and better(4) and better(8) and better(20) and all(72 % d == 0 for d in (2, 3, 4, 6, 8, 9, 12)) and all(69.3 / r < doubling(r) for r in (0.5, 2, 8, 20, 60)) and abs(70 / 2 - doubling(2)) < 0.01 and abs(72 / 8 - doubling(8)) < 0.01, says="(a) 1 + x and x − 1. (b) 1.03, 0.8, 0.02, −0.03 and 0.5, against 1.0305, 0.8187, 0.0198, −0.0305 and 0.4055. (c) About 69.3 ÷ r years: 34.65, 8.66 and 3.47 against 35.00, 9.01 and 3.80. (d) 72 is better from about 4 per cent up, and best near 8. The rule with 69.3 always gives too short a time, because ln(1 + u) is below u.")
    lg = math.log10
    a(4, _all(((3**0.001, "1.0011"), (ln(3), "1.099"), (ln(1.001), "0.0009995"), (0.0009995 / 0.001, "0.9995"), (exp(1.002001), "2.72373"), ((2.72373 - 2.71828) / 0.001, "5.45"), (2 * math.e, "5.437"), (exp(5), "148.4"), (lg(10.01), "1.000434"), (0.000434 / 0.01, "0.0434"), (0.4343 / 10, "0.0434"), (0.001 + exp(0.001), "1.0020005"), (ln(1.0020005), "0.0019985"), (0.0019985 / 0.001, "2.00"))) and close(1.001**2, 1.002001) and _same_slopes(lambda x: ln(x + exp(x)), lambda x: (1 + exp(x)) / (x + exp(x)), (0.0, 1.0)) and _same_slopes(lambda x: exp(x * x), lambda x: 2 * x * exp(x * x), (0.3, 1.0)) and _same_slopes(lg, lambda x: 0.4343 / x, (2.0, 10.0), rel=1e-4), says="(a) $$\\ln 3 \\cdot 3^x$$. (b) $$\\tfrac1x$$. (c) $$2x\\,e^{x^2}$$. (d) $$\\tfrac{1 + e^x}{x + e^x}$$. (e) 0. (f) $$\\tfrac{0.4343}{x}$$.")
    y5 = lambda x: x**3 * exp(-x) * math.sqrt(2 * x + 1)
    r5 = lambda x: 3 / x - 1 + 1 / (2 * x + 1)
    y5c = lambda x: (x * x + 1) ** x
    best5 = (6 + math.sqrt(60)) / 4
    a(5, _same_slopes(y5, lambda x: y5(x) * r5(x), (1.0, 2.0, 3.4)) and close(r5(2), 0.7) and close(r5(best5), 0, abs_=1e-12) and close(2 * best5**2 - 6 * best5 - 3, 0, abs_=1e-12) and _all(((exp(-2), "0.13534"), (math.sqrt(5), "2.23607"), (8 * 0.13534 * 2.23607, "2.4210"), (2.4210 * 0.7, "1.695"), (best5, "3.436"), (ln(2) + 1, "1.6931"), (2 * (ln(2) + 1), "3.386"), (y5(3.3), "3.654"), (y5(3.436), "3.664"), (y5(3.6), "3.651"), (y5c(1.0001), "2.000339"), ((2.000339 - 2) / 0.0001, "3.39"))) and _same_slopes(y5c, lambda x: y5c(x) * (ln(x * x + 1) + 2 * x * x / (x * x + 1)), (0.5, 1.0, 2.0)), says="(a) $$\\tfrac3x - 1 + \\tfrac{1}{2x + 1}$$, and $$y'(2) = 1.695$$. (b) At x = 3.436. (c) 3.386.")
    amp = lambda t: 0.80 * exp(-(t - 2) / 5)
    a(6, close(0.80 / 0.16, 5) and close(_slope(amp, 2.0), -0.16, rel=1e-6) and _all(((amp(0), "1.19"), (amp(10), "0.162"), (5 * ln(16), "13.86"), (2 + 5 * ln(16), "15.9"), (4.343 * 0.4, "1.74"), (10 / ln(10) * 0.4, "1.737"), (60 / 1.737, "34.5"), (exp(-13.8) * 1e6, "1.0"))) and close(0.05 / 0.80, 1 / 16) and close(_slope(lambda t: ln(amp(t) ** 2), 3.0), -0.4, rel=1e-6) and close(0.4 * 34.5, 13.8) and close(10 * math.log10(1e-6), -60), says="(a) 5 seconds. (b) $$0.80\\,e^{-(t-2)/5}$$: 1.19 micrometres at the stroke and 0.162 after 10 seconds. (c) After 15.9 seconds. (d) −0.4 per second, a time constant of 2.5 seconds. (e) 1.74 decibels a second, and 34.5 seconds for 60 decibels.")
    v7 = lambda t: 4000 * t * 2**-t
    dv7 = lambda t: 4000 * 2**-t * (1 - t * ln(2))
    t7 = 1 / ln(2)
    a(7, _same_slopes(v7, dv7, (0.5, 1.4, 3.0, 6.0)) and round((t7 - 1) * 60) == 27 and _all(((t7, "1.4427"), (math.e * ln(2), "1.8842"), (4000 / 1.8842, "2123"), (v7(t7), "2123"), (1 / 3 - ln(2), "-0.360"), (1 / 6 - ln(2), "-0.526"), (2**-1.4, "0.3789"), (1 - 1.4 * ln(2), "0.0296"), (4000 * 0.3789 * 0.0296, "44.9"), (dv7(1.4), "44.9"), (2**-1.5, "0.3536"), (1 - 1.5 * ln(2), "-0.0397"), (4000 * 0.3536 * -0.0397, "-56.2"), (dv7(1.5), "-56.2"), (v7(1.4), "2122.0"), (v7(1.5), "2121.3"))), says="(a) $$4{,}000 \\cdot 2^{-t}(1 - t \\ln 2)$$. (b) After 1.4427 hours, 1 hour 27 minutes, at 2,123 readers an hour. (c) $$\\tfrac1t - \\ln 2$$: −0.360 and −0.526, settling at −0.693, a halving in each hour. (d) 44.9 and −56.2.")
    el8 = lambda n: 1 + 1 / ln(n)
    T8 = lambda n: n * ln(n)
    T8b = lambda n: 50 * n + 0.02 * n * n
    el8b = lambda n: 1 + 0.02 * n / (50 + 0.02 * n)
    a(8, all(close(n * _slope(T8, n, n * 1e-6) / T8(n), el8(n), rel=1e-6) and close(n * _slope(T8b, n, n * 1e-6) / T8b(n), el8b(n), rel=1e-6) for n in (100.0, 2500.0, 1e5)) and _all(((ln(1000), "6.908"), (el8(1e3), "1.145"), (ln(1e6), "13.816"), (el8(1e6), "1.072"), (ln(1e9), "20.723"), (el8(1e9), "1.048"), (el8(1e5), "1.087"), (ln(12), "2.4849"), (ln(10), "2.3026"), (2.4849 / 2.3026, "1.079"), (1000**1.08, "1738"), ((1738 / 1500 - 1) * 100, "16"), (el8b(100), "1.04"), (el8b(1e5), "1.98"))) and close(T8(1e6) / T8(1e5), 12) and close(1000 * ln(1e9) / ln(1e6), 1500) and el8b(2500) == 1.5 and 50 * 2500 == 0.02 * 2500**2 and close(el8(math.e), 2), says="(a) $$1 + \\tfrac{1}{\\ln n}$$. (b) 1.145, 1.072 and 1.048. (c) 1.079. (d) 1,738 against 1,500. Measure at sizes far apart: the slope of n ln n falls, and that of a power law does not. (e) 1.04, 1.5 and 1.98.")
    m9 = lambda flux: -2.5 * math.log10(flux)
    a(9, _same_slopes(m9, lambda flux: -1.0857 / flux, (0.5, 1.0, 20.0), rel=1e-4) and _all(((1 / ln(10), "0.43429"), (2.5 * 0.43429, "1.0857"), (1.0857 * 0.01, "0.0109"), (m9(0.99), "0.01091"), (1.0857 * 0.015, "0.0163"), (1.0857 * 0.000084, "0.000091"), (0.002 / 1.0857, "0.0018"), (1.5 / 0.18, "8"), (0.002 / 1.0857 * 100 / 0.0084, "22"), (5 / 1.0857, "4.6"), (1 / 1.0857 * 100, "92"), (10**0.4, "2.512"))) and close(10 ** (5 / 2.5), 100) and round((2.512 - 1) * 100) == 151, says="(a) $$-\\tfrac{1.0857}{F}$$. One per cent less flux is 0.0109 magnitudes more. (b) 0.0163 and 0.000091 magnitudes. (c) 0.18 per cent. The giant, but not the small planet. (d) 460 per cent by the line, against a true factor of 100. The derivative is for small changes only.")
    loss_yes = lambda wt, x: -ln(sg(wt * x))
    loss_no = lambda wt, x: -ln(1 - sg(wt * x))
    grads = all(close(_slope(lambda wt: loss_yes(wt, x), w0), -(1 - sg(w0 * x)) * x, rel=1e-6) and close(_slope(lambda wt: loss_no(wt, x), w0), sg(w0 * x) * x, rel=1e-6) for x in (1.0, -1.0, 2.5) for w0 in (-0.7, 0.0, 1.3))
    steps, wt = [], 0.0
    for _ in range(3):
        slope = -1 / (1 + exp(wt))
        steps.append((wt, slope))
        wt -= slope
    total = lambda wt: loss_yes(wt, 1) + loss_no(wt, -1) + loss_no(wt, 1)
    a(10, grads and _all(((steps[0][1], "-0.5"), (steps[1][0], "0.5"), (steps[1][1], "-0.3775"), (steps[2][0], "0.8775"), (steps[2][1], "-0.2937"), (wt, "1.1712"), (ln(2), "0.693"), (sg(0.6), "0.6457"), (3 * 0.6457 - 2, "-0.063"), (sg(0.8), "0.6900"), (3 * 0.6900 - 2, "0.070"))) and all(close(loss_yes(v, 1), ln(1 + exp(-v))) and close(loss_no(v, -1), ln(1 + exp(-v))) and close(loss_no(v, 1), ln(1 + exp(v))) and close(_slope(total, v), 3 * sg(v) - 2, rel=1e-5, abs_=1e-8) for v in (-1.0, 0.3, 0.6, 0.8, 2.0)) and close(sg(ln(2)), 2 / 3) and close(ln((2 / 3) / (1 / 3)), ln(2)), says="(a) −(1 − p)x and px. (b) (p − t)x. (c) Both have the slope $$-\\tfrac{1}{1 + e^w}$$. The steps lead to 0.5, 0.8775 and 1.1712, and the slope is never 0. (d) At w = ln 2 = 0.693, where p = ⅔, the share of the examples that say yes.")
    B11 = ln(2) / 8
    g_h = lambda t: _gompertz(t)[0]
    g_s = lambda t: _gompertz(t)[1]
    g_d = lambda t: _gompertz(t)[2]
    t11 = 8 * ln(86.64) / ln(2)
    a(11, g_s(0) == 1 and all(close(-_slope(g_s, t, 1e-4) / g_s(t), g_h(t), rel=1e-6) and close(_slope(g_d, t, 1e-4) / g_d(t), B11 - g_h(t), rel=1e-5, abs_=1e-9) for t in (5.0, 20.0, 50.0, 60.0)) and _all(((B11, "0.0866"), (g_h(20), "0.0057"), (g_h(50), "0.0761"), (g_h(60), "0.181"), (2**6.25 - 1, "75.11"), (0.001 / B11, "0.011542"), (0.011542 * 75.11, "0.8669"), (exp(-0.8669), "0.420"), (g_s(50), "0.420"), (0.0866 / 0.001, "86.6"), (B11 / 0.001, "86.64"), (ln(86.64) / ln(2), "6.437"), (8 * 6.437, "51.5"), (t11, "51.5"), (exp(-0.011542 * 85.64), "0.372"), (0.0866 * 0.372, "0.0322"), (g_d(45), "0.0282"), (g_d(51.5), "0.0322"), (g_d(58), "0.0266"), (-(g_s(50.001) - g_s(49.999)) / (0.002 * g_s(50)), "0.0761"))) and close(86.64 - 1, 85.64) and 30 + 51.5 == 81.5, says="(a) The exponent has the rate −h, so $$S' = -hS$$. (b) 0.0057, 0.0761 and 0.181 a year, and 42 per cent reach 80. (c) At the age of 81.5, where the death rate equals B. (d) At age zero. A late hump of failures shows a rising rate.")
    root12 = lambda x: x ** (1 / x)
    pairs = [(x, y) for x in range(1, 60) for y in range(x + 1, 60) if x**y == y**x]
    a(12, _same_slopes(root12, lambda x: root12(x) * (1 - ln(x)) / (x * x), (0.7, 2.0, math.e, 5.0)) and _all(((root12(math.e), "1.4447"), (math.sqrt(2), "1.4142"), (3 ** (1 / 3), "1.4422"), (exp(math.pi), "23.14"), (math.pi**math.e, "22.46"), (root12(2.7), "1.44466"), (root12(2.75), "1.44463"), (root12(math.e), "1.44467"))) and close(root12(4), math.sqrt(2)) and max(range(1, 200), key=root12) == 3 and pairs == [(2, 4)], says="(a) $$x^{1/x} \\cdot \\tfrac{1 - \\ln x}{x^2}$$. (b) At x = e, where it is 1.4447. (c) n = 3. The numbers 2 and 4 tie. (d) $$e^{\\pi}$$ is larger. (e) No.")
    B13 = lambda x: x**5 / (exp(x) - 1)
    N13 = lambda x: x**3 / (exp(x) - 1)
    row13 = [3.0]
    for _ in range(5):
        row13.append(3 * (1 - exp(-round(row13[-1], 4))))
    x13 = 3.0
    for _ in range(200):
        x13 = 3 * (1 - exp(-x13))
    a(13, all(close(_slope(B13, x) / B13(x), 5 / x - exp(x) / (exp(x) - 1), rel=1e-6) for x in (1.0, 4.0, 6.0)) and close(_slope(B13, 4.965114), 0, abs_=1e-5) and close(_slope(N13, x13), 0, abs_=1e-6) and _all(((B13(4.9), "21.1926"), (B13(4.9651), "21.2014"), (B13(5.0), "21.1989"), (row13[1], "2.8506"), (row13[2], "2.8266"), (row13[3], "2.8224"), (row13[4], "2.8216"), (row13[5], "2.8215"), (x13, "2.8214"), (1 - exp(-2.8214), "0.94048"), (3 * 0.94048, "2.8214"), (0.014388 / (4.9651 * 5772) * 1e9, "502"), (0.014388 / (2.8214 * 5772) * 1e9, "883.5"), (5 * (1 - exp(-4.9651)), "4.9651"))) and close((1000 / 500) ** 2, 4), says="(a) $$\\tfrac5x - \\tfrac{e^x}{e^x - 1}$$. (b) Setting it to 0 gives $$x = 5(1 - e^{-x})$$. (c) 21.1926, 21.2014, 21.1989. (d) $$x = 3(1 - e^{-x})$$, with the solution 2.8214. (e) 502 nanometres and 883.5 nanometres. The top of a density depends on the unit against which it is counted.")
    f37 = lambda y: 0.3 * ln(y) + 0.1 * ln(1 - y)
    corner = lambda y: -ln(y) - ln(1 - y)
    a("paper, the best answer of the discriminator", close(0.3 / (0.3 + 0.1), 0.75) and _all(((f37(0.70), "-0.2274"), (f37(0.75), "-0.2249"), (f37(0.80), "-0.2279"), (corner(0.5), "1.386"), (corner(0.1), "2.408"))) and close(_slope(f37, 0.75), 0, abs_=1e-8) and close(_slope(corner, 0.5), 0, abs_=1e-8) and corner(0.3) > corner(0.5) < corner(0.7) and _slope(ln, 1.0 - 1e-6) > 0.99, says="| value | −0.2274 | −0.2249 | −0.2279 |")
    rows38 = ((-6, "0.0025", "0.9975"), (-4, "0.018", "0.982"), (-2, "0.119", "0.881"), (0, "0.5", "0.5"), (2, "0.881", "0.119"))
    a("paper, the two losses of the generator", all(rounds_to(sg(s), d) and rounds_to(1 - sg(s), second) and close(_slope(lambda v: ln(1 - sg(v)), s), -sg(s), rel=1e-6) and close(_slope(lambda v: ln(sg(v)), s), 1 - sg(s), rel=1e-6) for s, d, second in rows38) and round(0.9975 / 0.0025) == 399 and close(1 / 0.0025, 400) and rounds_to(0.0025 * (1 - 0.0025), "0.0025"), says="| −6 | 0.0025 | −0.0025 | 0.9975 |")
    a("paper, the value at the end", _all(((ln(0.5), "-0.693"), (2 * ln(0.5), "-1.386"), (-ln(4), "-1.386"), (-ln(0.5), "0.69"))), says="Each of the two logarithms in V is then ln ½ = −0.693, and their sum is −1.386, which is −ln 4.")
    late = [p(t, 4.0) for t in (80, 120, 160)]
    early = [p(t, 4.0) for t in (0, 40, 80)]
    three = lambda values: [float(f"{v:.3g}") for v in values]
    rates0 = [(ln(p(t + 40)) - ln(p(t))) / 40 for t in times[:5]]
    rates4 = [(ln(p(t + 40, 4.0)) - ln(p(t, 4.0))) / 40 for t in times[:5]]
    a("code, the program and the floor from three readings", all(close(r, -0.05) for r in rates0) and [f"{r:.4f}" for r in rates4] == ["-0.0494", "-0.0458", "-0.0309", "-0.0100", "-0.0017"] and _all(((_floor_from_three(*late), "4.000"), (_floor_from_three(late[0], late[1] + 0.05, late[2]), "3.982"), (_floor_from_three(*three(late)), "3.993"), (_floor_from_three(*early), "4.000"), (_floor_from_three(early[0], early[1] + 0.05, early[2]), "3.982"), (_floor_from_three(*three(early)), "3.869"))) and three(late) == [22.2, 6.47, 4.33] and three(early) == [1000.0, 139.0, 22.2] and close(4.000 - 3.982, 0.018), says="early readings: exact 4.000, middle +0.05 3.982, three digits 3.869")


# ----- 9.7 trigonometric, inverse and hyperbolic functions -----


def _lift97(t):
    """Sinking of the cabin floor in millimetres, t seconds after the load is on."""
    return 10 * (1 - math.exp(-2 * t) * (math.cos(10 * t) + 0.2 * math.sin(10 * t)))


def _turn97(i, n=1.333):
    """Turning of a ray in a raindrop in degrees, for the angle of entry i in degrees."""
    return 180 + 2 * i - 4 * math.degrees(math.asin(math.sin(math.radians(i)) / n))


def _bow97(n):
    """cos² i, i, r and the least turning D for the index n, the angles in degrees."""
    c2 = (n * n - 1) / 3
    i = math.degrees(math.acos(math.sqrt(c2)))
    r = math.degrees(math.asin(math.sin(math.radians(i)) / n))
    return c2, i, r, 180 + 2 * i - 4 * r


def _record97(parts, rate, seconds):
    """Samples of a sum of cosine waves, as the page's program takes them."""
    count = round(rate * seconds) + 1
    return [sum(a * math.cos(2 * math.pi * f * k / rate) for a, f in parts) for k in range(count)]


def _slopes97(y, rate):
    return [(y[k + 1] - y[k - 1]) * rate / 2 for k in range(1, len(y) - 1)]


def _bends97(y, rate):
    return [(y[k + 1] - 2 * y[k] + y[k - 1]) * rate * rate for k in range(1, len(y) - 1)]


def _peak97(y):
    return max(abs(v) for v in y)


def _above97(lo, hi, level=0.9):
    """Share of the angles between lo and hi whose sine is above the level."""
    first = math.asin(level)
    total, k = 0.0, math.floor((lo - math.pi) / (2 * math.pi)) - 1
    while first + 2 * math.pi * k < hi:
        a, b = max(lo, first + 2 * math.pi * k), min(hi, math.pi - first + 2 * math.pi * k)
        total += max(0.0, b - a)
        k += 1
    return total / (hi - lo)


@page(S + "trigonometric-inverse-and-hyperbolic-functions/")
def _(a):
    sin, cos, tan, exp, ln, sqrt, pi = math.sin, math.cos, math.tan, math.exp, math.log, math.sqrt, math.pi
    asin, acos, atan, deg, rad = math.asin, math.acos, math.atan, math.degrees, math.radians
    sinh, cosh, tanh = math.sinh, math.cosh, math.tanh
    sq = lambda f: (lambda x: f(x) ** 2)
    sg = lambda x: 1 / (1 + exp(-x))
    sym = lambda f, x, h=0.001: (f(x + h) - f(x - h)) / (2 * h)
    xs = (-1.2, -0.4, 0.3, 1.0, 1.4)

    w1, w2 = 2 * pi * 175, 2 * pi / 10
    a("opening, the phone and the ship", rounds_to(w1, "1100") and rounds_to(w2, "0.628") and rounds_to(0.012 * 1100, "13.2") and rounds_to(2 * w2, "1.26") and rounds_to(0.012e-3 * w1**2, "14.5") and rounds_to(13.2e-3 * 1100, "14.5") and rounds_to(2 * w2**2, "0.79") and rounds_to(1.26 * 0.628, "0.79") and round(14.5 / 0.79) == 18 and round(2000 / 0.012, -4) == 170000 and round(9.81 / 0.79) == 12 and 14.5 > 9.81 > 0.79, says="| top acceleration, Aω² | 14.5 m/s² | 0.79 m/s² |")
    rows1 = ((0, "0.0000", "1.0000"), (0.5, "0.4794", "0.8776"), (1, "0.8415", "0.5403"), (1.5, "0.9975", "0.0707"), (2, "0.9093", "−0.4161"), (3, "0.1411", "−0.9900"), (4, "−0.7568", "−0.6536"))
    a("step 1, the table", all(rounds_to(sin(x), s) and rounds_to(cos(x), c) and rounds_to(sym(sin, x), c) for x, s, c in rows1) and _all(((sin(1.001), "0.8420109"), (sin(0.999), "0.8409303"), (0.8420109 - 0.8409303, "0.0010806"), (0.0010806 / 0.002, "0.5403"))), says="| 4 | −0.7568 | −0.6536 | −0.6536 |")
    turned = all(close((1j * complex(cos(t), sin(t))).real, -sin(t)) and close((1j * complex(cos(t), sin(t))).imag, cos(t)) and close(cos(t), sin(t + pi / 2)) and close(-sin(t), cos(t + pi / 2)) for t in xs)
    a("step 1, the two rules", turned and _same_slopes(sin, cos, xs) and _same_slopes(cos, lambda x: -sin(x), xs) and _same_slopes(lambda x: -sin(x), lambda x: -cos(x), xs) and _same_slopes(lambda x: -cos(x), sin, xs), says="$$i\\,(\\cos t + i \\sin t) = -\\sin t + i \\cos t$$")
    a("step 2, degrees and hertz", _all(((sin(rad(31)), "0.51504"), (0.51504 - 0.5, "0.01504"), (pi / 180, "0.017453"), (cos(rad(30.5)), "0.86163"), (0.017453 * 0.86163, "0.01504"), (cos(rad(30)), "0.866"), (2 * pi, "6.28"), (4 * pi * pi, "39.5"))) and round(0.866 / 0.01504) == 58 and close(sym(lambda x: sin(rad(x)), 30.5, 0.5), 0.51504 - 0.5, rel=1e-3), says="Test it in the middle of the step, at 30.5°: $$0.017453 \\cdot 0.86163 = 0.01504$$. ✓")
    A, om, ph = 1.7, 2.3, 0.4
    y3, v3, c3 = (lambda t: A * sin(om * t + ph)), (lambda t: A * om * cos(om * t + ph)), (lambda t: -A * om * om * sin(om * t + ph))
    trolley = _same_slopes(lambda t: 0.03 * cos(20 * t), lambda t: -0.6 * sin(20 * t), xs) and _same_slopes(lambda t: -0.6 * sin(20 * t), lambda t: -12 * cos(20 * t), xs) and close(0.03 * 20, 0.6) and close(12 / 0.03, 400) and close(0.5 * 400, 200) and close(200 / 0.5, 400)
    a("step 3, a wave in time", _same_slopes(y3, v3, xs) and _same_slopes(v3, c3, xs) and all(close(c3(t), -om * om * y3(t)) for t in xs) and trolley and close(((1j * om) ** 2).real, -om * om) and 2**2 == 4, says="Once more: the acceleration is $$-12\\cos(20t)$$, which is −400 times x.")
    six = _same_slopes(tan, lambda x: 1 / cos(x) ** 2, xs) and _same_slopes(tan, lambda x: 1 + tan(x) ** 2, xs) and _same_slopes(lambda x: 1 / cos(x), lambda x: tan(x) / cos(x), xs) and _same_slopes(lambda x: 1 / sin(x), lambda x: -cos(x) / sin(x) ** 2, xs) and _same_slopes(lambda x: 1 / tan(x), lambda x: -1 / sin(x) ** 2, xs)
    a("step 4, the tangent and a laser pointer", six and _all(((4 * 0.017453, "0.070"), (4 * (1 + tan(rad(45)) ** 2) * 0.017453, "0.14"), (4 * (1 + tan(rad(60)) ** 2) * 0.017453, "0.28"))) and 1 + 3**2 == 10 and close(1 + tan(rad(60)) ** 2, 4) and all(close(cos(x), sin(pi / 2 - x)) for x in xs), says="Straight ahead, the spot moves $$4 \\cdot 0.017453 = 0.070$$ metres, 7 centimetres for a degree.")
    fade = lambda t: exp(-t) * sin(4 * t)
    top = atan(4) / 4
    one_wave = all(close(4 * cos(4 * t) - sin(4 * t), sqrt(17) * cos(4 * t + atan(1 / 4))) for t in xs)
    a("step 5, a wave that fades", _same_slopes(fade, lambda t: exp(-t) * (4 * cos(4 * t) - sin(4 * t)), xs) and close(_slope(fade, top), 0, abs_=1e-6) and _all(((atan(4), "1.3258"), (top, "0.331"), (pi / 8, "0.393"), (pi / 8 - top, "0.06"), (exp(-0.33145), "0.7179"), (1.3258 / 4, "0.33145"), (sin(1.3258), "0.9701"), (0.7179 * 0.9701, "0.696"), (fade(top), "0.696"), (exp(-pi / 4), "0.456"))) and close(fade(top + pi / 4) / fade(top), -exp(-pi / 4)) and one_wave, says="The height at that top is $$e^{-0.33145} \\cdot \\sin 1.3258 = 0.7179 \\cdot 0.9701 = 0.696$$.")
    call = lambda t: 2 * pi * (400 * t + 100 * t * t)
    a("step 5, squares and a gliding call", _same_slopes(sq(sin), lambda x: sin(2 * x), xs) and _same_slopes(sq(cos), lambda x: -sin(2 * x), xs) and close(_slope(call, 0.0, 1e-4) / (2 * pi), 400, rel=1e-6) and close(_slope(call, 2.0, 1e-4) / (2 * pi), 800, rel=1e-6) and close(_slope(call, 1.0, 1e-4) / (2 * pi), 600, rel=1e-6), says="the call starts at 400 hertz and rises by 200 hertz each second, to 800")
    tilt = ((0, "1.00", "0.57"), (30, "1.15", "0.66"), (60, "2.00", "1.15"), (85, "11.5", "6.6"))
    inner = (-0.9, -0.3, 0.0, 0.5, 0.8)
    a("step 6, the arcsine and a tilt sensor", _same_slopes(asin, lambda x: 1 / sqrt(1 - x * x), inner) and rounds_to(1 / sqrt(0.75), "1.1547") and rounds_to(sym(asin, 0.5), "1.1547") and all(rounds_to(1 / cos(rad(t)), f) and rounds_to(deg(0.01 / cos(rad(t))), c) for t, f, c in tilt) and all(close(cos(asin(x)), sqrt(1 - x * x)) for x in inner), says="| 85° | 11.5 | 6.6° |")
    two = all(close(_slope(lambda s, c=cos(t): atan(s / c), sin(t)), cos(t), rel=1e-6) for t in (0.1, 0.8, 1.4, 1.5))
    a("step 6, arccosine and arctangent", _same_slopes(acos, lambda x: -1 / sqrt(1 - x * x), inner) and all(close(asin(x) + acos(x), pi / 2) for x in inner) and _same_slopes(atan, lambda x: 1 / (1 + x * x), (-5.0, -1.0, 0.0, 2.0, 30.0)) and rounds_to(sym(atan, 2), "0.2000") and 1 / (1 + 2**2) == 0.2 and two and _all(((deg(0.01), "0.57"), (deg(0.01 / (1 + 1**2)), "0.29"), (deg(atan(1)), "45"))), says="On a wall of a road with a gradient of 100 per cent, which is 45°, one more per cent adds only 0.29°.")
    bands = ((-1.0, -0.8, "20.5"), (-0.8, -0.6, "9.0"), (-0.6, -0.4, "7.4"), (-0.4, -0.2, "6.7"), (-0.2, 0.0, "6.4"))
    a("step 6, how long a swing stays where", all(rounds_to((asin(hi) - asin(lo)) / pi * 100, shown) for lo, hi, shown in bands) and close(sum(float(shown) for _, _, shown in bands), 50) and _all(((asin(0.9), "1.1198"), (pi / 2, "1.5708"), (1.5708 - 1.1198, "0.451"), (0.451 / pi * 100, "14.4"), (2 * 20.5, "41"), (2 * (pi / 2 - asin(0.9)) / pi * 100, "29"), (2 * asin(0.1) / pi * 100, "6"))) and close(2 * 6.4, 12.8), says="| −1.0 to −0.8 | 20.5% |")
    rows7 = ((0.5, "0.4621", "0.786"), (1, "0.7616", "0.420"), (2, "0.9640", "0.071"), (3, "0.9951", "0.010"))
    wide = (-2.0, -0.5, 0.0, 1.0, 3.0)
    a("step 7, the hyperbolic functions", _same_slopes(cosh, sinh, wide) and _same_slopes(sinh, cosh, wide) and _same_slopes(tanh, lambda x: 1 - tanh(x) ** 2, wide) and all(rounds_to(tanh(x), t) and rounds_to(1 - tanh(x) ** 2, s) and rounds_to(1 - float(t) ** 2, s) for x, t, s in rows7) and all(close(tanh(x), 2 * sg(2 * x) - 1) and close(1 - tanh(x) ** 2, 4 * sg(2 * x) * (1 - sg(2 * x))) for x in wide) and close(sg(0) * (1 - sg(0)), 0.25), says="| 3 | 0.9951 | 0.010 |")
    k = sqrt(98.1)
    a("step 7, a pencil on its tip", _all(((3 * 9.81 / 0.30, "98.1"), (k, "9.90"), (2 * pi / 9.90, "0.63"), (ln(10) / 9.90, "0.23"), (math.acosh(100), "5.30"), (math.acosh(10000), "9.90"), (9.90 / 9.90, "1.00"))) and 0.5 < 5.30 / 9.90 < 0.56 and 1.00 - 5.30 / 9.90 < 0.5 and _same_slopes(lambda x: k * sinh(k * x), lambda x: k * k * cosh(k * x), (0.0, 0.1, 0.3)) and _same_slopes(lambda x: k * cosh(k * x), lambda x: k * k * sinh(k * x), (0.0, 0.1, 0.3)), says="which is at kt = 5.30, a little over half a second after you let go")
    a("step 7, the inverse hyperbolic functions", _same_slopes(math.atanh, lambda x: 1 / (1 - x * x), (-0.8, 0.0, 0.5, 0.9)) and _same_slopes(math.asinh, lambda x: 1 / sqrt(1 + x * x), wide) and rounds_to(2 / (1 - 0.9**2), "10.5") and 200 < 2 / (1 - 0.995**2) < 201 and 2 / (1 - 0) == 2, says="2 at the centre, 10.5 at r = 0.9 and about 200 at r = 0.995")
    saw = close(atan(tan(2.0)), 2.0 - pi) and close(atan(tan(1.0)), 1.0) and close(atan(tan(4.0)), 4.0 - pi) and close(_slope(lambda x: atan(tan(x)), 2.0), 1, rel=1e-6)
    a("step 8, where the rules stop", saw and close((abs(sin(1e-7)) - 0) / 1e-7, 1, rel=1e-6) and close((abs(sin(-1e-7)) - 0) / -1e-7, -1, rel=1e-6) and tan(pi / 2 + 0.01) < tan(pi / 2 - 0.01) and 1 / sqrt(1 - 0.999**2) > 22, says="It climbs from $$-\\tfrac{\\pi}{2}$$ to $$\\tfrac{\\pi}{2}$$, drops back and climbs again, in a sawtooth.")
    steps = ((0.7, 0.3), (2.0, -0.05), (-1.1, 0.001))
    exact = all(close((sin(x + h) - sin(x)) / h, cos(x + h / 2) * sin(h / 2) / (h / 2)) and close((sin(x + h) - sin(x - h)) / (2 * h), cos(x) * sin(h) / h) and close(sin(x + h) - sin(x - h), 2 * cos(x) * sin(h)) and close(cos(x + h) - cos(x - h), -2 * sin(x) * sin(h)) for x, h in steps)
    a("derivation, the exact quotients", exact and rounds_to(sin(0.001) / 0.001, "0.99999983") and rounds_to(1 - 0.001**2 / 6, "0.99999983") and close(abs(complex(cos(0.4), sin(0.4)) - 1), 2 * sin(0.2)), says="With h = 0.001 the factor is $$1 - \\tfrac{h^2}{6}$$ by lesson 6.14, which is 0.99999983.")
    y0, v0, om2 = 0.3, -1.1, 2.5
    wave = lambda t: y0 * cos(om2 * t) + v0 / om2 * sin(om2 * t)
    rate = lambda t: -y0 * om2 * sin(om2 * t) + v0 * cos(om2 * t)
    energy = [rate(t) ** 2 + om2**2 * wave(t) ** 2 for t in (0.0, 0.4, 1.3, 7.0)]
    run = lambda t: 0.4 * cosh(3 * t) + 0.1 * sinh(3 * t)
    run_rate = lambda t: 1.2 * sinh(3 * t) + 0.3 * cosh(3 * t)
    a("derivation, nothing but sine waves", all(close(e, v0**2 + om2**2 * y0**2) for e in energy) and close(wave(0), y0) and close(rate(0), v0) and _same_slopes(wave, rate, xs) and close(0.5 * 200 * 0.03**2, 0.09) and all(close((run_rate(t) - 3 * run(t)) * exp(3 * t), run_rate(0) - 3 * run(0)) and close((run_rate(t) + 3 * run(t)) * exp(-3 * t), run_rate(0) + 3 * run(0)) for t in (0.2, 1.0)), says="The trolley of lesson 6.7 passed its 0.09 joules back and forth between the two and never lost any.")

    lift = _lift97
    rows_lift = ((1, "0.314", "0.5335", "15.33", "5.33"), (2, "0.628", "0.2846", "7.15", "2.85"), (3, "0.942", "0.1518", "11.52", "1.52"), (4, "1.257", "0.0810", "9.19", "0.81"), (5, "1.571", "0.0432", "10.43", "0.43"))
    a("example 1, the rate and the swings", _same_slopes(lift, lambda t: 104 * exp(-2 * t) * sin(10 * t), (0.05, 0.3, 0.9, 1.6)) and lift(0) == 0 and all(rounds_to(n * pi / 10, t) and rounds_to(exp(-2 * n * pi / 10), e) and rounds_to(lift(n * pi / 10), s) and rounds_to(abs(lift(n * pi / 10) - 10), d) for n, t, e, s, d in rows_lift) and rounds_to(5.335 * 0.5335, "2.846") and rounds_to(exp(-pi / 5), "0.5335") and close(-ln(exp(-pi / 5)) * 10 / pi, 2), says="| 0.942 | 0.1518 | 11.52 | 1.52 too deep |")
    grid = [n * 1e-4 for n in range(30001)]
    last = max(t for t in grid if abs(lift(t) - 10) >= 1)
    a("example 1, the wait and the fastest sinking", all(abs(lift(t) - 10) <= 10.2 * exp(-2 * t) for t in grid[::50]) and rounds_to(last, "1.03") and close(_slope(lambda t: 104 * exp(-2 * t) * sin(10 * t), atan(5) / 10), 0, abs_=1e-5) and _all(((sqrt(1.04), "1.02"), (ln(10.2) / 2, "1.16"), (atan(5), "1.3734"), (atan(5) / 10, "0.137"), (exp(-0.2747), "0.7598"), (sin(1.3734), "0.9806"), (104 * 0.7598 * 0.9806, "77.5"), (pi / 20, "0.157"), (lift(0.101), "4.2703"), (lift(0.099), "4.1270"), ((4.2703 - 4.1270) / 0.002, "71.65"), (exp(-0.2), "0.8187"), (sin(1), "0.8415"), (104 * 0.8187 * 0.8415, "71.65"))), says="The first such moment has $$10t = \\arctan 5 = 1.3734$$, so t = 0.137 seconds.")
    n0 = 1.333
    turn_rad = lambda i: pi + 2 * i - 4 * asin(sin(i) / n0)
    c2, i0, r0, d0 = _bow97(n0)
    a("example 2, the least turning", _same_slopes(turn_rad, lambda i: 2 - 4 * cos(i) / sqrt(n0 * n0 - sin(i) ** 2), (0.2, 0.8, 1.2)) and close(_slope(turn_rad, rad(i0)), 0, abs_=1e-6) and _all(((2 - 4 / 1.333, "−1.001"), (1.333**2, "1.776889"), (0.776889 / 3, "0.258963"), (sqrt(0.258963), "0.50888"), (i0, "59.41"), (sin(rad(59.41)), "0.860831"), (0.860831 / 1.333, "0.645785"), (deg(asin(0.645785)), "40.225"), (2 * 59.41, "118.82"), (4 * 40.225, "160.90"), (180 + 118.82 - 160.90, "137.92"), (d0, "137.92"))) and _turn97(50) > d0 < _turn97(70), says="**137.9° is the smallest turning that any ray gets.**")
    rows_bow = ((0, "0", "180.0"), (20, "14.867", "160.5"), (40, "28.830", "144.7"), (50, "35.077", "139.7"), (55, "37.917", "138.3"), (59.41, "40.225", "137.9"), (65, "42.836", "138.7"), (70, "44.825", "140.7"), (80, "47.628", "149.5"), (90, "48.607", "165.6"))
    a("example 2, the table and the bow", all(rounds_to(deg(asin(sin(rad(i)) / n0)), r) and rounds_to(_turn97(i), d) and rounds_to(180 + 2 * i - 4 * float(r), d) for i, r, d in rows_bow) and _turn97(52.5) < 138.92 and _turn97(65.8) < 138.92 and _turn97(52.4) > 138.92 and _turn97(65.9) > 138.92 and _all(((sin(rad(65.8)) ** 2, "0.832"), (sin(rad(52.5)) ** 2, "0.629"), (0.832 - 0.629, "0.203"), (180 - 137.9, "42.1"), (137.92 + 1, "138.92"))) and 160.5 < 180 - 19 and 138.7 - 137.9 < 1, says="| 65° | 42.836° | 138.7° |")
    colours = ((1.331, "0.257187", "59.527", "40.356", "137.63", "42.37"), (1.343, "0.267883", "58.830", "39.577", "139.35", "40.65"))
    a("example 2, the colours", all(_all(zip(_bow97(n), shown[:4])) and rounds_to(180 + 2 * float(shown[1]) - 4 * float(shown[2]), shown[3]) and rounds_to(180 - float(shown[3]), shown[4]) and rounds_to(180 - _bow97(n)[3], shown[4]) for n, *shown in colours) and rounds_to(42.37 - 40.65, "1.72") and 1.72 > 3 * 0.52, says="| 180° − D | 42.37° | 40.65° |")
    hum = sum(cos(2 * pi * 10 * n / 240 + 0.7) for n in range(24))
    a("example 3, the tremor", _all(((0.25 * pi**2, "2.47"), (pi, "3.14"), (20 * pi, "62.8"), (0.25 * pi, "0.785"), (0.001 * 20 * pi, "0.0628"), (0.001 * (20 * pi) ** 2, "3.95"), (0.0628 / 0.785, "0.08"), (3.95 / 2.47, "1.6"), (2.47 + 3.95, "6.42"), (sin(pi * 0.05) / (pi * 0.05) * 100, "99.6"), (2.47 / 9.81, "0.25"))) and close(0.001 / 0.25, 0.004) and close(1 / 250, 0.004) and close(hum, 0, abs_=1e-9) and 240 / 10 == 24, says="| acceleration, Aω² | 2.47 m/s² | 3.95 m/s² | 1.6 |")
    a("what people get wrong", _all(((asin(0.5), "0.524"), (1 / sin(0.5), "2.09"), (pi / 180, "0.01745"))) and round(180 / pi) == 57 and int(1 / sqrt(1 - 0.999**2)) == 22 and close(_slope(lambda x: sin(3 * x), 0.0), 3, rel=1e-6) and close(atan(2) + atan(0.5), pi / 2) and close(atan(-2) + atan(-0.5), -pi / 2), says="At x = 0.999 it is 22.")

    p1 = _same_slopes(lambda x: 3 * sin(x) - 2 * cos(x), lambda x: 3 * cos(x) + 2 * sin(x), xs) and _same_slopes(lambda x: sin(5 * x), lambda x: 5 * cos(5 * x), xs) and _same_slopes(lambda x: cos(x * x), lambda x: -2 * x * sin(x * x), xs) and _same_slopes(lambda x: x * x * sin(x), lambda x: 2 * x * sin(x) + x * x * cos(x), xs) and _same_slopes(lambda x: tan(3 * x), lambda x: 3 / cos(3 * x) ** 2, (-0.4, 0.2, 0.45)) and _same_slopes(lambda x: exp(-2 * x) * cos(4 * x), lambda x: -2 * exp(-2 * x) * (cos(4 * x) + 2 * sin(4 * x)), xs)
    a(1, p1 and _all(((3 * cos(0) + 2 * sin(0), "3"), (5 * cos(1), "2.7015"), (5 * 0.54030, "2.7015"), (-2 * sin(1), "−1.683"), (-2 * 0.8415, "−1.683"), (-pi * pi, "−9.870"), (tan(0.6), "0.68414"), (0.68414**2, "0.46805"), (3 * (1 + 0.46805), "4.404"), (3 / cos(0.6) ** 2, "4.404"), (cos(1.002001), "0.538617"), (cos(0.998001), "0.541983"), (0.538617 - 0.541983, "−0.003366"), (-0.003366 / 0.002, "−1.683"))) and close(1.001**2, 1.002001) and close(0.999**2, 0.998001) and -2 * exp(0) * (cos(0) + 2 * sin(0)) == -2, says="(a) $$3\\cos x + 2\\sin x$$; 3. (b) $$5\\cos 5x$$; 2.7015. (c) $$-2x\\sin\\left(x^2\\right)$$; −1.683. (d) $$2x\\sin x + x^2\\cos x$$; −9.870. (e) $$\\tfrac{3}{\\cos^2 3x}$$; 4.404. (f) $$-2e^{-2x}\\left(\\cos 4x + 2\\sin 4x\\right)$$; −2.")
    a(2, _all(((sin(rad(45)), "0.70711"), (sin(rad(46)), "0.71934"), (0.71934 - 0.70711, "0.01223"), (cos(rad(45.5)), "0.70091"), (0.017453 * 0.70091, "0.01223"), ((pi / 180) ** 2, "0.0003046"), (2 * pi * 50, "314.16"), (0.013 * 314.16, "4.084"), (4.084 * 314.16, "1283"), (1283 / 9.81, "131"), (4.084 / 0.65, "6.28"), (1283 / 32.5, "39.5"), (0.010 * 1283 / 9.81, "1.3"))) and round(0.70711 / 0.01223) == 58 and close(0.013 * 50, 0.65) and close(0.013 * 50**2, 32.5) and 3000 / 60 == 50, says="(a) 0.01223 per degree, which is $$\\tfrac{\\pi}{180}\\cos(45.5°)$$. (b) $$-\\tfrac{\\pi}{180}\\sin(x°)$$, $$\\tfrac{\\pi}{180}\\sec^2(x°)$$ and $$-\\left(\\tfrac{\\pi}{180}\\right)^2\\sin(x°)$$. (c) 4.08 m/s and 1,283 m/s², 131 g. (d) He put hertz where radians a second belong.")
    both3 = lambda x: atan(x) + atan(1 / x)
    a(3, _same_slopes(lambda x: asin(2 * x), lambda x: 2 / sqrt(1 - 4 * x * x), (-0.4, 0.1, 0.3)) and close(2 / sqrt(1 - 0.36), 2.5) and _same_slopes(lambda x: atan(x / 3), lambda x: 3 / (9 + x * x), (-2.0, 0.5, 4.0)) and 3 / 25 == 0.12 and _same_slopes(lambda x: x * atan(x) - 0.5 * ln(1 + x * x), atan, (-2.0, 0.5, 4.0)) and all(close(_slope(both3, x), 0, abs_=1e-7) for x in (-3.0, -0.5, 0.4, 2.0)) and close(both3(1), pi / 2) and close(both3(-1), -pi / 2) and close(both3(7.3), pi / 2) and close(both3(-0.2), -pi / 2) and _all((((asin(0.602) - asin(0.598)) / 0.002, "2.500"), (sym(lambda x: atan(x / 3), 4), "0.1200"), (atan(2), "1.10715"), (atan(0.5), "0.46365"), (1.10715 + 0.46365, "1.57080"), (pi / 2, "1.57080"))), says="(a) $$\\tfrac{2}{\\sqrt{1 - 4x^2}}$$ for −0.5 < x < 0.5; 2.5. (b) $$\\tfrac{3}{9 + x^2}$$; 0.12. (c) arctan x. (d) 0, with the value $$\\tfrac{\\pi}{2}$$ for positive x and $$-\\tfrac{\\pi}{2}$$ for negative x: two intervals, two constants.")
    measured = (("−2.992", lambda x: cos(3 * x), -3 * sin(1.5)), ("0.841", sq(sin), sin(1)), ("1.155", asin, 1 / sqrt(0.75)), ("0.638", lambda x: x * cos(x), cos(0.5) - 0.5 * sin(0.5)), ("1.298", tan, 1 / cos(0.5) ** 2), ("2.350", lambda x: cosh(2 * x), 2 * sinh(1)))
    student = (("−0.997", -sin(1.5)), ("0.959", 2 * sin(0.5)), ("−3.818", -cos(0.5) / sin(0.5) ** 2), ("0.638", cos(0.5) - 0.5 * sin(0.5)), ("0.623", tan(0.5) / cos(0.5)), ("−2.350", -2 * sinh(1)))
    a(4, all(rounds_to(_slope(f, 0.5), shown) and rounds_to(right, shown) for shown, f, right in measured) and all(rounds_to(v, shown) for shown, v in student) and [m[0] == s[0] for m, s in zip(measured, student)] == [False, False, False, True, False, False] and rounds_to(tan(0.5), "0.5463") and rounds_to(1 + 0.5463**2, "1.298") and close(_slope(lambda x: 1 / sin(x), 0.5), -cos(0.5) / sin(0.5) ** 2, rel=1e-6) and close(-2.992 / -0.997, 3, rel=2e-3), says="Lines 1, 2, 3, 5 and 6 are wrong. Right: $$-3\\sin 3x$$, $$\\sin 2x$$, $$\\tfrac{1}{\\sqrt{1 - x^2}}$$, $$\\sec^2 x$$ and $$2\\sinh 2x$$.")
    rope = lambda x: 2.5 * cosh(x / 2.5)
    half = sum(math.hypot(1.5 / 3000, rope((n + 1) * 1.5 / 3000) - rope(n * 1.5 / 3000)) for n in range(3000))
    a(5, _same_slopes(lambda x: sinh(3 * x), lambda x: 3 * cosh(3 * x), (-0.5, 0.2, 1.0)) and _same_slopes(lambda x: tanh(x / 2), lambda x: 0.5 * (1 - tanh(x / 2) ** 2), wide) and all(close(_slope(lambda x: cosh(x) ** 2 - sinh(x) ** 2, x), 0, abs_=1e-6) for x in (-1.0, 0.3, 2.0)) and _same_slopes(lambda z: ln(cosh(z)), tanh, (0.1, 1.0, 3.0)) and _same_slopes(rope, lambda x: sinh(x / 2.5), (0.0, 0.7, 1.5)) and close(half, 2.5 * sinh(0.6), rel=1e-6) and _all(((tanh(0.1), "0.0997"), (tanh(1), "0.762"), (tanh(3), "0.995"), (tanh(10), "1.000"), (sinh(0.6), "0.6367"), (deg(atan(0.6367)), "32.5"), (2.5 * 0.6367, "1.592"), (2 * 1.592, "3.18"), (0.5 * (1 - 0.4621**2), "0.393"), (sym(lambda x: tanh(x / 2), 1), "0.393"), (exp(0.6), "1.82212"), (exp(-0.6), "0.54881"), (0.5 * (1.82212 - 0.54881), "0.6367"))) and close(1.5 / 2.5, 0.6) and round((3.18 - 3) * 100) == 18, says="(a) $$3\\cosh 3x$$, $$\\tfrac12\\left(1 - \\tanh^2\\tfrac{x}{2}\\right)$$ and 0. (b) tanh z: 0.0997, 0.762, 0.995 and 1.000, never more than 1. (c) A slope of 0.637, an angle of 32.5°, and 3.18 m of rope.")
    w6 = 2 * pi * 140000
    a(6, round(w6) == 879646 and _same_slopes(lambda t: 2 * sin(3 * t), lambda t: 6 * cos(3 * t), xs) and _same_slopes(lambda t: 8.8 * cos(3 * t), lambda t: -26.4 * sin(3 * t), xs) and _all(((5e-6 * 2 * 879646, "8.80"), (5e-6 * 2 * w6, "8.796"), (1e6 / 140000, "7.14"), (1e6 / 140000 / 4, "1.79"), (2 * pi * 50, "314.16"), (5e-6 * 2 * 314.16, "0.00314"), (5e-6 * 2 * 314.16, "0.0031416"), (8.796 / 0.0031416, "2800"), (1e-7 * 8.80 * 879646, "0.774"))) and 140000 / 50 == 2800 and all(close(-sin(t), cos(t + pi / 2)) for t in xs), says="(a) $$8.80\\cos(\\omega t)$$ volts. (b) Ahead by a quarter of a period, 1.79 millionths of a second. (c) 0.00314 V, which is 2,800 times less. (d) 0.774 A, a quarter of a period ahead of the voltage.")
    a(7, _all(((2 * pi * 400 / 60, "41.89"), (2 * pi * 1200 / 60, "125.66"), (0.002 * 41.89**2, "3.51"), (0.002 * 125.66**2, "31.6"), (31.6 / 9.81, "3.2"), (3.51 * 9, "31.6"), (sqrt(2452.5), "49.5"), (49.5 * 60 / (2 * pi), "473"), (4.905 / 15790, "0.00031"), (0.002 * 49.5**2, "4.90"), (9.81 / 2, "4.9"))) and close(4.905 / 0.002, 2452.5) and round(125.66**2, -1) == 15790 and 3.51 < 4.9 < 31.6 and 0.31 < 2 / 6 and 1200 / 400 == 3, says="(a) 3.51 and 31.6 m/s². (b) 9, the square of the ratio of the speeds. (c) From 473 turns a minute. (d) 0.31 mm.")
    bug = lambda t: 2 * pi * (100 * t + 300 * t * t)
    right8 = lambda t: 2 * pi * (100 * t + 150 * t * t)
    sweep = lambda t: 2 * pi * 300 / ln(10) * 10 ** (t / 3)
    hz = lambda g, t: _slope(g, t, 1e-5) / (2 * pi)
    a(8, all(close(hz(bug, t), 100 + 600 * t, rel=1e-6) and close(hz(right8, t), 100 + 300 * t, rel=1e-6) and close(hz(sweep, t), 100 * 10 ** (t / 3), rel=1e-6) for t in (0.0, 1.5, 3.0)) and 100 + 600 * 3 == 1900 and 100 + 600 * 1.5 == 1000 and 100 + 300 * 3 == 1000 and rounds_to(ln(10), "2.3026") and rounds_to(1000 * (1 + 2.3026), "3303") and close(100 * 10 ** (3 / 3), 1000) and close((bug(3.001) - bug(2.999)) / (2 * pi), 3.8) and close(3.8 / 0.002, 1900), says="(a) $$g = 2\\pi\\left(100\\,t + 300\\,t^2\\right)$$; it plays 100 + 600t, reaches 1,900 Hz and passes 1,000 Hz after 1.5 s. (b) $$2\\pi\\left(100\\,t + 150\\,t^2\\right)$$. (c) $$f + t\\,f'$$. (d) Shown; the recipe would end at 3,303 Hz.")
    sight = lambda x0, d: _slope(lambda t: atan((x0 - 40 * t) / d), 0.0)
    a(9, all(close(sight(x0, d), -40 * d / (d * d + x0 * x0), rel=1e-6) for x0, d in ((0.0, 5.0), (12.0, 5.0), (0.0, 2000.0), (300.0, 80.0))) and _all(((deg(40 / 5), "458"), (deg(40 / 2000), "1.15"), (200 / 169, "1.18"), (deg(200 / 169), "68"), (40 / 384400000 * 1e7, "1.04"), (deg(40 / 384400000 * 3600), "0.02"), (atan(12 / 5), "1.17601"), (atan(11.6 / 5), "1.16383"), (1.17601 - 1.16383, "0.01218"), (0.01218 / 0.01, "1.22"), (200 / (25 + 11.6**2), "1.25"))) and 40 / 1.6 == 25 and close(12 - 40 * 0.01, 11.6) and 40 * 5 == 200 and 25 + 144 == 169 and 1.18 < 1.22 < 1.25 and 458 > 360, says="(a) $$-\\tfrac{40\\,d}{d^2 + x^2}$$ radians a second. (b) 458° a second and 1.15° a second. (c) 1.18 radians a second. (d) At least 25 m. (e) $$10^{-7}$$ radians a second: the Moon comes along.")
    a(10, all(rounds_to(1 - tanh(x) ** 2, s) for x, s in ((0, "1"), (1, "0.420"), (2, "0.071"), (3, "0.010"))) and _all(((sqrt(0.5), "0.7071"), (1.7071 / 0.2929, "5.828"), (0.5 * ln(5.828), "0.881"), (math.atanh(sqrt(0.5)), "0.881"), (0.420**10, "0.00017"), (0.25**10, "0.00000095"), (sg(2), "0.8808"), (1 - 0.8808, "0.1192"), (4 * 0.8808 * 0.1192, "0.420"), (sym(tanh, 1), "0.420"))) and close(1 - tanh(0.881) ** 2, 0.5, rel=1e-3) and 0.00017 < 1 / 5000 and all(close(tanh(x), 2 * sg(2 * x) - 1) for x in wide), says="(a) 1, 0.420, 0.071 and 0.010. (b) For x between −0.881 and 0.881. (c) 0.00017 with the input 1, all of it with the input 0, and at best a millionth through ten sigmoids. (d) Shown, and both ways give 0.420 at x = 1.")
    share = lambda n: sin(2 * pi / n) / (2 * pi / n)
    second = lambda om, t, h: (sin(om * (t + h)) - 2 * sin(om * t) + sin(om * (t - h))) / (h * h)
    rows11 = ((4, "1.5708", "0.637"), (10, "0.6283", "0.935"), (20, "0.3142", "0.984"), (50, "0.1257", "0.997"))
    a(11, all(rounds_to(2 * pi / n, wh) and rounds_to(share(n), f) for n, wh, f in rows11) and close(share(2), 0, abs_=1e-12) and share(25) < 0.99 <= share(26) and all(close(second(om, t, h), -om * om * sin(om * t) * (sin(om * h / 2) / (om * h / 2)) ** 2) and close((sin(om * (t + h)) - sin(om * (t - h))) / (2 * h), om * cos(om * t) * sin(om * h) / (om * h)) for om, t, h in ((2.0, 0.3, 0.1), (62.8, 0.011, 1 / 30))) and _all(((sqrt(0.06), "0.245"), (2 * pi / 0.245, "25.6"), (2 * pi / 26, "0.24166"), (sin(0.24166) / 0.24166, "0.9903"), (pi / 3, "1.0472"), (sin(1.0472), "0.8660"), (0.8660 / 1.0472, "0.827"), (0.827**2, "0.684"), (0.684 * 3.95, "2.70"), ((sin(pi / 24) / (pi / 24)) ** 2, "0.994"), (0.994 * 3.95, "3.93"), ((sin(pi / 60) / (pi / 60)) ** 2, "0.999"), (2 * sin(0.62832), "1.17557"), (2 * 0.62832, "1.25664"), (1.17557 / 1.25664, "0.935"))) and 30 / 10 == 3 and 240 / 10 == 24 and 30 * 2 == 60, says="(a) Shown. (b) 0.637, 0.935, 0.984 and 0.997, and 0 for n = 2. (c) 26. (d) Shown. (e) 2.70 m/s² in place of 3.93: the spurious part depends on the frame rate.")
    feeder = lambda t: -0.09 * cos(4 * t) + 0.12 * sin(4 * t)
    feeder_rate = lambda t: 0.36 * sin(4 * t) + 0.48 * cos(4 * t)
    delta = atan(0.75)
    a(12, feeder(0) == -0.09 and close(feeder_rate(0), 0.48) and _same_slopes(feeder, feeder_rate, xs) and _same_slopes(feeder_rate, lambda t: -16 * feeder(t), xs) and all(close(feeder(t), 0.15 * sin(4 * t - delta)) and close(feeder_rate(t) ** 2 + 16 * feeder(t) ** 2, 0.36) for t in xs) and close(sqrt(0.09**2 + 0.12**2), 0.15) and close(0.48**2, 0.2304) and close(16 * 0.09**2, 0.1296) and close(16 * 0.0225, 0.36) and close(0.6**2, 0.36) and _all(((delta, "0.6435"), (1.5708 + 0.6435, "2.2143"), (2.2143 / 4, "0.554"), (0.15 * sin(-0.6435), "−0.09"), (0.6 * cos(-0.6435), "0.48"))) and close(0.15 * 4, 0.6) and close(0.15 * 16, 2.4) and close(feeder((pi / 2 + delta) / 4), 0.15) and close(sqrt(0.09**2 + (0.48 / 4) ** 2), 0.15), says="(a) a = −0.09 and b = 0.12. (b) 0.15 m, $$y = 0.15\\sin(4t - 0.6435)$$. (c) After 0.554 s; 0.6 m/s and 2.4 m/s². (d) 0.36 each time. (e) Shown.")
    e13 = 0.74
    kepler = [0.1]
    for _ in range(3):
        kepler.append(0.1 + e13 * sin(kepler[-1]))
    settled = 0.1
    for _ in range(300):
        settled = 0.1 + e13 * sin(settled)
    a(13, _same_slopes(lambda e: e - e13 * sin(e), lambda e: 1 - e13 * cos(e), (0.0, 0.5, 2.0, pi)) and all(rounds_to(v, shown) for v, shown in zip(kepler[1:], ("0.174", "0.228", "0.267"))) and _all(((1 / 0.26, "3.85"), (1 / 0.26, "3.846"), (1 / 1.74, "0.575"), (1.74 / 0.26, "6.7"), (0.1 * 3.846, "0.385"), (settled, "0.3622"), (sin(0.3622), "0.35433"), (0.74 * 0.35433, "0.2622"), (0.3622 - 0.74 * 0.35433, "0.1000"), ((0.385 / 0.3622 - 1) * 100, "6"), (1 / (1 - 0.74 * cos(0.3622)), "3.25"), (pi / 2 - 0.74, "0.8308"), (0.8308 / (2 * pi) * 12, "1.59"), (1.59 * 60, "95"), (sin(0.01), "0.0099998"), (0.01 - 0.74 * 0.0099998, "0.0026001"), (0.01 / 0.0026001, "3.846"))) and close(1 - e13, 0.26) and close(1 + e13, 1.74) and (pi - 0.8308) / (2 * pi) * 12 > 4, says="(a) $$1 - e\\cos E$$, always positive, so M rises with E and can be turned round. (b) $$\\tfrac{1}{1 - e\\cos E}$$: 3.85 at the nearest point and 0.575 at the farthest. (c) 0.385 by the tangent line and 0.3622 in truth. (d) At $$E = \\tfrac{\\pi}{2}$$, 1.59 hours after the nearest point.")

    net = lambda x: 0.5 * sin(3 * x) + 0.2 * sin(30 * x + 1)
    net1 = lambda x: 1.5 * cos(3 * x) + 6 * cos(30 * x + 1)
    net2 = lambda x: -4.5 * sin(3 * x) - 180 * sin(30 * x + 1)
    a("paper, a derivative of the network", _same_slopes(net, net1, (-0.3, 0.05, 0.4)) and _same_slopes(net1, net2, (-0.3, 0.05, 0.4)) and all(close(net1(x), 1.5 * sin(3 * x + pi / 2) + 6 * sin(30 * x + 1 + pi / 2)) for x in xs) and rounds_to(pi / 2, "1.571") and rounds_to(1 + 1.571, "2.571") and close(0.2 / 0.5, 0.4) and 6 / 1.5 == 4 and 180 / 4.5 == 40 and 30 / 3 == 10, says="| in Φ″ | 4.5 | 180 | 40 |")
    a("paper, the number 30", _all(((cos(1.5), "0.07074"), (0.5 * 0.07074, "0.03537"), (30 * 0.03537, "1.061"), (3 * 0.07074, "0.212"))) and close(_slope(lambda w: sin(w * 0.5), 3.0), 0.5 * cos(1.5), rel=1e-6) and close(_slope(lambda v: sin(30 * v * 0.5), 0.1), 30 * 0.5 * cos(1.5), rel=1e-6) and close(_slope(lambda x: sin(3 * x), 0.5), 3 * cos(1.5), rel=1e-6) and close(_slope(lambda x: sin(30 * 0.1 * x), 0.5), 3 * cos(1.5), rel=1e-6) and 30**2 == 900, says="The weight that the network computes with moves $$30^2 = 900$$ times as far as before.")
    law = lambda y: asin(y) / pi + 0.5
    a("paper, the arcsine law", _same_slopes(law, lambda y: 1 / (pi * sqrt(1 - y * y)), inner) and _all((((1 - law(0.9)) * 100, "14.4"), (_above97(-pi / 2, pi / 2) * 100, "14.4"), (_above97(-2, 2) * 100, "22.0"), (asin(0.9), "1.120"), (2 - 1.120, "0.880"), (0.880 / 4 * 100, "22.0"), (pi / 2 - 1.6, "−0.029"), (pi / 2 + 1.6, "3.171"), (2 * 0.029 / 3.2 * 100, "1.8"), (_above97(-30, 30) * 100, "14.5"), (_above97(-30 + pi / 2, 30 + pi / 2) * 100, "13.5"), (sin(2), "0.91"), ((law(-0.8) + 1 - law(0.8)) * 100, "41"))) and close(_above97(-2 * pi, 2 * pi), 1 - law(0.9)) and close(_above97(-2 * pi + 0.7, 2 * pi + 0.7), 1 - law(0.9)), says="For a = 30, the paper's ω0, the outputs above 0.9 are 14.5 per cent of all with b = 0 and 13.5 per cent with $$b = \\tfrac{\\pi}{2}$$.")
    bend, tremor = (0.25, 0.5), (0.001, 10.0)
    table = []
    for parts in ([bend], [tremor], [bend, tremor]):
        y = _record97(parts, 240, 4)
        table.append((f"{_peak97(y):.4f}", f"{_peak97(_slopes97(y, 240)):.4f}", f"{_peak97(_bends97(y, 240)):.3f}"))
    frames = []
    for rate in (30, 60, 120, 240):
        x = pi * 10 / rate
        rule = 0.001 * (20 * pi) ** 2 * (sin(x) / x) ** 2
        alone = _peak97(_bends97(_record97([tremor], rate, 4), rate))
        both = _peak97(_bends97(_record97([bend, tremor], rate, 4), rate))
        frames.append((f"{alone:.3f}", f"{rule:.3f}", f"{both:.3f}"))
    a("code, the program and its frame rates", table == [("0.2500", "0.7854", "2.467"), ("0.0010", "0.0621", "3.925"), ("0.2510", "0.8451", "6.393")] and frames == [("2.700", "2.700", "5.165"), ("3.600", "3.600", "6.067"), ("3.858", "3.858", "6.326"), ("3.925", "3.925", "6.393")] and _all(((0.001 * 20 * pi, "0.0628"), (0.001 * (20 * pi) ** 2, "3.948"), (sin(2 * pi / 24) / (2 * pi / 24), "0.989"), ((sin(pi / 24) / (pi / 24)) ** 2, "0.994"), (0.0628 * 0.989, "0.0621"), (5.165, "5.2"), (6.393, "6.4"))), says="    30   2.700   2.700   5.165")


# ----- 9.8 implicit differentiation and related rates -----


def _ground98(x, y):
    """Height of the ground with two hollows: the product of the squared distances to (3, 0) and (-3, 0)."""
    return (x * x + y * y + 9) ** 2 - 36 * x * x


def _shore98(c, x):
    """The upper shoreline of that ground at the level c."""
    return math.sqrt(-(x * x + 9) + math.sqrt(36 * x * x + c))


def _rates98(x, y):
    """The two partial rates A and B of the ground."""
    return 4 * x * (x * x + y * y - 9), 4 * y * (x * x + y * y + 9)


def _root98(f, lo, hi):
    """A zero of f between lo and hi by halving; f changes sign there."""
    flo = f(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (flo > 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def _ram98(phi):
    """Length of the tipper's ram for the angle phi in degrees at the hinge."""
    return math.sqrt(10.76 - 10.4 * math.cos(math.radians(phi)))


def _leak98(u):
    return 0.5 * 2 ** (u / 10)


def _settle98(w, x, start=0.0, tol=1e-12, rounds=2_000_000):
    """The layer tanh(wz + x), applied until one more round changes z by less than tol."""
    z = start
    for n in range(1, rounds + 1):
        new = math.tanh(w * z + x)
        if abs(new - z) < tol:
            return new, n
        z = new
    return z, rounds


@page(S + "implicit-differentiation-and-related-rates/")
def _(a):
    sin, cos, tan, exp, ln, sqrt, pi = math.sin, math.cos, math.tan, math.exp, math.log, math.sqrt, math.pi
    deg, rad, atan, acos, tanh = math.degrees, math.radians, math.atan, math.acos, math.tanh

    winch = ((7.80, 7.20, "0.542"), (5.00, 4.00, "0.625"), (3.75, 2.25, "0.833"), (3.25, 1.25, "1.300"), (3.05, 0.55, "2.773"))
    a("opening, the table", all(close(x * x + 9, L * L) and rounds_to(0.5 * L / x, v) for L, x, v in winch) and 2.773 / 0.5 > 5 and sqrt(9 / 24) > 0.55, says="| 3.05 m | 0.55 m | 2.773 m/s |")
    boat = lambda L: sqrt(L * L - 9)
    a("step 1, the rate and a real step", close(5 / 4 * -0.5, -0.625) and rounds_to(boat(4.9), "3.8743") and close(4.9**2 - 9, 15.01) and rounds_to(4 - 3.8743, "0.1257") and rounds_to((4 - boat(4.9)) / 0.2, "0.629") and close(_slope(lambda t: boat(5 - 0.5 * t), 0.0), -0.625, rel=1e-6), says="It has moved 0.1257 metres in 0.2 seconds, which is 0.629 metres a second.")
    amb = lambda t: sqrt(400 + 625 * t * t)
    a("step 1, both directions", all(close(_slope(amb, t), 25 * (25 * t) / amb(t), rel=1e-6) and 25 * (25 * t) / amb(t) < 25 for t in (0.3, 1.0, 4.0)) and all(L / x > 1 for L, x, _ in winch), says="The answer there was 25 times $$\\tfrac{x}{d}$$, less than 25.")

    cone = pi / 3 / 0.36
    height = lambda v: (v / cone) ** (1 / 3)
    a("step 2, the pile", _all(((cone, "2.909"), (3 * 2.909, "8.727"), (0.5 / (8.727 * 2.25), "0.0255"), (0.5 / (8.727 * 9), "0.0064"), (2.909 * 1.5**3, "9.82"), (9.82 + 0.5, "10.32"), ((10.32 / 2.909) ** (1 / 3), "1.525"))) and close(0.0064 / 0.0255, 0.25, rel=0.01) and close(_slope(lambda t: height(cone * 1.5**3 + 0.5 * t), 0.0), 0.5 / (pi * 2.5**2), rel=1e-6) and close(8.727 * 2.25, pi * 2.5**2, rel=1e-4), says="When the pile is 3 metres high, the same line gives 0.0064 metres a minute, a quarter of that.")
    a("step 2, the mistake and the figure", _all(((pi / 3 * 6.25, "6.545"), (0.5 / 6.545, "0.0764"))) and close(0.0764 / 0.0255, 3, rel=0.01) and round(100 * (height(cone * 1.5**3 + 5) - 1.5)) == 22 and round(100 * (height(cone * 27 + 5) - 3)) == 6 and round(cone * 1.5**3 / 0.5) == 20 and round(cone * 27 / 0.5) == 157, says="With V′ = 0.5, the height rises at 0.0764 metres a minute.")
    flow = lambda p, r: 0.37 * p * r**4
    a("step 3, per cent rates", close(flow(1.0, 0.99) / flow(1.0, 1.0), 0.99**4) and abs(0.99**4 - 0.96) < 0.001 and abs(1 / 0.99**4 - 1.04) < 0.002 and 4 * 50 == 200 and 2**4 == 16 and close(flow(16.0, 0.5), flow(1.0, 1.0)), says="It needs $$2^4 = 16$$ times the pressure.")

    upper = lambda x: sqrt(25 - x * x)
    second = lambda x: (-x + sqrt(x * x - 4 * (x * x - 7))) / 2
    a("step 4, the circle", close(_slope(upper, 3.0), -0.75, rel=1e-6) and close(_slope(lambda x: -upper(x), 3.0), 0.75, rel=1e-6) and all(close(-x / upper(x) * (upper(x) / x), -1) for x in (1.0, 3.0, 4.5)) and 9 + 16 == 25, says="At (3, 4) the slope is $$-\\tfrac34$$. At (3, −4) it is $$+\\tfrac34$$.")
    a("step 4, a curve with a product", 1 + 2 + 4 == 7 and close(second(1.0), 2) and close(_slope(second, 1.0), -4 / 5, rel=1e-6) and rounds_to(second(1.01), "1.99198") and rounds_to(2 - 1.99198, "0.00802") and all(close(_slope(second, x), -(2 * x + second(x)) / (x + 2 * second(x)), rel=1e-6) for x in (-1.0, 0.5, 2.0)), says="for x = 1.01 the equation gives y = 1.99198, a fall of 0.00802 over a run of 0.01.")

    spots = ((1.0, 2.0), (-2.5, 0.7), (4.0, -1.5), (0.3, 3.1))
    product = all(close(_ground98(x, y), ((x - 3) ** 2 + y * y) * ((x + 3) ** 2 + y * y)) for x, y in spots)
    partials = all(close(_slope(lambda t, y=y: _ground98(t, y), x), _rates98(x, y)[0], rel=1e-5) and close(_slope(lambda t, x=x: _ground98(x, t), y), _rates98(x, y)[1], rel=1e-5) for x, y in spots)
    slopes = all(close(_slope(lambda t, c=c: _shore98(c, t), x), -_rates98(x, _shore98(c, x))[0] / _rates98(x, _shore98(c, x))[1], rel=1e-5) for c, x in ((160, 1.0), (52, 3.0), (81, 2.0), (200, -4.0), (160, 4.2)))
    a("step 5, the ground and its shore", product and partials and slopes and _ground98(1, 2) == 160 and _rates98(1, 2) == (-16, 112) and close(16 / 112, 1 / 7) and rounds_to(1 / 7, "0.143") and rounds_to(_shore98(160, 1.1), "2.0143") and _ground98(0, 0) == 81 and _ground98(3, 0) == 0 and all(close(_ground98(x, 0), (x * x - 9) ** 2) and close(_ground98(0, x), (x * x + 9) ** 2) for x in (0.5, 2.0, 4.0)), says="above x = 1.1 the same shore lies at y = 2.0143, a rise of 0.0143 over a run of 0.1.")
    level = all(abs(_rates98(x, _shore98(c, x))[0]) < 1e-9 and close(x * x + _shore98(c, x) ** 2, 9) for c in (52, 81, 160) for x in (sqrt((324 - c) / 36),))
    a("step 5, the figure and the visual", level and close(_ground98(4.0, 0.0), 49) and _rates98(4.0, 0.0) == (112, 0) and close(_shore98(81, 0.1) / 0.1, 1, rel=0.01) and all(_ground98(x, y) >= 0 for x in range(-6, 7) for y in range(-4, 5)), says="Every place where a shoreline runs level lies on the dashed circle or on the vertical axis.")
    a("step 6, where there is no slope", (25 + 9) ** 2 - 36 * 25 == 256 and _rates98(5, 0) == (320, 0) and _rates98(0, 0) == (0, 0) and _rates98(3, 0) == (0, 0) and _rates98(-3, 0) == (0, 0) and 4 + 9 == 13, says="There A = 320 and B = 0.")

    fixed = lambda k: _root98(lambda x: x - k * cos(x), 0.0, 1.5)
    x1 = fixed(1.0)
    a("step 7, a number that moves", rounds_to(x1, "0.739085") and rounds_to(x1, "0.7391") and rounds_to(sin(x1), "0.673612") and rounds_to(0.739085 / 1.673612, "0.4416") and rounds_to(0.739085 + 0.01 * 0.4416, "0.743501") and rounds_to(fixed(1.01), "0.743479") and close(_slope(fixed, 1.0, 1e-5), cos(x1) / (1 + sin(x1)), rel=1e-5), says="Pressing keys for a = 1.01 gives 0.743479.")
    series = sum(0.8**n for n in range(400))
    a("step 7, direct effect and feedback", rounds_to(-sin(x1), "−0.674") and rounds_to(1 / 1.674, "0.60") and close(1 / (1 - 0.8), 5) and close(series, 5) and close(cos(x1) / (1 - (-sin(x1))), cos(x1) / (1 + sin(x1))) and rounds_to(fixed(1.2), "0.819") and rounds_to(0.2 * x1, "0.148") and rounds_to(fixed(1.2) - x1, "0.080"), says="the solution moves only $$\\tfrac{1}{1.674} = 0.60$$ times as far as the direct effect alone would carry it.")
    a("step 8, where the method stops", close(abs(0.3) + abs(0.7), 1) and close(_slope(lambda x: 1 - x, 0.3), -1, rel=1e-6) and close(_slope(lambda x: x - 1, 0.3), 1, rel=1e-6), says="Along each side the method gives the slope 1 or −1.")

    curve = lambda x: second(x)
    term = all(close(_slope(lambda t, m=m, n=n: t**m * curve(t) ** n, x), m * x ** (m - 1) * curve(x) ** n + n * x**m * curve(x) ** (n - 1) * _slope(curve, x), rel=1e-5) for m, n, x in ((2, 3, 1.0), (1, 1, 0.5), (3, 2, 2.0)))
    a("derivation, first degree and the knob", term and 1**2 == 1 and 2 * 1 == 2 and close(_slope(lambda k: x1 - k * cos(x1), 1.0), -cos(x1), rel=1e-6) and close(_slope(lambda x: x - cos(x), x1), 1 + sin(x1), rel=1e-6), says="For $$F = x - a\\cos x$$ those are −cos x and 1 + a sin x, which gives the result of Step 7.")
    gap = lambda t: sqrt((4 - 8 * t) ** 2 + (3 - 5 * t) ** 2)
    a("derivation, the rate of a distance", close(_slope(gap, 0.0), (4 * -8 + 3 * -5) / 5, rel=1e-6) and close(_slope(gap, 0.2), ((4 - 1.6) * -8 + (3 - 1) * -5) / gap(0.2), rel=1e-6), says="$$s\\,s' = \\Delta x \\cdot (\\Delta x)' + \\Delta y \\cdot (\\Delta y)'$$")

    turn = lambda phi: _ram98(phi) * 0.05 / (5.2 * sin(rad(phi)))
    rows1 = ((15, "0.845", "0.03140", "1.80"), (40, "1.671", "0.02500", "1.43"), (65, "2.523", "0.02677", "1.53"))
    a("example 1, the ram and the table", close(2.6**2 + 2.0**2, 10.76) and close(2 * 2.6 * 2.0, 10.4) and _all(((cos(rad(15)), "0.96593"), (10.76 - 10.4 * 0.96593, "0.7143"), (cos(rad(65)), "0.42262"), (10.76 - 10.4 * 0.42262, "6.3648"), (2.523 - 0.845, "1.678"), (1.678 / 0.05, "34"), (sin(rad(15)), "0.25882"), (0.8452 * 0.05, "0.04226"), (5.2 * 0.25882, "1.3459"), (0.04226 / 1.3459, "0.0314"))) and all(rounds_to(_ram98(p), c) and rounds_to(turn(p), r) and rounds_to(deg(turn(p)), d) and rounds_to(deg(float(r)), d) for p, c, r, d in rows1) and all(1.4 < deg(turn(p)) < 1.81 for p in range(15, 66)), says="| 65° | 2.523 m | 0.02677 | 1.53 a second |")
    angle_of = lambda c: deg(acos((10.76 - c * c) / 10.4))
    a("example 1, the rate against a real step", close(_slope(lambda t: rad(angle_of(_ram98(40) + 0.05 * t)), 0.0), turn(40), rel=1e-5) and rounds_to(_ram98(40), "1.6713") and _all(((1.6713 + 0.05, "1.7213"), ((10.76 - 1.7213**2) / 10.4, "0.74972"), (angle_of(1.7213), "41.43"), (41.43 - 40, "1.43"))), says="so φ = 41.43°. The bed turned 1.43° in that second.")
    a("example 1, the force", _all(((12000 * 9.81, "117720"), (117720 * 2.4 * 0.0314, "8871"), (2.4 * 0.0314, "0.075"), (5.2 * 0.25882 / 0.8452, "1.592"))) and round(8871 / 0.05, -2) == 177400 and round(117720 * 2.4 / 1.592, -2) == 177500 and round(177400 / 9.81 / 1000) == 18 and 0.075 > 0.05, says="$$117{,}720 \\cdot 2.4 \\cdot 0.0314 = 8{,}871 \\text{ watts}$$")
    a("example 1, the flat design", _all(((cos(rad(2)), "0.999391"), (10.76 - 10.4 * 0.999391, "0.36633"), (sqrt(0.36633), "0.6053"), (sin(rad(2)), "0.034899"), (0.6053 * 0.05 / (5.2 * 0.034899), "0.1668"), (deg(0.1668), "9.6"))) and 9.6 / 1.80 > 5 and round(177400 * 0.1668 / 0.0314, -4) == 940000 and sin(0) == 0, says="$$\\varphi' = \\frac{0.6053 \\cdot 0.05}{5.2 \\cdot 0.034899} = 0.1668 \\text{ rad/s}$$")

    hill = lambda x, y: 400 - x * x - x * y - 2 * y * y
    north = lambda x: (-x + sqrt(800 - 7 * x * x)) / 4
    south = lambda x: (-x - sqrt(800 - 7 * x * x)) / 4
    a("example 2, the line and its direction", hill(5, 5) == 300 and close(north(5.0), 5) and close(_slope(north, 5.0), -0.6, rel=1e-6) and 2 * 5 + 5 == 15 and 5 + 4 * 5 == 25 and round(deg(atan(0.6))) == 31 and all(close(hill(x, north(x)), 300) and close(hill(x, south(x)), 300) for x in (-9.0, 0.0, 5.0, 10.0)), says="At P the top is 15 and the bottom is 25, so the slope is −0.6.")
    a("example 2, the stake", _all(((sqrt(137), "11.7047"), ((-3 + sqrt(137)) / 2, "4.3523"), (north(6.0), "4.3523"), (4.4 - 4.3523, "0.0477"), (100 * 0.0477, "4.8"), (hill(6, 4.4), "298.88"), (300 - 298.88, "1.12"), (north(5.1), "4.93955"), (4.94 - 4.93955, "0.00045"), (hill(5.1, 4.94), "299.989"), (100 * (300 - hill(5.1, 4.94)), "1.1"))) and close(6 * 4.4, 26.4) and close(2 * 4.4**2, 38.72) and close(5.1**2 - 100, -73.99) and close(10000 * 0.00045, 4.5), says="with the solution 4.93955. The stake is 0.00045 units off, which is 4.5 centimetres")
    a("example 2, the four points and the second point", _all(((sqrt(100 / 14), "2.673"), (4 * sqrt(100 / 14), "10.69"), (sqrt(100 / 7), "3.780"), (2 * sqrt(100 / 7), "7.559"))) and close(hill(4 * sqrt(100 / 14), -sqrt(100 / 14)), 300) and close(hill(sqrt(100 / 7), -2 * sqrt(100 / 7)), 300) and 16 - 4 + 2 == 14 and 1 - 2 + 8 == 7 and close(south(5.0), -7.5) and close(_slope(south, 5.0), 0.1, rel=1e-6) and close(-(2 * 5 - 7.5) / (5 - 30), 0.1) and close(-0.6 * (1 / 0.6), -1) and close(1 / 0.6, 5 / 3) and _slope(lambda x: hill(x, 5), 5.0) < 0 and _slope(lambda y: hill(5, y), 5.0) < 0, says="so y = 5 or y = −7.5. The second point is (5, −7.5), on the south side of the hill.")

    settled = lambda load, lo, hi: _root98(lambda u: 0.5 * u - load - _leak98(u), lo, hi)
    feedback = lambda u: 0.13863 * _leak98(u)
    rows3 = ((4, 10.0, "1", "0.1386", "2.32"), (8, 20.0, "2", "0.2773", "2.77"), (11, 30.0, "4", "0.5545", "4.49"), (12, 36.96, "6.48", "0.8983", "19.7"))
    table3 = all(close(settled(load, 0, 38), u, rel=2e-4) and rounds_to(_leak98(u), g) and rounds_to(feedback(u), k) and rounds_to(2 / (1 - float(k)), r) and close(_slope(lambda t: settled(t, 0, 38), load, 1e-5), 2 / (1 - feedback(settled(load, 0, 38))), rel=1e-4) for load, u, g, k, r in rows3)
    a("example 3, the table", table3 and close(2 * ln(2) / 10, 0.13863, rel=1e-4) and rounds_to(ln(2) / 10, "0.0693") and close(10 + 2 * 16, 42) and close(4 + (60 - 10) / 2, 29) and rounds_to(19.7 * 0.01, "0.2"), says="| 12 W | 36.96 | 6.48 W | 0.8983 | 19.7 |")
    edge = 10 * math.log2(2 / 0.13863)
    a("example 3, the end of the solutions", _all(((1 / 0.13863, "7.21"), (edge, "38.5"), (0.5 * 38.5, "19.25"), (19.25 - 7.21, "12.04"), (0.5 * edge - _leak98(edge), "12.04"))) and all(0.5 * u - 12.05 - _leak98(u) < 0 for u in range(0, 80)) and 13 > 12.04 and 20 > 12.04, says="so the load there is 19.25 − 7.21 = 12.04 watts.")
    a("example 3, the second crossing", close(0.5 * 50, 9 + _leak98(50)) and _leak98(50) == 16 and _all(((0.13863 * 16, "2.22"), (2 / (1 - 2.22), "−1.64"), (settled(9, 0, 38), "22.9"), (settled(8.1, 0, 38), "20.278"), (20.278 - 20, "0.278"))) and close(_slope(lambda t: settled(t, 39, 70), 9.0, 1e-5), 2 / (1 - 0.13863 * 16), rel=1e-3) and 0.5 * 51 - 9 - _leak98(51) < 0 < 0.5 * 49 - 9 - _leak98(49), says="k = 0.13863 · 16 = 2.22, and $$u' = \\tfrac{2}{1 - 2.22} = -1.64$$.")
    half = 10 * math.log2(1 / 0.13863)
    a("example 3, how to notice", _all(((10 / 4, "2.5"), (10 / 3, "3.3"), (0.5 / 0.13863, "3.61"), (half, "28.5"), (0.5 * 28.5 - 3.61, "10.6"), (0.5 * half - _leak98(half), "10.6"))), says="a leakage below 3.61 watts, a temperature of 28.5 kelvin above the air and a load of 10.6 watts.")

    e = math.e
    folium = lambda x: _root98(lambda y: x**3 + y**3 - 9 * x * y, 3.0, 4.6)
    p1 = (36 + 64 == 100 and 1 - 3 + 9 == 7 and 8 + 64 == 72 == 9 * 2 * 4 and sqrt(4) + sqrt(9) == 5 and 9 * 8 == 72 and close(1 * e**1, e)
          and close(_slope(lambda x: -sqrt(100 - x * x), 6.0), 0.75, rel=1e-6)
          and close(_slope(lambda x: (x + sqrt(x * x - 4 * (x * x - 7))) / 2, 1.0), 0.2, rel=1e-6)
          and close(_slope(folium, 2.0), 0.8, rel=1e-5) and rounds_to(folium(2.01), "4.00798") and rounds_to(2.01**3, "8.1206") and close(9 * 2.01, 18.09)
          and close(_slope(lambda x: (5 - sqrt(x)) ** 2, 4.0), -1.5, rel=1e-6)
          and close(1 / _slope(lambda y: y * exp(y), 1.0), 1 / (2 * e), rel=1e-6) and rounds_to(1 / (2 * e), "0.184")
          and close(_slope(lambda x: (72 / (x * x)) ** (1 / 3), 3.0), -4 / 9, rel=1e-6))
    a(1, p1, says="(a) 0.75. (b) 0.2. (c) 0.8. (d) −1.5. (e) $$\\tfrac{1}{2e} = 0.184$$. (f) $$-\\tfrac49$$.")
    hyper = all(close(0.5 * (2 * p) * (2 * 12 / p), 24) and close(_slope(lambda x: 12 / x, p), -(12 / p) / p, rel=1e-6) for p in (2.0, 3.0, 5.5))
    p2 = (4 * 9 + 9 * 4 == 72 and close(_slope(lambda x: sqrt((72 - 4 * x * x) / 9), 3.0), -2 / 3, rel=1e-6) and 2 * 3 + 3 * 2 == 12 and 2 * 6 == 12 and 3 * 4 == 12
          and hyper and 4 * 3 + 3 * 4 == 24 and 3 * 2 + 6 == 12 and 0.5 * 6 * 8 == 24 and 0.5 * 4 * 12 == 24
          and close(_slope(lambda x: sqrt(8 * x), 8.0), 0.5, rel=1e-6) and close(8 + 0.5 * (-8 - 8), 0) and sqrt(6**2 + 8**2) == 10 and 2 + 8 == 10
          and all(close(sqrt((x - 2) ** 2 + 8 * x), x + 2) for x in (0.5, 3.0, 8.0)))
    a(2, p2, says="(a) Slope $$-\\tfrac23$$, tangent 2x + 3y = 12, through (6, 0) and (0, 4). (b) 4x + 3y = 24 and 3x + y = 12. Both triangles have the area 24, and so has every other. (c) Slope $$\\tfrac12$$, T = (−8, 0), FP = FT = 10. The ray is thrown to the focus.")
    ball = lambda v: (3 * v / (4 * pi)) ** (1 / 3)
    p3 = (close(-5 * 3 / 12, -1.25) and 5 * 5 + 12 * 12 == 169 and close(-12 * 2 / 5, -4.8) and close((8 * 3 + 6 * -2) / 10, 1.2)
          and _all(((4 * pi * 25, "314.16"), (100 / 314.16, "0.318"), (deg(0.08), "4.6"), (86400 * 0.0001, "8.6"), (sqrt(8.3**2 + 5.8**2), "10.126")))
          and close(_slope(lambda t: ball(4 / 3 * pi * 125 + 100 * t), 0.0), 100 / (4 * pi * 25), rel=1e-6)
          and close(_slope(lambda t: atan((30 + 5 * t) / 40), 0.0), 0.08, rel=1e-6) and close(0.64 * 5 / 40, 0.08)
          and close(sqrt(1.0002) - 1, 0.0001, rel=1e-3) and close(8.3**2, 68.89) and close(5.8**2, 33.64))
    a(3, p3, says="(a) −1.25. (b) −4.8. (c) 1.2. (d) 0.318 cm a second. (e) 0.08 radians, or 4.6 degrees, a second. (f) 0.01 per cent, and 8.6 seconds a day.")
    p4 = (4 + 8 == 12 and rounds_to(-2 * 2 / (3 * 4), "−0.333") and close(_slope(lambda x: (12 - x * x) ** (1 / 3), 2.0), -1 / 3, rel=1e-6)
          and rounds_to(-4 / 3, "−1.333") and close((25 - 6) / 8, 2.375)
          and close(1 / _slope(lambda y: y**3 + y, 1.0), 0.25, rel=1e-6) and 3 * 1 + 1 == 4
          and close(_slope(lambda x: 3 * x ** (1 / 3) - x, 1.0), 0, abs_=1e-6) and rounds_to(27.27 ** (1 / 3), "3.00997") and rounds_to(3.00997 - 1.01, "1.99997") and close(27 * 1.01, 27.27)
          and 16 - 9 == 7 and rounds_to(4 / 3, "1.333") and close(_slope(lambda x: sqrt(x * x - 7), 4.0), 4 / 3, rel=1e-6))
    a(4, p4, says="1 and 6 are right. 2: the product rule was left out, $$-\\tfrac43$$. 3: a constant has the derivative 0, $$-\\tfrac34$$. 4: the factor y′ is missing, $$\\tfrac14$$. 5: the inside of the bracket has the derivative 1 + y′, so the slope is 0.")
    quintic = lambda k: _root98(lambda x: x**5 + x - k, 0.0, 2.0)
    lambert = lambda k: _root98(lambda x: x * exp(x) - k, 0.0, 2.0)
    income = lambda k: (6 + sqrt(36 + k)) ** 2
    p5 = (close(_slope(quintic, 2.0, 1e-5), 1 / 6, rel=1e-5) and close(1 + 0.3 / 6, 1.05) and _all(((1.05**5, "1.2763"), (1.2763 + 1.05, "2.3263"), (quintic(2.3), "1.0463")))
          and close(_slope(lambert, e, 1e-5), 1 / (2 * e), rel=1e-5) and _all(((1 / (2 * e), "0.1839"), (3 - 2.7183, "0.2817"), (1 + 0.2817 * 0.1839, "1.0518"), (1.0518 * exp(1.0518), "3.011"), (lambert(3.0), "1.0499")))
          and close(income(28), 196) and close(28 + 12 * 14, 196) and _all(((6 / 14, "0.4286"), (1 / (1 - 0.4286), "1.75"), (income(29), "197.747"), (197.747 - 196, "1.747")))
          and close(_slope(income, 28.0), 1.75, rel=1e-6) and close(_slope(sqrt, 4.0), 1 / (2 * 2), rel=1e-6))
    a(5, p5, says="(a) $$\\tfrac16$$, and about 1.05. (b) 0.1839, and about 1.052. (c) Direct effect 1, feedback 0.4286, Y′ = 1.75. (d) $$x' = \\tfrac{1}{2x}$$. At a = 0 two solutions meet and vanish, and the curve of the solutions has an upright tangent.")
    depth = lambda v: sqrt(v / (10 * 25 / 1.5 / 2))
    wedge = 250 / 3 * 0.75**2
    p6 = (_all(((25 / 1.5, "16.67"), (0.5 * 25 / 1.5 * 10, "83.33"), (10 * 16.67, "166.7"), (2 * 83.33, "166.7"), (30 / 166.7, "0.18"), (0.18 / 0.3, "0.6"), (0.18 / 0.75, "0.24"), (0.18 / 1.5, "0.12"), (30 / 62.5, "0.48"), (83.33 * 1.5**2, "187.5"), (187.5 / 30, "6.25"), (250 / 30, "8.33"), (6.25 + 8.33, "14.58"), (83.33 * 0.5625, "46.87"), (sqrt(49.87 / 83.33), "0.7736"), (0.7736 - 0.75, "0.0236")))
          and close(16.67 * 0.75, 12.5, rel=1e-3) and close(0.5 * 12.5 * 10, 62.5) and close(0.48 / 0.24, 2) and close(30 / 250, 0.12) and close(_slope(lambda t: depth(wedge + 30 * t), 0.0), 0.24, rel=1e-4))
    a(6, p6, says="(a) $$d' = \\tfrac{0.18}{d}$$: 0.6, 0.24 and 0.12 metres an hour. (b) The wet length was frozen at its present value, which doubles the rate. (c) 0.12 metres an hour, and there is no jump, because the water surface grows without a jump. (d) About 14.6 hours.")
    image = lambda u: 1 / (5 - 1 / u)
    rows7 = ((40, "0.20101", "0.005025", "0.25"), (10, "0.20408", "0.020408", "4.2"), (4, "0.21053", "0.052632", "27.7"))
    p7 = (all(rounds_to(image(u), v) and rounds_to(image(u) / u, s) and rounds_to(1e4 * (image(u) / u) ** 2, r) and close(_slope(lambda t, u=u: image(u - 10 * t), 0.0), 10 * (image(u) / u) ** 2, rel=1e-5) for u, v, s, r in rows7)
          and _all(((1000 * (0.21053 - 0.20101), "9.5"), (sqrt(0.002), "0.04472"), (0.2 / 0.04472, "4.472"), (4.472 + 0.2, "4.67"), (1 / 9, "0.11111"), (1 / (5 - 0.11111), "0.204545"), (image(10), "0.204082"), (1000 * (0.204545 - 0.204082), "0.46")))
          and close(10 * (image(4.672) / 4.672) ** 2, 0.02, rel=1e-3) and 40 - 4 == 36)
    a(7, p7, says="(a) 201.0, 204.1 and 210.5 millimetres. (b) $$v' = -\\left(\\tfrac{v}{u}\\right)^2 u'$$. (c) 0.25, 4.2 and 27.7 millimetres a second. (d) From 4.67 metres on.")
    bearing = lambda t: atan((4 - 8 * t) / (3 - 5 * t))
    t8 = 47 / 89
    p8 = (close(sqrt(16 + 9), 5) and close((4 * -8 + 3 * -5) / 5, -9.4) and close((-24 + 20) / 25, -0.16) and close(_slope(bearing, 0.0), -0.16, rel=1e-6)
          and _all(((deg(-0.16), "−9.2"), (deg(-0.16) / 60, "−0.15"), (t8, "0.528"), (60 * t8, "32"), (4 - 8 * t8, "−0.225"), (3 - 5 * t8, "0.360"), (gap(t8), "0.424"), (0.424**2, "0.18"), (-4 / 0.18, "−22"), (deg(22) / 60, "21"), (sqrt(89), "9.434"), (4 / 9.434, "0.424")))
          and close(_slope(gap, t8), 0, abs_=1e-6) and close(((-8) * 3 - 4 * (-6)) / 25, 0) and close((-32 - 18) / 5, -10)
          and all(close(-8 * (3 - 5 * t) + 5 * (4 - 8 * t), -4) for t in (0.0, 0.3, 0.9)) and round(21 / 0.15) == 140 and close(-47 + 89 * t8, 0))
    a(8, p8, says="(a) 5 km, shrinking at 9.4 km/h. (b) −0.15 degrees a minute. (c) 0.424 km, after 32 minutes. (d) β′ = 0 and r′ = −10 km/h: it comes straight at you and arrives in half an hour. (e) 21 degrees a minute. Far away the bearing changes too slowly to be read at a glance.")
    p9 = (_all(((101325 / 1.225, "82714"), (sqrt(82714), "287.6"), (sqrt(115800), "340.3"), (0.004 * 288, "1.15"), (3**0.4, "1.552"), (288 * 1.552, "447"), (447 - 273, "174"), (sqrt(1.4), "1.183"), (287.6 * 1.183, "340.2"), (100 * (1 - 287.6 / 340), "15")))
          and round(1.4 * 82714, -2) == 115800 and close(1.01**1.4 - 1, 0.014, rel=0.01) and close(1.01**0.4 - 1, 0.004, rel=0.01) and 1816 - 1687 > 100 and 15 + 273 == 288)
    a(9, p9, says="(a) 1 per cent, $$\\tfrac{P}{\\rho}$$ = 82,714 and 287.6 m/s. (b) 1.4 per cent, 115,800 and 340.3 m/s. (c) By 0.4 per cent, about 1.15 kelvin. The pump squeezes the air too fast for the heat to leave.")
    best = lambda c: _root98(lambda w: 2 * c * w * (1 + exp(w)) - 1, 0.5, 8.0)
    w10 = best(0.005)
    p10 = (rounds_to(w10, "3.3593") and rounds_to(w10, "3.36") and close(_slope(lambda w: ln(1 + exp(-w)) + 0.005 * w * w, w10), 0, abs_=1e-6)
           and _all(((exp(3.3593), "28.769"), (3.3593 * 29.769, "100.0"), (3.3593 * 28.769, "96.64"), (29.769 + 96.64, "126.41"), (-100.0 / (0.005 * 126.41), "−158.2"), (3.3593 - 0.158, "3.20"), (-29.769 / 126.41, "−0.235"), (1 / 0.012, "83.33"), (best(0.006), "3.2155")))
           and close(_slope(best, 0.005, 1e-7), -158.2, rel=1e-3) and (3.3593 - 3.2155) / 3.3593 < 1 / 20 and close(0.006 / 0.005 - 1, 0.2))
    a(10, p10, says="(a) $$-\\tfrac{1}{1 + e^{w}} + 2cw = 0$$. (b) $$w' = -\\tfrac{w\\,(1 + e^{w})}{c\\,(1 + e^{w} + w\\,e^{w})}$$. (c) −158.2, and about 3.20. (d) −0.235 per cent for each per cent. The result depends only weakly on c, so c is searched in factors.")
    eight = _root98(lambda y: (0.09 + y * y) ** 2 - 18 * (0.09 - y * y), 0.0, 0.3)
    branch = lambda x: _root98(lambda y: x**3 + y**3 - 9 * x * y, 0.0, 0.5 * x)
    p11 = (all(close(_ground98(x, y) - 81, (x * x + y * y) ** 2 - 18 * (x * x - y * y)) for x, y in spots) and close(_shore98(81, 0.3), eight) and _all(((eight, "0.2970"), (eight / 0.3, "0.990"), (2 * 0.09 / 9, "0.02"), (1 - eight**2 / 0.09, "0.0196")))
           and all(1 - _shore98(81, x) ** 2 / (x * x) <= 2 * x * x / 9 for x in (0.05, 0.3, 1.0, 2.0)) and abs(-_rates98(0.01, _shore98(81, 0.01))[0] / _rates98(0.01, _shore98(81, 0.01))[1] - 1) < 0.001
           and all(close(branch(x), x * x / 9, rel=0.01) for x in (0.05, 0.1)))
    a(11, p11, says="(a) As stated. (b) $$\\tfrac{y}{x}$$ tends to 1 or to −1. The tangents are y = x and y = −x. (c) Nearly 1: the formula agrees on the way in. (d) The two axes.")

    def walk(step, count):
        x, y = 3.0, 4.0
        for _ in range(count):
            r = sqrt(x * x + y * y)
            x, y = x + step * y / r, y - step * x / r
        return x * x + y * y

    p12 = (close(4 - 0.75 * 0.5, 3.625) and close(3.5**2 + 3.625**2, 25.390625) and close(0.5**2 + 0.375**2, 0.390625) and close(walk(0.1, 314), 28.14) and close(walk(0.01, 3142), 25.3142)
           and _all(((2 * pi * 5, "31.4"), (sqrt(28.14), "5.30"), (sqrt(25.3142), "5.03"), (3.625 - 0.5 * 3.5 / 3.625, "3.14224"), (3.14224 - 0.5 * 4 / 3.14224, "2.50575"), (16 + 3.14224**2, "25.8737"), (20.25 + 2.50575**2, "26.5288"), (3.5**2 + 3.625**2, "25.3906"), (25.8737 - 25.3906, "0.4831"), (26.5288 - 25.8737, "0.6551"), (0.25 + (3.625 - 3.14224) ** 2, "0.4831"), (0.25 + (3.14224 - 2.50575) ** 2, "0.6551"), (0.5**2 + 0.375**2, "0.3906"), (100 * (5.30 / 5 - 1), "6")))
           and close(walk(1.0, 40), 65))
    a(12, p12, says="(a) At (3.5, 3.625), where $$x^2 + y^2 = 25.39$$. (b) The step is at a right angle to the radius, so Pythagoras adds $$s^2$$. (c) 5.30 from the origin after one round, and 5.03 with the shorter steps. (d) Rescale the point to the distance 5 after every step.")
    speed = lambda L: -0.5 * L / boat(L)
    accel = lambda x: -2.25 / x**3
    p13 = (all(close(_slope(lambda t, L=L: -speed(L - 0.5 * t), 0.0, 1e-5), -accel(boat(L)), rel=1e-4) and close((0.25 - speed(L) ** 2) / boat(L), accel(boat(L))) for L in (5.0, 3.25, 3.05))
           and _all(((2.25 / 64, "0.035"), (1.25**3, "1.953"), (2.25 / 1.953, "1.15"), (0.55**3, "0.1664"), (2.25 / 0.1664, "13.5"), (13.5 / 9.81, "1.4"), (400 * 13.5, "5400"), ((0.25 - 0.390625) / 4, "−0.0352"), (boat(4.8), "3.7470"), (3.8743 - 3.7470, "0.1273"), ((0.1273 - 0.1257) / 0.2, "0.0080"), (0.0080 / 0.2, "0.04")))
           and round(5400 * 3.05 / 0.55, -3) == 30000 and close(0.625**2, 0.390625))
    a(13, p13, says="(a) $$x'' = \\tfrac{L'^2 - x'^2}{x}$$. (b) As stated. (c) −0.035, −1.15 and −13.5 metres a second squared, the last 1.4 times g. (d) 5,400 newtons on the boat and about 30,000 on the rope. Something that was assumed fixed gives way first.")

    zs, z = [], 0.0
    for _ in range(8):
        z = tanh(0.8 * z + 0.5)
        zs.append(z)
    star, _n = _settle98(0.8, 0.5)
    shown = ("0.4621", "0.7012", "0.7860", "0.8106", None, "0.8190", None, "0.8196")
    a("paper, the layers", all(s is None or rounds_to(v, s) for v, s in zip(zs, shown)) and _all(((0.7012 - 0.4621, "0.239"), (0.7860 - 0.7012, "0.085"), (0.8106 - 0.7860, "0.025"), (star, "0.819637"), (star, "0.81964"), (1 - 0.81964**2, "0.3282"), (0.8 * 0.3282, "0.2626"))) and 0.28 < 0.025 / 0.085 < 0.36 and 0.33 < 0.085 / 0.239 < 0.36 and close((zs[7] - zs[6]) / (zs[6] - zs[5]), 0.2626, rel=0.03), says="| 8 | 0.8196 |")
    more, _n = _settle98(0.801, 0.5)
    rate = (1 - star * star) * star / (1 - 0.8 * (1 - star * star))
    a("paper, the backward pass", _all(((0.3282 * 0.8196, "0.2690"), (1 - 0.2626, "0.7374"), (0.2690 / 0.7374, "0.3648"), (rate, "0.3648"), (more, "0.820001"), (0.820001 - 0.819637, "0.000364"), (0.8196 - 1, "−0.1804"), (-0.1804 * 0.3648, "−0.0658"), (1 - 0.7860**2, "0.3822"), (0.3822 * 0.7860 / (1 - 0.8 * 0.3822), "0.433"))) and close((_settle98(0.8 + 1e-6, 0.5)[0] - _settle98(0.8 - 1e-6, 0.5)[0]) / 2e-6, rate, rel=1e-5) and rounds_to(rate, "0.364776") and rounds_to(rate, "0.365") and rounds_to(_settle98(1.0, 0.5)[0], "0.8812"), says="so it rose by 0.000364 for a thousandth more weight.")
    edge_rows = ((0.5, 29, 2), (0.9, 167, 10), (0.99, 1426, 100), (0.999, 10901, 1000))
    creep, crept = _settle98(1.0, 0.0, start=0.5, tol=1e-9)
    a("code, near the edge", all(_settle98(w, 0.0, start=0.5, tol=1e-9)[1] == n and abs(_settle98(w, 0.0, start=0.5, tol=1e-9)[0]) < 1e-5 and close(1 / (1 - w), r) for w, n, r in edge_rows) and crept == 721118 and rounds_to(creep, "0.0014") and rounds_to(1 - creep * creep, "0.999998") and round((1 - creep * creep) / (creep * creep), -1) == 480750, says="After 721,118 rounds one more round changed z by less than the tolerance, and the loop stopped.")


# ----- 9.9 linear approximation and error propagation -----


def _age99(s):
    """Carbon-14 age in years for the share s of the living level."""
    return -8267 * math.log(s)


def _root99(f, lo, hi):
    """A zero of f between lo and hi by halving; f changes sign there."""
    flo = f(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (flo > 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def _line99(f, x, doubts, h=1e-6):
    """Worst case and sum in squares of the doubts, carried through the tangent of f at x."""
    parts = []
    for i, u in enumerate(doubts):
        up = [v + (h if j == i else 0) for j, v in enumerate(x)]
        down = [v - (h if j == i else 0) for j, v in enumerate(x)]
        parts.append(abs((f(up) - f(down)) / (2 * h)) * u)
    return sum(parts), math.sqrt(sum(p * p for p in parts))


def _corners99(f, x, doubts):
    """Lowest and highest change of f over the corners of the box of doubts, and the root of their mean square."""
    base = f(x)
    moves = []
    for k in range(2 ** len(x)):
        corner = [v + (u if k >> i & 1 else -u) for i, (v, u) in enumerate(zip(x, doubts))]
        moves.append(f(corner) - base)
    return min(moves), max(moves), math.sqrt(sum(m * m for m in moves) / len(moves))


def _scatter99(values):
    """Mean and scatter (the root of the mean squared distance from the mean) of a list."""
    mean = sum(values) / len(values)
    return mean, math.sqrt(sum((v - mean) ** 2 for v in values) / len(values))


@page(S + "linear-approximation-and-error-propagation/")
def _(a):
    sin, cos, tan, exp, ln, sqrt, pi = math.sin, math.cos, math.tan, math.exp, math.log, math.sqrt, math.pi
    rad, log2 = math.radians, math.log2
    age = _age99
    sigma = lambda z: 1 / (1 + exp(-z))
    soft = lambda z: ln(1 + exp(z))

    lab = ((0.670, 3311, 37), (0.050, 24766, 496), (0.004, 45646, 6200))
    a("opening, the sheet", rounds_to(5730 / ln(2), "8267") and all(round(age(s)) == t and round(24.8 / s) == d for s, t, d in lab) and round(age(0.5)) == 5730 and close(age(0.25), 2 * age(0.5)), says="| B, wood from a bog | 0.050 | 24,766 | 496 |")
    ends = ((0.670, 3274, 3348, -37, 37), (0.050, 24284, 25277, -482, 511), (0.004, 41020, 57106, -4626, 11460))
    a("opening, the two ends", all(round(age(s + 0.003)) == lo and round(age(s - 0.003)) == hi and lo - round(age(s)) == dn and hi - round(age(s)) == up for s, lo, hi, dn, up in ends) and 0.002 - 0.003 < 0, says="| C | 41,020 | 57,106 | −4,626 and +11,460 |")

    a("step 1, the line at sample A", rounds_to(8267 / 0.670, "12339") and close(_slope(age, 0.670), -8267 / 0.670, rel=1e-6) and round(12339 * 0.003) == 37 and rounds_to(8267 * 0.003, "24.8") and rounds_to(12339 / 1000, "12.3") and 2**5 == 32, says=r"$$12{,}339 \cdot 0.003 = 37$$")
    fixed = lambda k: _root99(lambda x: x - k * cos(x), 0.0, 1.5)
    a("step 1, a line where no formula is", rounds_to(fixed(1.0), "0.739085") and rounds_to(_slope(fixed, 1.0), "0.4416") and rounds_to(0.739085 + 0.4416 * 0.05, "0.7612") and rounds_to(fixed(1.05), "0.7606"), says=r"$$0.739085 + 0.4416 \cdot 0.05 = 0.7612$$")
    table = ((5 + 0.1, sqrt(26), "5.09902"), (2 + 0.3 / 12, 8.3 ** (1 / 3), "2.02469"), (1 + 0.02, 1 / 0.98, "1.02041"), (0.05, ln(1.05), "0.04879"), (1.1, exp(0.1), "1.10517"), (1 + 2 * 0.017453, tan(rad(46)), "1.03553"))
    a("step 1, values by hand", all(rounds_to(true, shown) and abs(line - true) < 0.006 for line, true, shown in table) and rounds_to(rad(1), "0.017453") and rounds_to(1 + 2 * 0.017453, "1.03491") and close(1 / cos(rad(45)) ** 2, 2) and rounds_to(exp(0.1) - 1.1, "0.005") and rounds_to(2.025 - 8.3 ** (1 / 3), "0.0003") and round(0.005 / 0.0003) == 17, says="| tan 46° | 45° | 1.03491 | 1.03553 |")

    a("step 2, the form 1 + h", rounds_to(7 * (1 + 1 / 98), "7.0714") and rounds_to(sqrt(50), "7.0711") and all(close(_slope(f, 0.0), m, rel=1e-6) for f, m in ((lambda h: 1 / (1 + h), -1), (lambda h: sqrt(1 + h), 0.5), (lambda h: 1 / sqrt(1 + h), -0.5), (exp, 1), (lambda h: ln(1 + h), 1), (sin, 1), (tan, 1))) and abs(_slope(cos, 0.0)) < 1e-9, says="The true value is 7.0711.")
    a("step 2, small shares add", rounds_to(1.05 / 1.03, "1.0194") and close(1.03**2, 1.0609) and rounds_to(1 / 1.1, "0.909") and rounds_to(100 * (1 - 1 / 1.1), "9.1") and close(0.1**2, 0.01), says=r"Exactly, $$\tfrac{1.05}{1.03} = 1.0194$$.")
    a("step 2, the trap", rounds_to(1.0001**100, "1.01005") and rounds_to(1.01**100, "2.70") and close(100 * 0.0001, 0.01) and close(100 * 0.01, 1), says="is 1.01005, and the rule gives 1.01")

    rows = ((4, "5.385165", "0.014835"), (2, "5.196152", "0.003848"), (1, "5.099020", "0.000980"), (0.5, "5.049752", "0.000248"))
    miss = lambda h: 5 + 0.1 * h - sqrt(25 + h)
    a("step 3, the table", all(rounds_to(sqrt(25 + h), root) and rounds_to(miss(h), off) for h, root, off in rows) and all(3.7 < miss(2 * h) / miss(h) < 4.0 for h in (0.5, 1, 2)), says="| 0.5 | 5.049752 | 5.05 | 0.000248 |")
    a("step 3, the slope strays", rounds_to(1 / (2 * sqrt(26)), "0.0981") and rounds_to(1 / (2 * sqrt(29)), "0.0928") and close(_second(sqrt, 25.0), -0.002, rel=1e-4) and rounds_to(-miss(1), "-0.00098") and rounds_to(-miss(4), "-0.0148") and close(0.5 * 0.002 * 16, 0.016), says="For h = 4 it gives −0.016 against a true −0.0148.")
    a("step 3, a guarantee", close(5.4 - 0.016, 5.384) and 5.384 <= sqrt(29) <= 5.4 and rounds_to(sqrt(29), "5.3852"), says=r"$$5.384 \le \sqrt{29} \le 5.4$$")
    kepler = lambda m: _root99(lambda e: e - 0.74 * sin(e) - m, 0.0, 3.0)
    a("step 3, the satellite of lesson 9.7", rounds_to(1 / (1 - 0.74), "3.846") and rounds_to(3.846 * 0.1, "0.3846") and rounds_to(kepler(0.1), "0.3622") and rounds_to(1 - 0.74 * cos(0.3846), "0.3141") and rounds_to(1 / 0.3141, "3.184") and close(3.846 - 3.184, 0.662) and rounds_to(0.662 * 0.1, "0.066") and rounds_to(0.3846 - kepler(0.1), "0.022") and 0.022 < 0.066, says=r"$$\frac{1}{1 - 0.74\cos 0.3846} = \frac{1}{0.3141} = 3.184$$")
    a("step 3, small against what", _all(((0.003 / 0.670, "0.0045"), (50 * 0.003 / 0.670, "0.2"), (0.003 / 0.05, "0.06"), (50 * 0.003 / 0.05, "3"), (0.003 / 0.004, "0.75"), (50 * 0.003 / 0.004, "37.5"), (0.03 * 496, "15"))), says="| C | 0.75 | 37.5 per cent |")
    a("step 3, the rule with its error", all(close(_second(lambda h, p=p: (1 + h) ** p, 0.0), p * (p - 1), rel=1e-4, abs_=1e-6) for p in (0.5, -1.0, 2.0, 3.5)) and close(0.5 * 0.5 * -0.5, -1 / 8) and close(0.5 * -1 * -2, 1), says=r"For p = ½ that is $$-\tfrac{h^2}{8}$$")

    a("step 4, a coat of paint", rounds_to(4 * pi * 100 * 0.01, "12.57") and rounds_to(4 / 3 * pi * (10.01**3 - 10**3), "12.58") and round(8267 * 0.01) == 83, says="The exact difference of the two volumes is 12.58.")

    skid = lambda d: sqrt(13.734 * d)
    a("step 5, a formula that enlarges and one that shrinks", close(8267 / 0.050, 165340) and round(165.34 * 3) == 496 and rounds_to(_slope(skid, 30.0), "0.338") and rounds_to(0.338 * 0.5, "0.17") and rounds_to(skid(30), "20.3") and close(0.003 / 0.050, 0.06), says=r"$$\tfrac{8{,}267}{0.050} = 165{,}340$$")
    elast = lambda f, x: x * _slope(f, x) / f(x)
    a("step 5, the table of elasticities", all(close(elast(lambda x, p=p: x**p, 2.5), p, rel=1e-6) for p in (3, 0.5, -1)) and close(elast(exp, 20.0), 20, rel=1e-6) and close(elast(ln, 1.05), 1 / ln(1.05), rel=1e-6) and 20 < 1 / ln(1.05) < 21 and close(elast(lambda x: x - 7.03, 7.52), 7.52 / 0.49, rel=1e-6), says="| x − c | x ⁄ (x − c) |")
    a("step 5, decibels", rounds_to(ln(10) / 10, "0.2303") and rounds_to(0.2303 * 1.5, "0.345") and rounds_to(10**0.15, "1.41") and rounds_to(10**-0.15, "0.71"), says=r"$$0.2303 \cdot 1.5 = 0.345$$")

    fuel = lambda v: 100 * v[0] / v[1]
    a("step 6, the tank", _all(((4130 / 612, "6.75"), (100 / 612, "0.1634"), (100 * 41.3 / 612**2, "0.01103"), (0.1634 * 0.5, "0.082"), (0.01103 * 6, "0.066"), (fuel([41.8, 606]), "6.90"), (fuel([40.8, 618]), "6.60"), (_line99(fuel, [41.3, 612], [0.5, 6])[0], "0.148"))) and close(0.082 + 0.066, 0.148) and round(0.01 * 612) == 6, says="with the volume at 41.8 and the distance at 606, the formula gives 6.90, and with 40.8 and 618 it gives 6.60")
    a("step 6, relative doubts add", _all(((100 * 0.5 / 41.3, "1.21"), (100 * 6 / 612, "0.98"), (0.0219 * 6.75, "0.148"))) and close(1.21 + 0.98, 2.19), says="together 2.19 per cent, and 2.19 per cent of 6.75 is 0.148")
    a("step 6, is the difference real", rounds_to(fuel([39.9, 605]), "6.60") and rounds_to(_line99(fuel, [39.9, 605], [0.5, 6.05])[0], "0.15") and close(6.75 - 6.60, 0.15) and close(0.15 + 0.15, 0.30) and close(0.15 + 0.30, 0.45), says="39.9 litres for 605 kilometres, which is 6.60 with a doubt of 0.15")

    four = [s * 0.082 + t * 0.066 for s in (1, -1) for t in (1, -1)]
    a("step 7, two coins", sorted(round(v, 3) for v in four) == [-0.148, -0.016, 0.016, 0.148] and close(sum(v * v for v in four) / 4, 0.082**2 + 0.066**2) and rounds_to(sqrt(0.082**2 + 0.066**2), "0.105") and close(sum(four), 0, abs_=1e-12), says=r"$$\sqrt{a^2 + b^2} = \sqrt{0.082^2 + 0.066^2} = 0.105$$")
    a("step 7, the triangle and the root of n", rounds_to(sqrt(3**2 + 1), "3.16") and round(100 * (3.16 / 3 - 1)) == 5 and rounds_to(sqrt(9 + 0.25), "3.04") and all(close(sqrt(n), r) for n, r in ((4, 2), (16, 4), (100, 10))) and rounds_to(1.21 / sqrt(10), "0.38") and rounds_to(100 * 0.5 / 413, "0.12"), says="Ten trips that have no stop in common bring the 1.21 per cent of the pump down to 0.38 per cent.")

    ball = lambda d: pi / 6 * 0.00785 * d**3
    a("step 8, the steel ball", rounds_to(ball(12.7), "8.419") and rounds_to(_slope(ball, 12.7), "1.989") and rounds_to(0.005 / 1.989, "0.0025") and close(0.02 / 0.0025, 8) and rounds_to(100 * 0.005 / 8.419, "0.06"), says=r"$$\tfrac{0.005}{1.989} = 0.0025$$")
    parts = (100 * 0.1 / 152.3, 2 * 100 * 0.1 / 25.2, 100 * 0.1 / 38.9)
    total = lambda p: sqrt(sum(v * v for v in p))
    a("step 8, the budget", _all(((parts[0], "0.066"), (parts[1], "0.794"), (parts[2], "0.257"), (100 * 0.1 / 25.2, "0.397"), (parts[0] ** 2, "0.004"), (parts[1] ** 2, "0.630"), (parts[2] ** 2, "0.066"), (total(parts), "0.84"), (total(parts), "0.837"), (sum(parts), "1.12"), (4 * 152.3 / (pi * 2.52**2 * 3.89), "7.85"), (total((parts[0] / 10, parts[1], parts[2])), "0.834"), (total((parts[0], parts[1], parts[2] / 2)), "0.81"), (total((parts[0], parts[1] / 2, parts[2])), "0.48"))) and close(0.004 + 0.630 + 0.066, 0.700) and round(100 * 0.630 / 0.700) == 90, says="The squares add to 0.700, and the root is 0.84 per cent. The worst case would be 1.12 per cent.")
    a("step 8, working points and the marathon", close(100 * 0.2 / 2, 10) and close(100 * 0.2 / 40, 0.5) and round(42.195) == 42, says="a marathon is laid out about 42 metres long")

    power = lambda k: (3 / k + k**3) / 4
    a("step 9, seven failures", abs(100 * (power(1.1) - 1) - 1.5) < 0.1 and abs(100 * (power(0.9) - 1) - 1.5) < 0.1 and abs(_slope(power, 1.0)) < 1e-8 and close(sqrt(0.01), 0.1) and rounds_to(1 / 0.35, "2.9") and close(1 / 0.05, 20) and round(log2(1e10)) == 33 and 24.8 - 0.4 < 25 < 24.8 + 0.4, says="A bird that is 10 per cent too fast or too slow needs about 1.5 per cent more power, and never less.")

    bends = all(0.5 * _second(sqrt, 25.0) * h * h <= -miss(h) <= 0.5 * _second(sqrt, 25.0 + h) * h * h for h in (0.5, 1, 2, 4))
    a("derivation, the two bounds and the limit", bends and all(abs(miss(h)) <= abs(1 / (2 * sqrt(25 + h)) - 0.1) * h for h in (0.5, 1, 2, 4)) and close(-miss(1e-3) / 1e-6, -0.001, rel=1e-3), says=r"$$\tfrac12 m h^2 \le f(a + h) - L(a + h) \le \tfrac12 M h^2$$")
    change = fuel([41.8, 606]) - fuel([41.3, 612])
    a("derivation, two letters on the tank", rounds_to(change, "0.1493") and _all(((100 / 612 * 0.5, "0.0817"), (100 * 41.3 / 612**2 * 6, "0.0662"), (100 / 612**2 * 0.5 * 6, "0.0008"), (100 * 41.3 / 612**3 * 36, "0.0006"))) and close(0.0817 + 0.0662, 0.1479) and close(0.1493 - 0.1479, 0.0014) and close(0.0008 + 0.0006, 0.0014), says="From (41.3, 612) to (41.8, 606) the consumption changes by 0.1493.")

    ring = lambda v: v[0] / (v[0] - v[1])
    worst, typical = _line99(ring, [7.52, 7.03], [0.01, 0.01])
    a("example 1, two readings and a difference", _all(((ring([7.52, 7.03]), "15.35"), (7.03 / 0.2401, "29.28"), (7.52 / 0.2401, "31.32"), (worst, "0.606"), (typical, "0.429"), (0.293 + 0.313, "0.606"), (sqrt(0.293**2 + 0.313**2), "0.429"), (7.53 / 0.51, "14.76"), (7.51 / 0.47, "15.98"), (100 * 0.01 / 7.52, "0.13"), (100 * 0.606 / 15.35, "3.9"), (7.03 / 0.49, "14.3"))) and close(0.49**2, 0.2401) and round(3.9 / 0.13) == 30 and close(15.35 - 0.61, 14.74) and close(15.35 + 0.61, 15.96), says="**Answer:** (a) 15.35, with a doubt of 0.61 in the worst case and 0.43 typically.")
    a("example 1, the difference read once", _all(((100 * 0.01 / 0.49, "2.04"), (sqrt(0.13**2 + 2.04**2), "2.04"), (0.0217 * 15.35, "0.33"), (0.0204 * 15.35, "0.31"), (14.74 - 14.6, "0.14"), (15.02 - 14.6, "0.42"), (7.6 / 0.4, "19.0"), (7.4 / 0.6, "12.3"), (4 / 3 * pi * 0.1**3, "0.0042"), (7.52 / 0.49 - 7.52 / 0.4942, "0.13"))) and close(0.13 + 2.04, 2.17) and close(15.35 - 0.33, 15.02) and close(15.35 + 0.33, 15.68) and 0.13 / 0.33 > 1 / 3 and 12.3 > 8.5, says="(c) 15.35, with a doubt of 0.33 in the worst case and 0.31 typically.")

    c = 299_792_458
    u = (3874 / c) ** 2
    a("example 2, the speed", _all(((1e5 * 3874 / c, "1.29223"), (1e10 * u, "1.6699"), (1e11 * u / 2, "8.35"), (1e6 * 8.35e-11 * 86400, "7.21"), (0.25 * 0.99**-1.5, "0.25"), (1e21 * 0.13 * 1.67e-10**2, "3.6"), (1e11 * 3.6e-21 / 8.35e-11, "4"))) and 0.25 * 0.99**-1.5 < 0.26 and rounds_to(1 - u, "0.99999999983") and round(1 - u, 7) == 1.0 and abs(sqrt(1 - u) - (1 - u / 2)) < 1e-15, says=r"Over a day that is $$8.35 \cdot 10^{-11} \cdot 86{,}400 = 7.21 \cdot 10^{-6}$$ seconds.")
    lift = lambda r: 0.004435 * (1 / 6.371e6 - 1 / r)
    a("example 2, the height", _all(((1e7 / 6.371e6, "1.5696"), (1e7 / 2.656e7, "0.3765"), (1e10 * lift(2.656e7), "5.291"), (1e6 * 5.291e-10 * 86400, "45.7"), (10 / 6371, "0.0016"), (1e12 * 0.004435 * 1e4 / 6.371e6**2, "1.093"), (1e12 * lift(6.381e6), "1.091"), (1e9 * 1.093e-12 * 86400, "94"), (20189 / 6371, "3.17"), (1e9 * 0.004435 * 2.0189e7 / 6.371e6**2, "2.206"), (1e6 * 2.206e-9 * 86400, "191"), (1 + 20189 / 6371, "4.17"))) and close(1.5696 - 0.3765, 1.1931) and 26560 - 6371 == 20189 and close(0.004435 * 2.0189e7 / 6.371e6**2 / lift(2.656e7), 1 + 20189 / 6371), says="The rule is too large by the factor $$1 + \\tfrac{h}{R} = 4.17$$.")
    a("example 2, together", close(5.291 - 0.835, 4.456) and rounds_to(1e6 * 4.456e-10 * 86400, "38.5") and abs(38.5e-6 * c - 11540) < 5, says="(e) The satellite clock gains 38.5 millionths of a second a day, in which light travels 11.5 kilometres.")

    a("example 3, one tape", _all(((24.54 * 13.37, "328.1"), (sqrt(2) * 0.25, "0.354"), (0.00354 * 328.1, "1.16"), (0.005 * 328.1, "1.64"), (24.54 * 1.0025, "24.60"), (13.37 * 1.0025, "13.40"), (1.0025**2, "1.005006"), (328.10 * 1.005006, "329.74"), (330 - 329.74, "0.26"), (2 * (24.60 + 13.40), "76"), (24.54 / 13.37, "1.8355"))) and 165 * 2 == 330 and close(20.05 / 20, 1.0025) and close(24.54 * 1.0025 / (13.37 * 1.0025), 24.54 / 13.37), says="After the check against a steel tape the area is 329.74 square metres.")

    one = ((9 + 2 / 18, sqrt(83), "9.1111", 1), (3 - 1 / 27, 26 ** (1 / 3), "2.9630", 1), (0.25 - 0.1 / 16, 1 / 4.1, "0.24375", -1), (-0.03, ln(0.97), "-0.03", 1), (0.96, exp(-0.04), "0.96", -1), (0.5 - sqrt(3) / 2 * rad(2), cos(rad(62)), "0.46977", 1))
    a(1, all(rounds_to(line, shown) and (line - true) * sign > 0 and abs(line - true) < 0.001 for line, true, shown, sign in one), says="(a) 9.1111. (b) 2.9630. (c) 0.24375. (d) −0.03. (e) 0.96. (f) 0.46977. The lines of (a), (b), (d) and (f) are too high, and those of (c) and (e) too low.")
    two = ((lambda h: (1 + h) ** 7, 1, 7), (lambda h: (1 + h) ** -3, 1, -3), (lambda h: sqrt(1 - 4 * h), 1, -2), (lambda h: (1 + 2 * h) / (1 - h), 1, 3), (lambda h: exp(3 * h) / sqrt(1 + h), 1, 2.5), (lambda h: ln((1 + h) / (1 - h)), 0, 2), (lambda h: sqrt(9 + h), 3, 1 / 6), (lambda h: (2 + h) ** 5, 32, 80))
    shown = ("1.07214", "0.97059", "0.97980", "1.03030", "1.02534", "0.0200007", "3.001666", "32.80804")
    a(2, all(close(f(0.0), v) and close(_slope(f, 0.0), m, rel=1e-6) and rounds_to(f(0.01), s) for (f, v, m), s in zip(two, shown)) and close(1000 * 0.01, 10) and round(1.01**1000) == 20959 and abs(ln(1.01 / 0.99) - 0.02) < 1e-6, says="(a) 1 + 7h. (b) 1 − 3h. (c) 1 − 2h. (d) 1 + 3h. (e) 1 + 2.5h. (f) 2h. (g) $$3 + \\tfrac{h}{6}$$. (h) 32 + 80h. (i) The term n a was 10, and the rule holds only while n a is small.")
    a(3, close(10 + 2 / 20, 10.1) and close(0.5 * 0.00025 * 4, 0.0005) and 10.0995 <= sqrt(102) <= 10.1 and rounds_to(sqrt(102), "10.099505") and close(0.5 * 3 * 0.04, 0.06) and close(0.5 * 1.26 * 0.04, 0.0252) and 0.5 * 1.2252 * 0.04 <= 0.02451 < 0.5 * 1.2252 * 0.04 + 1e-5 and 1.2 <= exp(0.2) <= 1.2246 and 1.2 + 0.02451 <= 1.2246 and rounds_to(exp(0.2), "1.2214") and close(0.5 * 0.3 * 0.09, 0.0135) and rounds_to(0.3 - sin(0.3), "0.0045") and rounds_to(0.027 / 6, "0.0045") and rounds_to(sqrt(0.002), "0.0447") and rounds_to(1 / 0.9553**2, "1.096") and rounds_to(0.04472 / 1.04472, "0.0428") and rounds_to(0.0447 - ln(1.0447), "0.00097") and rounds_to(-0.0428 - ln(0.9572), "0.00094"), says="(a) Between 10.0995 and 10.1. (b) Between 1.2 and 1.2246. (c) At most 0.0135, against a true 0.0045, because the bend starts at 0. (d) For h up to 0.0447, and for negative h only down to −0.0428.")
    a(4, _all(((pi * 60**2, "11310"), (2 * pi * 60, "376.99"), (376.99 * 0.5, "188.5"), (100 * 0.5 / 60, "0.833"), (100 * 188.5 / 11310, "1.667"), (377**2 / (4 * pi), "11310"), (377 / (2 * pi), "60.0"), (100 * 0.5 / 377, "0.133"), (100 * 30 / 11310, "0.265"), (1 / 0.0025, "400"), (0.00002 / 0.0025**2, "3.2"), (exp(-2.8), "0.0608"), (0.175 * 0.0608, "0.0106"), (exp(-2.625), "0.0724"), (exp(-2.975), "0.0510"), (log2(1e6), "19.93"), (0.10 / 0.693, "0.14"), (log2(1.1e6), "20.07"), (log2(0.9e6), "19.78"), (sqrt(2500), "50"), (30 * 0.01, "0.3"), (100 * 30 / 2500, "1.2"), (100 * 0.3 / 50, "0.6"))) and close(0.35 * 0.5, 0.175) and 2**19 + 1 == 524289 and 2**20 == 1048576 and 1.1e6 > 2**20 and round(188 / 30) == 6, says="(a) 11,310 ± 188 cm², doubled. (b) 11,310 ± 30 cm², doubled, from a doubt that was six times smaller. (c) 400 ± 3.2 Hz, unchanged. (d) 0.061 ± 0.011, with the true ends 0.051 and 0.072. (e) 19.93 ± 0.14 bits. (f) 50 ± 0.3 m, halved.")
    a(5, _all(((0.5 + 0.0349 * 0.8660, "0.5302"), (rad(2), "0.0349"), (sin(rad(32)), "0.5299"), (sqrt(2) * 0.01, "0.014"), (100 * 1.8 / 150, "1.2"), (1.02**3, "1.0612"), (sin(rad(86)), "0.99756"), (100 * (1 - sin(rad(86))), "0.24"), (0.5 * 4 * 0.0349**2, "0.0024"), (1 / 0.75, "1.33"), (1 / 0.25, "4"))) and close(1.2 + 0.6, 1.8) and close(121.2 + 30.6, 151.8) and close(118.8 + 29.4, 148.2) and close(7.53 - 7.02, 0.51) and close(7.51 - 7.04, 0.47) and close(2 - 1.33, 0.67), says="(a) The step must be in radians: 0.5302. (b) The doubts add: 0.49 ± 0.02 at the worst. (c) 150 ± 1.8 cm, which is 1.2 per cent. (d) 6 per cent. (e) Up to 0.24 per cent shorter and never longer. (f) Between 1.33 and 4.")

    speed = lambda v: 3.6 * sqrt(2 * v[0] * 9.81 * v[1])
    kmh = speed([0.70, 30])
    rel = lambda du, dd: 0.5 * sqrt((100 * du / 0.70) ** 2 + (100 * dd / 30) ** 2)
    a(6, _all(((kmh, "73.07"), (100 * 0.5 / 30, "1.67"), (100 * 0.05 / 0.70, "7.14"), (0.5 * (1.67 + 7.14) / 100 * kmh, "3.22"), (rel(0.05, 0.5) / 100 * kmh, "2.68"), (kmh - 3.22, "69.85"), ((kmh - 70) / 2.68, "1.15"), (rel(0.02, 0.5) / 100 * kmh, "1.21"))) and round(100 * 7.14**2 / (7.14**2 + 1.67**2)) == 95 and abs(rel(0.05, 0.05) / 100 * kmh - 2.68) < 0.08 and rounds_to(_line99(speed, [0.70, 30], [0.05, 0.5])[0], "3.22"), says="(a) 1.67 and 7.14 per cent, both with the weight ½. (b) 3.22 kilometres an hour at the worst and 2.68 typically. (c) No longer with certainty: the worst case reaches down to 69.85. (d) The grip owns 95 per cent of the budget. The laser changes nothing, and a test skid would bring the doubt to 1.21. (e) The speed that was not lost in the skid, which makes the true speed higher.")
    cell = ((0, 2.50), (10, 3.00), (20, 3.20), (40, 3.26), (60, 3.29), (80, 3.32), (90, 3.34), (100, 3.45))
    slopes = [1000 * (v2 - v1) / (q2 - q1) for (q1, v1), (q2, v2) in zip(cell, cell[1:])]
    a(7, all(close(s, t, rel=1e-6) for s, t in zip(slopes, (50, 20, 3, 1.5, 1.5, 2, 11))) and all(rounds_to(10 / s, t) for s, t in zip(slopes, ("0.2", "0.5", "3.3", "6.7", "6.7", "5", "0.9"))) and round(60 - 6.7) == 53 and round(60 + 6.7) == 67 and close(3.29 - 0.03, 3.26), says="(a) 50, 20, 3, 1.5, 1.5, 2 and 11 thousandths of a volt for each per cent. (b) 0.2, 0.5, 3.3, 6.7, 6.7, 5 and 0.9 per cent of charge. (c) Between 53 and 67 per cent. (d) It shows 40 per cent. (e) At full charge and near empty, where the curve is steep. Counting alone adds up the error of the current sensor without limit.")
    loss = lambda t: 0.035 * (t - 25) ** 2
    a(8, close(_slope(loss, 25.0), 0, abs_=1e-9) and close(-_slope(loss, 5.0), 1.4, rel=1e-6) and close(loss(20), 0.875) and close(loss(30), 0.875) and rounds_to(0.875 * 0.0864, "0.076") and close(loss(5), 14) and close(1.4 * 5, 7) and rounds_to(loss(10), "7.9") and rounds_to(loss(0), "21.9") and close(19 / 2 * 5, 47.5) and rounds_to(47.5 * 0.0864, "4.1") and round(47.5 / 0.875) == 54 and close(86400 / 1e6, 0.0864), says="(a) 0 at 25 °C and 1.4 parts in a million for each degree at 5 °C. (b) The rule says no error. The truth is a loss between 0 and 0.875 parts in a million, at most 0.076 seconds a day. (c) 14 ± 7 by the rule, and between 7.9 and 21.9 in truth. (d) Because a worn watch lives near that temperature, and the error is then of the second order. Its sign is always the same, so a small offset the other way balances it. (e) ± 47.5 parts in a million, or ± 4.1 seconds a day, 54 times the worst error of the watch.")
    run_a, run_b = [76.1, 76.9, 76.4, 77.2, 76.4], [76.6, 77.5, 76.9, 77.9, 77.1]
    (ma, sa), (mb, sb) = _scatter99(run_a), _scatter99(run_b)
    md, sd = _scatter99([y - x for x, y in zip(run_a, run_b)])
    a(9, _all(((ma, "76.6"), (sa, "0.395"), (mb, "77.2"), (sb, "0.456"), (sa / sqrt(5), "0.177"), (sb / sqrt(5), "0.204"), (sqrt(0.177**2 + 0.204**2), "0.270"), (0.6 / 0.270, "2.2"), (md, "0.6"), (sd, "0.089"), (sd / sqrt(5), "0.040"), (0.6 / 0.040, "15"), (sqrt(0.4**2 + 0.5**2), "0.64"))) and round(15 / 2.2) == 7, says="(a) 76.6 with a scatter of 0.395, and 77.2 with 0.456. The reader used the scatter of single runs. (b) 0.177 and 0.204, together 0.270, so 2.2 doubts. (c) The differences have the mean 0.6 and the scatter 0.089, the doubt of their mean is 0.040, so 15 doubts. (d) The two columns share the luck of the random start, which cancels in each pair. The paired calculation is right. (e) Single runs or mean, how many runs, and paired or not.")
    x, y = 11.1556, 11.1264
    cond = lambda f, at: abs(at * _slope(f, at, h=at * 1e-9) / f(at))
    a(10, _all(((x - y, "0.0292"), (x / (x - y), "382"), (y / (x - y), "381"), (100 * (11.2 - x) / x, "0.398"), (100 * (y - 11.1) / y, "0.237"), (382 * 0.398 + 381 * 0.237, "242"), (100 * (0.1 - 0.0292) / 0.0292, "242"), (1 / ln(1.0000001) / 1e7, "1"), (1.5707 / (sin(1.5707) * cos(1.5707)) / 100, "163"), (1e-10 / ((1 + 1e-10) * math.log1p(1e-10)), "1"))) and close(cond(sqrt, 3.0), 0.5, rel=1e-5) and close(cond(lambda v: v**10, 3.0), 10, rel=1e-5) and close(cond(exp, 50.0), 50, rel=1e-5) and 1e-7 < 1.1e-16 / 1e-10 < 1e-5 and 1e-11 < 0.5 * 1e-10 < 1e-10, says="(a) $$\\tfrac{x}{x - y}$$ and $$\\tfrac{y}{x - y}$$, here 382 and 381. (b) 0.398 and 0.237 per cent, which become 242 per cent, exactly what the machine shows. (c) ½, 10, 50, 10⁷ and 16,300. The first three are harmless. (d) Six digits, against ten for the line. (e) About 1. The problem is well conditioned, and the loss comes from forming 1 + h on the way.")
    a(11, _all((((24284.0 + 25277.2) / 2 - 24765.7, "14.9"), (0.5 * 8267 / 0.05**2 * 0.003**2, "14.9"), ((41020 + 57106) / 2 - 45646, "3417"), (0.5 * 8267 / 0.004**2 * 0.003**2, "2325"), (100 / 7.5, "13.3"), (0.5 * 200 / 7.5**3 * 2.5**2, "1.48"), (15 - 100 / 7.5, "1.67"), ((9.5**2 + 10.5**2) / 2 / 50, "2.005"))) and close((100 / 5 + 100 / 10) / 2, 15) and close(10**2 / 50, 2) and close(_second(age, 0.05, h=1e-4), 8267 / 0.05**2, rel=1e-4) and close(0.5 * (2 / 50) * 0.5**2, 0.005), says="(a) The average lies $$\\tfrac12 f''(a)\\,u^2$$ above f(a). The first-order terms cancel. (b) 14.9 years for B, as predicted. For C the truth is 3,417 against a predicted 2,325, because the step reaches most of the way to the wall. (c) 15 seconds against 13.3, with a predicted difference of 1.48 and a true one of 1.67. (d) 2.005 against 2.000 watts, and the estimate is exact for a function of the second degree. (e) The scatter is reduced and the shift is not. Average the shares first for the age. Average the squares for the heat.")
    sens = lambda v: v / (1 + v) ** 2
    ohm = 10000 * exp(3950 * (1 / 277.15 - 1 / 298.15))
    steps = lambda r0: sens(ohm / r0) * 3950 / 277.15**2 * 1024
    a(12, close(sens(1), 0.25) and all(sens(v) < 0.25 for v in (0.2, 0.5, 0.9, 1.1, 2, 10)) and round(100 * sens(2) / 0.25) == 89 and close(sens(0.5), sens(2)) and round(100 * sens(10) / 0.25) == 33 and rounds_to(ohm / 10, "2729") and rounds_to(-100 * 3950 / 277.15**2, "-5.14") and close(_slope(lambda t: ln(10000 * exp(3950 * (1 / t - 1 / 298.15))), 277.15), -3950 / 277.15**2, rel=1e-5) and _all(((ohm / 27000, "1.011"), (sens(ohm / 27000), "0.2500"), (steps(27000), "13.2"), (ohm / 10000, "2.729"), (sens(ohm / 10000), "0.1963"), (steps(10000), "10.3"), (ohm / 1000, "27.29"), (sens(ohm / 1000), "0.0341"), (steps(1000), "1.8"))), says="(a) As shown, from $$V = \\tfrac{V_s}{1 + x}$$ and $$dx = x\\,\\tfrac{dR}{R}$$. (b) x = 1, where S = ¼. (c) 89 per cent and 33 per cent. The top is broad, so R₀ need not be exact. (d) 27,290 ohms and −5.14 per cent for each kelvin. (e) 13.2, 10.3 and 1.8 steps. The first two reach a tenth of a degree, and the third does not.")
    a(13, close(sqrt(100) * 0.05, 0.5) and close(100 * 0.005, 0.5) and close(sqrt(10000) * 0.05, 5) and close(10000 * 0.005, 50) and close((0.05 / 0.005) ** 2, 100) and _all(((100 * 0.5 / 75, "0.67"), (100 * 5 / 7500, "0.067"), (1000 / 1325, "0.7547"), (0.05 / sqrt(1325), "0.0014"), (sqrt(0.21**2 + 0.11**2), "0.24"))) and abs((0.05 / (0.05 / sqrt(1325))) ** 2 - 1325) < 1e-6 and close((0.3 / 0.05) ** 2, 36) and round(1000 / 0.755) in (1324, 1325), says="(a) 0.5 and 0.5 metres after 100 steps, 5 and 50 metres after 10,000. The repeating error adds in full. (b) After $$(u/b)^2$$ steps, here 100. (c) 0.67 and 0.067 per cent for the scatter, 0.67 per cent always for the repeating error. (d) To 0.0014 metres. The calibration overtakes the scatter after about 1,300 steps, the length of the calibration itself. (e) After 36 days. The steady error, because it can be measured and removed. (f) The statistical part shrinks with more data and the systematic part does not, and in combinations the systematic parts may share a cause.")

    w = (0.8, -0.5, 0.3, -0.9, 0.6, -0.4)
    px = (0.9, 0.1, 0.8, 0.2, 0.7, 0.1)
    moved = [p - 0.1 * (1 if wi > 0 else -1) for wi, p in zip(w, px)]
    dot = lambda p: sum(wi * v for wi, v in zip(w, p))
    a("paper, six pixels", close(dot(px), 1.11) and close(dot(moved), 0.76) and all(close(m, t) for m, t in zip(moved, (0.8, 0.2, 0.7, 0.3, 0.6, 0.2))) and close(sum(abs(v) for v in w), 3.5) and rounds_to(3.5 / 6, "0.583") and rounds_to(0.1 * 0.583 * 6, "0.35") and close(sum(v * v for v in w), 2.31) and rounds_to(0.1 * sqrt(2.31), "0.152") and rounds_to(0.35 / 0.152, "2.3"), says=r"$$\epsilon m n = 0.1 \cdot 0.583 \cdot 6 = 0.35$$")
    a("paper, n against the root of n", 28 * 28 == 784 and 224 * 224 * 3 == 150528 and round(sqrt(150528)) == 388 and round(0.007 * 150528) == 1054 and rounds_to(1 / 255, "0.0039") and round(0.25 * 255) == 64, says=r"$$0.007 \cdot 150{,}528 = 1{,}054$$")
    a("paper, one unit", _all(((sigma(4), "0.982"), (0.25 * 0.051 * 784, "10.0"), (sigma(-6), "0.0025"), (0.25 * 0.051 * 28, "0.36"), (sigma(4 - 0.36), "0.974"), (sigma(4 + 0.36), "0.987"), (soft(-4), "0.0181"), (-sigma(-4), "-0.0180"), (0.0180 * 10, "0.18"), (soft(6), "6.0025"), (6.0025 - 0.0181, "5.98"), (5.98 / 0.18, "33"))) and close(_slope(lambda z: soft(-z), 4.0), -sigma(-4), rel=1e-6) and _second(soft, 1.0) > 0, says=r"$$\epsilon m n = 0.25 \cdot 0.051 \cdot 784 = 10.0$$")

    ten = lambda v: sum(v)
    cases = (
        (ring, [7.52, 7.03], [0.01, 0.01], ("0.606", "0.429", "-0.582", "0.632", "0.430")),
        (fuel, [41.3, 612], [0.5, 6], ("0.148", "0.105", "-0.146", "0.149", "0.105")),
        (lambda v: age(v[0]), [0.670], [0.003], ("37.0", "37.0", "-36.9", "37.1", "37.0")),
        (lambda v: age(v[0]), [0.004], [0.003], ("6200", "6200", "-4626", "11460", "8739")),
        (ten, [1.0] * 10, [0.1] * 10, ("1.000", "0.316", "-1.000", "1.000", "0.316")),
    )
    a("code, the line against the corners", all(_all(zip(_line99(f, at, du) + _corners99(f, at, du), shown)) for f, at, du, shown in cases) and 2**10 == 1024, says="age C        6,200    6,200    -4,626   11,460    8,739")
    hall = [24.54, 13.37]
    shared = lambda f: (f([v * 0.9975 for v in hall]) - f(hall), f([v * 1.0025 for v in hall]) - f(hall))
    area = lambda v: v[0] * v[1]
    skirt = lambda v: 2 * (v[0] + v[1])
    shape = lambda v: v[0] / v[1]
    doubts = [v * 0.0025 for v in hall]
    a("code, one shared error", _all(((area(hall), "328.1"), (_line99(area, hall, doubts)[1], "1.160"), (shared(area)[0], "-1.638"), (shared(area)[1], "1.643"), (skirt(hall), "75.8"), (_line99(skirt, hall, doubts)[1], "0.140"), (shared(skirt)[0], "-0.190"), (shared(skirt)[1], "0.190"), (shape(hall), "1.835"), (_line99(shape, hall, doubts)[1], "0.006"))) and all(abs(v) < 1e-12 for v in shared(shape)), says="area        328.1     1.160          -1.638    1.643")


# ----- 9.10 the second derivative -----


def _diffs910(row):
    """The gains from each number of a row to the next."""
    return [b - a for a, b in zip(row, row[1:])]


def _second910(row):
    """The second differences of a row."""
    return _diffs910(_diffs910(row))


def _signs910(f, x):
    """The signs of the slope and of the second derivative of f at x."""
    return (1 if _slope(f, x) > 0 else -1, 1 if _second(f, x) > 0 else -1)


def _curv910(f, x):
    """The curvature of the graph of f at x."""
    return abs(_second(f, x)) / (1 + _slope(f, x) ** 2) ** 1.5


def _descend910(slope, w, rate, n):
    """The places after each of n steps against the slope, from w, with the learning rate."""
    path = []
    for _ in range(n):
        w = w - rate * slope(w)
        path.append(w)
    return path


@page(S + "the-second-derivative/")
def _(a):
    sin, cos, tan, exp, ln, sqrt, pi = math.sin, math.cos, math.tan, math.exp, math.log, math.sqrt, math.pi
    tanh, cosh, sinh, deg = math.tanh, math.cosh, math.sinh, math.degrees
    flips = lambda f, x, d=0.05: _second(f, x - d) * _second(f, x + d) < 0  # the bend changes at x

    share = [4, 10, 19, 31, 42, 50, 55]
    gain = _diffs910(share)
    a("opening, the counts", gain == [6, 9, 12, 11, 8, 5] and _second910(share) == [3, 3, -1, -3, -3], says="the change of the gain from week to week: +3, +3, −1, −3, −3")
    rows = ((3, 39, 12, "3.25", "6.25"), (4, 28, 11, "2.55", "6.55"), (5, 20, 8, "2.50", "7.50"), (6, 15, 5, "3.00", "9.00"))
    a("opening, the reports", all(70 - share[w] == miss and gain[w - 1] == g and rounds_to(miss / g, togo) and rounds_to(w + miss / g, end) for w, miss, g, togo, end in rows), says="| 4 | 28 | 11 | 2.55 | 6.55 |")
    a("opening, the nurse", 5 - 3 == 2 and 55 + 2 == 57 and 5 - 3 - 3 < 0, says="The share would stop at 57.")

    cubic = lambda x: x**3 - 6 * x**2 + 9 * x
    a("step 1, the table", all(close(_second(cubic, x), 6 * x - 12, rel=1e-4) for x in (0.0, 1.0, 3.0)) and close(_second(lambda x: x**5, 2.0), 5 * 4 * 8, rel=1e-4) and close(_second(lambda x: exp(-0.5 * x), 1.0), 0.25 * exp(-0.5), rel=1e-4) and close(_second(ln, 2.0), -0.25, rel=1e-4) and close(_second(lambda t: sin(3 * t), 0.4), -9 * sin(1.2), rel=1e-4), says=r"| $$x^3 - 6x^2 + 9x$$ | $$3x^2 - 12x + 9$$ | $$6x - 12$$ |")
    station_a = lambda p: 900 + 16 * p + 0.06 * p * p
    station_b = lambda p: 3600 + 22 * p + 0.02 * p * p
    a("step 1, the stations", close(_second(station_a, 200.0, h=1), 0.12, rel=1e-6) and close(_second(station_b, 400.0, h=1), 0.04, rel=1e-6) and close(0.12 / 0.04, 3) and 60**2 == 3600, says="the next one gets 12 cents dearer.")

    a("step 2, the size of a rate", _signs910(lambda x: (x - 5) ** 2, 2.0) == (-1, 1) and all((_slope(lambda x, g=g: _slope(g, x, 1e-4) ** 2, 0.7, 1e-3) > 0) == (_signs910(g, 0.7)[0] == _signs910(g, 0.7)[1]) for g in (exp, sqrt, cos, lambda x: exp(-x))), says="| − | + | falls, slower and slower | |")

    bond = lambda r: 1000 / (1 + r) ** 10
    p2 = 110000 / 1.03**12
    a("step 3, the bond", rounds_to(p2, "77152") and close(_second(bond, 0.03, h=1e-4), p2, rel=1e-4) and rounds_to(-_slope(bond, 0.03) * 0.01, "72.24") and rounds_to(bond(0.03) - bond(0.04), "68.53") and rounds_to(bond(0.02) - bond(0.03), "76.25"), says="The truth was a loss of 68.53 and a gain of 76.25.")
    a("step 3, half the bend", rounds_to(0.5 * p2 * 0.01**2, "3.86") and rounds_to(72.24 - 68.53, "3.71") and rounds_to(76.25 - 72.24, "4.01") and rounds_to(bond(0.02) - (bond(0.03) - _slope(bond, 0.03) * 0.01), "4.01") and rounds_to(bond(0.04) - (bond(0.03) + _slope(bond, 0.03) * 0.01), "3.71"), says="The true differences are 3.71 and 4.01.")
    wheat = lambda w: 2.4 * w - 0.2 * w * w
    a("step 3, the rain", close(wheat(4), 6.4) and close(wheat(2), 4.0) and close(wheat(6), 7.2) and close((wheat(2) + wheat(6)) / 2, 5.6) and close(0.8 / 6.4, 1 / 8) and close(0.5 * 0.4 * 2**2, 0.8) and close(_second(wheat, 4.0), -0.4, rel=1e-4), says="The second harvests 4.0 and 7.2 in turn, on average 5.6.")
    a("step 3, two means", close(0.5 * (ln(6) + ln(24)), ln(12)) and rounds_to(ln(12), "2.485") and rounds_to(ln(15), "2.708"), says=r"\ln \tfrac{6 + 24}{2} &= \ln 15 = 2.708")

    s = lambda t: 1 / (1 + exp(-t))
    a("step 4, the sigmoid", all(close(_second(s, t), s(t) * (1 - s(t)) * (1 - 2 * s(t)), rel=1e-4) for t in (-2.0, 0.7, 1.5)) and flips(s, 0.0) and close(s(0), 0.5), says="a sigmoid turns over exactly at half of its final height.")
    later = [55, 58, 60, 61, 62]
    a("step 4, what came later", _diffs910(later) == [3, 2, 1, 1] and (19 + 31) / 2 == 25 and 55 + 4 * 5 == 75, says="The straight line from week 6 had promised 75, the nurse 57, and the rule of the half 50.")
    a("step 4, an inflection", close(cubic(2), 2) and close(_slope(cubic, 2.0), -3, rel=1e-6) and flips(cubic, 2.0) and 3 * 4 - 24 + 9 == -3, says=r"$$3 \cdot 4 - 24 + 9 = -3$$")
    cbrt = lambda x: math.copysign(abs(x) ** (1 / 3), x)
    a("step 4, two traps", not flips(lambda x: x**4, 0.0) and flips(cbrt, 0.0) and close(_second(cbrt, 1.0), -2 / 9, rel=1e-4) and _second(cbrt, -1.0) > 0, says=r"$$f''(x) = -\tfrac29 x^{-5/3}$$")

    pos = lambda t: 500 * ((t / 25) ** 3 - (t / 25) ** 4 / 2)
    speed = lambda t: 20 * (3 * (t / 25) ** 2 - 2 * (t / 25) ** 3)
    acc = lambda t: 4.8 * (t / 25) * (1 - t / 25)
    a("step 5, the train", all(close(_slope(pos, t), speed(t), rel=1e-6) and close(_slope(speed, t), acc(t), rel=1e-6) for t in (3.0, 11.0, 20.0)) and close(acc(12.5), 1.2) and close(70 * 1.2, 84) and rounds_to(84 / 9.8, "8.6") and pos(25) == 250, says="is then pushed forward with 70 · 1.2 = 84 newtons")
    a("step 5, the jerk", close(4.8 / 25, 0.192) and close(_slope(acc, 0.0), 0.192, rel=1e-6) and rounds_to(0.192, "0.19"), says=r"= 0.192\,(1 - 2u)$$")

    a("step 6, week 4", close((31 + 50) / 2, 40.5) and close(42 - 40.5, 1.5) and _second910([31, 42, 50]) == [-3], says="the middle of 31 and 50 is 40.5")
    cubes = [n**3 for n in range(6)]
    a("step 6, constant differences", _diffs910(cubes) == [1, 7, 19, 37, 61] and _second910(cubes) == [6, 12, 18, 24] and _diffs910(_second910(cubes)) == [6, 6, 6], says="the second are 6, 12, 18, 24 and the third are 6, 6, 6")
    squares = [400, 441, 484, 592, 576, 625, 676]
    a("step 6, the wrong entry", _diffs910(squares) == [41, 43, 108, -16, 49, 51] and _second910(squares) == [2, 65, -124, 65, 2] and [v - 2 for v in (65, -124, 65)] == [63, -126, 63] and 592 - 63 == 529 == 23**2, says="it should be 592 − 63 = 529")
    a("step 6, noise", 4 * 3 / 1**2 == 12 > 9.81 and close(4 * 3 / 10**2, 0.12) and 4 * 0.5 == 2 < 3, says="and each second difference by up to 2")

    a("step 7, the root of 29", close(5.4 - 0.5 * 0.002 * 16, 5.384) and rounds_to(sqrt(29), "5.38516") and rounds_to(5.4 - sqrt(29), "0.0148") and rounds_to(sqrt(29) - 5.384, "0.0012") and (sqrt(29) - 5.384) < 0.1 * (5.4 - sqrt(29)), says="The line misses by 0.0148 and the parabola by 0.0012, less than a tenth of that.")
    reach = lambda t, bend: sqrt(2 * t / bend)
    a("step 7, how far to trust", rounds_to(reach(10, 0.12), "12.9") and rounds_to(reach(10, 0.04), "22.4") and close(reach(10, 0.04) / reach(10, 0.12), sqrt(3)) and close(0.5 * 0.12 * 100**2, 600) and close(station_a(300) - station_a(200) - 100 * 40, 600), says=r"$$\sqrt{\tfrac{20}{0.12}} = 12.9$$")
    d1, d2 = (lambda x: 1 - 1 / x**2), (lambda x: 2 / x**3)
    x1 = 0.8 - d1(0.8) / d2(0.8)
    x2 = x1 - d1(x1) / d2(x1)
    a("step 7, the bottom", close(d1(0.8), -0.5625) and close(d2(0.8), 3.90625) and close(x1, 0.944) and rounds_to(x2, "0.9954") and rounds_to(x2 - d1(x2) / d2(x2), "0.99997"), says="Do it again from there and you get 0.9954, and a third time 0.99997.")

    sales = lambda t: 40 + 9.5 * t + 0.5 * t * t
    a("step 8, two scales", abs(_second(lambda t: ln(1.1**t), 3.0)) < 1e-6 and _second(lambda t: 1.1**t, 3.0) > 0 and all(_second(lambda t: ln(sales(t)), t) < 0 < _second(sales, t) for t in (1.0, 5.0, 10.0)) and close(_second(lambda t: ln(sales(t)), 4.0), 1 / sales(4) - (13.5 / sales(4)) ** 2, rel=1e-3), says="Before you say \"it is accelerating\", say on which scale.")
    a("step 8, curvature and bend", rounds_to(100 * (1.01**1.5 - 1), "1.5") and rounds_to(2**1.5, "2.8"), says="For a slope of 0.1 they differ by 1.5 per cent, and for a slope of 1 by a factor of 2.8.")

    f, w, p, q = exp, 0.3, 0.2, 1.7
    c = w * p + (1 - w) * q
    a("derivation, chord and tangent", w * f(p) + (1 - w) * f(q) > f(c) and all(f(x) >= f(c) + f(c) * (x - c) for x in (-1, 0, 1, 2, 3)) and abs(w * (p - c) + (1 - w) * (q - c)) < 1e-12, says=r"$$w\,f(p) + (1 - w)\,f(q) \ge f(c)$$")
    outer, inner = (lambda u: u**3), (lambda x: sin(x) + 2)
    x = 0.6
    a("derivation, a chain", close(_second(lambda x: outer(inner(x)), x), 6 * inner(x) * cos(x) ** 2 + 3 * inner(x) ** 2 * -sin(x), rel=1e-4), says=r"\frac{dy}{du}\,\frac{d^2u}{dx^2}$$")
    turn = lambda f, x, h: (math.atan(_slope(f, x + h)) - math.atan(_slope(f, x - h))) / sqrt((2 * h) ** 2 + (f(x + h) - f(x - h)) ** 2)
    a("derivation, curvature", all(close(abs(turn(g, x, 1e-3)), _curv910(g, x), rel=1e-3) for g in (exp, lambda x: x * x) for x in (0.3, 1.0)), says=r"$$\frac{d\theta}{ds} = \frac{y''}{\bigl(1 + (y')^2\bigr)^{3/2}}$$")

    level = lambda t: 20 * t / (t * t + 4)
    level2 = lambda t: 40 * t * (t * t - 12) / (t * t + 4) ** 3
    ti = sqrt(12)
    a("example 1, the second derivative", all(close(_second(level, t), level2(t), rel=1e-3) for t in (0.5, 1.0, 2.0, 5.0)) and close(level2(1), -3.52) and close(level2(2), -1.25), says=r"$$C''(t) = \frac{40\,t\,(t^2 - 12)}{(t^2 + 4)^3}$$")
    end = ti + (level(ti) - 3) / 0.625
    a("example 1, the fastest fall", rounds_to(ti, "3.464") and round(60 * (ti - 3)) == 28 and rounds_to(level(ti), "4.330") and close(_slope(level, ti), -0.625, rel=1e-6) and flips(level, ti) and rounds_to(end, "5.59") and rounds_to(1.330 / 0.625, "2.13") and level(6) == 3 and round(60 * (6 - end)) == 24, says="The level falls fastest after 3 hours and 28 minutes")
    lo, hi = (40 - sqrt(304)) / 18, (40 + sqrt(304)) / 18
    a("example 1, around the peak", close(level(lo), 4.5) and close(level(hi), 4.5) and rounds_to(sqrt(304), "17.436") and rounds_to(lo, "1.25") and rounds_to(hi, "3.19") and rounds_to(hi - lo, "1.94") and rounds_to(sqrt(0.8), "0.894") and rounds_to(2 * sqrt(0.8), "1.79") and rounds_to(100 * (1 - 2 * sqrt(0.8) / (hi - lo)), "8"), says="The parabola says: above 4.5 from 1.11 to 2.89 hours, for 1.79 hours.")

    height = [0.0, 3.3, 13.0, 28.9, 50.7, 73.4, 92.8, 109.1, 122.5, 133.2]
    gains = [round(v, 1) for v in _diffs910(height)]
    change = [round(v, 1) for v in _diffs910(gains)]
    a("example 2a, the table", gains == [3.3, 9.7, 15.9, 21.8, 22.7, 19.4, 16.3, 13.4, 10.7] and change == [6.4, 6.2, 5.9, 0.9, -3.3, -3.1, -2.9, -2.7] and [round(4 * v, 1) for v in change] == [25.6, 24.8, 23.6, 3.6, -13.2, -12.4, -11.6, -10.8] and [round(2 * v, 1) for v in gains][-1] == 21.4, says="| 2.5 | 22.7 | 45.4 | −3.3 | −13.2 |")
    a("example 2b, the drag", rounds_to((45.4 + 38.8) / 2, "42.1") and rounds_to((26.8 + 21.4) / 2, "24.1") and rounds_to((42.1 / 24.1) ** 2, "3.05") and rounds_to(3.4 / 1.0, "3.4") and rounds_to(13.2 - 9.8, "3.4") and rounds_to(10.8 - 9.8, "1.0"), says="The square of their ratio is 3.05, and the drag has fallen by a factor of 3.4.")
    h = 24.1 / 10.8
    a("example 2c, the top", rounds_to(133.2 - 109.1, "24.1") and rounds_to(h, "2.23") and rounds_to(4 + h, "6.23") and rounds_to(122.5 + 24.1 * h - 5.4 * h * h, "149.4") and rounds_to(24.1 * 2.23, "53.74") and rounds_to(5.4 * 2.23**2, "26.85"), says="The top comes at 4.0 + 2.23 = 6.23 seconds.")
    bad = height[:6] + [96.8] + height[7:]
    bad2 = [round(v, 1) for v in _second910(bad)]
    a("example 2d, one bad reading", bad2[4:7] == [0.7, -11.1, 1.1] and [round(4 * v, 1) for v in bad2[4:7]] == [2.8, -44.4, 4.4] and [round(u - v, 1) for u, v in zip(bad2[4:7], change[4:7])] == [4.0, -8.0, 4.0], says="| 3.0 | −11.1 | −44.4 | −12.4 |")
    a("example 2e, how good", close(4 * 0.05 / 0.25, 0.8) and close(4 * 0.5 / 0.05**2, 800) and close(4 * 0.5 / 0.25, 8) and close(2 * 0.05 / 0.5, 0.2), says=r"$$\frac{4 \cdot 0.5}{0.05^2} = \frac{2}{0.0025} = 800$$")

    circle = lambda x: 50 - sqrt(2500 - x * x)
    a("example 3, the blow", rounds_to(7 * 3.6, "25") and rounds_to(circle(5), "0.2506") and close(25 / 100, 0.25) and close(49 * 0.02, 0.98) and rounds_to(deg(math.atan(0.98 / 9.8)), "5.7"), says=r"$$a = v^2\,y'' = 49 \cdot 0.02 = 0.98$$")
    trans = lambda x: x**3 / 6000
    a("example 3, the transition", rounds_to(trans(20), "1.33") and close(_slope(trans, 20.0), 0.2, rel=1e-6) and close(_second(trans, 20.0), 0.02, rel=1e-4) and rounds_to(20 / 7, "2.86") and rounds_to(0.98 / 2.86, "0.34"), says=r"$$\frac{0.98}{2.86} = 0.34$$")
    kap = 0.02 / 1.04**1.5
    a("example 3, bend and curvature", rounds_to(1.04**1.5, "1.0606") and rounds_to(kap, "0.01886") and rounds_to(1 / kap, "53.0") and rounds_to(100 * (1 - kap / 0.02), "6") and rounds_to(49 * (0.02 - kap), "0.06") and 100 / 2000 == 0.05 and 1.0025**1.5 - 1 < 0.005, says="The radius there is 53.0 metres and not 50.")

    seconds = ((lambda x: 5 * x**4 - 3 * x**2 + 8, lambda x: 60 * x**2 - 6), (lambda x: 1 / x, lambda x: 2 / x**3), (sqrt, lambda x: -0.25 * x**-1.5), (lambda x: exp(-3 * x), lambda x: 9 * exp(-3 * x)), (lambda x: sin(2 * x), lambda x: -4 * sin(2 * x)), (lambda x: x * exp(x), lambda x: (x + 2) * exp(x)), (lambda x: (3 * x + 1) ** 5, lambda x: 180 * (3 * x + 1) ** 3), (lambda x: 1 / (1 + x * x), lambda x: (6 * x * x - 2) / (1 + x * x) ** 3))
    a(1, all(close(_second(f, x, h=1e-3), g(x), rel=1e-3) for f, g in seconds for x in (0.4, 1.3)) and close(-0.25 * 4**-1.5, -0.03125), says="(a) $$60x^2 - 6$$. (b) $$\\tfrac{2}{x^3}$$. (c) $$-\\tfrac14 x^{-3/2}$$, which is −0.03125 at 4. (d) $$9e^{-3t}$$. (e) $$-4\\sin 2t$$. (f) $$(x + 2)\\,e^x$$. (g) $$180\\,(3x + 1)^3$$. (h) $$\\tfrac{6x^2 - 2}{(1 + x^2)^3}$$.")
    a(2, _second910([80, 74, 69, 65, 62]) == [1, 1, 1] and _diffs910([-18, -15, -11, -6]) == [3, 4, 5] and _diffs910([100, 97, 92]) == [-3, -5], says="(a) +, −. (b) −, −. (c) −, +. (d) −, +. (e) +, +. (f) +, −.")
    fa = lambda x: x**4 - 4 * x**3
    fb = lambda x: x * exp(-x)
    fd = lambda x: math.copysign(abs(x) ** (5 / 3), x)
    a(3, flips(fa, 0.0) and flips(fa, 2.0) and fa(2) == -16 and close(_slope(fa, 2.0), -16, rel=1e-6) and rounds_to(4 * 1.9**3 - 12 * 1.9**2, "-15.88") and rounds_to(4 * 2.1**3 - 12 * 2.1**2, "-15.88") and flips(fb, 2.0) and rounds_to(fb(2), "0.271") and not flips(lambda x: x**4 + x, 0.0) and flips(fd, 0.0) and _second(lambda x: 1 / x, -1.0) < 0 < _second(lambda x: 1 / x, 1.0), says="(a) Convex below 0 and above 2, concave between; inflections at (0, 0) and (2, −16). (b) Concave below 2, convex above; inflection at (2, 0.271). (c) Convex, no inflection. (d) Concave below 0, convex above; inflection at (0, 0). (e) Concave below 0, convex above, no inflection.")
    st = lambda t: t**3 - 9 * t * t + 24 * t
    vt = lambda t: 3 * (t - 2) * (t - 4)
    a(4, all(close(_slope(st, t), vt(t), rel=1e-5) for t in (0.5, 3.0, 4.5)) and st(2) == 20 and st(4) == 16 and st(5) == 20 and vt(3) == -3 and 20 + 4 + 4 == 28 and rounds_to(vt(0.1), "22.23") and [(1 if vt(t) > 0 else -1) == (1 if 6 * t - 18 > 0 else -1) for t in (1, 2.5, 3.5, 4.5)] == [False, True, False, True], says="(a) $$v = 3(t - 2)(t - 4)$$, a = 6t − 18. (b) At 2 s at 20 m, and at 4 s at 16 m. (c) Faster from 2 to 3 and from 4 to 5 seconds, slower from 0 to 2 and from 3 to 4. (d) At 3 s, with 3 m/s. (e) 20 m from the start, after a way of 28 m.")
    a(5, not flips(lambda x: x**6, 0.0) and close(_second(lambda x: x * x * sin(x), 1.2), 2 * sin(1.2) + 4.8 * cos(1.2) - 1.44 * sin(1.2), rel=1e-3) and close(_second(lambda t: cos(5 * t), 0.3), -25 * cos(1.5), rel=1e-3) and 3 - 4 == -1, says="(a) No inflection, the sign does not change. (b) True only for forward motion. (c) $$2\\sin x + 4x\\cos x - x^2\\sin x$$. (d) $$-25\\cos 5t$$. (e) −1 degree per hour per hour. (f) Slower growth is growth.")
    sun = lambda t: 250 / (1 + 24 * exp(-0.1 * t))
    peak = 10 * ln(24)
    gomp = lambda W: W * ln(1 / W)
    a(6, all(close(_slope(sun, t), 0.1 * sun(t) * (1 - sun(t) / 250), rel=1e-5) for t in (10.0, 40.0)) and close(sun(peak), 125) and rounds_to(peak, "31.8") and close(_slope(sun, peak), 6.25, rel=1e-6) and rounds_to(sun(20), "58.9") and rounds_to(sun(45), "197.4") and rounds_to(1 / exp(1), "0.368") and rounds_to(2 / exp(1), "0.736") and rounds_to(100 * (1 - 2 / exp(1)), "26") and all(gomp(1 / exp(1)) > gomp(1 / exp(1) + d) for d in (-0.02, 0.02)) and rounds_to(sun(24.8), "83.1") and rounds_to(125 - sun(24.8), "41.9"), says="(a) $$H'' = 0.1\\,H'\\left(1 - \\tfrac{2H}{250}\\right)$$. (b) At 125 cm, on day 31.8, with 6.25 cm a day. (c) Day 20: rises, faster and faster. Day 45: rises, slower and slower. (d) The logistic curve turns over at half of its final value. (e) At $$\\tfrac Ke$$, 37 per cent. The rule would give 26 per cent too little.")
    sag = lambda x: 0.002 * (9 * x * x - x**3)
    a(7, close(sag(3), 0.108) and close(_slope(sag, 3.0), 0.054, rel=1e-5) and rounds_to(deg(math.atan(0.054)), "3.1") and close(_second(sag, 0.0), 0.036, rel=1e-4) and abs(_second(sag, 3.0)) < 1e-6 and rounds_to(1 / 0.036, "27.8") and rounds_to((1 + 0.054**2) ** 1.5, "1.0044") and close(0.02 * 0.036, 0.00072), says="(a) 10.8 cm, at a slope of 0.054. (b) $$y'' = 0.036 - 0.012x$$: most at the fixed end, not at all at the free end. (c) 27.8 m; yes, the slopes are small. (d) 0.072 per cent, at the fixed end. (e) At y instead of $$y''$$.")
    firm = [40, 50, 61, 73, 86, 100]
    a(8, _diffs910(firm) == [10, 11, 12, 13, 14] and [sales(t) for t in range(6)] == firm and all(rounds_to(100 * g / b, shown) and rounds_to(ln(1 + g / b), lg) for g, b, shown, lg in zip(_diffs910(firm), firm, ("25.0", "22.0", "19.7", "17.8", "16.3"), ("0.223", "0.199", "0.180", "0.164", "0.151"))) and rounds_to(1 / 40 - (9.5 / 40) ** 2, "-0.0314") and rounds_to((9.5 / 40) ** 2, "0.0564") and rounds_to(9.5**2 / 40, "2.26"), says="(a) Gains 10 to 14, rising by 1: accelerating. (b) From 25.0 to 16.3 per cent: slowing. (c) $$(\\ln f)'' = -0.0314$$ at the start. (d) $$f''f > (f')^2$$. (e) Each should have named the unit.")
    pix = [60, 60, 60, 80, 120, 160, 180, 180, 180]
    sharp = lambda row, k: [row[0]] + [v - k * d for v, d in zip(row[1:-1], _second910(row))] + [row[-1]]
    a(9, _second910(pix) == [0, 20, 20, 0, -20, -20, 0] and sharp(pix, 1) == [60, 60, 40, 60, 120, 180, 200, 180, 180] and sharp(pix, 4) == [60, 60, -20, 0, 120, 240, 260, 180, 180] and sharp([100, 100, 108, 100, 100], 1) == [100, 92, 124, 92, 100] and sum(pix) == sum(sharp(pix, 1)) == 1080 and max(_diffs910(pix)) == 40 and max(_diffs910(sharp(pix, 1))) == 60, says="(a) 0, 20, 20, 0, −20, −20, 0. (b) At 120, where the second difference changes its sign. (c) 60, 60, 40, 60, 120, 180, 200, 180, 180: steeper, with a halo. (d) Values of −20 and 260, which are cut off. (e) 124, with neighbours of 92: the noise is tripled.")
    fuel = lambda x: 100 / x
    a(10, fuel(5) - fuel(10) == 10 and fuel(20) - fuel(40) == 2.5 and 200 / (fuel(5) + fuel(20)) == 8 and (5 + 20) / 2 == 12.5 == (fuel(5) + fuel(20)) / 2 and rounds_to(200 / 12.5**3, "0.1024") and rounds_to(0.5 * 0.1024 * 7.5**2, "2.88") and close(12.5 - fuel(12.5), 4.5) and 200 / 5**3 == 1.6 and 15 < 1.6 / 0.1024 < 16 and 20000 / 100 * 10 == 2000 and 20000 / 100 * 2.5 == 500, says="(a) $$F = \\tfrac{100}{x}$$, $$F' < 0$$, $$F'' > 0$$: falls, slower and slower. (b) A, with 10 litres against 2.5. (c) 8, not 12.5. (d) 2.88 against 4.5 litres, because the bend changes a lot over the step. (e) Equal gains on that scale are not equal savings.")
    ring = lambda z: (1 + z * z) ** -1.5
    pair = lambda x: ring(x + 0.5) + ring(x - 0.5)
    a(11, [math.factorial(n) for n in (3, 4, 5, 6)] == [6, 24, 120, 720] and rounds_to(cos(0.5), "0.87758") and all(cos(x) > 1 - x * x / 2 for x in (0.1, 0.5, 2)) and all(close(_second(ring, z), 3 * (4 * z * z - 1) / (1 + z * z) ** 3.5, rel=1e-3) for z in (0.0, 0.2, 1.0)) and flips(ring, 0.5) and abs(_second(pair, 0.0)) < 1e-5 and rounds_to(pair(0), "1.43108") and rounds_to(pair(0.1), "1.43092") and rounds_to(100 * (1 - pair(0.1) / pair(0)), "0.011") and rounds_to(100 * (1 - ring(0.1)), "1.48") and rounds_to(ring(0.1), "0.9852"), says="(a) The n-th, with the value n!: pauses for n = 3 and 5, valleys for 4 and 6. (b) Even: valley or hill by the sign. Odd: it passes through. (c) g rises through 0 with a pause, k has a valley. (d) $$g'' = \\tfrac{3(4z^2 - 1)}{(1 + z^2)^{7/2}}$$, 0 at half a radius. (e) d = 1, one radius. The field changes by 0.011 per cent instead of 1.48.")
    half = lambda x: sqrt(9 - x * x)
    low = -0.5 * ln(2)
    a(12, all(close(_curv910(half, x), 1 / 3, rel=1e-3) for x in (-1.0, 0.5, 2.0)) and close(_second(half, 1.0), -9 / half(1) ** 3, rel=1e-3) and [rounds_to(0.5 * (1 + 4 * x * x) ** 1.5, shown) for x, shown in ((0, "0.5"), (1, "5.59"), (2, "35.0"))] == [True] * 3 and rounds_to(low, "-0.347") and rounds_to(0.5 / 1.5**3, "0.14815") and rounds_to(1 / sqrt(0.5 / 1.5**3), "2.60") and rounds_to(sqrt(0.5 / 1.5**3), "0.385") and rounds_to(_curv910(exp, -0.3), "0.3843") and rounds_to(_curv910(exp, -0.4), "0.3842") and rounds_to(sqrt(0.5 / 1.5**3), "0.3849") and rounds_to(sqrt(490.5), "22.1") and rounds_to(3.6 * sqrt(490.5), "80"), says="(a) $$y'' = -\\tfrac{R^2}{y^3}$$ and $$\\kappa = \\tfrac1R$$. (b) 0.5, 5.59 and 35.0. (c) At $$x = -\\tfrac12 \\ln 2$$, with the radius 2.60. (d) At 22.1 m/s, 80 km/h.")
    fade = lambda t: exp(-t) * sin(4 * t)
    y13 = lambda t: 2 * exp(t) - exp(2 * t)
    a(13, all(abs(_second(fade, t) + 2 * _slope(fade, t) + 17 * fade(t)) < 1e-3 for t in (0.3, 1.1)) and all(close(cosh(x), sqrt(1 + sinh(x) ** 2)) and close(_curv910(cosh, x), 1 / cosh(x) ** 2, rel=1e-3) for x in (0.0, 1.5)) and all(r * r - 3 * r + 2 == 0 for r in (1, 2)) and y13(0) == 1 and abs(_slope(y13, 0.0)) < 1e-6 and all(abs(_second(y13, t) - 3 * _slope(y13, t) + 2 * y13(t)) < 1e-3 for t in (0.0, 0.8)), says="(a) The S terms and the K terms add up to 0; 17y is the spring and 2y′ the brake. (b) $$\\kappa = \\tfrac{1}{y^2}$$. (c) r = 1 and r = 2. (d) $$y = 2e^t - e^{2t}$$; one value for the place and one for the velocity.")

    sg = lambda x: 1.7159 * tanh(2 * x / 3)
    top = 1.5 * math.atanh(1 / sqrt(3))
    a("paper, where it bends most", rounds_to(tanh(2 / 3), "0.58278") and rounds_to(sg(1), "1.0000") and rounds_to(top, "0.988") and rounds_to(abs(_second(sg, top)), "0.58707") and rounds_to(abs(_second(sg, 1.0)), "0.58699") and _second(sg, 1.0) < 0 and abs(_second(sg, top)) > max(abs(_second(sg, top + d)) for d in (-0.1, 0.1)), says="The place is 0.988, and the bend there is 0.58707 against 0.58699 at 1")
    a("paper, the slopes", all(rounds_to(sg(x), v) and rounds_to(_slope(sg, x), m) for x, v, m in ((1.0, "1.000", "0.755"), (2.0, "1.493", "0.278"), (3.0, "1.654", "0.081"))) and rounds_to(_slope(sg, 0.0), "1.144") and 0.65 < 0.755 / 1.144 < 0.67, says="| 2 | 1.493 | 0.278 |")
    cost1 = lambda W: 6 * (W - 2)
    steps = {0.1: [3.2, 2.48, 2.192], 1 / 6: [2, 2, 2], 0.25: [0.5, 2.75, 1.625], 1 / 3: [-1, 5, -1], 0.4: [-2.2, 7.88, -6.232]}
    a("paper, the length of a step", all(abs(got - w) < 1e-9 for r, want in steps.items() for got, w in zip(_descend910(cost1, 5.0, r, 3), want)) and cost1(5) == 18 and (18 - 0) / (5 - 2) == 6, says="| 0.4 | −1.4 | −2.2, 7.88, −6.232 |")
    walk = lambda go, W=1.0: [W := go(W) for _ in range(3)]
    ch, qu, co = walk(lambda W: W - tanh(W)), walk(lambda W: 2 * W / 3), walk(lambda W: W - tan(W))
    a("paper, not a parabola", rounds_to(ch[0], "0.238") and rounds_to(ch[1], "0.0044") and 2.5e-8 < ch[2] < 3.5e-8 and [round(v, 3) for v in qu] == [0.667, 0.444, 0.296] and rounds_to(co[0], "-0.557") and rounds_to(co[1], "0.066") and rounds_to(co[2], "-0.0001"), says="| cos W | W − tan W | −0.557, 0.066, −0.0001 |")
    a("paper, many weights", close(1 - 0.06 / 3, 0.98) and math.ceil(ln(0.01) / ln(0.98)) == 228, says="it takes 228 steps to get rid of 99 per cent of it")
    a("code, the border", close(0.4 * 2**2, 1.6) and close(2 * (0.6 - 0.4 * 4), -2) and rounds_to(2 / 13, "0.15") and close(1 + 3 * 2**2, 13), says=r"$$w - 0.4\,(w + w^3) = w\,(0.6 - 0.4w^2)$$")


# ----- 9.11 maxima and minima -----


def _zero911(g, a, b):
    """The place between a and b where g changes its sign, by halving."""
    for _ in range(200):
        m = (a + b) / 2
        if g(a) * g(m) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2


def _kind911(f, x, d=1e-3):
    """hill, valley or pause, from the values on both sides of x."""
    left, right = f(x) - f(x - d), f(x) - f(x + d)
    return "hill" if left > 0 and right > 0 else "valley" if left < 0 and right < 0 else "pause"


def _grid911(f, a, b, n=200000):
    """The best place of f on a fine grid from a to b, with its value."""
    return max(((f(a + (b - a) * i / n), a + (b - a) * i / n) for i in range(n + 1)))


@page(S + "maxima-and-minima/")
def _(a):
    sin, cos, exp, ln, sqrt, pi, e, log2 = math.sin, math.cos, math.exp, math.log, math.sqrt, math.pi, math.e, math.log2

    loss = lambda r, k=0.15: 100 * pi / (ln(r / 5) / k + 100 / r)
    rows = ((0, "15.7", "314"), (2, "19.0", "380"), (5, "21.5", "430"), (10, "22.5", "449"), (20, "21.3", "427"), (40, "18.6", "372"), (79, "15.7", "314"))
    a("opening, the table", all(rounds_to(loss(5 + t), w) and rounds_to(20 * loss(5 + t), all20) for t, w, all20 in rows), says="| 10 | 22.5 | 449 |")
    a("opening, the top", close(_zero911(lambda r: _slope(loss, r), 8.0, 30.0), 15, rel=1e-4) and _kind911(loss, 15.0) == "hill" and all(loss(5 + t) > loss(5) for t in range(1, 79)) and loss(85) < loss(5), says="It would have to be 79 millimetres thick before it did any good at all.")
    a("step 2, foam", close(100 * 0.035, 3.5) and rounds_to(loss(5, 0.035), "15.7") and rounds_to(loss(15, 0.035), "8.3") and all(_slope(lambda r: loss(r, 0.035), r) < 0 for r in (5.1, 8.0, 20.0)), says="from 15.7 down to 8.3 watts")

    f = lambda x: x**3 - 12 * x + 5
    a("step 2, the cubic", [f(x) for x in (-3, -2, 2, 5, 3)] == [14, 21, -11, 70, -4] and close(_grid911(f, -3, 5)[1], 5) and close(_grid911(f, -3, 3)[1], -2, rel=1e-3), says="The largest value is 70, at the right edge.")
    g = lambda x: abs(x * x - 4)
    a("step 2, the corners", [g(x) for x in (-3, -2, 0, 2, 3)] == [5, 0, 4, 0, 5], says="The largest value is 5, taken twice, and the smallest is 0, also taken twice.")
    g = lambda x: 3 * x**5 - 20 * x**3
    d = lambda x: 15 * x * x * (x * x - 4)
    a("step 3, the signs", all(close(_slope(g, x), d(x), rel=1e-5) for x in (-3.0, -1.0, 1.0, 3.0)) and d(-3) > 0 > d(-1) and d(1) < 0 < d(3) and g(-2) == 64 and g(2) == -64 and [_kind911(g, x) for x in (-2, 0, 2)] == ["hill", "pause", "valley"], says="That is a pause and no extremum at all.")
    a("step 3, the bend", all(60 * x**3 - 120 * x == v for x, v in ((-2, -240), (0, 0), (2, 240))) and _kind911(lambda x: x**4, 0.0) == "valley", says="At −2 it is −240, a dome, hence a hilltop.")

    kelly = lambda s, q=0.6: q * log2(1 + s) + (1 - q) * log2(1 - s)
    a("step 4, Kelly", close(_zero911(lambda s: _slope(kelly, s), 0.01, 0.9), 0.2, rel=1e-5) and rounds_to(kelly(0.1), "0.02170") and rounds_to(kelly(0.2), "0.02905") and rounds_to(kelly(0.3), "0.02128") and close(_zero911(lambda s: _slope(lambda u: kelly(u, 0.8), s), 0.01, 0.95), 0.6, rel=1e-5), says=r"\ell = q - p = 2q - 1")
    t = lambda x: x / (1 + x * x)
    a("step 4, three on the line", (-2) ** 3 + 24 == 16 and 10**3 - 120 > 16 and close(t(1), 0.5) and close(t(-1), -0.5) and _kind911(t, 1.0) == "hill" and t(1000) < 0.002 and 0.999 < 1e4 / (1 + 1e4) < 1, says="so ½ is the maximum and −½ the minimum.")

    cheese = lambda x: 90 * x - 5 * x * x
    a("step 5, the cellar", cheese(6) == 360 and cheese(7) - cheese(6) == 25 and cheese(8) - cheese(7) == 15 and close(_slope(cheese, 6.0), 30, rel=1e-6) and close(_slope(cheese, 7.0), 20, rel=1e-6) and abs(_slope(cheese, 9.0)) < 1e-6 and cheese(0) == 0, says="To the dollar: P(7) − P(6) = 385 − 360 = 25 thousand.")
    a("step 5, a bad wire", close(_slope(lambda s: kelly(s, 0.45), 0.0), -0.1 / ln(2), rel=1e-4) and all(_slope(lambda s: kelly(s, 0.45), s) < _slope(lambda s: kelly(s, 0.45), s - 0.05) for s in (0.1, 0.3, 0.6)), says=r"\tfrac{q - p}{\ln 2} = -\tfrac{0.1}{\ln 2}")

    prod = lambda x: x * x * (30 - x) ** 3
    a("step 6, the product", close(_grid911(prod, 0, 30, 30000)[1], 12) and all(close(_grid911(lambda x: x**m * (10 - x) ** n, 0, 10, 10000)[1], 10 * m / (m + n), rel=2e-4) for m, n in ((1, 3), (2, 2), (3, 1))), says="30 was split into 12 and 18, in the ratio 2 to 3, the ratio of the exponents.")
    wall = lambda r: ln(r / 5) / 0.15 + 100 / r
    a("step 6, turned over", close(1 / (0.15 * 15), 100 / 15**2) and _kind911(wall, 15.0) == "valley" and (-3) ** 2 > 2**2, says="W has a *valley* at 15.")

    bend = -(0.6 / 1.2**2 + 0.4 / 0.8**2) / ln(2)
    a("step 7, half the stake", rounds_to(bend, "-1.503") and rounds_to(0.6 / 1.44 + 0.4 / 0.64, "1.0417") and rounds_to(-0.5 * bend * 0.01, "0.0075") and rounds_to(100 * kelly(0.1) / kelly(0.2), "75") and 0.7 < kelly(0.3) / kelly(0.2) < 0.75 and kelly(0.4) < 0, says="The true value at 0.1 is 0.02170, which is 75 per cent of it.")
    glue = lambda x: 40 - 0.01 * (x - 150) ** 2
    s1, s2 = (35.9 - 36.3) / 40, (36.3 - 2 * 40.2 + 35.9) / 400
    a("step 7, the glue", close(glue(145), 39.75) and close(glue(155), 39.75) and 0.25 / 40 < 0.01 and close(s1, -0.01) and close(s2, -0.0205) and rounds_to(-s1 / s2, "-0.5") and rounds_to(150 - s1 / s2, "149.5"), says="degrees away, at 149.5.")
    whole = lambda x: x * x * exp(-x / 1.24)
    a("step 8, whole numbers", close(_zero911(lambda x: _slope(whole, x), 1.0, 5.0), 2.48, rel=1e-4) and rounds_to(whole(2), "0.797") and rounds_to(whole(3), "0.801"), says="Its value at 2 is 0.797 and at 3 it is 0.801")

    up = lambda v, u=1.2: 20 * v**3 / (v - u)
    trip = lambda v: up(v) * 4000 / 3600
    a("example 1, the best speed", close(_zero911(lambda v: _slope(up, v), 1.3, 3.0), 1.8, rel=1e-5) and rounds_to(up(1.8), "194.4") and close(trip(1.8), 216) and rounds_to(4000 / 0.6, "6667") and close(1.8**3, 5.832), says="that is 216 watt-hours")
    a("example 1, too slow", rounds_to(up(1.4), "274.4") and rounds_to(trip(1.4), "305") and 848 < 4000 - 240 * 3600 / up(1.4) < 855 and close(1.4**3, 2.744) and close((4000 / 0.2) / (4000 / 0.6), 3) and 1.4**3 / 1.8**3 < 0.5, says="about 850 metres short of the camp")
    gate = 1.2 + 4000 / 4800
    a("example 1, the gate", rounds_to(gate, "2.0333") and rounds_to(up(gate), "201.8") and rounds_to(trip(gate), "224") and rounds_to(trip(gate) - trip(1.8), "8") and _slope(up, gate) > 0, says="joules a metre, 224 watt-hours in all.")
    a("example 1, down and exact", all(_slope(lambda v: up(v, -1.2), v) > 0 for v in (0.1, 1.0, 3.0)) and rounds_to(4000 / 1.2, "3333") and rounds_to(up(1.62), "202.5") and rounds_to(up(1.98), "199.0") and rounds_to(100 * (up(1.62) / up(1.8) - 1), "4.1") and rounds_to(100 * (up(1.98) / up(1.8) - 1), "2.4"), says="| 1.62 | 202.5 | 4.1 % |")

    low, high = (lambda x: 81 * x - 4.5 * x * x), (lambda x: 54 * x - 4.5 * x * x + 216)
    day = lambda x: 126 * x - 4.5 * x * x - (45 * x if x <= 8 else 360 + 72 * (x - 8))
    a("example 2, two pieces", all(close(day(x), low(x)) for x in (1, 5, 8)) and all(close(day(x), high(x)) for x in (8, 9, 14)) and low(8) == high(8) == 360, says="They meet, so P is continuous")
    a("example 2, the best", close(_grid911(day, 0, 14, 14000)[1], 8) and day(14) == 90 and low(9) == 364.5 and high(6) == 378 and day(9) == 337.5 and day(6) == 324, says="The best is 8 hours, with 360 dollars a day.")
    shift = lambda w1, w2, k=126: _grid911(lambda x: k * x - 4.5 * x * x - (w1 * x if x <= 8 else 8 * w1 + w2 * (x - 8)), 0, 14, 1400)[1]
    a("example 2, the wages", all(close(shift(w1, w2), 8) for w1, w2 in ((53.9, 72), (45, 54.1), (53, 55))) and shift(56, 72) < 8 < shift(45, 52) and close(shift(45, 72, 143), 8) and shift(45, 72, 146) > 8, says=r"\text{normal wage} < 54 < \text{overtime wage}")
    a("example 2, the misses", day(8) - day(7) == 13.5 and day(8) - day(9) == 22.5 and close(day(8) - day(7.5), 5.625) and close(day(8) - day(8.5), 10.125), says="from 13.50 to 5.63 and from 22.50 to 10.13")

    sun = lambda v, s=3.0: v * max(9 - exp(v - 16), s - exp(v - 34))
    left = _zero911(lambda v: 9 - (1 + v) * exp(v - 16), 10, 17)
    right = lambda s: _zero911(lambda v: s - (1 + v) * exp(v - 34), 25, 35)
    a("example 3, the list", rounds_to(left, "15.40") and rounds_to(sun(left), "130.1") and rounds_to(right(3), "31.61") and rounds_to(sun(right(3)), "91.9") and rounds_to(16 + ln(6), "17.79") and rounds_to(3 * 17.79, "53.4") and rounds_to(34 + ln(3), "35.10") and exp(17.79 - 34) < 1.1e-7, says="| 15.40 | level | 130.1 |")
    c, v, seen = 16 + ln(9), 16.0, []
    for _ in range(3):
        v = c - ln(1 + v)
        seen.append(v)
    a("example 3, by repeating", rounds_to(c, "18.197") and all(rounds_to(x, s) for x, s in zip(seen, ("15.364", "15.402", "15.400"))) and rounds_to(9 - exp(-0.6), "8.4512"), says="From V = 16 you get 15.364, then 15.402, then 15.400")
    a("example 3, the loss and the shade", rounds_to(sun(left) - sun(right(3)), "38") and rounds_to(100 * (1 - sun(right(3)) / sun(left)), "29") and all(rounds_to(right(s) * (s - exp(right(s) - 34)), w) for s, w in ((4, "123.7"), (4.2, "130.1"), (5, "155.7"))), says="With 4 amperes from the shaded panel it is 123.7 watts, with 4.2 it is 130.1, and with 5 it is 155.7.")

    r23 = lambda x: abs(x) ** (2 / 3) * (5 - x)
    dsum = lambda x: x + 2 * cos(x)
    a(1, (-3) ** 3 + 81 == 54 and 3**3 - 81 == -54 and 16 - 32 == -16 and [_kind911(lambda x: x**4 - 8 * x * x, x) for x in (-2, 0, 2)] == ["valley", "hill", "valley"] and rounds_to(4 * exp(-2), "0.541") and _kind911(lambda x: x * x * exp(-x), 2.0) == "hill" and rounds_to(dsum(pi / 6), "2.256") and rounds_to(dsum(5 * pi / 6), "0.886") and _kind911(dsum, pi / 6) == "hill" and _kind911(dsum, 5 * pi / 6) == "valley" and _kind911(r23, 0.0) == "valley" and _kind911(r23, 2.0) == "hill" and rounds_to(r23(2), "4.762") and rounds_to(r23(-0.1), "1.099") and rounds_to(r23(0.1), "1.056"), says="(a) Hilltop 54 at −3, valley −54 at 3. (b) Valleys −16 at ±2, hilltop 0 at 0. (c) Valley 0 at 0, hilltop 0.541 at 2. (d) Hilltop 2.256 at π/6, valley 0.886 at 5π/6. (e) A pause at 3. (f) A sharp valley 0 at 0, hilltop 4.762 at 2.")
    ab = lambda x: abs(x * x - 5 * x + 4)
    root = lambda x: x - 2 * sqrt(x)
    a(2, [x**3 - 3 * x * x for x in (-1, 0, 2, 3)] == [-4, 0, -4, 0] and [root(x) for x in (0, 1, 9)] == [0, -1, 3] and [ab(x) for x in (0, 1, 2.5, 4, 6, 5)] == [4, 0, 2.25, 0, 10, 4] and close(_grid911(ab, 0, 6, 6000)[0], 10) and close(ln(e * e), 2) and close(1 / 0.001, 1000), says="(a) Largest 0 at 0 and 3, smallest −4 at −1 and 2. (b) Largest 3 at 9, smallest −1 at 1. (c) Largest 10 at 6, smallest 0 at 1 and 4. (d) Largest 2 at e², smallest 0 at 1. (e) Neither exists.")
    pts, vals = [(-5, 2), (-3, 0), (-2, -1), (-1, 0), (1, -2)], [0.0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        vals.append(vals[-1] + (y0 + y1) / 2 * (x1 - x0))
    tail = [vals[-1] + 4.5, vals[-1] + 4.5 - 2]
    a(3, vals == [0, 2, 1.5, 1, -1] and tail == [3.5, 1.5] and max(vals + tail) == 3.5 and min(vals + tail) == -1 and (3 + 0) / 2 * 3 == 4.5 and (0 - 2) / 2 * 2 == -2, says="(a) −5, −3, −1, 1, 4, 6. (b) Hilltop, pause, valley with a corner, hilltop. (c) Largest 3.5 at 4, smallest −1 at 1. (d) The values become 13.5 and 9, and the places stay.")
    a(4, rounds_to(2 / e, "0.736") and 3 + 9 / 3 == 6 and rounds_to(ln(4) - 1, "0.386") and 1 - 4 == -3 and rounds_to(ln(10) - 2.5, "-0.197") and _kind911(lambda x: x * exp(-x / 2), 2.0) == "hill" and _kind911(lambda x: x + 9 / x, 3.0) == "valley" and _kind911(lambda x: ln(x) - x / 4, 4.0) == "hill" and _kind911(lambda x: x**4 - 4 * x, 1.0) == "valley", says="(a) Largest 0.736 at 2, smallest 0 at 0. (b) Smallest 6 at 3, no largest. (c) Largest 0.386 at 4, no smallest. (d) Smallest ½ at 2, no largest. (e) Smallest −3 at 1, no largest. (f) Neither: 0 and 1 are approached and not reached.")
    unit = lambda x: 60 - 0.5 * x - 800 / x
    a(5, _kind911(lambda x: x**3 - 3 * x * x + 3 * x, 1.0, 0.1) == "pause" and close(1 / 16, 0.0625) and -2 + 4 / -2 == -4 and 2 + 4 / 2 == 4 and close(unit(40), 20) and _kind911(unit, 40.0, 0.1) == "hill" and 40 * unit(40) == 800 and close(60 * unit(60), 1000) and rounds_to(unit(60), "16.67"), says="(a) A pause. (b) Largest 1 at 1, smallest 1/16 at 4. (c) Smallest 0 at 0, where there is no derivative, largest 1 at both edges. (d) Local extrema on two branches with a break between them may stand in any order. (e) The profit is largest at 60 units, with 1,000 dollars against 800.")
    today = lambda t: 2000 * exp(0.4 * sqrt(t) - 0.04 * t)
    a(6, close(_grid911(today, 1, 60, 59000)[1], 25, rel=1e-3) and rounds_to(2000 * exp(2), "14778") and rounds_to(today(25), "5437") and rounds_to(today(16), "5223") and 5437 - 5223 == 214 and rounds_to(100 * (1 - today(16) / today(25)), "3.9"), says="(a) After 25 years. (b) The derivative of the logarithm changes from + to − there and nowhere else. (c) 14,778 dollars, worth 5,437 today. (d) Wait as long as the cask grows faster than the bank, and sell when the rates are equal. (e) 3.9 per cent.")
    farms = (0, 1, 2, 6, 11)
    far = lambda x, fs=farms: sum(abs(x - v) for v in fs)
    a(7, close(-_grid911(lambda x: -far(x), 0, 11, 1100)[0], 16) and far(2) == 16 and far(4) == 18 and sum((4 - v) ** 2 for v in farms) == 82 and sum((2 - v) ** 2 for v in farms) == 102 and sum(farms) / 5 == 4 and (0 + 1 + 2 + 6 + 31) / 5 == 8 and 31 / 2 == 15.5 and all(far(x, (0, 1, 6, 11)) == 16 for x in (1, 3, 6)) and far(0.5, (0, 1, 6, 11)) > 16, says="(a) At 2, the median, with 16 kilometres. (b) At 4, the mean. (c) At 5.5, half-way between the ends. (d) The letterbox stays, the pylon goes to 8 and the defibrillator to 15.5. (e) Every place from 1 to 6 is equally good.")
    coin = lambda s: 0.5 * ln(1 + 0.5 * s) + 0.5 * ln(1 - 0.4 * s)
    a(8, rounds_to(0.9**25, "0.072") and close(_grid911(coin, 0, 1, 10000)[1], 0.25) and rounds_to(coin(0.25), "0.0062") and rounds_to(1.0125**25, "1.36") and close(1.25 * 0.8, 1) and rounds_to(coin(0.125), "0.00467") and rounds_to(100 * coin(0.125) / coin(0.25), "75") and rounds_to(1.05**50, "11.5"), says="(a) By 0.072. (b) A quarter. (c) From a half on. (d) Three quarters. (e) The average over many people, which few of them get.")
    bush = lambda t, w=9: 600 * t / (t + 4) / (w + t)
    a(9, close(_grid911(bush, 0, 40, 40000)[1], 6) and close(bush(6), 24) and close(2400 / 100, 24) and close(_grid911(lambda t: bush(t, 4), 0, 40, 40000)[1], 4) and close(bush(4, 4), 37.5) and close(36 / 40, 0.9) and close(bush(36), 12) and rounds_to(bush(5), "23.8") and rounds_to(bush(7), "23.9"), says="(a) 6 minutes, for 24 grams a minute. (b) f′(6) = 24 as well. (c) The line from (−9, 0) touches the curve at the best time. (d) 4 minutes. (e) Half as well as possible. Biologists have found bees, starlings and parasitic wasps close to this rule, and call it the marginal value theorem.")
    grow = lambda s: 0.4 * s * (1 - s / 500)
    stock, years = 200.0, []
    while stock > 0:
        stock += grow(stock) - 50
        years.append(stock)
    fifth = 200.0
    for _ in range(300):
        fifth += grow(fifth) - fifth / 5
    calm = lambda s: s if s <= 0 else s + grow(s) - 48
    ends = []
    for s in (205.0, 240.0, 400.0, 195.0):
        for _ in range(400):
            s = calm(s)
        ends.append(s)
    a(10, close(grow(250), 50) and close(grow(200), 48) and close(grow(300), 48) and len(years) == 22 and rounds_to(years[9], "169") and rounds_to(years[14], "134") and rounds_to(years[19], "52") and all(abs(s - 300) < 1 for s in ends[:3]) and ends[3] <= 0 and close(0.0008 * 50**2, 2) and abs(fifth - 250) < 0.01 and close(200 / 5, 40), says="(a) At 250 thousand tonnes, with 50 a year. (b) The stock shrinks slowly, then quickly, and is gone in the 22nd year. (c) 200 and 300. It settles at 300 from anywhere above 200 and collapses from below. (d) At a level top the loss grows with the square of the distance. (e) At 250, with a catch of 50, and it recovers.")
    least = lambda u: up(1.5 * u, u)
    a(11, close(least(1.2), 194.4) and close(least(2.0), 135 * 4) and close(_slope(least, 1.2), 324, rel=1e-5) and rounds_to(least(1.3), "228.15") and rounds_to(194.4 + 32.4, "226.8") and rounds_to(up(1.8, 1.3), "233.3") and close(_slope(lambda u: up(1.8, u), 1.2), 324, rel=1e-5) and rounds_to(up(1.8, 1.3) - least(1.3), "5") and close(3e6 * 0.01, 30000), says="(a) $$20v^3/(v - u)$$ at v = 1.5u is 135u². (b) 226.8 against 228.15. (c) 233.3. (d) Both derivatives are 270u, because at the best place the detour over v contributes 0. (e) It rises by at most 30,000 dollars, and by nearly that much if one cent is a small change of the price.")
    mix = lambda q: 0.6 * ln(q) + 0.4 * ln(1 - q)
    a(12, all(ln(x) <= x - 1 for x in (0.1, 0.9, 1.0, 1.1, 5)) and rounds_to(mix(0.5), "-0.6931") and rounds_to(mix(0.6), "-0.6730") and close(_grid911(mix, 0.01, 0.99, 9800)[1], 0.6) and close(_grid911(lambda x: ln(x) / x, 1, 10, 90000)[1], e, rel=1e-4) and e**pi > pi**e and rounds_to(e**pi, "23.14") and rounds_to(pi**e, "22.46"), says="(a) The smallest value is 0 at 1, so ln x ≤ x − 1. (b) Add up (a) for the fractions q/p. (c) ℓ = 2q − 1. (d) 1/e at x = e. (e) $$e^{\\pi}$$ is larger.")
    odd = lambda x: 2 * x * (2 + sin(1 / x)) - cos(1 / x)
    wavy = lambda x: x + 2 * sin(x)
    a(13, all(odd(1 / (2 * pi * n)) < 0 < odd(1 / ((2 * n + 1) * pi)) for n in range(1, 50)) and rounds_to(odd(1 / (2 * pi)), "-0.363") and rounds_to(wavy(2 * pi / 3), "3.826") and rounds_to(wavy(4 * pi / 3), "2.457") and close(wavy(2 * pi / 3 + 2 * pi) - wavy(2 * pi / 3), 2 * pi) and _kind911(wavy, 2 * pi / 3) == "hill", says="(a) The largest value on the interval is inside, and there f′ = 0. Without this a slope could change its sign without a critical point. (b) Take the smallest value between the two. (c) f(x) ≥ x² proves the minimum. The sign test does not apply. (d) Hilltops at 2π/3 and valleys at 4π/3, each plus whole turns. No global maximum.")

    share = lambda g: g * exp(-2 * g)
    a("paper, the maximum", close(_grid911(share, 0, 3, 30000)[1], 0.5) and rounds_to(2 * e, "5.4366") and rounds_to(1 / (2 * e), "0.1839") and rounds_to(60 / (2 * e * 0.034), "324.6") and rounds_to(60 * 0.186 / 0.034, "328"), says="The paper prints 324, which is right.")
    users = lambda k: k * 0.034 / 60
    rows = ((200, "0.154", "0.36", "1.165", "9.3"), (300, "0.327", "0.92", "0.726", "3.3"), (324, "0.470", "1.56", "0.531", "1.9"))
    ok = True
    for k, g1, r1, g2, r2 in rows:
        lower = _zero911(lambda g: share(g) - users(k), 1e-9, 0.5)
        upper = _zero911(lambda g: share(g) - users(k), 0.5, 20)
        ok = ok and rounds_to(lower, g1) and rounds_to(exp(2 * lower) - 1, r1) and rounds_to(upper, g2) and rounds_to(exp(2 * upper) - 1, r2)
    a("paper, two solutions", ok and close(users(300), 0.17) and rounds_to(1.165 / 0.154, "7.6") and rounds_to(100 * (0.531 / 0.470 - 1), "13"), says="| 300 | 0.327 | 0.92 | 0.726 | 3.3 |")
    a("paper, the claims", rounds_to(e - 1, "1.72") and rounds_to(0.15 * 60 / 0.034, "265") and rounds_to(1 / e, "0.368") and rounds_to(60 / (e * 0.034), "649"), says="0.15 is 265 users, and not 324.")


# ----- 9.12 optimisation from words -----


def _low912(f, a, b):
    """The place of the smallest value of f between a and b, for a function with one valley."""
    for _ in range(200):
        c, d = a + (b - a) * 0.381966, a + (b - a) * 0.618034
        if f(c) < f(d):
            b = d
        else:
            a = c
    return (a + b) / 2


def _save912(t, mu=300, om=0.5, c=10, r=10, d=1):
    """Time and energy for a minute of work, by the model of Aupy and others (powers 10, 10 and 100, in units of 10)."""
    a, b = (1 - om) * c, 1 - (d + r + om * c) / mu
    time = t / ((t - a) * (b - t / (2 * mu)))
    fails = time / mu
    compute = 1 + fails * (om * c + (t * t - c * c) / (2 * t) + om * c * c / (2 * t))
    disk = c / (t - a) + fails * (r + c * c / (2 * t))
    return time, time + compute + 10 * disk


@page(S + "optimisation-from-words/")
def _(a):
    sin, cos, tan, ln, sqrt, pi, e, hyp, deg, rad = math.sin, math.cos, math.tan, math.log, math.sqrt, math.pi, math.e, math.hypot, math.degrees, math.radians

    guests = lambda p: 600 - 20 * p
    rows = ((10, 400, 2400), (15, 300, 3300), (17, 260, 3380), (30, 0, 0))
    a("opening, the table", all(guests(p) == g and (p - 4) * g == left for p, g, left in rows) and max(range(10, 31), key=lambda p: p * guests(p)) == 15 and max(range(10, 31), key=lambda p: (p - 4) * guests(p)) == 17, says="| most left over | 17 | 260 | 3,380 |")
    a("opening, the margin", all((p - 3) / (p + 1) > (p - 4) / p for p in range(10, 30)) and rounds_to(100 * 26 / 30, "87"), says="87 per cent")

    shape = lambda k: ((850 / (2 * k)) ** (1 / 3), 425 / (pi * (850 / (2 * k)) ** (2 / 3)))
    cans = [shape(k) for k in (2 * pi, 8, 9.6)]
    a("step 1, the cans", [(round(20 * r), round(10 * h)) for r, h in cans] == [(81, 81), (75, 96), (71, 108)] and close(_low912(lambda r: 8 * r * r + 850 / r, 0.5, 20), cans[1][0], rel=1e-6), says="| the same, lids thicker | 71 | 108 |")
    a("step 1, r and h", rounds_to(cans[1][0], "3.76") and rounds_to(425 / (pi * 3.76**2), "9.57") and rounds_to(cans[2][0], "3.54") and rounds_to(cans[2][1], "10.8") and rounds_to(850 / 16, "53.13"), says="r = 3.54 and h = 10.8")

    lorry = lambda v, wage: 0.1 + v * v / 20000 + wage / v
    a("step 2, the lorry", rounds_to(_low912(lambda v: lorry(v, 24), 5, 200), "62") and rounds_to(_low912(lambda v: lorry(v, 60), 5, 200), "84") and close(240000 ** (1 / 3), _low912(lambda v: lorry(v, 24), 5, 200), rel=1e-6), says="v³ = 600,000, and the best speed is 84")

    dust = lambda t: 5 * t + 1620 / t
    a("step 3, the panels", close(_low912(dust, 1, 100), 18, rel=1e-6) and dust(18) == 180 and close(dust(9), 225) and close(dust(36), 225), says="$$f(18) = 90 + 90 = 180$$")
    a("step 3, the width", all(rounds_to((k + 1 / k) / 2, w) for k, w in ((0.5, "1.25"), (0.8, "1.025"), (1.25, "1.025"), (2, "1.25"))) and close(sqrt(1.2), 1.0954, rel=1e-4), says="| 0.8 | 1.025 |")
    r = cans[1][0]
    a("step 3, one to two", rounds_to(8 * r * r, "113") and rounds_to(850 / r, "226") and close(2 * 8 * r * r, 850 / r), says="2\\ \\%\\ \\text{of } 113 = 1\\ \\%\\ \\text{of } 226")

    beam = lambda w: w * (900 - w * w)
    w = 30 / sqrt(3)
    a("step 4, the log", close(_low912(lambda x: -beam(x), 1, 29), w, rel=1e-6) and rounds_to(w, "17.3") and rounds_to(sqrt(600), "24.5") and rounds_to(beam(w), "10392") and rounds_to(beam(30 / sqrt(2)), "9546") and rounds_to(30 / sqrt(2), "21.2") and close(27000 * cos(math.acos(w / 30)) * sin(math.acos(w / 30)) ** 2, beam(w)), says="It carries 10,392 in these units.")

    walk = lambda x: hyp(x, 2) / 5 + hyp(4 - x, 1.5) / 2.5
    rate = lambda x: x / (5 * hyp(x, 2)) - (4 - x) / (2.5 * hyp(4 - x, 1.5))
    x = _low912(walk, 0, 4)
    a("step 5, the entry", rounds_to(x, "3.29") and rounds_to(rate(3.25), "-0.0086") and rounds_to(rate(3.30), "0.0019") and rounds_to(60 * walk(x), "86.0") and rounds_to(8 / 3.5, "2.29") and rounds_to(60 * walk(8 / 3.5), "91.1") and rounds_to(60 * walk(4), "89.7"), says="T′ is −0.0086 at 3.25 and 0.0019 at 3.30.")
    a("step 5, the angles", rounds_to(deg(math.atan(x / 2)), "58.7") and rounds_to(deg(math.atan((4 - x) / 1.5)), "25.3") and rounds_to(x / hyp(x, 2), "0.855") and rounds_to((4 - x) / hyp(4 - x, 1.5), "0.427") and close(x / hyp(x, 2), 2 * (4 - x) / hyp(4 - x, 1.5), rel=1e-6), says="58.7 and 25.3 degrees")

    a("step 6, neighbours", rounds_to(dust(17), "180.3") and rounds_to(dust(19), "180.3") and rounds_to(dust(14), "185.7") and rounds_to(dust(21), "182.1") and rounds_to(dust(10), "212") and rounds_to(dust(29), "201"), says="f(14) = 185.7 \\qquad f(21) = 182.1")
    bake = lambda n: (4 * min(n, 50) + 4 * min(n, 150)) / 2 - n
    a("step 7, the baker", bake(100) == 200 and bake(150) == 250 and max(range(0, 201), key=bake) == 150 and 3380 - 2400 == 980 and 400 - 260 == 140, says="140 more listeners are worth 980 dollars")
    a("derivation, the shape", all(close((lambda r: 425 * v / (pi * r * r) / (2 * r))((425 * v / 8) ** (1 / 3)), 4 / pi) for v in (0.5, 1, 7)) and rounds_to(4 / pi, "1.27"), says="\\frac{h}{2r} = \\frac{4}{\\pi} = 1.27")

    cost = lambda x, sea=130, far=1500: sea * hyp(x, 600) + 50 * (far - x)
    a("example 1, a and b", close(_low912(cost, 0, 1500), 250, rel=1e-5) and close(cost(250), 147000) and cost(0) == 153000 and rounds_to(130 * hyp(600, 1500), "210021") and rounds_to(hyp(600, 1500), "1615.5"), says="$$C(250) = 84{,}500 + 62{,}500 = 147{,}000$$")
    a("example 1, c", 130 * 200 / hyp(200, 600) < 50 and rounds_to(130 * hyp(200, 600), "82219") and rounds_to(hyp(200, 600), "632.5") and 130 * 650 + 50 * 50 == 87000, says="632.5 metres of sea cable for 82,219 dollars")
    a("example 1, d", rounds_to(cost(150), "147901") and rounds_to(cost(350), "147801") and rounds_to(hyp(150, 600), "618.47") and rounds_to(hyp(350, 600), "694.62") and rounds_to(cost(200), "147219") and rounds_to(cost(300), "147207"), says="The rocks cost 801 dollars.")

    pipe = lambda d, k=4000: 5000 * d + k / d**5
    d = 2 ** (1 / 3)
    a("example 2, a", close(_low912(pipe, 0.5, 4), d, rel=1e-6) and rounds_to(d, "1.26") and close(5000 * d, 5 * 4000 / d**5) and rounds_to(pipe(d) / 10, "756"), says="6,300 + 1,260 = 7,560")
    a("example 2, b", all(rounds_to(4000 / q**5, p) and rounds_to(pipe(q), t) for q, p, t in ((0.9, "6774", "11274"), (1.1, "2484", "7984"), (1.25, "1311", "7561"), (1.6, "381", "8381"))), says="| 1.1 | 5,500 | 2,484 | 7,984 |")
    a("example 2, d", rounds_to(32 ** (1 / 6), "1.78") and rounds_to(pipe(1.25, 32000), "16736") and rounds_to(pipe(1.6, 32000), "11052") and 8381 - 7561 == 820 and 16736 - 11052 == 5684, says="| 1.6 | 8,381 | 11,052 |")

    room = lambda t: 1.6 / sin(rad(t)) + 0.9 / cos(rad(t))
    t = _low912(room, 5, 85)
    a("example 3, a", rounds_to(t, "50.46") and rounds_to(room(t), "3.49") and close(tan(rad(t)) ** 3, 1.6 / 0.9, rel=1e-5) and rounds_to(tan(rad(t)), "1.2114") and rounds_to(sin(rad(t)), "0.7712") and rounds_to(cos(rad(t)), "0.6366") and room(33) > 4 > room(34) and room(66) < 4 < room(67), says="and θ = 50.46°")
    wider = lambda p, q: (p ** (2 / 3) + q ** (2 / 3)) ** 1.5
    a("example 3, b and c", rounds_to(hyp(room(t), 2.4), "4.23") and rounds_to(hyp(3.49, 2.4), "4.24") and rounds_to(1 / sin(rad(t)), "1.30") and rounds_to(1 / cos(rad(t)), "1.57") and rounds_to(wider(1.6, 1.0) - wider(1.6, 0.9), "0.16") and rounds_to(wider(1.7, 0.9) - wider(1.6, 0.9), "0.13"), says="Ten centimetres give about 16 centimetres of pipe there, and 13 in the wide one.")

    a(1, (lambda x: x * (60 - 2 * x))(10) == 400 and close(10 * 10 + 4 * 10 * 40, 1700) and all((x - 4) ** 2 + (2 * x + 1) ** 2 == 5 * x * x - 4 * x + 17 for x in range(-5, 6)) and (80 + 5 * 0) * 40 == 3200, says="(a) x(60 − 2x) on $$[0, 30]$$. (b) x² + 16,000/x, x > 0. (c) x + 50/x, x > 0. (d) 5x² − 4x + 17. (e) (80 + 5n)(40 − 2n), n from 0 to 20. (f) 2x(12 − x²) on $$[0, \\sqrt{12}]$$.")
    a(2, max(range(0, 31), key=lambda x: x * (60 - 2 * x)) == 15 and close(_low912(lambda x: x * x + 16000 / x, 1, 100), 20, rel=1e-5) and rounds_to(sqrt(50), "7.07") and rounds_to(2 * sqrt(50), "14.14") and close(_low912(lambda x: 5 * x * x - 4 * x + 17, -5, 5), 0.4, rel=1e-5) and rounds_to(sqrt(16.2), "4.02") and max(range(0, 21), key=lambda n: (80 + 5 * n) * (40 - 2 * n)) == 2 and 90 * 36 == 3240 and close(_low912(lambda x: -2 * x * (12 - x * x), 0, 3.4), 2, rel=1e-5), says="(a) 15 m by 30 m. (b) 20 by 20 by 10 cm. (c) both 7.07. (d) (0.4, 1.8). (e) 90 dollars. (f) 4 by 8.")
    six = lambda n: 4 * n + 150 / n
    a(3, all(close(_low912(g, 0.1, 100), p, rel=1e-5) and close(g(p), v) for g, p, v in ((lambda x: 3 * x + 12 / x, 2, 12), (lambda x: 0.5 * x + 200 / x, 20, 20), (lambda x: 2 * x + 3 + 50 / x, 5, 23), (lambda x: x * x + 54 / x, 3, 27))) and rounds_to(6 + 20 / 6, "9.33") and min(range(1, 50), key=six) == 6 and six(6) == 49 and rounds_to(six(7), "49.43"), says="(a) 12 at 2. (b) 20 at 20. (c) 23 at 5. (d) 27 at 3. (e) 9.33 at the edge 6. (f) 49 at n = 6.")
    a(4, True, says="(a) Hang up. (b) One bus a day. (c) Stop the machines. (d) Remove the battery. (e) Turn all but one away. The repair always brings in what the first version left out.")
    filt = lambda n: n + 1236 / n**4
    a(5, close(_low912(lambda x: -x * (20 - 2 * x) ** 2, 0, 10), 10 / 3, rel=1e-5) and rounds_to(10 / 3 * (40 / 3) ** 2, "593") and max(range(0, 13), key=lambda y: (12 - y) * y * y) == 8 and 4 * 64 == 256 and rounds_to(_low912(filt, 1, 20), "5.48") and min(range(1, 20), key=filt) == 6 and rounds_to(filt(5), "6.98") and rounds_to(filt(6), "6.95") and lorry(50, 24) < lorry(49, 24), says="(a) 3.33 cm. (b) 4 and 8. (c) Divide by T, 18 days. (d) 6 filters. (e) 50, the edge.")
    lot = lambda x, m=1000, s=2, c=0.1: 100 * ((c * x + s) / (240 * m) + s / x)
    best = sqrt(240 * 1000 * 2 / 0.1)
    a(6, close(_low912(lot, 10, 1e5), best, rel=1e-5) and rounds_to(best, "2191") and rounds_to(lot(best), "0.183") and rounds_to(lot(1000), "0.2425") and rounds_to(lot(5000), "0.2492") and rounds_to(lot(1000) - lot(best), "0.059") and rounds_to(lot(5000) - lot(best), "0.066") and close(sqrt(240 * 4000 * 2 / 0.1), 2 * best) and rounds_to(200 / 240000, "0.0008"), says='(a) Y as above. (b) The two terms with X are equal at the best place. (c) 2,191 pieces, 0.183 cents and not 0.188, and 0.06 to 0.07 cents more at the two ends. (d) "Four-fold" is right, and the other sentence lacks the word "root". (e) S/(240M) is a constant and does not move the best X.')
    pay = lambda n: 40 * n if n <= 25 else n * (60 - 0.8 * n)
    a(7, close(pay(37), 1124.8) and close(pay(38), 1124.8) and all(pay(n) < 1124.8 - 1e-6 for n in range(1, 61) if n not in (37, 38)) and max(range(1, 61), key=lambda n: pay(n) - 6 * n) == 34 and close(pay(34) - 204, 911.2) and close(pay(33) - 198, 910.8) and close(pay(45), 1080) and close(pay(30), 1080) and close(pay(60), 720) and pay(18) == 720 and close(60 - 0.8 * 37.5, 30), says="(a) 40n up to 25, then n(60 − 0.8n). (b) 37 or 38 for the takings, 34 for what is left. (c) Both groups pay 1,080. (d) Both pay 720. The discount is given to everybody and grows without a limit. (e) A lowest price of 30 dollars.")
    area = lambda t: 100 * sin(rad(t)) * (1 + cos(rad(t)))
    a(8, close(_low912(lambda t: -area(t), 1, 179), 60, rel=1e-5) and rounds_to(area(60), "129.9") and close(area(90), 100) and 7.5 * 15 == 112.5 and rounds_to(450 / pi, "143.2") and rounds_to(100 * (1 - area(60) / (450 / pi)), "9") and close(_low912(lambda x: -(30 * x - 1.5 * x * x), 0, 15), 10, rel=1e-5) and rounds_to(area(45), "120.7") and rounds_to(area(75), "121.6"), says="(a) The angle avoids a root. (b) 60 degrees, 129.9 cm². (c) 100 and 112.5. (d) 9 per cent. (e) x = 10. No, because both letters may change together.")
    load = lambda s, lam: 2 * s + 8 * lam / s
    a(9, close(_low912(lambda s: load(s, 100), 1, 200), 20, rel=1e-5) and load(20, 100) == 80 and load(40, 400) == 160 and rounds_to(100 * 100 / 120, "83") and rounds_to(100 * 400 / 440, "91") and rounds_to(160 - load(sqrt(800), 200), "47") and rounds_to(load(100 / 0.99 - 100, 100), "794"), says="(a) s = 20, capacity 120, 280 dollars. (b) 83 per cent, 40 and 40. (c) 440, 91 per cent, the square root of the traffic. (d) 47 dollars a day. (e) 794 instead of 80. The objective had left out a cost.")
    river = lambda x, k=1: hyp(3, x) + k * hyp(5, 6 - x)
    j = 3 - sqrt(3)
    a(10, close(_low912(river, 0, 6), 2.25, rel=1e-5) and close(river(2.25), 10) and rounds_to(river(4), "10.39") and rounds_to(_low912(lambda x: river(x, 2), 0, 6), "3.85") and rounds_to(j, "1.268") and rounds_to(hyp(j, 0.732), "1.464") and rounds_to(hyp(6 - j, 5 - (1 + j)), "5.464") and rounds_to(1 + j + hyp(j, 2 - j) + hyp(6 - j, 4 - j), "9.196"), says="(a) x = 2.25, 10 km, equal angles. (b) The straight line to the mirror image. (c) 0.39 km, 4 per cent. (d) sin α = 2 sin β. (e) 9.196 km. The best of a family of plans need not be the best plan.")
    share = lambda k, m, n: (n * k**m + m * k**-n) / (m + n)
    a(11, all(abs(share(1 + h, m, n) - 1 - m * n * h * h / 2) < 40 * abs(h) ** 3 for m, n in ((1, 1), (2, 1), (1, 5)) for h in (0.01, -0.01, 0.003)) and rounds_to(share(1.1, 1, 5), "1.0202") and rounds_to(share(0.9, 1, 5), "1.0323") and rounds_to(1.1 ** (1 / 6), "1.016") and rounds_to(share(1.1, 1, 1), "1.0045"), says="(a) mA = nB, total A(1 + m/n). (b) By 1/(m + n) per cent. (c) About 1.6 per cent. (d) As shown. (e) 0.5, 1 and 2.5 per cent. The larger the powers, the less forgiving.")
    box = lambda x, p, q, v=1000: 2 * p * x * x + 4 * q * v / x
    a(12, all((lambda x: close(v / x**2 / x, p / q, rel=1e-4) and close(2 * (2 * p * x * x), 4 * q * v / x, rel=1e-4))(_low912(lambda x: box(x, p, q, v), 0.1, 200)) for p, q, v in ((1, 1, 1000), (2, 1, 700), (3, 5, 40))) and rounds_to(box(9, 1, 1), "606.4"), says="(a) dh = −(2h/x) dx. (b) px = qh, h/x = p/q. (c) 2px² against 4px². (d) Twice as high as wide. Carrying and stacking are missing. (e) The same shape.")
    luck = lambda r, n=10: r / n * sum(1 / k for k in range(r, n))
    a(13, all(rounds_to(luck(r), v) for r, v in ((2, "0.366"), (3, "0.399"), (4, "0.398"), (5, "0.373"))) and max(range(1, 10), key=luck) == 3 and max(range(1, 1000), key=lambda r: luck(r, 1000)) == 368 and close(_low912(lambda x: x * ln(x), 0.01, 1), 1 / e, rel=1e-5) and close(luck(9), 0.1), says="(a) Too little knowledge, or the best is gone. (b) r/(k − 1). (c) Add over k. (d) r = 3, with 0.399. (e) The share 1/e, and the chance is 1/e too. (f) It counts only the very best. Who wants a good flat should stop looking sooner.")

    a("paper, half a period", all(close((t - c) / t * (t - c) / 2 + c / t * (t - c / 2), t / 2) for t, c in ((53, 10), (20, 3), (128, 7))), says="All the C have gone.")
    mine = [_low912(lambda t: _save912(t)[i], 11, 400) for i in (0, 1)]
    a("paper, the two periods", rounds_to(mine[0], "53.3") and close(mine[0], sqrt(2 * 300 * 5 * (1 - 16 / 300)), rel=1e-5) and rounds_to(mine[1], "128") and rounds_to(1 - 16 / 300, "0.9467"), says="\\sqrt{2 \\cdot 300 \\cdot 5 \\cdot 0.9467} = 53.3")
    a("paper, the table", all(rounds_to(_save912(t)[0], u) and rounds_to(_save912(t)[1], v) for t, u, v in ((53.3, "1.286", "4.96"), (60, "1.288", "4.72"), (100, "1.350", "4.12"), (128, "1.419", "4.05"), (200, "1.672", "4.34"))), says="| 100 | 1.350 | 4.12 |")
    ratio = lambda mu: _low912(lambda t: _save912(t, mu, 0)[1], 11, mu) / _low912(lambda t: _save912(t, mu, 0)[0], 11, mu)
    a("paper, the root", rounds_to(sqrt(5.5), "2.35") and rounds_to(ratio(300), "1.80") and rounds_to(ratio(300000), "2.33"), says="the factor is 1.80 when μ is 300 minutes, and 2.33 when μ is 300,000")
    a("paper, the slips", 20e6 / 1e6 == 20 and rounds_to(1.419 / 1.286, "1.103") and rounds_to(4.96 / 4.05, "1.22") and rounds_to(100 * (4.96 - 4.05) / 4.96, "18"), says="that is 18 per cent")
    a("paper, saving your work", rounds_to(sqrt(36000) / 10, "19") and rounds_to(0.5 / 190, "0.0026") and rounds_to(190 / 72000, "0.0026") and rounds_to(3600 * (0.5 / 190 + 190 / 72000), "19") and close(10800 / 72000, 0.15), says="some 19 seconds in an hour")


# ----- 9.13 sketching a curve -----


def _root913(f, a, b):
    """A place between a and b where f changes its sign."""
    up = f(b) > 0
    for _ in range(200):
        m = (a + b) / 2
        if (f(m) > 0) == up:
            b = m
        else:
            a = m
    return (a + b) / 2


def _turns913(f, a, b, steps=20000):
    """The places between a and b where f changes from rising to falling or back, and where its bend changes."""
    h = (b - a) / steps
    xs = [a + (i + 0.5) * h for i in range(steps)]
    ys = [f(x) for x in xs]
    d1 = [ys[i + 1] - ys[i] for i in range(steps - 1)]
    d2 = [d1[i + 1] - d1[i] for i in range(steps - 2)]
    level = [xs[i + 1] for i in range(steps - 2) if (d1[i] > 0) != (d1[i + 1] > 0)]
    bends = [xs[i + 1] for i in range(steps - 3) if (d2[i] > 0) != (d2[i + 1] > 0)]
    return level, bends


@page(S + "sketching-a-curve-from-its-formula/")
def _(a):
    exp, ln, sqrt, e, tanh = math.exp, math.log, math.sqrt, math.e, math.tanh
    near = lambda got, want, tol=2e-3: len(got) == len(want) and all(abs(g - w) < tol for g, w in zip(got, want))

    pump = lambda x: 2 * x * x / sqrt(x**4 - 7.84 * x * x + 16)
    a("opening, the readings", [round(pump(x), 1) for x in (1, 6, 10, 14)] == [0.7, 2.2, 2.1, 2.0] and close(pump(2), 10), says="| shake | 0.7 | 2.2 | 2.1 | 2.0 |")
    a("opening, the level 2", close(pump(sqrt(16 / 7.84)), 2) and rounds_to(sqrt(16 / 7.84), "1.43") and all(pump(1.43 + k / 10) > 2 for k in range(1, 500)), says="x = 1.43")
    lv, bn = _turns913(pump, 0.01, 14)
    a("step 5, the pump", near(lv, [1 / sqrt(0.245)]) and len(bn) == 2 and rounds_to(1 / sqrt(0.245), "2.02") and rounds_to(pump(1 / sqrt(0.245)), "10.05") and close(1 - 7.84 * 0.245 + 16 * 0.245**2, 0.0396) and rounds_to(2 / sqrt(0.0396), "10.05"), says="0.0396")

    p36 = lambda x: -0.25 * (x + 3) * (x - 1) ** 2 * (x - 4)
    d36 = lambda x: -0.25 * (x - 1) * (4 * x * x - 5 * x - 23)
    r1, r2 = (5 - sqrt(393)) / 8, (5 + sqrt(393)) / 8
    a("step 1, lesson 3.6", all(close(_slope(p36, x), d36(x), rel=1e-6) for x in (-2.5, 0.3, 2, 4.4)) and rounds_to(r1, "-1.853") and rounds_to(r2, "3.103") and rounds_to(p36(r1), "13.66") and rounds_to(p36(r2), "6.05"), says="13.66 and 6.05")
    p37 = lambda x: (x * x - 4) / (x * x - 2 * x - 3)
    a("step 1, lesson 3.7", all(close(_slope(p37, x), -2 * (x * x - x + 4) / (x * x - 2 * x - 3) ** 2, rel=1e-5) for x in (-3, -1.5, 0, 1.4, 2.5, 5)) and rounds_to(p37(3.1), "13.7") and close(1.25 / 0.1, 12.5), says="The exact value at 3.1 is 13.7")

    sk = lambda x: x * x / 4 + 4 / x
    a("step 3, the skeleton", near(_turns913(sk, 0.2, 9)[0], [2]) and not _turns913(sk, -9, -0.2)[0] and close(sk(2), 3) and close(sk(-(16 ** (1 / 3))), 0, abs_=1e-9), says="The valley is at (2, 3)")

    ce = lambda x: x**3 * exp(-x)
    s3 = sqrt(3)
    lv, bn = _turns913(ce, -1, 9)
    a("step 4, the marks", near(lv, [3]) and near(bn, [0, 3 - s3, 3 + s3]) and rounds_to(3 - s3, "1.27") and rounds_to(3 + s3, "4.73") and rounds_to(ce(3 - s3), "0.57") and rounds_to(ce(3), "1.34") and rounds_to(ce(3 + s3), "0.93"), says="f(1.27) = 0.57, f(3) = 1.34, f(4.73) = 0.93")
    a("step 4, the slopes", rounds_to(_slope(ce, 3 - s3), "0.78") and rounds_to(_slope(ce, 3 + s3), "-0.34"), says="At 1.27 it is 0.78, and at 4.73 it is −0.34")
    a("step 8, the window", rounds_to(ce(-10) / 1e6, "-22"), says="−22 million")
    a("step 8, the ripple", close(1 + 100 / 50, 3) and close(1 - 100 / 50, -1), says="between −1 and 3")

    a("step 6, the starts", rounds_to(exp(-10), "0.000045") and rounds_to(exp(-5), "0.0067") and near(_turns913(lambda x: x * ln(x), 0.001, 1.2)[0], [1 / e]) and rounds_to(1 / e, "0.37"), says="x = \\tfrac1e = 0.37")
    a("step 7, the scale", all(near(_turns913(lambda x: x * exp(-k * x), 0, 6 / k)[0], [1 / k]) and near(_turns913(lambda x: x * exp(-k * x), 0, 6 / k)[1], [2 / k]) for k in (0.5, 1, 3)), says="\\tfrac{1}{ae}")
    a("step 7, the shape", [len(_turns913(lambda x: x**3 - k * x, -3, 3)[0]) for k in (-1, 0, 1, 3)] == [0, 0, 2, 2], says="a hill and a valley are born together")

    T = lambda s: 800 * s / (1 + 25 * s * s)
    lv, bn = _turns913(T, -1, 1)
    a("example 1, the sketch", near(lv, [-0.2, 0.2]) and near(bn, [-s3 / 5, 0, s3 / 5]) and close(T(0.2), 80) and close(T(s3 / 5), 40 * s3) and rounds_to(40 * s3, "69.3") and rounds_to(T(1), "30.8") and close(_slope(T, s3 / 5), -100, rel=1e-6), says="40\\sqrt3 = 69.3")
    a("example 1, the derivatives", all(close(_slope(T, s), 800 * (1 - 25 * s * s) / (1 + 25 * s * s) ** 2, rel=1e-5) and close(_second(T, s), 40000 * s * (25 * s * s - 3) / (1 + 25 * s * s) ** 3, rel=1e-3) for s in (0.05, 0.3, 0.7)), says="40{,}000\\,s\\,(25s^2 - 3)")
    q = sqrt(800**2 - 4 * 1500 * 60)
    a("example 1, the loads", rounds_to((800 - q) / 3000, "0.090") and rounds_to((800 + q) / 3000, "0.443") and close(T((800 - q) / 3000), 60) and rounds_to(T(0.5), "55.2") and close(T(0.4), 64), says="s = 0.090 or s = 0.443")

    D = lambda u: u * u / (u - 10)
    a("example 2, one fraction", all(close(D(u), u + 10 * u / (u - 10)) and close(D(u), u + 10 + 100 / (u - 10)) for u in (-5, 3, 15, 40)), says="u + 10 + \\tfrac{100}{u - 10}")
    a("example 2, hill and valley", near(_turns913(D, 11, 50)[0], [20], 3e-3) and near(_turns913(D, -20, 9)[0], [0], 3e-3) and close(D(20), 40), says="The valley is at (20, 40) and the hill at (0, 0)")
    walls = lambda d: ((d - sqrt(d * d - 40 * d)) / 2, (d + sqrt(d * d - 40 * d)) / 2)
    a("example 2, the walls", walls(45) == (15, 30) and rounds_to(walls(60)[0], "12.7") and rounds_to(walls(60)[1], "47.3") and 35 * 35 < 40 * 35, says="12.7 or 47.3 centimetres")

    bells = lambda d: lambda t: exp(-((t - d) ** 2) / 2) + exp(-((t + d) ** 2) / 2)
    d0 = 6.5 / 7
    a("example 3, one hill", rounds_to(d0, "0.929") and near(_turns913(bells(d0), -4.003, 4)[0], [0]) and len(_turns913(bells(1.5), -4.003, 4)[0]) == 3 and rounds_to(100 * (1 - bells(d0)(d0) / bells(d0)(0)), "9"), says="only 9 per cent lower")
    a("example 3, the bend in the middle", all(close(_second(bells(d), 0), 2 * (d * d - 1) * exp(-d * d / 2), rel=1e-4, abs_=1e-6) for d in (0.6, d0, 1, 1.5)), says="2\\,(d^2 - 1)\\,e^{-d^2/2}")

    five = {"a": (lambda x: (12 * x - x**3) / 8, -5, 5, [-2, 2], [0]), "b": (lambda x: 4 * x * x / (x * x + 3), -6, 6.01, [0], [-1, 1]), "c": (lambda x: (x * x + 5) / (x - 2), 2.2, 14, [5], []), "d": (lambda x: 1 / x - 1 / x**2, 0.2, 9, [2], [3]), "e": (lambda x: x * x * exp(-x), -1, 9, [0, 2], [2 - sqrt(2), 2 + sqrt(2)])}
    a("problem 2, the marks", all(near(_turns913(f, lo, hi)[0], ext) and near(_turns913(f, lo, hi)[1], inf) for f, lo, hi, ext, inf in five.values()) and near(_turns913(five["c"][0], -9, 1.8)[0], [-1]), says="Hill (−1, −2), valley (5, 10)")
    a(2, all(near(_turns913(f, lo, hi)[0], ext) and near(_turns913(f, lo, hi)[1], inf) for f, lo, hi, ext, inf in five.values()) and near(_turns913(five["c"][0], -9, 1.8)[0], [-1]), says="(a) Valley (−2, −2), hill (2, 2), inflection (0, 0). (b) Valley (0, 0), inflections (±1, 1). (c) Hill (−1, −2), valley (5, 10). (d) Hill (2, 1/4), inflection (3, 2/9). (e) Valley (0, 0), hill (2, 0.541), inflections at 0.586 and 3.414.")
    pe = five["e"][0]
    a("problem 2, the heights", rounds_to(pe(2), "0.541") and rounds_to(pe(2 - sqrt(2)), "0.191") and rounds_to(pe(2 + sqrt(2)), "0.384") and close(five["d"][0](3), 2 / 9) and close(five["c"][0](-1), -2) and close(five["c"][0](5), 10), says="(0.586, 0.191) and (3.414, 0.384)")
    a("problem 1, the checks", close(five["a"][0](1), 1.375) and rounds_to(five["b"][0](10), "3.88") and close(five["c"][0](0), -2.5) and close(five["d"][0](-1), -2) and rounds_to(pe(10), "0.0045"), says="f(10) = 3.88")
    a(1, close(five["a"][0](1), 1.375) and rounds_to(five["b"][0](10), "3.88") and close(five["c"][0](0), -2.5) and close(five["d"][0](-1), -2) and rounds_to(pe(10), "0.0045"), says="(a) A valley and a hill. (b) A valley at 0. (c) A hill on the left branch and a valley on the right one. (d) A hill beyond 1. (e) A valley at 0 and a hill to the right of it.")
    a.words(3)
    a.words(5)
    a("problem 4, values at 2", [round(v, 3) for v in (8 / 5, 4 / 17, 4 / 5, 8 / 17)] == [1.6, 0.235, 0.8, 0.471], says="1.6, 0.235, 0.8 and 0.471")
    a(4, [round(v, 3) for v in (8 / 5, 4 / 17, 4 / 5, 8 / 17)] == [1.6, 0.235, 0.8, 0.471], says="A: x³/(1 + x²). B: x²/(1 + x⁴). C: x²/(1 + x²). D: x³/(1 + x⁴).")

    ring = lambda t: (1 + t * t) ** -1.5
    volt = lambda t: 3 * t * (1 + t * t) ** -2.5
    a("problem 6, the voltage", all(close(-_slope(ring, t), volt(t), rel=1e-6) for t in (0.2, 0.5, 1.5)) and near(_turns913(volt, -3, 3)[0], [-0.5, 0.5]) and near(_turns913(ring, -3, 3.01)[1], [-0.5, 0.5]) and rounds_to(volt(0.5), "0.859") and rounds_to(ring(0.5), "0.716"), says="= 0.859")
    a(6, all(close(-_slope(ring, t), volt(t), rel=1e-6) for t in (0.2, 0.5, 1.5)) and near(_turns913(volt, -3, 3)[0], [-0.5, 0.5]) and near(_turns913(ring, -3, 3.01)[1], [-0.5, 0.5]) and rounds_to(volt(0.5), "0.859") and rounds_to(ring(0.5), "0.716"), says="(a) A hill (0, 1) with changes of bend at ±½. (b) U = 3t/$$(1+t^2)^{5/2}$$: zero at 0, hill of 0.859 at ½, valley at −½. The marks of g are the zeros and hills of U. (c) The second swing is shorter and higher.")
    a("problem 6, the check", rounds_to(ring(0.49), "0.7241") and rounds_to(ring(0.51), "0.7070") and rounds_to((0.7241 - 0.7070) / 0.02, "0.86", ) or abs((0.7241 - 0.7070) / 0.02 - 0.86) < 0.006, says="from 0.7241 to 0.7070, by 0.0171")

    V = lambda r: 1 / r**2 - 2 / r
    lv, bn = _turns913(V, 0.3, 6)
    a("problem 7, the landscape", near(lv, [1]) and near(bn, [1.5]) and close(V(1.5), -8 / 9) and close(V(2), -0.75) and close(V(2 / 3), -0.75) and close(V(0.5), 0, abs_=1e-12), says="0.667 and 2")
    a(7, near(lv, [1]) and near(bn, [1.5]) and close(V(1.5), -8 / 9) and close(V(2), -0.75) and close(V(2 / 3), -0.75) and close(V(0.5), 0, abs_=1e-12), says="(a) Wall at 0, zero at ½, valley (1, −1), inflection (1.5, −8/9), level 0 from below. (b) Between 0.667 and 2, an ellipse. For −1 a circle. (c) It comes in to 0.449 and leaves for good. (d) The first term rules near 0.")
    a("problem 7, the visitor", close(V(-2 + sqrt(6)), 0.5) and rounds_to(-2 + sqrt(6), "0.449"), says="-2 + \\sqrt6 = 0.449")

    a("problem 8, the marks", near(_turns913(lambda x: x**3 - 0.03 * x, -0.25, 0.25)[0], [-0.1, 0.1]) and near(_turns913(lambda x: 0.01 * x**3 - 3 * x, -22, 22)[0], [-10, 10], 5e-3) and near(_turns913(lambda x: x * exp(-50 * x), -0.01, 0.15)[0], [0.02]) and near(_turns913(lambda x: x + 0.0001 / x, 0.001, 0.05)[0], [0.01]), says="±0.25 by ±0.006")
    a(8, near(_turns913(lambda x: x**3 - 0.03 * x, -0.25, 0.25)[0], [-0.1, 0.1]) and near(_turns913(lambda x: 0.01 * x**3 - 3 * x, -22, 22)[0], [-10, 10], 5e-3) and near(_turns913(lambda x: x * exp(-50 * x), -0.01, 0.15)[0], [0.02]) and near(_turns913(lambda x: x + 0.0001 / x, 0.001, 0.05)[0], [0.01]), says="(a) ±0.25 by ±0.006. (b) ±22 by ±50. (c) −0.01 to 0.15 by −0.02 to 0.01. (d) ±0.05 by ±0.08. Other windows of about this size are as good.")
    a("problem 8, the heights", close(-0.001 + 0.003, 0.002) and close(10 - 30, -20) and rounds_to(0.02 / e, "0.00736") and rounds_to(sqrt(0.03), "0.173") and rounds_to(sqrt(300), "17.3") and 500 / ln(10) > 200, says="0.00736")

    P = lambda x: 90 * x * x / (x * x + 9) - 10 * x
    dP = lambda x: 1620 * x / (x * x + 9) ** 2 - 10
    x1, x2 = (9 - sqrt(45)) / 2, (9 + sqrt(45)) / 2
    top = _root913(dP, 1.7, 8)
    a("problem 9, the zeros", rounds_to(x1, "1.15") and rounds_to(x2, "7.85") and close(P(x1), 0, abs_=1e-9) and close(P(x2), 0, abs_=1e-9) and rounds_to(1.146 * 7.854, "9.00"), says="1.15 and 7.85")
    a("problem 9, the best sum", 4 < top < 4.1 and rounds_to(top, "4.1") and rounds_to(P(4.1), "17.6") and rounds_to(P(0.5), "-2.57") and rounds_to(1620 * s3 / 144, "19.5") and rounds_to(1620 * s3, "2806"), says="58.6 − 41 = 17.6 thousand")
    a(9, 4 < top < 4.1 and rounds_to(top, "4.1") and rounds_to(P(4.1), "17.6") and rounds_to(P(0.5), "-2.57") and rounds_to(1620 * s3 / 144, "19.5") and rounds_to(1620 * s3, "2806"), says="(a) An S-curve from 0 to 90, steepest at 1,730 euros. (b) A valley between 0 and 1,150 and a hill between 1,150 and 7,850. (c) About 4,100 euros, with a profit of about 17,600. (d) 500 euros is close to the worst choice.")
    a("problem 9, the table", [round(162 * x, 1) for x in (4, 4.1, 4.2)] == [648, 664.2, 680.4] and [round((x * x + 9) ** 2, 1) for x in (4, 4.1, 4.2)] == [625, 666.2, 709.7], says="| (x² + 9)² | 625 | 666.2 | 709.7 |")

    A = lambda t: 20 * t / (t * t + 4)
    B = lambda t: 2.5 * e * t * exp(-t / 2)
    a("problem 10, the same hill", close(A(2), 5) and close(B(2), 5) and near(_turns913(A, 0, 9)[0], [2]) and near(_turns913(B, 0, 9)[0], [2]) and rounds_to(2.5 * e, "6.80"), says="6.80t")
    a("problem 10, the table", [f"{A(t):.2f}" for t in (1, 3, 6, 12, 24)] == ["4.00", "4.62", "3.00", "1.62", "0.83"] and [f"{B(t):.2f}" for t in (1, 3, 6, 12)] == ["4.12", "4.55", "2.03", "0.20"] and rounds_to(B(24), "0.001"), says="| B | 4.12 | 4.55 | 2.03 | 0.20 | 0.001 |")
    a("problem 10, safe again", rounds_to(100 + sqrt(9996), "199.98") and rounds_to(_root913(lambda t: B(t) - 0.1, 3, 30), "13.7") and 199.98 / 24 > 8, says="13.7 hours")
    a(10, rounds_to(100 + sqrt(9996), "199.98") and rounds_to(_root913(lambda t: B(t) - 0.1, 3, 30), "13.7") and 199.98 / 24 > 8, says="(a) Both are 5 at t = 2, with a change from plus to minus. (b) A falls like 20/t and B like an exponential. A reading after 12 hours decides. (c) A, and about 200 hours. (d) The same hill does not mean the same curve. Look at the edges.")

    R, ga, gb = 0.08314, 3.64, 0.0427
    gas = lambda v, t: R * t / (v - gb) - ga / v**2
    qv = lambda v: 2 * ga * (v - gb) ** 2 / v**3
    a("problem 11, the border", near(_turns913(qv, gb, 0.4)[0], [3 * gb], 1e-3) and close(qv(3 * gb), 8 * ga / (27 * gb)) and rounds_to(8 * ga / (27 * R * gb), "303.8") and rounds_to(303.8 - 273.15, "30.7") or abs(303.8 - 273.15 - 30.65) < 1e-6, says="30.7 °C")
    lv = _turns913(lambda v: gas(v, 280), 0.06, 0.4)[0]
    a("problem 11, the bump", near(lv, [0.0954, 0.1851], 1e-3) and rounds_to(gas(lv[0], 280), "41.8") and rounds_to(gas(lv[1], 280), "57.2") and rounds_to(gas(0.1281, 303.8), "74", ) or abs(gas(0.1281, 303.8) - 73.94) < 0.01, says="295.8 - 221.8 = 74.0")
    a(11, near(lv, [0.0954, 0.1851], 1e-3) and rounds_to(gas(lv[0], 280), "41.8") and rounds_to(gas(lv[1], 280), "57.2") and rounds_to(gas(0.1281, 303.8), "74", ) or abs(gas(0.1281, 303.8) - 73.94) < 0.01, says="(a) ∞ and 0 from above. Nothing is forced. (b) Shown. (c) Two level places for RT < 8a/(27b), one at the border, none above. (d) 303.8 K = 30.7 °C. (e) More room and more pressure is unstable. The gas splits into liquid and vapour.")

    cub = lambda x: 2 * x**3 - 12 * x * x + 18 * x + 1
    a("problem 13, the cubic", near(_turns913(cub, -1, 5)[0], [1, 3]) and near(_turns913(cub, -1, 5)[1], [2]) and (cub(1), cub(2), cub(3)) == (9, 5, 1), says="hill (1, 9), valley (3, 1), inflection (2, 5)")
    a(13, near(_turns913(cub, -1, 5)[0], [1, 3]) and near(_turns913(cub, -1, 5)[1], [2]) and (cub(1), cub(2), cub(3)) == (9, 5, 1), says="(a) f″ is a slanting line. (b) $$g = au^3 + mu$$ is odd: half-turn symmetry about the point of inflection. (c) Shown. (d) The first kind: hill (1, 9), valley (3, 1), inflection (2, 5). (e) At x = 4, and again at x = 10.")
    g13 = lambda x: (x - 4) ** 3 - 27 * (x - 4)
    a("problem 13, the box", near(_turns913(g13, -3, 11)[0], [1, 7]) and g13(10) == g13(1), says="So x = 10")
    a("problem 12, the counts", len(_turns913(bells(1.5), -5.003, 5)[1]) == 4 and len(_turns913(lambda x: 1 / (1 + x * x), -5.003, 5)[1]) == 2 and rounds_to(1 / s3, "0.577"), says="at ±0.577")
    a(12, len(_turns913(bells(1.5), -5.003, 5)[1]) == 4 and len(_turns913(lambda x: 1 / (1 + x * x), -5.003, 5)[1]) == 2 and rounds_to(1 / s3, "0.577"), says="(a) f″ has at most n − 2 zeros. (b) f″ has odd degree and changes sign. (c) x⁴ and x⁴ − 6x². One is impossible. (d) At least two, and always an even number.")

    sig = lambda z: 1 / (1 + exp(-z))
    Sw = lambda u: u * sig(u)
    w = _root913(lambda u: u - 1 - exp(-u), 1, 2)
    keys, k = [], 1.25
    for _i in range(5):
        k = 1 + exp(-k)
        keys.append(round(k, 4))
    a("paper, the valley", keys == [1.2865, 1.2762, 1.2791, 1.2783, 1.2785] and near(_turns913(Sw, -6, 6)[0], [-w]) and rounds_to(w, "1.278") and rounds_to(-Sw(-w), "0.278") and close(w - Sw(w), -Sw(-w)), says="1.2865, 1.2762, 1.2791, 1.2783, 1.2785")
    a("paper, slope 1", close(Sw(w), 1) and close(_slope(Sw, w), 1, rel=1e-8) and all(close(1 - _slope(Sw, u), (1 - sig(u)) * (1 - Sw(u)), rel=1e-5, abs_=1e-8) for u in (-3, 0.5, 4)), says="the slope is 1 exactly where the curve has the height 1")
    z = _root913(lambda u: u * tanh(u / 2) - 2, 1, 4)
    a("paper, the steepest place", rounds_to(z, "2.399") and rounds_to(_slope(Sw, z), "1.0998") and rounds_to(_slope(Sw, -z), "-0.0998") and near(_turns913(Sw, -6, 6)[1], [-z, z]), says="u = ±2.399")
    a("paper, the letter", rounds_to(w / 0.1, "12.8") and rounds_to(-Sw(-w) / 0.1, "2.8") and all(close(x * sig(b * x), Sw(b * x) / b) for x in (-3, 1.3) for b in (0.1, 2)), says="The dip is at −12.8, and it is 2.8 deep")
    slip = 2 * sig(1) + sig(2) * (1 - 2 * sig(2))
    a("paper, the slip", rounds_to(slip, "0.791") and rounds_to(sig(2) + 2 * sig(2) * (1 - sig(2)), "1.091") and close(_slope(lambda x: x * sig(2 * x), 1), sig(2) + 2 * sig(2) * (1 - sig(2)), rel=1e-7) and rounds_to(2 * sig(1), "1.462"), says="1.462 − 0.671 = 0.791")
    soft = lambda x: ln(1 + exp(x))
    a("paper, softplus", close(soft(2) - 1, soft(-2) + 1) and rounds_to(ln(2), "0.693") and max((soft(x / 10) - max(x / 10, 0) for x in range(-50, 51))) == soft(0), says="ln 2 = 0.693")


# ----- 9.14 the mean value theorem -----


def _ceiling914(fa, fb, h, up, down=None):
    """The upper corner of the diamond between two readings: how far along the gap, and how high."""
    down = up if down is None else down
    s = (fb - fa + down * h) / (up + down)
    return s, fa + up * s


@page(S + "the-mean-value-theorem/")
def _(a):
    exp, ln, sqrt, sin, cos, pi = math.exp, math.log, math.sqrt, math.sin, math.cos, math.pi
    lg = math.log10
    near = lambda xs, ys, tol=5e-3: len(xs) == len(ys) and all(abs(x - y) < tol for x, y in zip(xs, ys))
    avg = lambda f, p, q: (f(q) - f(p)) / (q - p)

    a("the diver", close((27.0 - 5.4) / 2, 10.8) and close(5.4 / 9 * 60, 36) and close(120 - 72, 48), says="looked for the boat for 48 seconds")
    a("step 1, three examples", avg(lambda x: x * x, 1, 5) == 6 and avg(lambda x: x**3, -1, 2) == 3 and avg(lambda x: x**3, -2, 2) == 4 and rounds_to(sqrt(4 / 3), "1.155"), says="3x² = 4 gives x = 1.155 and x = −1.155")
    f = lambda x: 3**x - 2 * x - 1
    lv = _turns913(f, -6, 5)[0]
    a("step 2, the count", close(f(0), 0) and close(f(1), 0) and rounds_to(2 / ln(3), "1.820") and near(lv, [ln(2 / ln(3)) / ln(3)]) and f(-6) > 0 and f(5) > 0, says="= 1.820$$")
    a("step 4, the corner", close(_ceiling914(-5.4, -5.4, 2, 9)[1], 3.6) and close(5.4 + 9, 14.4), says="somewhere between −3.6 and 14.4 metres")
    a("step 4, the sampling", close(9 * (1 / 9) / 2, 0.5) and rounds_to(60 / 9, "6.7"), says="which is 6.7 seconds")
    a("step 5, the root", close(10.2**2, 104.04) and rounds_to(10 + 4 / 20.4, "10.1961") and 10.1960 < sqrt(104) < 10.2 and rounds_to(sqrt(104), "10.1980"), says="10.1960 and 10.2")
    a("step 5, one per cent", rounds_to(0.01 / 1.01, "0.00990") and all(x / (1 + x) <= ln(1 + x) <= x for x in (0.001, 0.01, 0.5, 3, 40)), says="between 0.00990 and 0.01000")
    x = 0.5
    r = (x, 1 - x**2 / 2, x - x**3 / 6, 1 - x**2 / 2 + x**4 / 24, x - x**3 / 6 + x**5 / 120)
    a("step 5, the ladder", r[2] < sin(x) < r[4] < r[0] and r[1] < cos(x) < r[3] and rounds_to(r[2], "0.479167") and 0.479427 < r[4] < 0.479428, says="between 0.479167 and 0.479428")
    p = 0.7390851332151607
    v = 1.0
    for _i in range(20):
        v = cos(v)
    a("step 6, the cosine key", close(cos(p), p) and rounds_to(cos(1), "0.5403") and rounds_to(sin(1), "0.8415") and rounds_to(1 - p, "0.2609") and rounds_to(0.8415**20 * 0.2609, "0.0083") and rounds_to(abs(v - p), "0.0001") and rounds_to(sin(p), "0.67"), says="0.8415^{20} \\cdot 0.2609 = 0.0083")
    a("step 6, when to stop", rounds_to(0.98 / 0.02 * 0.001, "0.049") and close(0.5 / 0.5, 1), says="an error of 0.049")
    a("step 7, the list", close(avg(math.cbrt, -1, 8), 1 / 3) and close(_slope(math.cbrt, 1), 1 / 3, rel=1e-8) and avg(lambda x: x**3, 0, 3) == 9 and 3 * 1.5**2 == 6.75 and (0 + 27) / 2 == 13.5 and rounds_to(sqrt(3), "1.73") and rounds_to(sqrt(4 / 3), "1.155"), says="The place is c = 1.73")

    n1 = 4 / 0.004
    steps = [math.ceil(exp(-k) / 0.004 - 1e-9) for k in range(4)]
    a("example 1, the steps", close(n1, 1000) and steps == [250, 92, 34, 13] and sum(steps) == 389 and [f"{exp(-k):.4f}" for k in (1, 2, 3)] == ["0.3679", "0.1353", "0.0498"], says="Together 389 steps")
    a("example 1, the spacings", rounds_to(0.004 / 0.3679, "0.01087") and rounds_to(0.004 / 0.1353, "0.02956") and rounds_to(0.004 / 0.0498, "0.0803"), says="| 4th | 0.0498 | 0.0803 | 13 |")
    a("example 1, the lines", rounds_to(sqrt(0.016), "0.1265") and rounds_to(4 / 0.1265, "31.6") and rounds_to((1 + exp(-0.125)) / 2 - exp(-0.0625), "0.001835") and rounds_to(1 - exp(-0.002), "0.001998") and 0.125**2 / 8 < 0.002, says="an error of 0.001835")

    ka, kb = 0.0000541, 0.0000251
    g = lambda u: -2 * lg(ka + kb * u)
    dg = lambda u: -2 / ln(10) * kb / (ka + kb * u)
    a("example 2, the slope", close(dg(6), _slope(g, 6), rel=1e-6) and rounds_to(-dg(5), "0.1214") and all(-dg(5) >= -dg(5 + i / 10) for i in range(51)), says="So k = 0.1214")
    a("example 2, the range", rounds_to(g(5), "7.491") and rounds_to(g(10), "7.031") and rounds_to(g(5) - 5, "2.49") and rounds_to(g(10) - 10, "-2.97"), says="F(5) = 2.49")
    u = [5.0]
    for _i in range(40):
        u.append(g(u[-1]))
    fix = u[-1]
    a("example 2, three rounds", [f"{q:.4f}" for q in u[1:4]] == ["7.4914", "7.2319", "7.2556"] and rounds_to(5 * 0.1214**2, "0.074") and rounds_to(5 * 0.1214**3, "0.0089") and rounds_to(fix, "7.2536") and rounds_to(0.1214 / 0.8786 * 0.0237, "0.0033") and rounds_to(u[3] - fix, "0.0020"), says="5 \\to 7.4914 \\to 7.2319 \\to 7.2556")
    a("example 2, the pressure", rounds_to(1 / 7.2556**2, "0.0190") and close(0.0190 * 5000 * 125, 11875) and rounds_to(11875 / 9810, "1.2") and rounds_to(100 * 2 * 0.01 / 7.2556, "0.3"), says="= 11,875 pascals")
    back = lambda q: (10 ** (-q / 2) - ka) / kb
    w = [7.25]
    for _i in range(5):
        w.append(back(w[-1]))
    a("example 2, the other way", rounds_to(w[1], "7.292") and rounds_to(w[2], "6.843") and rounds_to(w[3], "12.94") and rounds_to(w[4], "-2.14") and rounds_to(w[5] / 1000, "469") and rounds_to(1 / dg(fix), "-10.8") and rounds_to(dg(fix), "-0.0923"), says="7.25 \\to 7.292 \\to 6.843 \\to 12.94 \\to -2.14")
    chord = lambda t: 2 * 60 * abs(sin(pi * t / 60))
    a("example 3, the table", [f"{abs(chord(t)):.1f}" for t in (60, 30, 20, 10, 5)] == ["0.0", "120.0", "103.9", "60.0", "31.1"] and [f"{abs(chord(t)) / t:.1f}" for t in (60, 30, 20, 10, 5)] == ["0.0", "4.0", "5.2", "6.0", "6.2"] and rounds_to(2 * pi, "6.28"), says="| 20 s | 103.9 m | 5.2 m/s |")
    a("mistake 9", (-1) ** 3 + 3 + 5 == 7 and 1 - 3 + 5 == 3, says="both places lie above the axis")

    a(1, avg(lambda x: x * x - 3 * x, 1, 6) == 4 and avg(sqrt, 4, 36) == 1 / 8 and close(avg(lambda x: 1 / x, 2, 18), -1 / 36) and avg(lambda x: x**3, -2, 4) == 12, says="(a) 3.5, the middle. (b) 16, not the middle (20). (c) 6, not the middle (10). (d) 2, not the middle (1); −2 does not count, because it is an end.")
    a(2, close(avg(lambda x: abs(x - 2), 0, 5), 0.2) and close(avg(math.cbrt, -8, 8), 0.25) and rounds_to((4 / 3) ** 1.5, "1.54") and close(_slope(math.cbrt, (4 / 3) ** 1.5), 0.25, rel=1e-7) and close(_slope(lambda x: sqrt(4 * x - x * x), 2), 0, abs_=1e-9), says="(a) not allowed, and no c. (b) not allowed, yet c = 1.54 and c = −1.54. (c) not allowed, and no c. (d) allowed, c = 2.")
    f3 = lambda x: 2**x - x * x
    z = _root913(f3, -1, 0)
    a(3, f3(2) == 0 == f3(4) and rounds_to(z, "-0.7667") and rounds_to(0.7667**2, "0.5878") and rounds_to(2**-0.7667, "0.5878") and ln(1) - 1 + 2 == 1, says="(a) one. (b) two. (c) three: 2, 4 and −0.7667.")
    a("problem 3, the counts", len(_turns913(lambda x: x**5 + 2 * x - 1, -3.001, 3)[0]) == 0 and near(_turns913(lambda x: ln(x) - x + 2, 0.01, 9)[0], [1]), says="**Exactly two**")
    a(4, 7 + 1 / 14.2 < sqrt(50) < 7 + 1 / 14 and 7.0704 < 7 + 1 / 14.2 and 7 + 1 / 14 < 7.0715 and 0.1742 < 0.1 / 1.1 + 0.1 / 1.2 < ln(1.2) < 0.1 + 0.1 / 1.1 < 0.19092 and rounds_to(pi / 180, "0.01745"), says="(a) 7.0704 and 7.0715. (b) 0.1667 and 0.2. (c) 0.1742 and 0.1909. (d) 0.01745. With more and shorter pieces the two bounds in (c) close in on ln 1.2 from both sides. That is how Stage 10 begins.")
    a("problem 4, half as wide", rounds_to(0.2 - 0.2 / 1.2, "0.0333") and rounds_to(0.1 + 0.1 / 1.1 - 0.1 / 1.1 - 0.1 / 1.2, "0.0167"), says="was 0.0333 and is now 0.0167")
    r5 = [(36 + s * sqrt(36**2 - 48 * 22)) / 24 for s in (-1, 1)]
    a(5, 1 / (1.5 - 1) == 2 and 1 / (1.5 - 2) == -2 and rounds_to(r5[0], "0.85") and rounds_to(r5[1], "2.15"), says="true are (c), (e) and (f). False are (a), (b) and (d).")
    a(6, close(12 / 80 * 60, 9) and close(560 - 540, 20) and rounds_to(12 / (8.75 / 60), "82.3") and rounds_to(12 / (560 / 3600), "77.1"), says="(a) 9 minutes. (b) It was 80 at every moment. (c) Yes, for at most 20 seconds. (d) At some moment it did 82.3, so one of the assumptions is wrong.")
    s, top = _ceiling914(812, 816, 10, 6, 4)
    s2, low = _ceiling914(-812, -816, 10, 4, 6)
    a(7, close(s, 4.4) and close(top, 838.4) and close(s2, 5.6) and close(-low, 789.6) and close(_ceiling914(0, 0, 1, 6, 4)[1], 2.4) and rounds_to(5 / 2.4, "2.08") and close(2.4 * 2, 4.8), says="(a) 838.4 degrees. (b) 789.6 degrees. (c) The log does not exclude a spoiled glaze. (d) Every two minutes (at most 2.08).")
    big, stop = {}, {}
    for c in (3, 1.2):
        S0, n = 1.0, 0
        while True:
            S1 = 1 - exp(-c * S0)
            n += 1
            if S0 - S1 < 0.001:
                break
            S0 = S1
        stop[c] = (S1, S0 - S1)
        for _i in range(2000):
            S1 = 1 - exp(-c * S1)
        big[c] = S1
    a(8, rounds_to(big[3], "0.9405") and rounds_to(stop[3][0], "0.94053") and rounds_to(big[1.2], "0.3137") and rounds_to(stop[1.2][0], "0.3179") and rounds_to(stop[1.2][1], "0.0009") and rounds_to(3 * 0.05952, "0.1786"), says="(a) c(1 − S). (b) k = 0.179 and about 0.82; the second answer is off by about 0.004. (c) g′ falls, so its value at the solution is the largest on the way, and the estimate becomes a guarantee. (d) The program stays at 0, a fixed point that repels.")
    a("problem 8, the factors", rounds_to(1.2 * (1 - 0.3179), "0.8185") and rounds_to(0.8185 / 0.1815, "4.5") and rounds_to(1.2 * (1 - big[1.2]), "0.8236") and rounds_to(0.8236 / 0.1764, "4.67") and rounds_to(0.1786 / 0.8214, "0.22") and rounds_to(stop[1.2][0] - big[1.2], "0.004"), says="the factor is 4.67")
    D = lambda t: 1000 * 1.03**t - 1000 - 36 * t
    a(9, rounds_to(1000 * ln(1.03), "29.56") and D(12) < 0 < D(13) and rounds_to(_root913(D, 12, 13), "12.93") and near(_turns913(D, 0, 40)[0], [6.67], 0.01) and rounds_to(-D(7), "22.13") and rounds_to(ln(1.218) / ln(1.03), "6.67"), says="(a) the second, 36 against 29.56 euros a year. (b) D′ has at most one zero, so D has at most two. (c) In the 13th year. (d) After 6.67 years, just before the saver looked.")
    a("problem 9, the accounts", rounds_to(1000 * 1.03**12, "1425.76") and rounds_to(1000 * 1.03**13, "1468.53") and 1000 + 36 * 12 == 1432 and 1000 + 36 * 13 == 1468, says="1,468.53 and 1,468")
    up = [52, 57, 63, 60, 54]
    a(10, [round(_ceiling914(q, r_, 10, 0.8)[1], 6) for q, r_ in zip(up, up[1:])] == [58.5, 64, 65.5, 61] and close(_ceiling914(63, 62, 3, 0.8)[1], 63.7) and close(_ceiling914(62, 60, 7, 0.8)[1], 63.8) and close(_ceiling914(63, 60, 10, 0.8)[0], 3.125) and close((60 - 49) / 10, 1.1), says="(a) 58.5, 64, 65.5 and 61. (b) The first and the last. (c) 64. (d) At most one point can be gained. (e) Their readings refute the 0.8.")
    L = 63 / ln(6.25)
    a(11, sqrt(12 * 75) == 30 and rounds_to(ln(6.25), "1.8326") and rounds_to(L, "34.38") and (12 + 75) / 2 == 43.5 and rounds_to(sqrt(100 + 1 / 3), "10.01665") and rounds_to(sqrt(100 + 0.01 / 3), "10.000167") and close(avg(lambda x: x**3, 9, 11), 301), says="(a) as shown. (b) $$\\tfrac{b - a}{\\ln b - \\ln a}$$; 30, 34.38 and 43.5. (c) s ≤ sinh s ≤ s cosh s, by two races. (d) $$\\sqrt{m^2 + d^2/3}$$; 0.01665 and 0.000167. (e) It shrinks with the square of the length.")
    a("problem 11, the two races", all(t <= math.sinh(t) <= t * math.cosh(t) for t in (0.01, 0.5, 2, 6)), says="s ≤ sinh s ≤ s cosh s")
    W = lambda q: -100 * q - 40 + 60 / q + 60 / q**2 + 60 / q**3
    irr = _root913(W, 2, 1)
    f12 = lambda x: x**7 - 3 * x * x + 1
    a(12, rounds_to(100 * (irr - 1), "9.8") and f12(0) == 1 and f12(1) == -1 and f12(2) > 0 and f12(-2) < 0 and len([1 for i in range(-400, 400) if f12((i + 0.5) / 100) * f12((i + 1.5) / 100) < 0]) == 3, says="(a) W falls, so at most one zero. (b) W′ has at most one zero, so W has at most two. (c) Induction on the number of changes: each step loses one change and allows one zero more. (d) Three real zeros, two of them positive, and four that are not real.")
    V = lambda q: -100 * q**3 + 220 * q * q - 61 * q - 66
    a("problem 12, the pit", abs(V(1.1)) < 1e-9 and abs(V(1.5)) < 1e-9 and rounds_to(-40 / 1.098, "-36.43") and rounds_to(60 / 1.098**2, "49.77") and rounds_to(60 / 1.098**3, "45.33") and rounds_to(60 / 1.098**4, "41.28"), says="Lesson 7.10 found two")
    h = pi / 180
    a(13, rounds_to(h * h / 8, "0.0000381") and rounds_to(h * h, "0.00030462") and rounds_to(sin(89.5 * h) - (sin(89 * h) + 1) / 2, "0.0000381") and all(sin((k + 0.5) * h) > (sin(k * h) + sin((k + 1) * h)) / 2 for k in range(180)), says="(a) $$\\tfrac{h^2}{4}$$. (b) F has at least three zeros, so F″ has at least one. (c) as shown. (d) at most 0.0000381. (e) Too small, because the curve is a dome.")
    a("problem 13, the middle", rounds_to(sin(89 * h), "0.99984770") and rounds_to((sin(89 * h) + 1) / 2, "0.99992385") and rounds_to(sin(89.5 * h), "0.99996192"), says="0.99996192")

    crit = lambda y: -y if y <= 2 else (-2 if y <= 3 else y - 5)
    a("paper, the critic", close((crit(0) + crit(6)) / 2 - (crit(2) + crit(3)) / 2, 2.5), says="No critic can beat 2.5")
    a("paper, the chance", rounds_to((1 / 3 + 1 / 4) / 4, "0.146") and close(0.99 + 0.01 * 20, 1.19), says="= 0.146$$")
    best = lambda d: max((v_ / 1000 * d - 10 * (v_ / 1000 - 1) ** 2, v_ / 1000) for v_ in range(0, 4000))[1]
    a("paper, work it", close(best(1), 1.05) and close(best(3), 1.15) and close(best(20), 2) and close(1.15 * 3 - 10 * 0.0225, 3.225) and close(1.3 * 3 - 0.9, 3), says="= 3.225")


# ----- 9.15 L'Hopital's rule -----


@page(S + "lhopitals-rule/")
def _(a):
    exp, ln, sqrt, sin, cos, tan, pi = math.exp, math.log, math.sqrt, math.sin, math.cos, math.tan, math.pi
    sinh, cosh = math.sinh, math.cosh
    at = lambda q, x, limit, tol: abs(q(x) - limit) < tol

    plain = lambda v: 0.01 * (10 - v) / (exp((10 - v) / 10) - 1)
    a("the table of rates", [f"{plain(v):.4f}" for v in (0, 5, 15, 20)] == ["0.0582", "0.0771", "0.1271", "0.1582"], says="| rate | 0.0582 | 0.0771 | error | 0.1271 | 0.1582 |")
    a("three repairs", rounds_to((0.0771 + 0.1271) / 2, "0.1021") and rounds_to(plain(9.999999999999998), "0.08") and at(plain, 10.001, 0.1, 1e-5), says="The program answers 0.08.")
    a("step 1, the nerve", close(-0.01 / -0.1, 0.1) and close(_slope(lambda v: 0.01 * (10 - v), 10), -0.01, rel=1e-6) and close(_slope(lambda v: exp((10 - v) / 10) - 1, 10), -0.1, rel=1e-6), says="\\frac{-0.01}{-0.1} = 0.1")
    a("step 1, four quotients", at(lambda x: (exp(2 * x) - 1) / ln(1 + x), 1e-6, 2, 1e-5) and at(lambda x: (sqrt(9 + x) - 3) / x, 1e-5, 1 / 6, 1e-5) and at(lambda x: (x**3 - 8) / (x * x + x - 6), 2.00001, 12 / 5, 1e-4) and at(lambda x: cos(x) / (x - pi / 2), pi / 2 + 1e-5, -1, 1e-6), says="| 12 and 5 | $$\\tfrac{12}{5}$$ |")
    a("step 2, one round is enough", at(lambda x: (exp(x) - 1) / (x * x + x), 1e-6, 1, 1e-5), says="The limit is 1, and you have finished.")
    a("step 2, three rounds", at(lambda x: (x - sin(x)) / x**3, 0.01, 1 / 6, 1e-6) and at(lambda x: (1 - cos(x)) / x**2, 0.001, 0.5, 1e-6), says="The limit is $$\\tfrac16$$.")
    a("step 3, the lorry", close((90 / 60 + 2) / 1, 3.5) and rounds_to(92 / 60, "1.533") and rounds_to(902 / 600, "1.503"), says="| 10 hours | 902 km | 600 km | 1.503 |")
    a("step 3, the long run", rounds_to(exp(10) / 1000, "22.026") and rounds_to(100**3 / exp(10), "45.4") and at(lambda x: ln(x) / sqrt(x), 1e14, 0, 1e-5) and at(lambda x: x**3 / exp(x / 10), 600, 0, 1e-15), says="= 45.4$$")
    a("step 4, the product", at(lambda x: x * ln(x), 1e-9, 0, 1e-7) and at(lambda x: x**x, 1e-9, 1, 1e-7) and at(lambda x: x ** (1 / x), 1e9, 1, 1e-7) and rounds_to(math.e ** (1 / math.e), "1.44"), says="It rises to 1.44 at e first.")
    a("step 4, the difference", at(lambda x: 1 / ln(x) - 1 / (x - 1), 1.0001, 0.5, 1e-4), says="\\frac{1}{\\ln x + 2} \\longrightarrow \\frac12")
    a("step 4, the power", at(lambda x: (1 + sin(2 * x)) ** (1 / x), 1e-6, exp(2), 1e-4) and rounds_to(exp(2), "7.39"), says="e² = 7.39")
    a("step 4, any number", all(close(x ** (3 / ln(x)), exp(3), rel=1e-12) for x in (0.5, 1e-3, 1e-9)), says="the expression is the constant $$e^c$$")
    meter = lambda t: 12 * t + 6 / pi * (1 - cos(2 * pi * t))
    a("step 5, the meter", close(_slope(meter, 0.3), 12 + 12 * sin(0.6 * pi), rel=1e-6) and at(lambda t: meter(t) / t, 1e5 + 0.5, 12, 1e-4), says="E'(t) = 12 + 12\\sin 2\\pi t")
    a("step 5, the circle and the worse", at(lambda x: x / sqrt(x * x + 1), 1e5, 1, 1e-9) and at(lambda x: exp(-1 / x) / x, 0.02, 0, 1e-15), says="satisfies $$L = \\tfrac1L$$")
    a("step 5, first terms", at(lambda x: (exp(3 * x) - 1) * sin(x) ** 2 / (x * x * ln(1 + 2 * x)), 1e-6, 1.5, 1e-5), says="The limit is $$\\tfrac32$$, and nobody")
    q = lambda u: u / math.expm1(u)
    a("step 7, Chen", rounds_to((10 - 9.999999999999998) / 10 * 1e16, "1.8") and exp((10 - 9.999999999999998) / 10) - 1 == 2.0**-52 and rounds_to(2.0**-52 * 1e16, "2.2") and rounds_to(2.22 / 1.776, "1.25"), says="25 per cent too large")
    a("step 7, the slope", at(lambda u: (q(u) - 1) / u, 1e-5, -0.5, 1e-5) and at(lambda u: (q(u) - 1 + u / 2) / u**2, 0.01, 1 / 12, 1e-5), says="The next term, found in the same way with more patience, is $$\\tfrac{u^2}{12}$$")
    cross = 1.2e-15 ** (1 / 3)
    a("step 7, where to change over", rounds_to(cross * 1e5, "1.06") and 1e-16 / 1e-5 < 1.01e-11 and 1e-10 / 12 < 1e-11, says="about one part in $$10^{11}$$")
    a("step 7, Ben", rounds_to(0.1 * (1 + 0.25 / 12), "0.1021") and (plain(9) + plain(11)) / 2 - 0.1 < 0.0001, says="0.1 \\cdot \\left(1 + \\tfrac{0.25}{12}\\right) = 0.1021")

    st = lambda x: x + sin(x) * cos(x)
    x = 40.3
    a("derivation, Stolz", close(_slope(st, x), 2 * cos(x) ** 2, rel=1e-6) and close(_slope(lambda t: exp(sin(t)) * st(t), x), exp(sin(x)) * cos(x) * (2 * cos(x) + st(x)), rel=1e-6) and rounds_to(exp(-1), "0.37") and rounds_to(exp(1), "2.72"), says="swings between 0.37 and 2.72")
    a("derivation, two places", close(3 * (1 / sqrt(3)) ** 2, 1) and close(2 * 0.5, 1), says="the first is at $$\\tfrac{x}{\\sqrt 3}$$")

    w = lambda n: 100 / (n - 1) * (10 ** (n - 1) - 1)
    a("example 1, the table", [f"{w(n):.1f}" for n in (1.4, 1.2, 1.1, 1.05, 1.01)] == ["378.0", "292.4", "258.9", "244.0", "232.9"] and rounds_to(100 * ln(10), "230.3"), says="| W | 378.0 | 292.4 | 258.9 | 244.0 | 232.9 | 230.3 |")
    a("example 1, the slope", rounds_to(ln(10) ** 2, "5.302") and rounds_to(50 * ln(10) ** 2, "265") and rounds_to(265 * 0.05, "13.3") and rounds_to(230.3 + 13.3, "243.6") and rounds_to((378 - 230.3) / 3.78, "39") and at(lambda n: (w(n) - 100 * ln(10)) / (n - 1), 1.0001, 50 * ln(10) ** 2, 0.1), says="230.3 + 13.3 = 243.6")
    full = lambda s, m=4: s**m * (1 - s) / (1 - s ** (m + 1))
    cars = lambda s: s / (1 - s) - 5 * s**5 / (1 - s**5)
    a("example 2, the share", rounds_to(full(0.5), "0.0323") and at(full, 1.00001, 0.2, 1e-5) and close(full(0.7), 0.7**4 / sum(0.7**k for k in range(5))), says="= 0.0323 \\end{aligned}$$")
    a("example 2, the cars", at(cars, 1.001, 2, 0.01) and close(cars(0.6), sum(k * 0.6**k for k in range(5)) / sum(0.6**k for k in range(5))) and 1 - 25 + 24 == 0 and -1 - 5 + 6 == 0, says="\\longrightarrow \\frac{20}{10} = 2")
    a("example 2, the crowd", at(full, 1e4, 1, 2e-4) and at(lambda s: s * (1 - full(s)), 1e4, 1, 2e-4), says="One car in the time of one wash")
    a("example 2, the choice", rounds_to(1 / 6, "0.167") and rounds_to(0.8333**4, "0.4822") and rounds_to((1 / 1.2) ** 4, "0.4823") and rounds_to((1 / 1.2) ** 5, "0.4019") and rounds_to(full(1 / 1.2), "0.134") and rounds_to(0.4823 * 0.1667, "0.0804"), says="13.4 per cent are lost in place of 16.7")
    age = lambda life: life - 5 / math.expm1(5 / life)
    a("example 3, the wrong turn", rounds_to(5 / 2.4, "2.083") and rounds_to(exp(2.083), "8.03") and rounds_to(age(2.4), "1.69") and rounds_to(5 / 7.03, "0.711"), says="= 2.4 - 0.711 = 1.69")
    a("example 3, the ceiling", at(age, 1e5, 2.5, 1e-3), says="come back after 2.5 years on average")
    life = lambda m: 25 / (12 * (2.5 - m))
    a("example 3, the life", close(12 * 0.1 / 5, 0.24) and close(0.24 / 5, 0.048) and [f"{life(m):.1f}" for m in (2.3, 2.4, 2.45)] == ["10.4", "20.8", "41.7"] and rounds_to(5 * (1 / 0.24 - 1 / math.expm1(0.24)), "2.400"), says="| mean life in years | 10.4 | 20.8 | 41.7 | without end |")
    a("example 3, the uncertainty", rounds_to(5 / sqrt(12) / 10, "0.14") and 9 < 25 / 12 / (2.5 - 2.27) < 11 and rounds_to(100 * (1 - exp(-0.24)), "21") and rounds_to(100 * (1 - exp(-5 / 2.4)), "88"), says="21 per cent, and for a mean life of 2.4 years 88 per cent")
    a("example 3, close", rounds_to(1 / 0.24, "4.16667") and rounds_to(1 / math.expm1(0.24), "3.68665"), says="4.16667 - 3.68665 = 0.48002")
    a("pitfall 9", rounds_to(30**3 / exp(3) / 1000, "1.344"), says="at x = 30 it is 1,344")

    a(1, at(lambda x: (x**5 - 1) / (x**3 - 1), 1.00001, 5 / 3, 1e-4) and at(lambda x: (exp(4 * x) - 1) / sin(2 * x), 1e-6, 2, 1e-5) and at(lambda x: tan(3 * x) / ln(1 + x), 1e-6, 3, 1e-5) and at(lambda x: (5**x - 2**x) / x, 1e-7, ln(2.5), 1e-5) and at(lambda x: (1 - cos(x)) / (x + x * x), 1e-5, 0, 1e-5) and rounds_to(ln(2.5), "0.916") and rounds_to(0.61051 / 0.331, "1.844"), says="(a) $$\\tfrac53$$. (b) 2. (c) 1. (d) 3. (e) ln 2.5. (f) 0. (g) none.")
    a(2, at(lambda x: (x - ln(1 + x)) / x**2, 1e-4, 0.5, 1e-4) and at(lambda x: (tan(x) - x) / x**3, 0.001, 1 / 3, 1e-4) and at(lambda x: (cosh(x) - cos(x)) / x**2, 0.001, 1, 1e-6) and at(lambda x: (2 * sinh(x) - 2 * x) / (x - sin(x)), 0.01, 2, 1e-3) and rounds_to((tan(0.1) - 0.1) / 0.001, "0.3347") and rounds_to((0.1 - ln(1.1)) / 0.01, "0.4690"), says="(a) two rounds, $$\\tfrac12$$. (b) three rounds, or one and a known limit, $$\\tfrac13$$. (c) two rounds, 1. (d) three rounds, 2.")
    a(3, at(lambda x: ln(x) ** 2 / x, 1e8, 0, 1e-5) and at(lambda x: exp(x) / (exp(x) + x), 40, 1, 1e-12) and at(lambda x: ln(1 + exp(x)) / x, 100, 1, 1e-9) and at(lambda x: (x * x + 3 * x) / 2**x, 60, 0, 1e-12) and at(lambda x: (2 * x + cos(x)) / x, 1e6, 2, 1e-5) and rounds_to(13.8155**2 / 1e6, "0.00019"), says="(a) 0. (b) 1. (c) 1. (d) 0. (e) 2, but not by the rule.")
    a(4, at(lambda x: x * x * ln(x), 1e-5, 0, 1e-8) and at(lambda x: x * sin(3 / x), 1e4, 3, 1e-6) and at(lambda x: 1 / x - 1 / sin(x), 1e-3, 0, 1e-3) and at(lambda x: cos(x) ** (1 / x**2), 0.01, exp(-0.5), 1e-4) and rounds_to(exp(-0.5), "0.6065") and at(lambda x: (exp(x) + x) ** (1 / x), 50, math.e, 1e-6) and rounds_to(0.99995**10000, "0.6065"), says="(a) 0. (b) 3. (c) 0. (d) $$e^{-1/2}$$. (e) e.")
    a(5, at(lambda x: ln(1 + x) / (x * x + 2 * x), 1e-6, 0.5, 1e-5) and at(lambda x: sqrt(x) * ln(x), 1e-10, 0, 1e-3) and at(lambda x: (1 + 2 / x) ** (3 * x), 1e7, exp(6), 0.01) and rounds_to(exp(6), "403") and rounds_to(1.002**3000, "401") and at(lambda x: x * sin(1 / x), 1e-7, 0, 1e-6), says="only (3) is right. The others: $$\\tfrac32$$, $$\\tfrac12$$, e⁶, 1 and 0.")
    w0, w1 = 2 * pi / 3, 2 * pi / 3.1
    bell = lambda t, o: 0.02 * (cos(o * t) - cos(w0 * t)) / (w0**2 - o**2)
    a(6, at(lambda o: bell(40.6, o), w0 * (1 + 1e-6), 0.02 * 40.6 * sin(w0 * 40.6) / (2 * w0), 1e-4) and rounds_to(1.2 / (2 * 2.0944), "0.286") and rounds_to(0.5 * 4.1888 / 0.02, "105") and rounds_to(w1, "2.0268") and rounds_to(w0**2, "4.3865") and rounds_to(w1**2, "4.1081") and rounds_to(0.04 / 0.2784, "0.144") and max(abs(bell(k / 50, w1)) for k in range(20000)) < 0.144, says="(a) $$\\tfrac{b t \\sin \\omega_0 t}{2\\omega_0}$$. (b) 0.29 m, and 105 seconds. (c) At most 0.144 m. (d) The bound depends on ω and has no bound itself.")
    ga, gb = [0.75] + [0.05] * 5, [0.4, 0.35, 0.25]
    hill = lambda p, d: sum(x**d for x in p) ** (1 / (1 - d))
    ent = lambda p: -sum(x * ln(x) for x in p)
    a(7, hill(ga, 0) == 6 and hill(gb, 0) == 3 and rounds_to(hill(ga, 2), "1.74") and rounds_to(hill(gb, 2), "2.90") and rounds_to(ent(ga), "0.96469") and rounds_to(ent(gb), "1.08053") and rounds_to(exp(ent(ga)), "2.62") and rounds_to(exp(ent(gb)), "2.95") and at(lambda d: hill(ga, d), 1.0001, exp(ent(ga)), 1e-3) and at(lambda d: hill(ga, d), 500, 4 / 3, 1e-2) and at(lambda d: hill(gb, d), 500, 2.5, 1e-2) and hill(ga, 0.81) > hill(gb, 0.81) and hill(ga, 0.84) < hill(gb, 0.84), says="(a) The number of species; 1.74 and 2.90. (b) $$1^\\infty$$, with the limit $$e^H$$: 2.62 and 2.95. (c) One divided by the largest share. (d) A for rare species, B for common ones.")
    win = lambda s, i, m: (s**i - 1) / (s**m - 1)
    s = 19 / 18
    a(8, rounds_to(s**20, "2.9486") and rounds_to(s**100, "222.90") and rounds_to(win(s, 20, 100), "0.0088") and at(lambda v: win(v, 20, 100), 1.0000001, 0.2, 1e-5) and close((win(1.00001, 20, 100) - 0.2) / 0.00001, -8, rel=1e-2) and rounds_to(8 / 18, "0.44") and rounds_to(40 / 18, "2.2") and rounds_to(s**5, "1.3104") and rounds_to(win(s, 1, 5), "0.179") and rounds_to(win(1.001, 20, 100), "0.1921"), says="(a) 0.9 per cent. (b) 20 per cent. (c) The slope is −8 for each 1 of s; the line fails because 40h is not small. (d) 18 per cent.")
    ein = lambda x: x * x * exp(x) / (exp(x) - 1) ** 2
    a(9, close(ein(1.7), (0.85 / sinh(0.85)) ** 2) and rounds_to(sinh(2.2), "4.4571") and rounds_to(ein(4.4), "0.2436") and rounds_to(24.94 * ein(4.4), "6.08") and at(ein, 1e-3, 1, 1e-6) and at(ein, 60, 0, 1e-20) and rounds_to(sqrt(0.15), "0.387") and rounds_to(1320 / 0.775 / 100, "17") and rounds_to(ein(0.775), "0.9514") and at(lambda y: (sinh(y) - y) / y**3, 0.01, 1 / 6, 1e-5), says="(b) 24.94 and 0. (c) 6.08 joules. (d) From about 1,700 kelvin on.")
    side = lambda o, t: 3 / o * (1 - cos(o * t))
    a(10, close(3 * 0.0002 * 3600 / 2, 1.08) and close(3 * 0.0009 * 3600 / 2, 4.86) and rounds_to(side(0.0002, 60), "1.08") and rounds_to(sin(0.027), "0.0269967") and rounds_to(180 * 0.999878 * 0.0269967, "4.859") and rounds_to(side(0.0009, 60), "4.859") and at(lambda o: 3 / o * sin(o * 60), 1e-6, 180, 1e-4), says="(a) X = v t, Y = 0. (b) About $$\\tfrac{v\\omega t^2}{2}$$; 1.08 m. (c) It misses 4.9 m sideways. (d) With $$\\tfrac{\\sin h}{h}$$, h = $$\\tfrac{\\omega t}{2}$$.")
    first = lambda x: (sqrt(2 * x - x**4) - x ** (1 / 3)) / (1 - x**0.75)
    a(11, at(first, 1.00001, 16 / 9, 1e-3) and rounds_to(first(1.001), "1.7825") and rounds_to(first(0.999), "1.7730") and rounds_to(16 / 9, "1.7778") and at(lambda x: (1 - x) / (1 - sqrt(x)), 1.00001, 2, 1e-4), says="(a) A number times a. (b) $$\\tfrac{16}{9}a$$. (c) 2a, both ways.")
    loss = lambda al, z: abs(al - 2) / al * ((z / abs(al - 2) + 1) ** (al / 2) - 1)
    a(12, at(lambda al: loss(al, 9), 1e-6, ln(5.5), 1e-5) and at(lambda al: loss(al, 9), 2 - 1e-7, 4.5, 1e-4) and at(lambda al: loss(al, 9), -1e6, 1 - exp(-4.5), 1e-4) and rounds_to((2 - loss(1.999, 4)) / 0.001, "7.28") and rounds_to(ln(4 / 0.001), "8.294") and rounds_to(ln(10), "2.303") and all(abs((9 / 2 - loss(2 - b, 9)) / b - 9 / 4 * (ln(9 / b) - 1)) < 0.05 for b in (1e-4, 1e-5)), says="(a) $$\\ln(\\tfrac w2 + 1)$$. (b) $$\\tfrac w2$$. (c) $$1 - e^{-w/2}$$. (d) It is ln 10, because the rate grows like $$\\tfrac w4 \\ln\\tfrac1b$$.")
    place = lambda h: h / math.log1p(h)
    a(13, rounds_to((place(0.1) - 1) / 0.1, "0.492") and rounds_to((place(0.01) - 1) / 0.01, "0.4992") and rounds_to(place(0.1), "1.0492") and rounds_to(place(0.01), "1.0049917") and rounds_to(1 / sqrt(3), "0.577") and rounds_to(ln(1.1), "0.0953102"), says="(a) θ = 0.492 and 0.4992. (c) θ = $$\\tfrac{1}{\\sqrt 3}$$. (d) The middle of the stretch.")

    p, l1, l2 = 0.8, ln(0.8), ln(0.2)
    h2 = ent([0.8, 0.2])

    def skew(al, p1=0.8):
        u, v = p1 ** (2 - al), (1 - p1) ** (2 - al)
        return u / (u + v)

    def rate(al, p1=0.8):
        e = ent([p1, 1 - p1])
        return (p1 - skew(al, p1) - (al - 1) * (p1 * ln(p1) + skew(al, p1) * e)) / (al - 1) ** 2

    mean = 0.8 * l1**2 + 0.2 * l2**2
    a("paper, by hand", rounds_to(l1, "-0.223144") and rounds_to(l2, "-1.609438") and rounds_to(h2, "0.500402") and rounds_to(0.8**0.9, "0.818052") and rounds_to(0.2**0.9, "0.234924") and rounds_to(skew(1.1), "0.776895") and rounds_to(p * l1, "-0.178515") and rounds_to(0.776895 * h2, "0.388760") and close((0.8 - 0.776895) / 0.01, 2.3105) and rounds_to(rate(1.1), "0.2080"), says="2.3105 − 2.1025 = 0.2080")
    a("paper, the limit", rounds_to(mean, "0.55789") and rounds_to(l1**2, "0.04979") and rounds_to(l2**2, "2.59029") and rounds_to(0.4 * (mean - l1**2), "0.2032") and at(rate, 1.0001, 0.4 * (mean - l1**2), 1e-4), says="= 0.4 \\cdot (0.55789 - 0.04979) = 0.2032")

    def entmax(al):
        """The first of two shares for the scores ln 4 and 0: p1^(al - 1) - p2^(al - 1) = (al - 1) ln 4."""
        lo, hi = 0.5, 1.0
        for _i in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if m ** (al - 1) - (1 - m) ** (al - 1) < (al - 1) * ln(4) else (lo, m)
        return (lo + hi) / 2

    a("paper, moving shares", [f"{rate(al):.4f}" for al in (1.1, 1.01, 1.001)] == ["0.2080", "0.2037", "0.2033"] and [f"{rate(al, entmax(al)):.4f}" for al in (1.1, 1.01, 1.001)] == ["0.2208", "0.2049", "0.2034"] and rounds_to((entmax(1.1) - 0.8) / 0.1, "0.21"), says="| shares moving with α | 0.2208 | 0.2049 | 0.2034 |")
    a("paper, the slip", close(h2 * p * (l1 + h2), h2 * p * l1 + p * h2**2) and not close(h2 * h2 * p * (l1 + h2), h2 * p * l1 + p * h2**2), says="So one of the two factors in the first line is too many.")
    a("paper, two numbers near 2,218", rounds_to((0.8 - skew(1.0001)) / 1e-8 / 1000, "2.218") and rounds_to((p * l1 + skew(1.0001) * h2) / 1e-4 / 1000, "2.218"), says="Two numbers near 2,218 are subtracted")
    fam = lambda al, t: (t - t**al) / (al * (al - 1))
    a("paper, work it", rounds_to(0.2**1.1, "0.170268") and rounds_to(fam(1.1, 0.2), "0.2703") and rounds_to(0.2 * 1.609438, "0.3219") and rounds_to(fam(1.01, 0.2), "0.3161") and close(fam(2, 0.3), (0.3 - 0.09) / 2) and fam(3, 1) == 0, says="At α = 1.01 the value is 0.3161, on the way.")


# ----- 9.16 Newton's method -----


def _newton916(f, d, x, rounds):
    """The guesses of the bare rule, the start first. Stops early at a level place."""
    xs = [x]
    for _ in range(rounds):
        if d(x) == 0:
            break
        x = x - f(x) / d(x)
        xs.append(x)
    return xs


def _shown916(xs, places):
    return [f"{x:.{places}f}" for x in xs]


@page(S + "newtons-method/")
def _(a):
    exp, ln, sqrt, sin, cos, pi = math.exp, math.log, math.sqrt, math.sin, math.cos, math.pi
    sinh, cosh = math.sinh, math.cosh
    go, show = _newton916, _shown916

    tank = lambda t: t - sin(t) - pi / 2
    slope = lambda t: 1 - cos(t)
    theta = go(tank, slope, 2, 9)[-1]
    share = lambda depth: (lambda t: (t - sin(t)) / (2 * pi))(2 * math.acos(1 - depth / 0.8))
    a("the mark on the stick", rounds_to(0.8 * (1 - cos(theta / 2)), "0.477") and rounds_to(theta / 2, "1.154941") and rounds_to(share(0.4), "0.196") and close(2 * math.acos(0.5), 2 * pi / 3), says="= 0.477 \\text{ metres}")
    a("Chen's four numbers", show(go(tank, slope, 2, 3), 6) == ["2.000000", "2.339014", "2.310063", "2.309881"], says="2, 2.3390, 2.310063, 2.309881.")
    a("Ben's halvings", 1 / 2**20 < 1e-6 and tank(2) < 0 < tank(3), says="Twenty rounds, and you have six decimals.")
    a("step 1", rounds_to(tank(2), "-0.4801") and rounds_to(slope(2), "1.4161") and rounds_to(0.4801 / 1.4161, "0.3390"), says="\\frac{0.4801}{1.4161} = 0.3390")
    g = go(tank, slope, 2, 4)
    a("step 2, the table", _all([(tank(g[1]), "0.0491"), (slope(g[1]), "1.6949"), (g[2] - g[1], "-0.0290"), (tank(g[2]), "0.000304"), (slope(g[2]), "1.6737"), (g[3] - g[2], "-0.000182"), (slope(g[3]), "1.6736")]), says="| 3 | 2.310063 | 0.000304 | 1.6737 | −0.000182 |")
    from fractions import Fraction as Fr
    c, cd = lambda x: x**3 - 2 * x - 5, lambda x: 3 * x * x - 2
    xs = go(c, cd, Fr(2), 5)
    err = [float(x - xs[5]) for x in xs[:5]]
    a("step 2, the equation of 1669", _all([(err[0], "-0.095"), (err[1], "0.0054"), (err[2], "0.000017"), (err[3] * 1e10, "1.6"), (err[4] * 1e20, "1.4")]) and round(xs[4] * 10**19) == 20945514815423265915, says="| 4 | 2.0945514815423265915 |")
    a("step 2, the law", [f"{abs(err[k + 1]) / err[k] ** 2:.3f}" for k in range(4)] == ["0.609", "0.561", "0.563", "0.563"] and 2.0**-66 < 1.5e-20 < 2.0**-65, says="gives 0.609, 0.561, 0.563 and 0.563")
    r = float(xs[5])
    a("step 3, K", rounds_to(6 * r, "12.567") and rounds_to(cd(r), "11.161") and rounds_to(12.567 / 2 / 11.161, "0.563") and rounds_to(1 / 0.563, "1.8"), says="\\frac{12.567}{2 \\cdot 11.161} = 0.563")
    a("step 3, 0.9 squared", _all([(0.9**2, "0.81"), (0.9**4, "0.66"), (0.9**8, "0.43")]), says="it becomes 0.81, 0.66, 0.43")
    a("step 3, when to stop", rounds_to(sin(theta) / 2 / slope(theta), "0.221") and rounds_to(0.221 * 0.000182**2 * 1e9, "7") and abs(g[3] - theta) < 8e-9, says="= 7 \\cdot 10^{-9}$$")
    a("step 4, nearly level", rounds_to(tank(0.5), "-1.5502") and rounds_to(slope(0.5), "0.1224") and rounds_to(1.5502 / 0.1224, "12.7") and rounds_to(go(tank, slope, 0.5, 1)[1], "13.2"), says="= 12.7$$, and the new guess 13.2")
    q, qd = lambda x: x**3 - 2 * x + 2, lambda x: 3 * x * x - 2
    near = go(q, qd, 0.1, 60)
    a("step 4, a circle", go(q, qd, 0, 4) == [0, 1, 0, 1, 0] and sorted(show(near[-2:], 6)) == ["0.000000", "1.000000"] and close(q(-1.7692923542), 0, abs_=1e-8), says="a solution exists at −1.769")
    h, hd = lambda x: x * exp(-x), lambda x: (1 - x) * exp(-x)
    run = go(h, hd, 2, 4)
    a("step 4, a run", show(run, 2) == ["2.00", "4.00", "5.33", "6.56", "7.74"] and _all([(h(run[0]), "0.27"), (h(run[1]), "0.073"), (h(run[2]), "0.026"), (h(run[3]), "0.009")]), says="0.27, 0.073, 0.026, 0.009")
    a("step 4, the cube root", close(5 - math.cbrt(5) / (math.cbrt(5) / 15), -10), says="$$x - 3x = -2x$$")
    b, bd = lambda x: x**3 - 3 * x + 2, lambda x: 3 * x * x - 3
    a("step 4, a double zero", show(go(b, bd, 2, 5), 3) == ["2.000", "1.556", "1.298", "1.155", "1.080", "1.040"] and close(b(5), (5 - 1) ** 2 * (5 + 2)), says="1.556, 1.298, 1.155, 1.080, 1.040")
    w = go(lambda x: x * x + 1, lambda x: 2 * x, 0.5, 5)
    a("step 4, no zero", show(w, 2) == ["0.50", "-0.75", "0.29", "-1.57", "-0.47", "0.84"], says="−0.75, 0.29, −1.57, −0.47, 0.84")
    safe = go(tank, slope, pi, 6)
    five = go(lambda t: t - sin(t) - pi / 10, slope, pi, 8)
    a("step 5, the safe start", show(safe[:3], 4) == ["3.1416", "2.3562", "2.3103"] and rounds_to(safe[3], "2.30988") and all(u > v for u, v in zip(safe[:4], safe[1:5])) and abs(five[6] - five[8]) < 1e-9 < abs(five[4] - five[8]), says="3.1416, 2.3562, 2.3103, 2.30988")
    mid = (0.5 + 2 * pi) / 2
    a("step 5, the net", rounds_to(mid, "3.39") and show(go(tank, slope, mid, 3)[1:], 5) == ["2.34116", "2.31009", "2.30988"], says="so halve: 3.39")
    e1, e1d = lambda x: exp(x) - 1000, lambda x: exp(x)
    far = go(e1, e1d, 1, 400)
    k = next(i for i in range(1, 400) if abs(far[i] - ln(1000)) < 1e-9)
    a("step 6, the exponential", rounds_to(far[1], "367.9") and rounds_to(far[2], "366.9") and rounds_to(far[3], "365.9") and 366 <= k <= 370 and abs(go(e1, e1d, 8, 5)[-1] - ln(1000)) < 1e-9, says="It takes 366 rounds until nine decimals are right.")
    F, Fd = lambda v: 0.0032 * v**4 - 3 * v - 162, lambda v: 0.0128 * v**3 - 3
    a("step 7, the godwit", _all(list(zip(go(F, Fd, 15, 3)[1:], ["16.119", "16.0070", "16.0058"]))), says="From v = 15: 16.119, 16.0070, 16.0058.")
    t0, t1 = 2.0, 2.4
    s1 = tank(t1) - tank(t0) - slope(t0) * (t1 - t0)
    bend = 2 * s1 / (t1 - t0) ** 2
    a("derivation, the miss", sin(t0) > bend > sin(t1), says="+ \\tfrac12 f''(c)\\,(t - x)^2 \\end{aligned}$$")
    a("derivation, the new error", all((x2 := x - tank(x) / slope(x)) > theta and min(sin(x), sin(theta)) <= 2 * slope(x) * (x2 - theta) / (x - theta) ** 2 <= 1 for x in (2.0, 2.2, 2.5, 3.0)), says="x_{\\text{new}} - r = \\frac{f''(c)}{2f'(x)}\\,(x - r)^2")

    L, Ld = lambda v: v + 2 * exp(20 * (v - 1.8)) - 5, lambda v: 1 + 40 * exp(20 * (v - 1.8))
    v = go(L, Ld, 1.8, 4)
    a("example 1, the table", show(v[:4], 4) == ["1.8000", "1.8293", "1.8235", "1.8231"] and _all([(L(v[1]), "0.4206"), (Ld(v[1]), "72.83"), (v[2] - v[1], "-0.0058"), (L(v[2]), "0.0231"), (Ld(v[2]), "64.99"), (v[3] - v[2], "-0.0004"), (L(v[3]), "0.0001"), (Ld(v[3]), "64.54")]), says="| 2 | 1.8293 | 0.4206 | 72.83 | −0.0058 |")
    vol = go(L, Ld, 1.8, 9)[-1]
    slow = go(L, Ld, 5, 80)
    k = next(i for i in range(80) if abs(slow[i] - vol) < 1e-6)
    a("example 1, the current and the slow start", rounds_to(5 - vol, "3.1769") and rounds_to((5 - vol) / 100, "0.0318") and rounds_to((5 - 1.82) / 0.05, "64") and 67 <= k <= 70 and len(str(int(exp(64)))) == 28 and close(20 * 46.2, 924), says="needs 69 rounds")
    H, Hd = lambda v: v - 1.8 - 0.05 * ln((5 - v) / 2), lambda v: 1 + 0.05 / (5 - v)
    key = [1.8]
    for _ in range(3):
        key.append(1.8 + 0.05 * ln((5 - key[-1]) / 2))
    a("example 1, the logarithm", _all(list(zip(go(H, Hd, 1, 2)[1:], ["1.8244", "1.823137"]))) and _all(list(zip(key[1:], ["1.8235", "1.82313", "1.823137"]))) and 1.01 < Hd(1) < Hd(2.5) <= 1.0201 and rounds_to(0.05 / (5 - vol), "0.016") and close(3.2 / 0.02, 160), says="1.8244 and 1.823137")
    kep = lambda M: ((lambda E: E - 0.967 * sin(E) - M), (lambda E: 1 - 0.967 * cos(E)))
    E = go(*kep(0.05), 1.017, 8)
    f, d = kep(0.05)
    a("example 2, the rounds", _all([(E[1], "0.7229"), (E[2], "0.6022"), (E[3], "0.5804"), (E[4], "0.57968"), (E[8], "0.579681"), (f(E[0]), "0.14453"), (d(E[0]), "0.4914"), (E[1] - E[0], "-0.2941"), (f(E[1]), "0.03317"), (d(E[1]), "0.2749"), (E[2] - E[1], "-0.1207"), (f(E[2]), "0.00444"), (d(E[2]), "0.2031"), (E[3] - E[2], "-0.0219"), (f(E[3]), "0.00013"), (d(E[3]), "0.1913"), (E[4] - E[3], "-0.0007")]) and abs(E[4] - E[8]) < 1e-6 < abs(E[3] - E[8]), says="| 0.7229 | 0.03317 | 0.2749 | −0.1207 |")
    count = {}
    for M in (0.01, 1):
        path = go(*kep(M), M + 0.967, 12)
        count[M] = (next(i for i in range(12) if abs(path[i] - path[-1]) < 1e-6), 0.967 * sin(path[-1]) / 2 / (1 - 0.967 * cos(path[-1])), path[0] - path[-1])
    a("example 2, early and late", count[0.01][0] == 6 and count[1][0] == 2 and _all([(count[0.01][1], "1.89"), (count[1][1], "0.344"), (count[0.01][2], "0.74"), (count[1][2], "0.06"), (1 / count[0.01][1], "0.53"), (1 / count[1][1], "2.9")]), says="\\tfrac{0.9114}{2 \\cdot 1.3231} = 0.344")
    wild = go(*kep(1), 0, 13)
    a("example 2, the innocent start", show(wild[1:7], 1) == ["30.3", "-22.4", "-9.8", "-3.9", "-0.6", "4.5"] and rounds_to(wild[13], "1.9114") and abs(wild[12] - 1.9114) > 1e-7, says="30.3, −22.4, −9.8, −3.9, −0.6, 4.5")
    a("example 2, where it is", rounds_to(17.8 * (1 - 0.967 * cos(E[8])), "3.40") and rounds_to(0.05 / 2 / pi * 76, "0.605"), says="17.8 · (1 − 0.8090) = 3.40")
    flow = lambda t: (t - sin(t)) ** (5 / 3) / (2 * pi * t ** (2 / 3))
    fd = lambda t: flow(t) * (5 / 3 * (1 - cos(t)) / (t - sin(t)) - 2 / 3 / t)
    want = lambda goal: ((lambda t: flow(t) - goal), fd)
    wrong, right = go(*want(1.05), 2 * pi, 6), go(*want(1.05), 3, 7)
    a("example 3, two answers", show(wrong[:4], 4) == ["6.2832", "5.8119", "5.7956", "5.7955"] and rounds_to(30 * (1 - cos(wrong[-1] / 2)), "59.1") and rounds_to(fd(2 * pi), "-0.106") and show(right[1:6], 4) == ["4.4746", "4.7476", "4.8243", "4.8315", "4.8316"] and rounds_to(30 * (1 - cos(right[-1] / 2)), "52.4") and rounds_to(30 * (1 - cos(right[-1] / 2)) / 60, "0.87"), says="= 52.4 \\text{ centimetres}")
    top = _root913(fd, 4.5, 6)
    odd = go(*want(1.05), 5.3, 12)
    lost = go(*want(1.10), 5.0, 6)
    a("example 3, two surprises", rounds_to(fd(5.3), "-0.005") and rounds_to(odd[1], "10.4") and rounds_to(odd[-1], "8.1348") and rounds_to(30 * (1 - cos(odd[-1] / 2)), "48.0") and rounds_to(flow(top), "1.076") and rounds_to((1 - cos(top / 2)) / 2, "0.94") and show(lost, 2) == ["5.00", "5.47", "4.79", "5.20", "6.61", "5.05", "5.57"], says="5.00, 5.47, 4.79, 5.20, 6.61, 5.05, 5.57")
    a("wrong 1", rounds_to(h(10), "0.0005"), says="at 10 the value is 0.0005")

    a(1, _all([(go(lambda x: x * x - 7, lambda x: 2 * x, 3, 1)[1], "2.6667"), (go(lambda x: x**3 + x - 1, lambda x: 3 * x * x + 1, 1, 1)[1], "0.7500"), (go(lambda x: 3 * x - 12, lambda x: 3, 100, 1)[1], "4"), (go(lambda x: ln(x) - 1, lambda x: 1 / x, 2, 1)[1], "2.6137"), (go(lambda x: exp(x) - 5, exp, 2, 1)[1], "1.6767"), (go(lambda x: sin(x) - x / 2, lambda x: cos(x) - 0.5, 2, 1)[1], "1.9010"), (sin(1.9010) - 0.9505, "-0.0045")]), says="(a) 2.6667. (b) 0.7500. (c) 4. (d) 2.6137. (e) 1.6767. (f) 1.9010.")
    cube = lambda x: (2 * x + 20 / x**2) / 3
    rec = [0.1]
    for _ in range(3):
        rec.append(rec[-1] * (2 - 7 * rec[-1]))
    bad = [0.3]
    for _ in range(2):
        bad.append(bad[-1] * (2 - 7 * bad[-1]))
    a(2, rounds_to(cube(3), "2.7407") and rounds_to(cube(cube(3)), "2.7147") and rounds_to(20 ** (1 / 3), "2.7144") and _all(list(zip(rec[1:], ["0.13", "0.1417", "0.142848"]))) and rounds_to(1 - 7 * rec[3], "0.0000656") and close(1 - 7 * rec[2], (1 - 7 * rec[1]) ** 2, rel=1e-9) and _all([(1 - 7 * bad[0], "-1.1"), (1 - 7 * bad[1], "1.21"), (1 - 7 * bad[2], "1.46")]), says="(a) The Babylonian rule. (b) $$\\tfrac13\\left(2x + \\tfrac{a}{x^2}\\right)$$; 2.7407 and 2.7147. (c) The first form divides by a. (d) 0.13, 0.1417, 0.142848. (e) From every start between 0 and $$\\tfrac2a$$.")
    halves, keys = [1.5, 1.25, 1.125, 1.1875, 1.21875], [0.7640, 0.7221, 0.7504, 0.7314, 0.7442]
    cosine = go(lambda x: x - cos(x), lambda x: 1 + sin(x), 0.75, 3)
    dub = [3.5, 3.25, 3.125, 3.0625, 3.03125]
    steps = lambda xs: [v - u for u, v in zip(xs, xs[1:])]
    a(3, [abs(s) for s in steps(halves)] == [0.25, 0.125, 0.0625, 0.03125] and all(abs(v / u + 0.67) < 0.01 for u, v in zip(steps(keys), steps(keys)[1:])) and show(cosine, 6) == ["0.750000", "0.739111", "0.739085", "0.739085"] and rounds_to(0.7442 - cosine[-1], "0.0051") and all(v / u == 0.5 for u, v in zip(steps(dub), steps(dub)[1:])), says="(A) halving, 1.2. (B) a key with the slope −0.67, 0.7. (C) Newton, all six. (D) a double zero, near 3.0.")
    u3, u3d = lambda x: (x + 3) * (x - 1) * (x - 4) / 6, lambda x: (3 * x * x - 4 * x - 11) / 6
    ends = {x: go(u3, u3d, x, 40)[-1] for x in (-5, -1.2, 0, 2.6, 3, 6)}
    a(4, _all([(ends[-5], "-3"), (ends[-1.2], "4"), (ends[0], "1"), (ends[2.6], "-3"), (ends[3], "4"), (ends[6], "4"), (u3(-1.2), "3.432"), (u3d(-1.2), "-0.3133"), (go(u3, u3d, -1.2, 1)[1], "9.75"), (u3(2.6), "-2.0907"), (u3d(2.6), "-0.1867"), (go(u3, u3d, 2.6, 1)[1], "-8.6")]) and close(go(u3, u3d, 3, 1)[1], 6) and close(u3d(3), 2 / 3), says="(a) A to −3, F to 4. (c) B to 4, D to −3, E to 4. A start does not find the nearest zero, but the one that its tangents lead to.")
    a(5, close(2 + 1 / 4, 2.25) and rounds_to(1.75**2, "3.06") and rounds_to(1 + cos(1) / sin(1), "1.64") and rounds_to(1 - (1 - cos(1)) / (1 + sin(1)), "0.7504") and rounds_to(sin(math.radians(2)), "0.0349") and rounds_to(0.8**10, "0.107") and show(go(lambda x: x**5, lambda x: 5 * x**4, 1, 4)[1:], 4) == ["0.8000", "0.6400", "0.5120", "0.4096"], says="(1) sign, (2) f was not brought to one side, (3) level start, (4) degrees, (5) a zero that counts five times.")
    gt, gd = lambda x: sin(x) - x * cos(x) - pi / 2, lambda x: x * sin(x)
    goat = go(gt, gd, 2, 6)
    grass = lambda x: 1 + (x * cos(x) - sin(x)) / pi
    a(6, _all([(grass(2 * pi / 3), "0.39"), (goat[1], "1.90608"), (goat[2], "1.905696"), (goat[-1], "1.905696"), (gt(2), "0.17079"), (gd(2), "1.81859"), (gt(goat[1]), "0.000699"), (gd(goat[1]), "1.79995"), (20 * cos(goat[-1] / 2), "11.587"), (gd(goat[-1]) / pi, "0.573"), (10 * sin(goat[-1] / 2), "8.15"), (0.1 / 8.15 * 0.573, "0.0070")]) and close(grass(goat[-1]), 0.5, abs_=1e-9), says="(a) 39 per cent. (c) a = 1.905696, 11.59 metres. (d) By about 0.7 per cent of the meadow.")
    sv, sd = lambda r: (1 + r) ** 84 - 1 - 100 * r, lambda r: 84 * (1 + r) ** 83 - 100
    low, high = go(sv, sd, 0.001, 9), go(sv, sd, 0.00459, 9)
    valley = (100 / 84) ** (1 / 83) - 1
    a(7, _all([(sv(0.001), "-0.012417"), (sd(0.001), "-8.734"), (low[1], "-0.000422"), (low[2], "-0.000032"), (valley, "0.0021"), (16 / 3486, "0.00459"), (sv(0.00459), "0.010141"), (sd(0.00459), "22.844"), (high[1], "0.004146"), (high[2], "0.004092"), (high[-1], "0.0040916"), ((1 + high[-1]) ** 12, "1.0502")]) and abs(low[-1]) < 1e-12 and close(100 * ((1 + high[-1]) ** 84 - 1) / high[-1], 10000, rel=1e-6) and 84 * 83 // 2 == 3486, says="(a) r = 0, from the multiplication. (b) To 0. (c) At 0.0021; start to the right of it. (d) 0.409 per cent a month. (e) 5.02 per cent.")
    vin, vd = lambda x: x**3 + 18 * x * x - 18.01 * x - 0.18, lambda x: 3 * x * x + 36 * x - 18.01
    drop = go(vin, vd, 1, 8)
    raw = lambda n: n**3 + 1.8e-5 * n * n - 1.801e-11 * n - 1.8e-19
    a(8, _all([(vin(1), "0.81"), (vd(1), "20.99"), (drop[1], "0.9614"), (vin(drop[1]), "0.0312"), (vd(drop[1]), "19.374"), (drop[2], "0.95980"), (6 - math.log10(drop[-1]), "6.018"), (-1.8e-19 / 1.801e-11 * 1e8, "-1.0"), (go(vin, vd, 0, 9)[-1], "-0.0099"), (go(vin, vd, -20, 12)[-1], "-18.95")]) and close(raw(drop[-1] * 1e-6) * 1e18, 0, abs_=1e-9), says="(a) −10⁻⁸ after one round. (c) 0.9598. (d) 6.02. (e) A step small against the guess.")
    f1, d1 = lambda x: cos(x) * cosh(x) - 1, lambda x: -sin(x) * cosh(x) + cos(x) * sinh(x)
    f2, d2 = lambda x: cos(x) - 1 / cosh(x), lambda x: -sin(x) + sinh(x) / cosh(x) ** 2
    bars = [go(f2, d2, k * pi / 2, 6)[-1] for k in (3, 5, 7)]
    a(9, _all([(cosh(1.5 * pi), "55.6634"), (go(f1, d1, 1.5 * pi, 1)[1], "4.73035"), (go(f2, d2, 1.5 * pi, 1)[1], "4.73004"), (f1(4), "-18.85"), (d1(4), "2.83"), (f2(4), "-0.690"), (d2(4), "0.793"), (go(f1, d1, 4, 1)[1], "10.66"), (go(f2, d2, 4, 1)[1], "4.87"), (bars[0], "4.7300"), (bars[1], "7.8532"), (bars[2], "10.9956"), ((bars[1] / bars[0]) ** 2, "2.76"), ((bars[2] / bars[0]) ** 2, "5.40")]), says="(a) Because $$\\tfrac{1}{\\cosh x}$$ is nearly 0 there. (b) 4.73035 and 4.73004. (c) The first form is nearly level at 4. (d) 1 : 2.76 : 5.40.")
    ride = lambda P: ((lambda v: 0.2 * v**3 + 4 * v - P), (lambda v: 0.6 * v * v + 4))
    hill = ((lambda v: 0.2 * v**3 - 30 * v - 50), (lambda v: 0.6 * v * v - 30))
    old, new = go(*ride(200), 8, 9), go(*ride(230), 10, 9)[-1]
    warm = go(*ride(230), old[-1], 1)[1]
    a(10, _all([(old[1], "9.547"), (old[2], "9.339"), (old[-1], "9.334"), (3.6 * old[-1], "33.6"), (new, "9.8414"), (warm, "9.8675"), (warm - new, "0.026"), (1.2 * new / 2 / (0.6 * new**2 + 4), "0.1"), (go(*hill, 0, 1)[1], "-1.67"), (go(*hill, 0, 9)[-1], "-1.70"), (sqrt(50), "7.07")]) and _all(list(zip(go(*hill, 20, 4)[1:], ["15.48", "13.48", "13.03", "13.008"]))), says="(a) 9.547 and 9.339. (b) 9.8675, an error of 0.026. (d) −1.67. (e) v = 20, or any speed that is surely too high.")
    a(11, all(rounds_to(v / u, s) for u, v, s in ((0.0904, 0.0606, "0.670"), (0.0606, 0.0405, "0.668"), (0.0405, 0.0271, "0.669"))) and rounds_to(0.0904 * 8 / 27, "0.0268") and rounds_to(sqrt(2e-16 / 3) * 1e9, "8") and close(go(lambda x: (x - 2) ** 3, lambda x: 3 * (x - 2) ** 2, 5, 1)[1] - 2, 3 * (1 - 1 / 3)), says="(b) 3. (c) It jumps to and fro. (e) To about $$10^{-8}$$: half of the digits.")
    sec = [Fr(2), Fr(21, 10)]
    for _ in range(3):
        x, y = sec[-2], sec[-1]
        sec.append(y - c(y) * (y - x) / (c(y) - c(x)))
    miss = [abs(float(x - xs[5])) for x in sec]
    x, y, n = Fr(3), Fr(2), Fr(5)
    a(12, _all([(miss[2], "0.00030"), (miss[3] * 1e7, "9.2"), (miss[4] * 1e10, "1.6"), (0.563 * 0.00030 * 0.00000092 * 1e10, "1.6"), (1.618**2, "2.618")]) and y - (y * y - n) * (y - x) / (y * y - x * x) == (x * y + n) / (x + y) and rounds_to((1 + sqrt(5)) / 2, "1.618"), says="(b) The product of the two errors over x + y. (c) dₙ₊₁ = dₙ + dₙ₋₁, Fibonacci. (d) 1.618. (e) The secant method.")
    cot = lambda t: cos(t) / sin(t)
    turn = lambda x: (x - 1 / x) / 2
    ring = [cot(pi / 7)]
    for _ in range(3):
        ring.append(turn(ring[-1]))
    z = [1 + 1j]
    for _ in range(3):
        z.append(turn(z[-1]))
    a(13, close(turn(0.5), -0.75) and rounds_to(math.atan2(1, 0.5), "1.10715") and close(cot(2 * math.atan2(1, 0.5)), -0.75) and turn(1) == 0 and show(ring, 4) == ["2.0765", "0.7975", "-0.2282", "2.0765"] and _all([(0.00008 * 2**10, "0.08"), (0.00008 * 2**14, "1.3")]) and z[1] == 0.25 + 0.75j and close(z[2].real, -0.075) and close(z[2].imag, 0.975) and rounds_to(z[3].real, "0.0017") and rounds_to(z[3].imag, "0.9973"), says="(b) Doubling the angle. (c) 1; and cot $$\\tfrac\\pi7$$ = 2.0765. (d) About 14 rounds. (e) To i.")

    code = lambda x: math.frexp(x)[1] - 1 + 127 + (2 * math.frexp(x)[0] - 1)
    back = lambda c: (1 + (c - math.floor(c))) * 2.0 ** (math.floor(c) - 127)
    const = {k: k / 2**23 for k in (0x5F3759DF, 0x5F37642F, 0x5F375A86)}
    begin = lambda x, k=0x5F3759DF: back(const[k] - code(x) / 2)
    after = lambda y, x: y / 2 * (3 - x * y * y)
    a("the paper, x = 16", rounds_to(const[0x5F3759DF], "190.4324") and code(16) == 131 and rounds_to(begin(16), "0.24155") and rounds_to(after(0.24155, 16), "0.24958") and rounds_to(3 - 16 * 0.24155**2, "2.06646") and rounds_to(begin(16) / 0.25 - 1, "-0.034") and rounds_to(after(begin(16), 16) * 4 - 1, "-0.0017"), says="= 0.120775 \\cdot 2.06646 = 0.24958")
    a("the paper, the error law", all(close(after((1 + e) / sqrt(3), 3) * sqrt(3) - 1, -1.5 * e * e - 0.5 * e**3, rel=1e-6) for e in (-0.034, 0.01, 0.2)) and _all([(-1.5 * 0.034376**2, "-0.0017726"), (0.5 * 0.034376**3, "0.0000203"), (-1.5 * 0.034376**2 + 0.5 * 0.034376**3, "-0.0017523")]), says="-\\tfrac32\\delta^2 - \\tfrac12\\delta^3")
    rows = {}
    for k in const:
        rel = [begin(1 + i / 4000, k) * sqrt(1 + i / 4000) - 1 for i in range(12000)]
        lo, hi = -min(rel), max(rel)
        rows[k] = [100 * v for v in (lo, hi, 1.5 * lo**2 - 0.5 * lo**3, 1.5 * hi**2 + 0.5 * hi**3)]
    a("the paper, three constants", all(abs(v - s) < 0.00021 for k, line in ((0x5F3759DF, (3.4376, 3.3960, 0.1752, 0.1749)), (0x5F37642F, (3.4213, 3.4213, 0.1736, 0.1776)), (0x5F375A86, (3.4365, 3.3976, 0.1751, 0.1751))) for v, s in zip(rows[k], line)), says="| …5a86 | 3.4365 | 3.3976 | 0.1751 and 0.1751 |")
    a("the paper, a slip", 0xB759DF - 0x400000 == 0x7759DF and 0xB759DF < 0x4000000, says="0x400000 is right, and then the result is right too")
    a("the paper, work it", rounds_to(begin(3), "0.5912") and rounds_to(after(0.5912, 3), "0.57685") and rounds_to(begin(3) * sqrt(3) - 1, "0.024") and rounds_to(1 - after(begin(3), 3) * sqrt(3), "0.0009") and rounds_to(1.5 * 0.0017523**2 * 1e6, "4.606") and rounds_to(sqrt(3) - 1, "0.73") and rounds_to(0.0342**2 / 3, "0.00039") and close(0.034365 - 0.033976, 0.00039, abs_=1e-5), says="0.034365 − 0.033976 = 0.00039")


# ----- Stage 9 mixed practice -----


@page(S + "mixed-practice/")
def _(a):
    exp, ln, sqrt, sin, cos, tan, pi, e = math.exp, math.log, math.sqrt, math.sin, math.cos, math.tan, math.pi, math.e
    rad = math.radians

    # 1 kettle
    y = [18, 21, 31, 41.5, 52, 62.5, 73, 83.5, 94, 100, 100]
    mid = lambda k: (y[k + 1] - y[k - 1]) / 40
    a(1, close(mid(5), 0.525) and all(close(y[k + 1] - y[k], 10.5) for k in range(2, 8)) and _all([(0.525 * 4186, "2198"), (6 / 0.525, "11.4"), (mid(8), "0.41"), (mid(9), "0.15"), (2200 * 171 / 1000, "376"), (82 * 4.186, "343")]), says="(a) 0.525 degrees a second, 2.2 kilowatts. (b) After about 171 seconds. (c) 0.41 and 0.15, mixtures of two rates. (d) It has none: a corner.")
    # 2 six expressions
    six = [
        (lambda x: x * x * ln(x) - x * x / 2, lambda x: 2 * x * ln(x), 0),
        (lambda x: ln(x * x * exp(-x)), lambda x: 2 / x - 1, 1),
        (lambda x: exp(-x) / (1 + exp(-x)), lambda x: -exp(x) / (exp(x) + 1) ** 2, None),
        (lambda x: sqrt(1 + sin(x) ** 2), lambda x: sin(x) * cos(x) / sqrt(1 + sin(x) ** 2), None),
        (lambda x: (x + 1) ** 2 / (x * x + 1), lambda x: 2 * (1 - x * x) / (x * x + 1) ** 2, 0),
        (lambda x: math.atan(sqrt(x)), lambda x: 1 / ((1 + x) * 2 * sqrt(x)), 0.25),
    ]
    a(2, all(close(_slope(f, x), d(x), rel=1e-6, abs_=1e-7) for f, d, _ in six for x in (0.7, 1, 2.3)) and all(v is None or close(d(1), v) for _, d, v in six) and rounds_to(six[2][1](1), "-0.1966") and rounds_to(six[3][1](1), "0.3479") and rounds_to((0.268745 - 0.269138) / 0.002, "-0.1965"), says="(a) 2x ln x, 0. (b) 2 ⁄ x − 1, 1. (c) −0.1966. (d) 0.3479. (e) 0. (f) 0.25.")
    # 3 parcel
    vol = lambda w: w * w * (300 - 4 * w)
    tube = lambda r: pi * r * r * (300 - 2 * pi * r)
    a(3, vol(50) == 250000 == max(vol(w / 10) for w in range(1, 750)) and max(vol(w / 10) for w in range(550, 750)) == vol(55) == 242000 and rounds_to(100 / pi, "31.8") and rounds_to(tube(100 / pi) / 10, "31831") and close(_slope(tube, 100 / pi), 0, abs_=1e-2) and vol(49) == 249704 and vol(51) == 249696 and 120 + 2 * (80 + 10) == 300, says="(a) 50 by 50 by 100, 250 litres. (b) 55 by 55 by 80, 242 litres. (c) 318 litres. (d) The shape is only a factor. (e) Yes, up to 10 cm thick.")
    # 4 clock
    turn = 5.5 * pi / 180
    dist = lambda t: sqrt(2.25 - 2.16 * cos(pi / 2 - turn * t))
    fast = max(range(9001), key=lambda k: -_slope(dist, k / 1000))
    a(4, rounds_to(turn, "0.09599") and rounds_to(_slope(dist, 0), "-0.0691") and rounds_to(fast / 1000, "8.8") and rounds_to(math.degrees(math.acos(0.75)), "41.4") and rounds_to(-_slope(dist, fast / 1000), "0.0864") and close(1.08 * 5.5 / 1.5, 3.96) and rounds_to(2 * pi * 1.2 / 60, "0.126") and rounds_to(dist(1) - 1.5, "-0.0707") and close(0.9**2 + (1.2**2 - 0.9**2), 1.2**2), says="(a) D = √(2.25 − 2.16 cos θ). (b) −6.9 centimetres a minute. (c) At 41.4 degrees, at about 3:09. (d) Degrees.")
    # 5 ticket price
    e2 = -47 / 780 / 0.05
    a(5, close(-35 / 1000 / 0.05, -0.7) and rounds_to(e2, "-1.2") and rounds_to(12.6 * 965, "12159") and 18 * 780 == 14040 and rounds_to(18.9 * 733, "13854") and close(12 + 0.6 * 6, 15.6) and close(-1.2 * 15 / 18, -1) and 15 * 780 == 11700 and rounds_to(15.9 * 733, "11655") and rounds_to(-5 / 50, "-0.1") and rounds_to(-65 / 50, "-1.3"), says="(a) 0.7 and 1.2 per cent. (b) The first raises, the second lowers. (c) About 15.60 euros. (d) It stays at 18. (e) One week is not enough.")
    # 6 six limits
    a(6, _all([((0.01**2 + 1) / 2.01, "0.4976"), ((2000 + cos(1000)) / 1000, "2.0006"), (sin(0.01) / 0.0101, "0.9901"), (ln(1.01) / (1.01**2 - 1), "0.4950"), (0.1**0.01, "0.9772")]) and close((1 - cos(0.003)) / 0.001**2, 4.5, rel=1e-5), says="(1) ½. (2) 2. (3) 1. (4) right. (5) ½. (6) 1, but not for that reason.")
    # 7 lake
    rate = lambda x: -(x - 1) * (x - 6) * (x - 11) / 5
    level = lambda x: -(((x - 6) ** 4) / 4 - 12.5 * (x - 6) ** 2) / 5
    low = min(range(1201), key=lambda k: rate(k / 100) if 100 < k < 600 else 99) / 100
    a(7, close(_slope(level, 2.3), rate(2.3), rel=1e-6) and close(level(1), level(11)) and level(1) > level(0) > level(6) and rounds_to(low, "3.1") and -10 < rate(low) < -9.5 and rounds_to(rate(0), "13") and rounds_to(level(6) - level(1), "-31") and rounds_to(level(1) - level(0), "6") and rounds_to((12 - low - 8) * 30, "27"), says="(a) Highest on 1 February and 1 December, lowest on 1 July. (b) At the beginning of April, nearly 10 centimetres a month. (c) False, false, true, true. (d) Not the level itself, only its changes.")
    # 8 river
    wide = lambda al, b=40: b * tan(rad(al))
    a(8, rounds_to(wide(80), "226.9") and _all([(2 * rad(0.5) / sin(rad(160)), "0.051"), (2 * rad(0.5), "0.017"), (1 / sin(rad(160)), "2.9"), (tan(rad(80.5)), "5.976"), (tan(rad(79.5)), "5.396"), (wide(80.5) / wide(80) - 1, "0.054"), (wide(79.5) / wide(80) - 1, "-0.049")]), says="(a) 227 metres. (b) 0.5 and 5.1 per cent. (c) 45 degrees: walk until the angle is that. (d) Degrees in place of radians.")
    # 9 cod
    a(9, close(0.5 / 50, 0.01) and rounds_to(0.5 / 15, "0.033") and rounds_to(0.5 / 15 / 3, "0.011") and close(5 / 4, 1.25) and rounds_to(100 * ln(5), "161") and close(_slope(lambda t: 50 * exp(-0.01 * t), 0), -0.5, rel=1e-6) and rounds_to(exp(1.61), "5.00"), says="(a) 1 and 3.3 per cent a second. (b) 1.25 and 2. (c) 1.1 per cent a second. (d) 10 + d = 50 $$e^{-0.01t}$$, 161 seconds.")
    # 10 ring
    ring = lambda x, y: x * x - 2 * x * y + 4 * y * y
    up = lambda x: (x + sqrt(48 - 3 * x * x)) / 4
    a(10, close(ring(0, sqrt(3)), 12) and close(_slope(up, 0), 0.25, rel=1e-6) and ring(2, 2) == 12 and ring(4, 1) == 12 and close(max(up(k / 1000) for k in range(-4000, 4001)), 2) and close(up(4), 1), says="(a) The slope ¼. (b) 8 by 4 centimetres. (d) The point is not on the curve.")
    # 11 tests
    p1 = lambda x: x * x * 3**x
    a(11, rounds_to(6 * ln(3), "6.59") and rounds_to(p1(1.01) - 3, "0.0941") and rounds_to(_slope(p1, 1), "9.30") and rounds_to(0.01 / 4.01, "0.002494") and rounds_to(-2 / e, "-0.7358") and rounds_to((exp(-(1.01**2)) - exp(-(0.99**2))) / 0.02, "-0.736") and rounds_to(5 * sin(7), "3.285") and rounds_to(_quotient(lambda x: sin(5 * x) ** 2, 0.699, 0.002), "3.285") and close(_slope(lambda x: sqrt(x * x + 9), 2), 2 / sqrt(13), rel=1e-6) and close(_slope(lambda x: x / (x + 4), 0.7), 4 / 4.7**2, rel=1e-6), says="(1), (2), (4) and (5) are wrong. (3) and (6) pass. The best single test is a symmetric quotient at an ordinary place.")
    # 12 tracer
    def scan(half):
        b, k = ln(2) / half, 1 / 30
        return b, 30 * ln(1 + k / b), lambda t: (1 - exp(-k * t)) * exp(-b * t)

    b, t, f = scan(110)
    c, s, g = scan(20.4)
    a(12, _all([(b, "0.006301"), (1 / 30 / b, "5.290"), (t, "55.2"), (1 - exp(-t / 30), "0.841"), (exp(-b * t), "0.706"), (f(t), "0.594"), (f(45), "0.585"), (f(75), "0.572"), (1 - f(45) / f(t), "0.015"), (1 - f(75) / f(t), "0.037"), (c, "0.03398"), (1 / 30 / c, "0.981"), (s, "20.5"), (g(s), "0.247"), (b * exp(-b * t), "0.00445"), ((1 / 30 + b) * exp(-(1 / 30 + b) * t), "0.00445")]) and close(_slope(f, t), 0, abs_=1e-8), says="(b) 55 minutes. (c) 1.5 and 3.7 per cent. (d) After 20.5 minutes, with 0.247 in place of 0.594.")
    # 13 floor
    r = 8 / 8.005
    phi = sqrt(6 * (1 - r))
    fine = _root913(lambda p: p * r - sin(p), 0.01, 1)
    high = lambda x: (lambda q: (8 + x) / (2 * q) * (1 - cos(q)))(_root913(lambda p: p * 8 / (8 + x) - sin(p), 0.001, 1))
    a(13, _all([(r, "0.99937539"), (phi, "0.061218"), (fine, "0.061224"), ((sin(phi) - r * phi) * 1e9, "7.2"), (cos(phi) - r, "-0.0012486"), (high(0.005), "0.1225"), (sqrt(0.015), "0.1225"), (high(0.00125), "0.061"), (sqrt(4.0025**2 - 16), "0.141")]) and close(phi - (sin(phi) - r * phi) / (cos(phi) - r), fine, rel=1e-6), says="(b) φ = 0.061218, then 0.061224. (c) 12 centimetres. (d) A root is upright at 0. (e) They leave a gap.")
    # 14 tax

    def tax(x):
        z = (x - 17005) / 10000
        return (181.19 * z + 2397) * z + 991.21 if x <= 66760 else 0.42 * x - 10636.31 if x <= 277825 else 0.45 * x - 18971.06

    a(14, _all([(tax(40000), "7461"), (tax(40000) / 40000, "0.187"), (_slope(tax, 40000, 1), "0.323"), (tax(41000), "7786"), (tax(66760), "17402.95"), (0.42 * 66760 - 10636.31, "17402.89"), ((2 * 181.19 * 4.9755 + 2397) / 10000, "0.4200"), (0.42 * 277825 - 10636.31, "106050.19"), (0.45 * 277825 - 18971.06, "106050.19")]) and rounds_to(tax(41000) - tax(40000), "325"), says="(a) 7,461 euros; 18.7 per cent; 32.3 cents. (b) 675 euros more. (c) Smooth at 66,760, a corner at 277,825.")
    # 15 where is the x
    nine = [
        (lambda x: x**pi, lambda x: pi * x ** (pi - 1)),
        (lambda x: pi**x, lambda x: pi**x * ln(pi)),
        (lambda x: x ** sqrt(x), lambda x: x ** sqrt(x) * (ln(x) + 2) / (2 * sqrt(x))),
        (lambda x: ln(x) ** 3, lambda x: 3 * ln(x) ** 2 / x),
        (lambda x: ln(x**3), lambda x: 3 / x),
        (lambda x: 2 ** (x * x), lambda x: 2 ** (x * x) * ln(2) * 2 * x),
        (lambda x: math.log10(x), lambda x: 1 / (x * ln(10))),
        (lambda x: (x * x + 1) ** x, lambda x: (x * x + 1) ** x * (ln(x * x + 1) + 2 * x * x / (x * x + 1))),
    ]
    logs = lambda x: [pi * ln(x), sqrt(x) * ln(x), x * ln(pi), x * ln(x * x + 1), x * x * ln(2)]
    a(15, all(close(_slope(f, x), d(x), rel=1e-6) for f, d in nine for x in (0.7, 1.6, 2.4)) and logs(1000) == sorted(logs(1000)) and rounds_to(nine[2][1](4), "13.545") and rounds_to((4.001 ** sqrt(4.001) - 16) / 0.001, "13.55"), says="as above. The order from slow to fast is (a), (c), (b), (h), (f).")
    # 16 lamp
    hill = lambda x: 40 - x * x / 250
    t = sqrt(7500)
    a(16, rounds_to(t, "86.6") and close(hill(t), 10) and close(hill(t) + _slope(hill, t) * (0 - t), 70, rel=1e-6) and rounds_to(2 * t / 250, "0.6928") and rounds_to(t + 10 / (2 * t / 250), "101.0") and close(hill(100) + 0.8 * 100, 80) and close(70 / 0.8, 87.5) and rounds_to(hill(87.5), "9.4") and rounds_to(70 - 0.6928 * 50, "35.4") and hill(50) == 30, says="(a) To 86.6 metres. (b) From 100 to 101 metres. (c) 40 metres. (d) Four times. (e) Into the hill.")
    # 17 tram
    v = 36 - sqrt(216)
    a(17, 900 / 60 * 3.6 == 54 and rounds_to(v, "21.3") and close(v * (60 - v / 1.2), 900) and rounds_to(v * 3.6, "77") and rounds_to(21.3 * (60 - 17.75), "899.9") and rounds_to(900 / (50 / 3.6) + 50 / 3.6 / 1.2, "76.4"), says="(a) Wrong: 54 was passed. (c) At least 77 kilometres an hour. (d) At least 76 seconds.")
    # 18 cosine plan
    eta = lambda t: (1 + cos(pi * t)) / 2
    a(18, eta(0) == 1 and close(eta(0.5), 0.5) and close(eta(1), 0) and close(_slope(eta, 0.5), -pi / 2, rel=1e-6) and close(_slope(eta, 0.3), -pi / 2 * sin(0.3 * pi), rel=1e-6) and rounds_to(pi / 2, "1.57") and rounds_to(math.acos(0.8) / pi, "0.205") and close(eta(math.acos(0.8) / pi), 0.9), says="(b) In the middle, 1.57 times as fast as the line. (c) 20.5 per cent each, against 10. (d) Continuous everywhere, a corner at S.")
    # 19 only exponentials
    tea = lambda t: 20 + 60 * exp(-0.05 * t)
    a(19, close(_slope(tea, 7), -0.05 * (tea(7) - 20), rel=1e-6) and rounds_to(tea(20), "42.1") and close(_slope(lambda x: 1 / (1 - x), 0.4), (1 / 0.6) ** 2, rel=1e-6), says="(a) Only $$C e^{kx}$$. (b) 20 + 60 $$e^{-0.05t}$$, 42 degrees. (c) No. (d) It breaks down at x = 1.")
    # 20 jack
    w = lambda h: sqrt(1024 - h * h)
    a(20, _all([(w(8), "30.98"), (w(16), "27.71"), (w(24), "21.17"), (0.2 * w(8) / 8, "0.77"), (0.2 * w(16) / 16, "0.35"), (0.2 * w(24) / 24, "0.18"), ((w(8) - w(24)) / 0.2, "49"), (16 / (0.2 * w(8) / 8), "21"), (sqrt(1024 - 30.784**2), "8.74")]) and [round(4000 * w(h) / h, -2) for h in (8, 16, 24)] == [15500, 6900, 3500], says="(a) −w ⁄ h. (b) 7.7, 3.5 and 1.8 millimetres. (c) 49 turns, not 21. (d) 15,500, 6,900 and 3,500 newtons.")
    # 21 primes
    f = lambda x: x / ln(x)
    d1 = lambda x: (ln(x) - 1) / ln(x) ** 2
    d2 = lambda x: (2 - ln(x)) / (x * ln(x) ** 3)
    primes = [n for n in range(1000, 1101) if all(n % k for k in range(2, 34))]
    a(21, all(close(_slope(f, x), d1(x), rel=1e-5) and close(_slope(d1, x), d2(x), rel=1e-5) for x in (0.3, 0.8, 1.9, 5, 20)) and close(f(e), e) and rounds_to(e * e, "7.39") and rounds_to(f(e * e), "3.69") and d2(0.5) < 0 < d2(3) and d2(9) < 0 and rounds_to(d1(1000), "0.124") and rounds_to(d1(1e6), "0.0671") and rounds_to(1 / d1(1000), "8") and rounds_to(1 / d1(1e6), "15") and len(primes) == 16, says="(a) As in the figure: valley at (e, e), inflection at (7.39, 3.69). (b) Below e. (c) One in 8 and one in 15.")
    # 22 water
    a(22, _all([(exp(-0.42), "0.657"), (exp(-0.34), "0.712"), (0.994 / 1.011, "0.98318")]) and close(-0.6 - 1.1 - 0.4, -2.1), says="(a) −2.1 and −1.7 per cent a year. (b) −34 and −29 per cent. (c) 3.1 per cent a year.")
    # 23 pooled tests
    cost = lambda n, p=0.01: 1 / n + 1 - (1 - p) ** n
    q = 0.99
    c1, c2 = -0.01 - q**10 * ln(q), 0.002 - q**10 * ln(q) ** 2
    best = min(cost(n, p) for n in range(2, 200) for p in (0.307,))
    a(23, _all([(cost(10), "0.19562"), (cost(11), "0.19557"), (c1, "-0.0009107"), (c2, "0.0019086"), (10 - c1 / c2, "10.48"), (2**-0.5, "0.7071"), (3 ** (-1 / 3), "0.6934"), (cost(3, 0.3), "0.990"), (cost(3, 0.31), "1.005")]) and min(range(2, 50), key=cost) in (10, 11) and best > 1 > min(cost(n, 0.306) for n in range(2, 200)), says="(b) n = 10, about 0.196 tests for each person. (c) 10.48; no. (d) For p above 0.307.")
    # 24 backwards
    back = [
        (lambda x: 2 * x**3 - 2 * x * x + x, lambda x: 6 * x * x - 4 * x + 1),
        (lambda x: sin(3 * x) / 3, lambda x: cos(3 * x)),
        (lambda x: exp(x * x), lambda x: 2 * x * exp(x * x)),
        (lambda x: ln(x + 5), lambda x: 1 / (x + 5)),
        (math.atan, lambda x: 1 / (1 + x * x)),
        (lambda x: x * exp(x), lambda x: (x + 1) * exp(x)),
        (lambda x: sin(x) / x, lambda x: (x * cos(x) - sin(x)) / x**2),
    ]
    a(24, all(close(_slope(f, x), d(x), rel=1e-6) for f, d in back for x in (0.4, 1.3)) and back[0][0](1) + 9 == 10, says="(a) 2x³ − 2x² + x + C, with C = 9. (b) ⅓ sin 3x. (c) $$e^{x^2}$$. (d) ln(x + 5). (e) arctan x. (f) x eˣ. (g) sin x ⁄ x. (h) No formula.")


# ----- Stage 9 paper lab: Leibniz 1684, Rumelhart, Hinton and Williams 1986 -----


def _net918(hidden, out, row):
    """Totals and states of the symmetry network for one row; the bias is the last weight."""
    sig = lambda x: 1 / (1 + math.exp(-x))
    low = list(row) + [1]
    h = [sum(p * q for p, q in zip(low, w)) for w in hidden]
    o = sum(p * q for p, q in zip([sig(v) for v in h] + [1], out))
    return h, [sig(v) for v in h], o, sig(o)


def _train918(start, eps, most):
    """The error at every sweep of the network trained as in the paper, until every miss is below 0.2."""
    rows = [(r, float(r == r[::-1])) for r in itertools.product((0, 1), repeat=6)]
    rng = random.Random(start)
    net = [[rng.uniform(-0.3, 0.3) for _ in range(k)] for k in (7, 7, 3)]
    speed = [[0.0] * k for k in (7, 7, 3)]
    errors, outputs = [], {}
    for t in range(most):
        by, error, worst, seen = [[0.0] * k for k in (7, 7, 3)], 0.0, 0.0, []
        for r, d in rows:
            _, h, _, y = _net918(net[:2], net[2], r)
            seen.append(y)
            error, worst = error + (y - d) ** 2 / 2, max(worst, abs(y - d))
            top = (y - d) * y * (1 - y)
            for j, v in enumerate(h + [1]):
                by[2][j] += top * v
            for j in (0, 1):
                under = top * net[2][j] * h[j] * (1 - h[j])
                for i, v in enumerate(r + (1,)):
                    by[j][i] += under * v
        errors.append(error)
        outputs[t] = (min(seen), max(seen))
        if worst < 0.2:
            break
        for w, v, g in zip(net, speed, by):
            for i in range(len(w)):
                v[i] = -eps * g[i] + 0.9 * v[i]
                w[i] += v[i]
    return errors, outputs


@page(S + "paper-lab/")
def _(a):
    ln, sq, exp = math.log, math.sqrt, math.exp
    sig = lambda x: 1 / (1 + exp(-x))

    # 1 the definition of dv
    v = lambda x: x * x / 4
    a(1, _slope(v, 4, 1e-6) - 2 < 1e-6 and v(4) == 4 and 4 - v(4) / 2 == 2 and _all([(sq(20), "4.472"), (4 / 4.472, "0.894"), (v(4.01), "4.020025"), ((v(4.01) - v(4)) / 0.01, "2.0025"), (math.sin(math.pi / 4), "0.707")]) and 4 / 2 == 2 and v(14) - v(4) == 45 and 10 * 2 == 20, says="(a) Slope 2, B at x = 2, XB = 2, VB = 4.472. (b) 0.894 as printed and 2 with the subtangent. The curve grows by 2.0025 for each unit, so 2 is right. (c) No, a sine stays below 1. (d) The subtangent DX. The first definition has a slip. (e) dv = 20, while the curve grows by 45. Nothing in it is infinitely small.")

    # 2 the product
    a(2, _all([(5.1 * 3.2 - 15, "1.32"), (5 * 0.2 + 3 * 0.1, "1.3"), (0.1 * 0.2, "0.02"), (5.01 * 3.02, "15.1302"), (5 * 0.02 + 3 * 0.01, "0.13"), (0.01 * 0.02, "0.0002")]) and all(close((x + h) * (w + k) - x * w, x * k + w * h + h * k) for x, w, h, k in ((5, 3, 0.1, 0.2), (-2, 7, 0.3, -1))), says="(a) 1.32 against 1.3, then 0.1302 against 0.13. The leftover falls with the square of the step. (b) The leftover is Δx · Δv. It disappears only in the limit. (c) A constant v would make the product constant, and the two sides would not double together. (d) da = 0. Going back leaves a constant open.")

    # 3 the double sign
    low = lambda v0, y0, dv, dy: (y0 * dv - v0 * dy) / y0**2
    odd = [(6, 3, 1, 1), (6, 3, 1, 0.2), (6, 3, -1, 1), (-4, 2, 1, 3), (5, -2, -1, 0.5), (0.3, 7, 2, -2)]
    a(3, _all([(6.1 / 3.1, "1.9677"), (low(6, 3, 1, 1), "-0.333"), (6.1 / 3.02, "2.0199"), (low(6, 3, 1, 0.2), "0.2"), (low(6, 3, -1, 1), "-1"), ((2 - 6.1 / 3.1) / 0.1, "0.323")]) and all((low(*o) > 0) == ((o[0] + 1e-6 * o[2]) / (o[1] + 1e-6 * o[3]) > o[0] / o[1]) for o in odd), says="(a) It falls, and the lower signs are chosen. (b) It rises, and the lower signs are chosen. (c) The lower signs always, because dv and dy carry their own signs. (d) The true rate is −1, and neither reading gives it.")

    # 4 the bend from the sign of ddv alone
    four = {"x2": lambda x: x * x, "root": sq, "arch": lambda x: 10 - x * x, "over": lambda x: 1 / x}
    convex = {k: g(0.9) + g(1.1) > 2 * g(1) for k, g in four.items()}
    rising = {k: g(1.1) > g(1) for k, g in four.items()}
    curved = {k: _second(g, 1, 1e-3) > 0 for k, g in four.items()}
    same = {k: rising[k] == curved[k] for k in four}
    a(4, {k for k in four if same[k] == (not convex[k])} == {"arch", "over"} and {k for k in four if same[k] == convex[k]} == {"x2", "root"} and curved == convex and [round((1 + 0.1 * (k + 1)) ** 2 - (1 + 0.1 * k) ** 2, 2) for k in range(3)] == [0.21, 0.23, 0.25] and [10 - x * x for x in range(-2, 3)] == [6, 9, 10, 9, 6], says="(a) See the table. (b) For 10 − x² and 1/x. (c) For x² and √x. (d) The sign of ddv alone. The size of the increments tells steepness and not the bend. (e) Increments 3, 1, −1, −3. Only the reading as sizes needs the exception.")

    # 5 contrary flexure
    cub = lambda x: x**3 - 3 * x * x + 5 * x
    q4 = lambda x: x**4 + x + 1
    a(5, all(close(cub(x) - (2 * x + 1), (x - 1) ** 3, abs_=1e-9) for x in (-2, 0.3, 4)) and _second(cub, 0.9, 1e-3) < 0 < _second(cub, 1.1, 1e-3) and all(q4(x) - (x + 1) > 0 for x in (-0.1, 0.1)) and _second(q4, -0.1, 1e-3) > 0 and (-0.1) ** 3 < 0 < 0.1**3, says="(a) At x = 1, with the tangent 2x + 1 and the difference (x − 1)³. (b) All three conditions are met and the bend does not change. (c) The bend changes, and the sentence excludes it. (d) ddv changes its sign. The number of equal roots is odd and at least 3.")

    # 6 the fourth line
    printed = lambda p, q, x: -q / (p * x ** ((q + p) / q))
    right = lambda p, q, x: -p / (q * x ** ((p + q) / q))
    a(6, printed(1, 1, 3) == right(1, 1, 3) and _all([(4.01**-0.5, "0.499376"), ((4.01**-0.5 - 0.5) / 0.01, "-0.0624"), (printed(1, 2, 4), "-0.25"), (right(1, 2, 4), "-0.0625")]) and all(abs(_slope(lambda x: x ** (-p / q), 1.7, 1e-6) - right(p, q, 1.7)) < 1e-6 for p, q in ((1, 2), (3, 2), (2, 5))) and all(close(printed(p, p, 2.3), right(p, p, 2.3)) for p in (1, 2, 5)) and abs(printed(3, 2, 1.7) - right(3, 2, 1.7)) > 0.1, says="(a) A plus, and the line passes. (b) −0.25 against the true −0.0625, so it fails. (c) $$-a\\,dx$$ over $$b\\,\\sqrt[b]{x^{a+b}}$$. (d) Every pair with a = b. His own test was made on the line above.")

    # 7 one root
    at7 = lambda y: 10 / sq(9 + y * y)
    a(7, at7(4) == 2 and close(-2 * 8 / 10 / 5, -0.32) and abs(_slope(at7, 4, 1e-6) + 0.32) < 1e-6 and close(-32 / 100, -0.32) and _all([(at7(4.1), "1.9684"), ((at7(4.1) - 2) / 0.1, "-0.316"), (4 * 0.32, "1.28"), (2 + 1.28, "3.28"), (1 / 0.32, "3.125")]), says="(a) dr = 8 dy, 5 dx + 1.6 dy = 0, dx : dy = −0.32. (b) The same. (c) +0.32, and the step along the curve gives −0.316, so the printed minus is wrong. (d) 1.28 long, with D at 3.28, on the far side from A.")

    # 8 the long equation
    A, B, C, E0, F0, G, H, L, M = -2, 3, 8, 1, 1, 3, 1, 1, 2

    def left(x, y):
        return x / y + (A + B * x) * (C - x * x) / (E0 * x + F0 * x * x) ** 2 + A * x * sq(G * G + y * y) + y * y / sq(H * H + L * x + M * x * x)

    n, p, q, r, s = 1, 7, 2, 25, 4
    by_x, by_y = _slope(lambda t: left(t, 4), 1, 1e-6), _slope(lambda t: left(1, t), 4, 1e-6)
    print_y = -1 / 4 + A * 4 / sq(r) - 2 * 4 / sq(s)
    print_x = 1 / 4 - 2 * n * p * 3 / q**3 + (-2 * n + p * B) / q**2 + A * sq(r) - 16 * 5 / (2 * s * sq(s))
    a(8, left(1, 4) == 0 and abs(by_x + 15.25) < 1e-4 and abs(by_y - 2.3375) < 1e-4 and close(print_x, -15.25) and close(print_y, -5.85) and _all([(2.3375 / 15.25, "0.1533"), (15.25 / 2.3375, "6.524"), (4 * 2.3375 / 15.25, "0.613"), (5.85 / 15.25, "0.384")]) and close(0.0625 + 1.6 - 4, -2.3375) and abs(left(1.001, 4.0065)) < 2e-4 and rounds_to(left(1.001, 4), "-0.0153"), says="(a) n = 1, p = 7, q = 2, r = 25, s = 4, sum 0. (b) 3 dx, −2 dx, 3 dx, 8 dy, 5 dx. (c) −15.25 dx + 2.3375 dy = 0. (d) dx : dy = 0.1533, slope 6.524, DX = 0.613. (e) The second half gives −15.25 and is right. In the first half the double sign of the first piece, its yy, and the sign of the second piece are wrong. (f) The piece x : y has one length too many.")

    # 9 refraction
    f9 = lambda x: sq(16 + (7 - x) ** 2)
    g9 = lambda x: sq(9 + x * x)
    w9 = lambda x: 4 * f9(x) + 3 * g9(x)
    a(9, f9(4) == 5 == g9(4) and close(4 * 3 / 5, 2.4) and close(3 * 4 / 5, 2.4) and w9(4) == 35 and _all([(f9(3.9), "5.0606"), (g9(3.9), "4.9204"), (w9(3.9), "35.004"), (f9(4.1), "4.9406"), (g9(4.1), "5.0804"), (w9(4.1), "35.004")]) and all(_second(w9, x, 1e-3) > 0 for x in (-5, 0, 2, 4, 7, 12)) and abs(_slope(w9, 4, 1e-6)) < 1e-6, says="(a) −h(p − x)/f + rx/g = 0. (b) Two negative pieces would have to add up to 0. The sign of dl is the slip. (c) The angles do not depend on the lengths. QF and FP are then the sines, and h : r = QF : FP. (d) 2.4 on both sides, and ω = 35 against 35.004 on either side. (e) ω bulges downwards everywhere, so the level place is the only one and a least one.")

    # 10 six points
    six = (-16, -5, 3.5, 9, 16, 35)
    dist = lambda x, y: [math.hypot(x - t, y) for t in six]
    up, along = sum(12 / t for t in dist(0, 12)), sum(-(0 - t) / d for t, d in zip(six, dist(0, 12)))
    a(10, dist(0, 12) == [20, 13, 12.5, 15, 20, 37] and sum(dist(0, 12)) == 117.5 and _all([(up, "4.207"), (along, "1.441"), (along / up, "0.343"), (12 * up / along, "35.0"), (sum(dist(0.1, 12.034)), "117.500")]) and _all(list(zip(dist(0.1, 12.034), ("20.100", "13.070", "12.505", "14.968", "19.941", "36.916")))) and 2**6 == 64 and 2**2 == 4, says="(a) The six differentials add up to 0. The points 4 and 5 lie to the left of the foot. (b) 20, 13, 12.5, 15, 20, 37, g = 117.5, slope 0.343, T2 = 35.0. (c) The sum is 117.500. (d) 4 and 64.")

    # 11 the constant subtangent
    a(11, _all([(100 * 1.1, "110"), (100 * 1.1**2, "121"), (100 * 1.1**3, "133.1"), (100 * 1.1**10, "259.4"), (100 * 1.01**100, "270.5"), (100 * math.e, "271.8")]) and all(abs(3 * sq(x) / _slope(lambda t: 3 * sq(t), x, 1e-6) - 2 * x) < 1e-4 for x in (0.5, 2, 9)) and abs(100 * exp(0.7) / _slope(lambda t: 100 * exp(t / 10), 7, 1e-6) - 10) < 1e-4, says="(a) The derivative of w is w/a, and $$w = w_0\\,e^{x/a}$$. (b) 110, 121, 133.1 and 259.4, then 270.5, and the true curve 271.8. (c) For all three, each with its own ratio. (d) $$w = C\\sqrt x$$.")

    # 12 the forward pass
    def forward(w):
        h1, h2 = sig(w[0]), sig(w[1])
        o1, o2 = sig(w[2] * h1 + w[3] * h2), sig(w[4] * h1 + w[5] * h2)
        return h1, h2, o1, o2, ((o1 - 1) ** 2 + o2**2) / 2

    start = [1, -1, 2, -1, -1, 3]
    h1, h2, o1, o2, err = forward(start)
    a(12, _all([(h1, "0.7311"), (h2, "0.2689"), (h1, "0.73106"), (h2, "0.26894"), (2 * h1 - h2, "1.1932"), (-h1 + 3 * h2, "0.0758"), (o1, "0.7673"), (o2, "0.5189"), (err, "0.1617")]) and close(h1 + h2, 1), says="(a) Hidden 0.7311 and 0.2689, outputs 0.7673 and 0.5189. (b) E = 0.1617. (c) For 2y₁ − 3y₂ > 1. The bias −1 is the threshold 1 moved to the other side. (d) Yes, E changes smoothly.")

    # 13 symmetry needs a hidden layer
    rows = list(itertools.product((0, 1), repeat=6))
    sym = [t for t in rows if t == t[::-1]]
    tries = [(b, w1, w2) for b in range(-6, 7) for w1 in range(-6, 7) for w2 in range(-6, 7)]
    a(13, len(sym) == 8 and sum(t[0] for t in sym) == 4 and not any(b > 0 and w1 + w2 + b > 0 and w1 + b < 0 and w2 + b < 0 for b, w1, w2 in tries), says="(a) 8 of 64, 4 of 32, 4 of 32, one in eight each time. (b) The sums of the pairs contradict each other. (c) The rows 000000, 100001, 100000, 000001 give the same four conditions. (d) No. The derivatives exist, but straight functions make the hidden layer useless.")

    # 14, 15 the backward pass
    e1, e2 = (o1 - 1) * o1 * (1 - o1), o2 * o2 * (1 - o2)
    y1, y2 = 2 * e1 - e2, -e1 + 3 * e2
    t1, t2 = y1 * h1 * (1 - h1), y2 * h2 * (1 - h2)
    by = [t1, t2, e1 * h1, e1 * h2, e2 * h1, e2 * h2]
    nudge = [_slope(lambda z: forward(start[:k] + [z] + start[k + 1:])[4], start[k], 1e-6) for k in range(6)]
    a(14, all(abs(u - w) < 1e-6 for u, w in zip(by, nudge)), says="(a) The derivative of the square, then the chain rule with y(1 − y). (b) The weight enters $$x_j$$ multiplied by $$y_i$$. For a bias that factor is 1. (c) Every way from $$y_i$$ to E adds its part. (d) (7) replaces (4), and the work goes from the top down.")
    moved = forward([w - g for w, g in zip(start, by)])[4]
    nudged = forward([1, -1, 2, -1, -0.99, 3])[4]
    a(15, _all([(e1, "-0.0415"), (e2, "0.1295"), (y1, "-0.2126"), (y2, "0.4302"), (t1, "-0.0418"), (t2, "0.0846"), (by[2], "-0.0304"), (by[3], "-0.0112"), (by[4], "0.0947"), (by[5], "0.0348"), (nudged, "0.162667"), (err, "0.161718"), ((nudged - err) / 0.01, "0.095"), (sum(g * g for g in by), "0.0201"), (moved, "0.1424")]) and max(by, key=abs) == by[4], says="(a) Outputs −0.0415 and 0.1295, hidden −0.2126 and 0.4302 for the states, −0.0418 and 0.0846 for the totals. (b) See the table. The weight from hidden 1 to output 2, with 0.0947. (c) 0.095. (d) By 0.0201. In truth it falls by about 0.019.")

    # 16 Leibniz's equation backwards
    bn, bp, bq, br, bs = p / q**2, n / q**2, -2 * n * p / q**3, A / (2 * sq(r)), -16 / (2 * s * sq(s))
    a(16, (bn, bp, bq, bs) == (1.75, 0.25, -1.75, -1) and close(br, -0.2) and close(1 / 4 + A * sq(r) + bn * 3 - bp * 2 + bq * 3 + bs * 5, -15.25) and close(-1 / 16 + 8 / 2 + br * 8, 2.3375), says="(a) 1.75, 0.25, −1.75, −0.2 and −1. (b) −15.25 and 2.3375. (c) The same. (d) One run for each letter there, one run for all letters here.")

    # 17 counting
    family = 24 * 6 + 12 * 6 + 12 * 12 + 12 * 6 + 6 * 24
    a(17, 6 * 2 + 2 + 3 == 17 and family == 576 and 12 + 12 + 6 + 24 == 54 and family + 54 == 630 and 1500 * 100 * 631 == 94_650_000 and 631 / 2 == 315.5, says="(a) 17. (b) 630. (c) 631 against 2. (d) 94.65 million against 300,000.")

    # 18 a shared weight
    e18 = lambda w: (2 * w**3 - 1) ** 2 / 2
    a(18, 3 * -0.375 == -1.125 and abs(_slope(e18, 0.5, 1e-6) + 1.125) < 1e-6 and rounds_to(e18(0.51), "0.26989") and e18(0.5) == 0.28125 and rounds_to(e18(0.51) - e18(0.5), "-0.0114"), says="(a) −0.375 for each. (b) −1.125, the sum. (c) The direction is the same, with a third of the step. (d) Because (5) and (6) use the states of every step.")

    # 19 confident and wrong
    push = lambda y: y * y * (1 - y)
    a(19, _all([(push(0.5), "0.125"), (push(0.9), "0.081"), (push(0.99), "0.0098"), (push(0.999), "0.0010"), (4 / 27, "0.148"), (ln(0.8 / 0.2), "1.39"), (ln(0.99 / 0.01), "4.60")]) and close(push(2 / 3), 4 / 27) and all(push(k / 1000) <= 4 / 27 for k in range(1001)) and abs(_slope(lambda x: -ln(1 - sig(x)), 1.3, 1e-6) - sig(1.3)) < 1e-6, says="(a) 0.125, 0.081, 0.0098 and 0.0010. The worst unit is pushed least. (b) At y = 2/3, with 4/27 = 0.148. (c) 1.39, 4.60, and none. (d) It becomes y, and the push grows with the error.")

    # 20 momentum
    step = [0.0]
    for _ in range(200):
        step.append(-1 + 0.9 * step[-1])
    flip = 0.0
    for k in range(200):
        flip = -((-1) ** k) + 0.9 * flip
    a(20, close(step[-1], -10, rel=1e-6) and rounds_to(-step[7] / 10, "0.52") and rounds_to(abs(flip), "0.53") and close(0.1 / 0.1, 1) and close(0.005 / 0.5, 0.01) and close(0.01 / 0.1, 0.1), says="(a) −ε times the sum of αᵏ g(t − k). (b) 10 times −εg, and 52 per cent of it after 7 sweeps. (c) 0.53 times the plain step. (d) Factors 1, 0.01 and 0.1.")

    # 21 one valley
    def sweeps(h, alpha):
        w, move, k = 1.0, 0.0, 0
        while abs(w) > 0.001 or abs(move) > 0.001:
            move = -0.1 * h * w + alpha * move
            w, k = w + move, k + 1
        return k

    big, small = (1.899 + sq(1.899**2 - 3.6)) / 2, (1.899 - sq(1.899**2 - 3.6)) / 2
    a(21, _all([(ln(1000) / -ln(0.9), "65.6"), (big, "0.98887"), (small, "0.91013"), (sq(0.9), "0.9487")]) and [math.ceil(ln(1000) / -ln(z)) for z in (0.9, 0.999, big, sq(0.9))] == [66, 6905, 618, 132] and sweeps(1, 0) == 66 and abs(sweeps(1, 0.9) - 132) < 21 and abs(sweeps(0.01, 0.9) - 618) < 15 and close(abs(complex(0.9, 0.3)), sq(0.9)), says="(a) 0.9 and 66 sweeps, 0.999 and 6,905 sweeps. (b) r = 0.98887 and 0.91013. (c) Both have the size 0.9487, and w swings to a stop. (d) 6,905 sweeps against about 618.")

    # 22 weight decay
    a(22, rounds_to(0.002 / 0.998, "0.002004") and close(-0.01 * -0.02004 + 0.9 * 0.002004, 0.002004) and _all([(0.02004 * 4, "0.080"), (0.02004 * 0.01, "0.0002"), (0.998**1500, "0.05")]), says="(a) 0.002004w. (b) g = −0.02004w. (c) 0.080 and 0.0002. Yes, as the square of the weight. (d) Those on which E does not depend.")

    # 23 equal units stay equal
    def twin(first):
        net, speed = [list(first), list(first), [0.2, 0.2, 0.1]], [[0.0] * 7, [0.0] * 7, [0.0] * 3]
        for _ in range(5):
            g = [[0.0] * 7, [0.0] * 7, [0.0] * 3]
            for t in rows:
                _, h, _, y = _net918(net[:2], net[2], t)
                top = (y - (t == t[::-1])) * y * (1 - y)
                for j, u in enumerate(h + [1]):
                    g[2][j] += top * u
                for j in (0, 1):
                    for i, u in enumerate(t + (1,)):
                        g[j][i] += top * net[2][j] * h[j] * (1 - h[j]) * u
            for w, m, d in zip(net, speed, g):
                for i in range(len(w)):
                    m[i] = -0.1 * d[i] + 0.9 * m[i]
                    w[i] += m[i]
        return net

    t23 = twin([0.1, -0.2, 0.3, 0.05, -0.1, 0.2, 0.1])
    a(23, t23[0] == t23[1] and t23[2][0] == t23[2][1] and t23[0] != [0.1, -0.2, 0.3, 0.05, -0.1, 0.2, 0.1], says="(a) Every line of the computation gives equal results for equal units. (b) Those of the weights from the inputs, and the hidden units stay equal afterwards. (c) No.")

    # 24, 25 the audit of Figure 1
    hid = [[14.2, -3.6, 7.2, -7.2, 3.6, -14.2, -1.1], [-14.2, 3.6, -7.1, 7.1, -3.6, 14.2, -1.1]]
    out = [-8.8, -8.8, 6.4]
    ans = {t: _net918(hid, out, t) for t in rows}
    off = {t: ans[t][3] for t in rows if t not in sym}
    worst = max(off, key=off.get)
    a(24, all(rounds_to(ans[t][1][0], "0.2497") and rounds_to(ans[t][1][1], "0.2497") and rounds_to(ans[t][3], "0.881") for t in sym) and worst == (1, 1, 0, 1, 0, 0) and _all([(off[worst], "0.156"), (ans[worst][1][0], "0.9089"), (ans[worst][1][1], "0.0100"), (ans[worst][2], "-1.686"), (off[(1, 0, 0, 0, 0, 0)], "0.083"), (17.6 * sig(-1.1), "4.40"), (8.8 * sum(ans[worst][1]), "8.09"), ((4.395 + 8.086) / 2, "6.24")]), says="(a) Totals −1.1, states 0.2497, output 0.881. (b) 0.156. (c) 0.083. (d) On above 0.8 and off below 0.2. (e) Between 4.40 and 8.09.")
    sums = sorted(round(sum(u * w for u, w in zip(t, (14.2, -3.6, 7.2))), 1) for t in itertools.product((0, 1), repeat=3))
    cancel = lambda w: ["".join(map(str, t)) for t in rows if t not in sym and sum(u * z for u, z in zip(t, list(w) + [-z for z in w[::-1]])) == 0]
    a(25, sums == [-3.6, 0, 3.6, 7.2, 10.6, 14.2, 17.8, 21.4] and rounds_to(min(y - x for x, y in zip(sums, sums[1:])), "3.4") and sorted(cancel((1, 2, 3))) == ["001011", "110100"] and not cancel((2, 3, 4)) and not cancel((1, 2, 4)) and 3.6 * 512 > 1800, says="(a) −3.6, 0, 3.6, 7.2, 10.6, 14.2, 17.8, 21.4, with the smallest gap 3.4. (b) 110100 and 001011, two rows. (c) No, 2 : 3 : 4 works as well. The three sizes must differ, and none may be the sum of the other two. (d) Double nine times, to 512 times the smallest.")

    # 26 the plain, from this page's own run
    errors, outputs = _train918(3, 0.1, 5200)
    calm, seen = _train918(3, 0.03, 1300)
    e26 = lambda y: (8 * (1 - y) ** 2 + 56 * y * y) / 2
    a(26, e26(0) == 4 and e26(1 / 8) == 3.5 and all(e26(k / 1000) >= 3.5 for k in range(1001)) and 56 * 0.125 - 8 * 0.125 == 6 and len(errors) - 1 == 5073 and len(calm) - 1 == 1203 and _all(list(zip(errors[:6], ("8.00", "4.41", "3.50", "3.71", "3.86", "3.94")))[1:]) and errors[4600] > 3.9 > errors[4700] and outputs[50][1] < 0.000013 and 0.001 < seen[50][1] < 0.01, says="(a) 4 for y = 0, and least at y = 1/8 with 3.5. (b) About −0.00001 for each of the eight rows. (c) No, the network left it without help. (d) The derivative is 6, and momentum carries the bias far below 0. (e) A slower start does not overshoot to where the slope dies out.")

    # 27 a barrier and the way round it
    e27 = lambda w, b=0.0: (sig(4 * w + b) ** 2 + (1 - sig(w + b)) ** 2) / 2
    a(27, _all([(e27(-1), "0.267"), (e27(-0.33), "0.191"), (e27(0), "0.250"), (e27(1.1), "0.519"), (e27(3), "0.501"), (e27(6), "0.500"), (_slope(lambda b: e27(-0.33, b), 0, 1e-6), "-0.106"), (sig(-4), "0.018"), (sig(5), "0.993"), (_slope(lambda b: e27(2, b), 0, 1e-6), "-0.012")]) and abs(_slope(e27, -0.3284, 1e-6)) < 1e-4 and abs(_slope(e27, 1.104, 1e-6)) < 1e-4 and all(e27(k / 10) > 0.4999 for k in range(8, 200)), says="(a) A valley with 0.191 near −0.33, a hill with 0.519 near 1.1, and a plain towards 0.5. From −1 the valley, from 2 the plain. (b) Both totals have the sign of w. (c) −0.106, so it is a hillside. (d) For example w = −3, b = 8. (e) The first output is wrong and sure of itself, so it hardly counts. The extra direction opened the valley. It does not lead off the plain.")
    a("the table of six points", _all([(12 / 13, "0.923"), (12 / 37, "0.324"), (-5 / 13, "-0.385"), (35 / 37, "0.946")]), says="| 9 | 37 | 0.324 | 0.946 |")
    a("the cheap trick", rounds_to((7 * (8 / 9) ** 2 + 56 * (1 / 9) ** 2) / 2, "3.11"), says="= 3.11$$")
