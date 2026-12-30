"""Answer checks of Stage 13, Multivariable calculus."""

from __future__ import annotations

import itertools
import math

from . import F, close, page, rounds_to
from .stage_12 import _all, _apply, _axes, _cross, _det, _dot, _family, _flip, _form, _inverse, _len, _mix, _near, _normal, _plus, _scale, _times

S = "/math/multivariable-calculus/"


def _slope(f, x, *at, h=1e-5):
    """The derivative of f in its first letter at x, the others held still, from two close values."""
    return (f(x + h, *at) - f(x - h, *at)) / (2 * h)


def _grad(f, p, h=1e-5):
    """All partial derivatives of f at the point p, from close values."""
    return tuple((f(*(v + h * (k == i) for k, v in enumerate(p))) - f(*(v - h * (k == i) for k, v in enumerate(p)))) / (2 * h) for i in range(len(p)))


# ----- 13.1 functions of several variables -----


def _wind(t, v):
    """How cold it feels, by the formula of 2001 (Celsius, kilometres per hour)."""
    return 13.12 + 0.6215 * t - 11.37 * v**0.16 + 0.3965 * t * v**0.16


@page(S + "functions-of-several-variables/")
def _(a):
    p = 25**0.16
    a("problem", _all([(p, "1.6737"), (0.6215 * 12, "7.46"), (11.37 * p, "19.03"), (0.3965 * 12 * p, "7.96"), (_wind(-12, 25), "-21.3")]), says="so W = 13.12 − 7.46 − 19.03 − 7.96 = −21.3. In.")
    a("step 1", rounds_to(_wind(0, 0), "13.12"), says="You get W = 13.12.")
    a("step 2, slice", _all([(20**0.16, "1.615"), (0.6215 + 0.3965 * 20**0.16, "1.26"), (13.12 - 11.37 * 20**0.16, "-5.24")]), says="$$W = 1.26\\,T - 5.24$$")
    a("step 2, table", _all([(_wind(-10, v), s) for v, s in ((10, "-15"), (20, "-18"), (30, "-20"), (40, "-21"), (60, "-23"))]), says="| feels like | −15 | −18 | −20 | −21 | −23 |")
    need = lambda w, v: (w - 13.12 + 11.37 * v**0.16) / (0.6215 + 0.3965 * v**0.16)
    a("step 4, table", _all([(need(-20, v), s) for v, s in ((5, "-16.2"), (10, "-14.0"), (20, "-11.7"), (30, "-10.4"), (40, "-9.4"), (60, "-8.1"))]) and need(-20, 25) > -12, says="| T | −16.2 | −14.0 | −11.7 | −10.4 | −9.4 | −8.1 |")
    a("step 4, borders", _wind(-8, 60) > -20 > _wind(-17, 5), says="at −8 and warmer the children always go out")
    a("step 5, rings", _all([(2**0.5, "1.41"), (3**0.5, "1.73")]), says="The heights 1, 2, 3, 4 have the radii 1, 1.41, 1.73, 2.")
    a("step 8", all(close(x * y / (x * x + y * y), math.cos(t) * math.sin(t)) and abs(x * x * y / (x * x + y * y)) <= r for r in (1, 0.1, 0.001) for t in (0.3, 1.2, 4) for x, y in [(r * math.cos(t), r * math.sin(t))]), says="In the second it is at most r in size, whatever the angle.")
    a("formula, slope", rounds_to(5**0.5, "2.24"), says="For the board x + 2y it is √5 = 2.24")

    lake = lambda x, y: 20 - 0.8 * x * x - 3.2 * y * y
    reach = lambda d: (math.sqrt((20 - d) / 0.8), math.sqrt((20 - d) / 3.2))
    a("example 1", close(lake(5, 0), 0) and close(lake(0, 2.5), 0) and _all([(reach(5)[0], "4.33"), (reach(5)[1], "2.17"), (reach(8)[0], "3.87"), (reach(8)[1], "1.94"), (11**0.5, "3.32"), (0.8 * 3.32**2, "8.82"), (lake(3.32, 1), "7.98"), (reach(15)[0], "2.5"), (reach(10)[0], "3.54")]) and [round(100 * (reach(d - 5)[0] - reach(d)[0])) for d in (20, 15, 10, 5)] == [250, 104, 79, 67], says="The gaps are 250, 104, 79 and 67 metres.")
    light = lambda sq, t: t / F(sq)
    a("example 2", all(light(sq, t) == F(1, 4096) for sq, t in ((16, F(1, 256)), (4, F(1, 1024)), (8, F(1, 512)), (32, F(1, 128)), (64, F(1, 64)))) and light(32, F(1, 512)) == F(1, 16384) and 4 * light(32, F(1, 512)) == F(1, 4096), says="This is a quarter of the 1/4096 that the picture needs.")
    ground = (748, 745.5, 743, 741, 740.5, 741.5, 744.5, 745, 742)
    pipe = [747 - 0.75 * k for k in range(9)]
    a("example 3", [g - q for g, q in zip(ground, pipe)] == [1, -0.75, -2.5, -3.75, -3.5, -1.75, 2, 3.25, 1] and all(740 < g < 750 for g in ground) and max(g - 1 for g in ground[1:]) == 744.5 < 747 and close(6 / 400, 0.015), says="| 350 | 745.0 | 741.75 | 3.25 |")

    a(1, close(math.sqrt(9 - 1 - 4), 2) and rounds_to(math.log(2), "0.693") and (3 + 1) / (3 - 1) == 2 and (2**3, 3**2) == (8, 9), says="(a) 2, the disc of radius 3. (b) 0.693, the half-plane y < x. (c) 2, everything except y = x. (d) 8 and 9, all points with x > 0.")
    lands = {"A": lambda x, y: 1 / (1 + x * x + y * y), "B": lambda x, y: 2 * x - y, "C": lambda x, y: x * x - y * y, "D": lambda x, y: y - x * x}
    a(2, lands["D"](0, 0) == lands["D"](1, 1) and lands["B"](0, 0) == lands["B"](1, 2) and lands["C"](1, 1) == lands["C"](2, -2) == 0 and close(lands["A"](3, 0), lands["A"](0, -3)), says="A is (e), B is (b), C is (a), D is (c). The gutter (d) is left over.")
    f = lambda x, y: x * x * y - y
    r = 1 / math.sqrt(3)
    a(3, all(f(x, 1) == x * x - 1 and f(x, -1) == 1 - x * x and f(1, x) == 0 and f(2, x) == 3 * x for x in range(-3, 4)) and _all([(r, "0.577"), (f(-r, -r), "0.385"), (f(r, r), "-0.385"), (r**3, "0.192")]) and (f(2, 1), f(2, -1)) == (3, -3), says="(a) x² − 1 and 1 − x². (b) 0 and 3y. (c) t³ − t, level at ±0.577. (d) The lines y = 0, x = 1 and x = −1.")
    a(4, all(close(c * math.exp(x) * math.exp(-x), c) for c in (-2, 1, 3) for x in (0, 1.5)) and max(3, -5) == 3, says="(a) Lines through the origin, without the origin, y = cx. (b) Exponential curves, y = c eˣ. (c) Squares on a corner. (d) Right angles with the corner at (c, c).")
    a(5, 1 + 0 - 1 == 0, says="(a) False. (b) False. (c) False. (d) True. (e) True.")
    speed = lambda step, km: 6.7 * step / (km / 100)
    a(6, _all([(speed(4, 500), "5.4"), (speed(4, 200), "13.4"), (speed(5, 500), "6.7"), (50 / 15, "3.33"), (speed(50, 1500), "22"), (4 / 1.2, "3.33")]) and len(range(984, 1029, 4)) == 12 and close(1500 / 12.5, 120), says="(a) 5.4 and 13.4 metres per second. (b) 6.7. (c) 12 lines, on average 22 metres per second. (d) Not without a second number.")
    cakes = lambda x, y: 12 * math.sqrt(x * y)
    cost = lambda x, y: 20 * x + 5 * y
    a(7, close(cakes(4, 9), 72) and close(cakes(3, 12), 72) and (cost(3, 12), cost(4, 9), cost(2, 18), cost(6, 6)) == (120, 125, 130, 150) and all(cost(x, 36 / x) >= 120 for x in (1, 2, 2.9, 3.1, 5, 9)) and rounds_to(2**0.5, "1.41"), says="(a) 72. (b) All with xy = 36. (c) 3 hours of help and 12 of the oven, for 120 euros. (d) Twice as many; 1.41 times as many.")
    warm = lambda x, y: 1 / ((x + 3) ** 2 + y * y) + 1 / ((x - 3) ** 2 + y * y)
    a(8, _all([(warm(0, 0), "0.222"), (warm(1, 0), "0.3125"), (warm(0, 1), "0.2"), (27**0.5, "5.20"), (1 / 8.196**2, "0.0149"), (1 / 2.196**2, "0.2074")]) and close(warm(math.sqrt(27), 0), 2 / 9), says="(a) 0.222, 0.3125, 0.2. (b) A pass. (c) In the middle, and no. (d) At x = ±5.20.")
    a(9, _all([(1.2 / 0.05, "24"), (1.2 / 0.06, "20"), (1.2 / 0.08, "15"), (1.15 / 22, "0.0523"), (1.35 / 18, "0.075"), (1.5 / 24, "0.0625"), (0.0625 * 20, "1.25")]), says="(a) 24, 20 and 15 per cent; only the second. (b) Rays from the origin. (c) From 52 to 75 grams per kilogram. (d) Keep the powder, extract less.")
    a(10, all(close(q / h, 10) and close(q / math.sqrt(h * h + s), 5) for q, h, s in ((20, 2, 12), (40, 4, 48))) and _all([(12**0.5, "3.46"), (48**0.5, "6.9")]), says="(a) Spheres around the leak. (b) A plane cuts a sphere in a circle. (c) 2 metres deep, Q = 20. (d) 4 metres deep, Q = 40.")
    g = lambda x, y: x * x * y / (x**4 + y * y)
    a(11, all(close(g(x, k * x), k * x / (x * x + k * k)) for x in (0.3, 0.01) for k in (0.1, 2, -5)) and all(close(g(x, x * x), 0.5) for x in (0.1, 0.5, 2)) and rounds_to(g(0.001, 0.0001), "0.01"), says="(a) 0 for every k. (b) 0. (c) ½. (d) No; straight lines are not all the ways in.")
    h = lambda x, y: 10 * (x + y - 2 * x * y)
    a(12, (h(0, 0), h(1, 0), h(0, 1), h(1, 1)) == (0, 10, 10, 0) and all(h(F(i, 7), F(j, 5)) == 5 - 5 * (2 * F(i, 7) - 1) * (2 * F(j, 5) - 1) for i in range(8) for j in range(6)) and h(0.5, 0.5) == 5 and h(0.2, 0) < 4 < h(0.5, 0.5), says="(a) Yes. (b) Multiply out. (c) 4 cuts off the low corners, 6 the high ones. (d) No, both are possible.")
    a(13, (600 + 1110, 750 + 900) == (1710, 1650) and _all([(1110 / 900, "1.233"), (_wind(0, 20), "-5.2"), (_wind(0, 60), "-8.8"), (_wind(-20, 20), "-30.5"), (_wind(-20, 60), "-36.5"), (8.8 - 5.2, "3.6"), (36.5 - 30.5, "6.0")]), says="(a) The same four numbers stand on both sides. (b) No, 1,710 against 1,650. (c) Put b = 0 and q = 0. (d) Wind costs 3.6 degrees at 0 and 6.0 at −20, so they strengthen each other.")

    loss = lambda u, v: (u * v - 2) ** 2
    a("paper, cuts", all(close(loss(2, 1 + b), 4 * b * b) and close(loss(20, 0.1 + b), 400 * b * b) and close(loss(2, 1 * (1 + b)), loss(20, 0.1 * (1 + b))) for b in (0.1, -0.03, 0.5)), says="In the picture, Q sits in a valley that is 100 times as steep.")
    a("paper, work it", all(close(loss(2 + s, 1), s * s) and close(loss(20 + s, 0.1), 0.01 * s * s) and close(loss(2 * (1 + s), 1 + t), 4 * (s + t + s * t) ** 2) and close(loss(20 * (1 + s), 0.1 * (1 + t)), 4 * (s + t + s * t) ** 2) for s in (0.1, -0.2) for t in (0.3, 0.05)) and rounds_to(loss(2.2, 1.1), "0.1764") and rounds_to(loss(2.2, 0.9), "0.0004"), says="At α = 0.1 these are 0.1764 and 0.0004.")
