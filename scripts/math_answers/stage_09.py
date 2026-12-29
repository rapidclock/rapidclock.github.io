"""Answer checks of Stage 9, Differential calculus."""

from __future__ import annotations

import math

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
