"""Answer checks of Stage 13, Multivariable calculus."""

from __future__ import annotations

import itertools
import math
import random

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


# ----- 13.2 partial derivatives -----


def _bell(z):
    """The area under the bell curve up to z."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def _ticket(x, left, c=100.0, r=0.05, v=0.2):
    """Black and Scholes, equation (13): share price x, remaining time, fixed price, interest, unrest."""
    d1 = (math.log(x / c) + (r + v * v / 2) * left) / (v * math.sqrt(left))
    return x * _bell(d1) - c * math.exp(-r * left) * _bell(d1 - v * math.sqrt(left)), d1


@page(S + "partial-derivatives/")
def _(a):
    def d(f, i, *at, h=1e-4):
        up, down = list(at), list(at)
        up[i] += h
        down[i] -= h
        return (f(*up) - f(*down)) / (2 * h)

    def both(f, *at, h=1e-3):
        x, y = at
        return (f(x + h, y + h) - f(x - h, y + h) - f(x + h, y - h) + f(x - h, y - h)) / (4 * h * h)

    grow = lambda u, v: 60 * u / (u + 4) * v / (v + 4)
    a("problem", close(grow(1, 4), 6), says="so P = 60 · 0.2 · 0.5 = 6.")
    a("step 3, table", _all([(d(grow, 0, 1, 4), "4.80"), (d(grow, 1, 1, 4), "0.75"), (d(grow, 0, 12, 4), "0.47"), (d(grow, 1, 12, 4), "2.81"), (4.8 / 4, "1.20"), (0.47 / 4, "0.12")]), says="| January | 1 | 4 | 4.80 | 0.75 |")
    a("step 4", close(grow(32 / 22, 4), 8) and close(grow(1, 8), 8) and _all([(32 / 22 - 1, "0.45"), (2 / 0.45, "4.4")]), says="From January it is 0.45 to the next line on the right")
    a("step 5", _all([(grow(1, 5), "6.67"), (grow(2, 4), "10.00"), (grow(2, 5), "11.11"), (grow(2, 5) - grow(2, 4) - grow(1, 5) + grow(1, 4), "0.44"), (both(grow, 1, 4), "0.60")]), says="and at (1, 4) this is 960/(25 · 64) = 0.60.")
    a("step 6", _all([(d(lambda x, y: x**3 * y * y, 0, 2.0, 3.0), "108.0"), (both(lambda x, y: x**3 * y * y, 2.0, 3.0), "72.0")]), says="f_{yx} &= 6x^2y")
    a("step 7", _all([(4.8 * 0.5 + 0.75 * 0.5, "2.8"), (grow(1.5, 4.5) - 6, "2.66"), (5.55 * 0.05, "0.278"), (grow(1.05, 4.05) - 6, "0.276"), (0.6 * 0.25, "0.15")]), says="The true value is 2.66, because half a unit is not quite small here.")

    loss = lambda t, w: 480 * (t - 5) / (w + 2)
    a("example 1", (loss(21, 6), loss(21, 18), loss(20, 7)) == (960, 384, 800) and _all([(d(loss, 0, 21, 6), "60.0"), (d(loss, 1, 21, 6), "-120.0"), (both(loss, 21, 6), "-7.5"), (d(loss, 0, 21, 18), "24.0"), (d(loss, 1, 21, 18), "-19.2")]), says="The formula gives H(20, 7) = 480 · 15 : 9 = 800, a saving of 160.")
    pv, vt, tp = (lambda v, t: 8.3 * t / v), (lambda p, t: 8.3 * t / p), (lambda p, v: p * v / 8.3)
    v = vt(100, 300)
    a("example 2", rounds_to(d(pv, 0, v, 300) * d(vt, 1, 100, 300) * d(tp, 0, 100, v), "-1.0000") and _all([(d(pv, 1, v, 300), "0.33"), (d(tp, 0, 100, v), "3.00"), (v, "24.9"), (8.3 * 301 / 24.9, "100.33")]), says="At 301 kelvin the pressure is 8.3 · 301 : 24.9 = 100.33.")
    keep = lambda r, s: r * s / 2 - math.pi * r**3
    a("example 3", _all([(2 * math.pi, "6.28"), (4 * math.pi, "12.57"), (6 * math.pi, "18.85"), (d(keep, 0, 1.0, 6 * math.pi), "0.000"), (math.pi * 1.21 * 2, "7.60"), (18.85 / (2 * math.pi * 1.1) - 1.1, "1.63"), (1.1 * 18.85 / 2, "10.37"), (math.pi * 1.331, "4.18"), (keep(1.1, 6 * math.pi), "6.19"), (2 * math.pi - 6.186, "0.10")]), says="the second formula gives 1.1 · 18.85 : 2 − π · 1.331 = 10.37 − 4.18 = 6.19.")

    p = (1.3, 0.7)
    r = math.hypot(*p)
    a(1, _near([d(f, i, *p) for f in (lambda x, y: 4 * x * x * y - 3 * y * y + 7, lambda x, y: math.exp(x * y), lambda x, y: x / (x + y), math.hypot, lambda x, y: x**y) for i in (0, 1)], [8 * 1.3 * 0.7, 4 * 1.69 - 4.2, 0.7 * math.exp(0.91), 1.3 * math.exp(0.91), 0.7 / 4, -1.3 / 4, 1.3 / r, 0.7 / r, 0.7 * 1.3**-0.3, 1.3**0.7 * math.log(1.3)], 1e-6) and rounds_to(3.01 / 4.01 - 0.75, "0.000623"), says="(a) 8xy and 4x² − 6y. (b) y $$e^{xy}$$ and x $$e^{xy}$$. (c) y/(x + y)² and −x/(x + y)². (d) x/√(x² + y²) and y/√(x² + y²). (e) y $$x^{y-1}$$ and xʸ ln x.")
    rows = ((12.6, 14.2, 15.8), (12.0, 13.4, 14.6), (11.0, 12.2, 13.0))
    a(2, _all([((rows[1][2] - rows[1][0]) / 4, "0.65"), ((rows[2][1] - rows[0][1]) / 2, "-1.0"), (13.4 + 0.325 - 0.2, "13.5"), ((rows[2][2] - rows[2][0] - rows[0][2] + rows[0][0]) / 8, "-0.15")]) and _near([(q[2] - q[0]) / 4 for q in rows], [0.8, 0.65, 0.5]), says="(a) 0.65 and −1.0 degrees per kilometre. (b) 13.5 degrees. (c) −0.15. (d) The further north, the weaker the warming to the east.")
    hill = lambda x, y: 50 - 100 / 9 * math.hypot(x, y / 0.78)
    a(3, d(hill, 0, -2.7, 0) > 1 and abs(d(hill, 1, -2.7, 0)) < 1e-6 and d(hill, 0, 2.0, 1.86) < -1 and d(hill, 1, 2.0, 1.86) < -1 and abs(d(hill, 0, 0, -2.106)) < 1e-6 and d(hill, 1, 0, -2.106) > 1 and close(hill(-2.7, 0), 20) and close(hill(0, -2.106), 20) and 10 < hill(2, 1.86) < 20, says="A: positive and 0. B: negative and negative. C: 0 and positive. Largest at A.")
    q = 1.3 + 1.4
    a(4, _near([both(f, *p) for f in (lambda x, y: x**3 * y + 2 * x * y * y, lambda x, y: math.log(x + 2 * y), lambda x, y: x * math.sin(y))], [3 * 1.69 + 2.8, -2 / q**2, math.cos(0.7)], 1e-5), says="(a) 6xy, 4x, mixed 3x² + 4y. (b) −1/(x + 2y)², −4/(x + 2y)², mixed −2/(x + 2y)². (c) 0, −x sin y, mixed cos y.")
    a(5, d(lambda x, y: y * y, 0, 1.0, 2.0) == 0 and close(0.1 * 0.1 / 0.02, 0.5) and rounds_to(both(lambda x, y: math.sin(x) + y**3, *p), "0.00000"), says="(a) False. (b) True. (c) False. (d) True. (e) True.")
    feel = lambda t, w: _wind(t, w)
    a(6, _all([(20**0.16, "1.615"), (20**-0.84, "0.0807"), (d(feel, 0, -10, 20), "1.26"), (-11.37 - 3.965, "-15.335"), (d(feel, 1, -10, 20), "-0.198"), (1.26 / 0.198, "6.4"), (both(feel, -10, 20), "0.0051"), (60**-0.84, "0.0321"), (d(feel, 1, -10, 60), "-0.079"), (_wind(-10, 21) - _wind(-10, 20), "-0.194")]), says="(a) 1.26 per degree and −0.198 per km/h. (b) 6.4 km/h. (c) 0.0051; they strengthen each other. (d) −0.079; more wind on top of much wind hardly counts.")
    tea, coffee = (lambda p, q: 150 - 40 * p + 12 * q), (lambda p, q: 260 - 45 * q + 12 * p)
    a(7, _near([tea(3, 3.5), coffee(3, 3.5), tea(3, 3.7), coffee(3, 3.7), 3 * (tea(3, 3.7) - tea(3, 3.5)), 3.7 * 129.5 - 3.5 * 138.5, 260 - 315 + 36, -3.8 - 1.8], [72, 138.5, 74.4, 129.5, 7.2, -5.6, -19, -5.6]), says="(a) Rivals, because both cross terms are positive. (b) They are bought together. (c) Tea +7.20, coffee −5.60 euros. (d) Too little.")
    w = 2 * math.pi / 365
    earth = lambda t, z: 10 + 9 * math.exp(-z / 2.4) * math.sin(w * t - z / 2.4)
    bend = lambda t, z: d(lambda t, z: d(earth, 1, t, z, h=1e-3), 1, t, z, h=1e-3)
    a(8, _all([(w, "0.0172"), (9 * math.exp(-1), "3.3"), (9 * math.exp(-2.5), "0.74"), (2.4 * math.pi, "7.5"), (9 * math.exp(-math.pi), "0.39"), (0.0172 * 5.76 / 2, "0.050")]) and all(rounds_to(d(earth, 0, t, z) - w * 2.88 * bend(t, z), "0.0000") for t in (10, 200) for z in (1.0, 5.0)) and all(earth(273.75, 2.4 * math.pi) >= earth(t, 2.4 * math.pi) for t in range(366)), says="(a) ±3.3 and ±0.74 degrees. (b) 7.5 metres. (c) ωE cos s and 2a²E cos s. (d) k = ω/(2a²) = 0.050 m² per day.")
    hump = lambda x, t: math.exp(-((x - 3 * t) ** 2))
    a(9, close(-12 * -0.4, 4.8) and rounds_to(d(hump, 1, 0.4, 0.2) + 3 * d(hump, 0, 0.4, 0.2), "0.0000") and rounds_to(d(lambda x, t: d(hump, 1, x, t, h=1e-3), 1, 0.4, 0.2, h=1e-3) - 9 * d(lambda x, t: d(hump, 0, x, t, h=1e-3), 0, 0.4, 0.2, h=1e-3), "0.000"), says="(a) The same value of x − ct is found further right later. (b), (c) Chain rule; yes, waves to the left as well. (d) They rise at 4.8 metres per second.")
    a(10, 300 - 150 - 200 + 100 == 50 and F(150, 100) == F(300, 200) and rounds_to(both(lambda x, y: math.log(grow(x, y)), 1, 4), "0.0000"), says="(a) Yes, by 50 sacks. (b) Right as well, on the scale of percentages. (c) ln f is a sum. (d) One has to name the scale.")
    odd = lambda x, y: x * y * (x * x - y * y) / (x * x + y * y) if x or y else 0.0
    a(11, all(rounds_to(d(odd, 0, 0.0, y, h=1e-6) + y, "0.000000") and rounds_to(d(odd, 1, y, 0.0, h=1e-6) - y, "0.000000") for y in (0.5, -2.0, 0.01)) and odd(0.1, 0.001) / 1e-4 > 0.99 and odd(0.001, 0.1) / 1e-4 < -0.99, says="(a) −y. (b) x. (c) −1 and 1. (d) The mixed derivative is not continuous at the origin.")
    one, two = (lambda x, y: x * x * y + x + y**3), (lambda x, y: 3 * x * x * y + x * y * y)
    a(12, _near([d(one, 0, *p), d(one, 1, *p), d(two, 0, *p), d(two, 1, *p)], [2 * 0.91 + 1, 1.69 + 3 * 0.49, 6 * 0.91 + 0.49, 3 * 1.69 + 1.82], 1e-6), says="(a) x²y + x + y³ + c. (b) There is none, because g′(y) would have to contain x. (c) Compare the mixed derivatives. (d) c = 6, f = 3x²y + xy² + const.")
    cakes = lambda x, y: 12 * math.sqrt(x * y)
    a(13, _all([(d(cakes, 0, 4, 9), "9.000"), (d(cakes, 1, 4, 9), "4.000")]) and close(cakes(4, 9), 72) and close(4 * 9 + 9 * 4, 72), says=r"(a) Yes. (b) x $$f_{x}$$ + y $$f_{y}$$ = f. (c) 9 and 4 cakes per hour, and nothing is left. (d) x $$f_{x}$$ + y $$f_{y}$$ = 2f.")

    worth = {10: 2.875, 15: 5.0, 20: 7.875}
    a("paper, bet", [x - 2 * worth[x] for x in (10, 15, 20)] == [4.25, 5.0, 4.25] and close((worth[20] - worth[10]) / 10, 0.5) and close((worth[20] - 10 + worth[10]) / 25, 0.03), says="That is the missing money.")
    steps = [0.5 + 0.03 * k for k in range(5)]
    a("paper, adjusting", rounds_to(sum(0.015 / one for one in steps), "0.13"), says="loses about 13 cents on the way to 20, and not 75.")
    a("paper, time", close(0.06 * 5 - 0.06 * 15 * 0.5 - 0.5 * 0.16 * 225 * 0.03, -0.69) and close(-2 * 0.54 + 2 * 0.69, 0.3) and close(0.06 * 5, 0.3), says="0.30 − 0.45 − 0.54 = −0.69 dollars per year.")
    a("paper, delta", all(rounds_to(d(lambda x, t: _ticket(x, t)[0], 0, x, 0.5) - _bell(_ticket(x, 0.5)[1]), "0.00000") for x in (80.0, 100.0, 125.0)), says="The bracket is 0, and that needs a proof.")
    a("code", _all([(_ticket(100, 0.5)[0], "6.889"), (0.43 / 6.89, "0.06")]), says="With an option worth 6.89, daily adjusting still leaves an error of about 6 per cent.")


# ----- 13.3 gradient and directional derivatives -----


def _toward(f, p, arrow):
    """The slope of f at p in the direction of the arrow, whatever its length."""
    return _dot(_grad(f, p), arrow) / _len(arrow)


@page(S + "gradient-and-directional-derivatives/")
def _(a):
    deg = lambda t: math.degrees(math.atan(t))
    ski = (0.36, 0.48)
    a("problem", _all([(deg(0.36), "20"), (deg(0.48), "26"), (deg(0.6), "31")]), says="That is 0.48, or 26 degrees.")
    a("step 1", close(3 * 0.36 + 4 * 0.48, 3) and _len((3, 4)) == 5, says="The slope in this direction is 3.00 : 5 = 0.60.")
    way = lambda arrow: _dot(ski, arrow) / _len(arrow)
    a("step 2, table", _all([(way(v), s) for v, s in (((0, 1), "0.480"), ((1, 1), "0.594"), ((1, 0), "0.360"), ((1, -1), "-0.085"), ((-1, 1), "0.085"))]), says="| south-east | −0.085 | north-west | 0.085 |")
    a("step 4", close(_len(ski), 0.6) and close(0.6 * math.cos(math.radians(60)), 0.3) and rounds_to(math.degrees(math.atan2(-0.36, -0.48)) % 360, "217") and 202.5 < 217 < 225, says="So the friends must stay at least 60 degrees away from the steepest direction.")
    a("step 6", _near(_grad(lambda *p: sum(v * v for v in p), (1.0, 2.0, -2.0)), (2, 4, -4), 1e-5), says="It points straight away from the centre, as it should.")
    a("step 7", rounds_to(deg(3), "72"), says="a slope of 3.00, a wall of 72 degrees.")

    sugar = lambda x, y: 600 / math.hypot(x, y)
    g = _grad(sugar, (30.0, 40.0))
    a("example 1", _near(g, (-0.144, -0.192), 1e-6) and _all([(_dot(g, (-20, 0)), "2.88"), (0.144 * 14.14, "2.036"), (0.192 * 14.14, "2.715"), (_dot(g, (-200**0.5, 200**0.5)), "-0.68"), (math.hypot(10, 40), "41.2"), (sugar(10, 40), "14.55"), (sugar(30, 40), "12.00")]), says="The change is 2.55, a bit less than 2.88")
    q = (6378 / 6357) ** 2
    far = math.sqrt(2) / math.sqrt(1 / 6378**2 + 1 / 6357**2)
    a("example 2", _all([(q, "1.00662"), (deg(q), "45.19"), (far, "6367"), (math.radians(deg(q) - 45), "0.0033"), (far * math.sin(math.radians(deg(q) - 45)), "21")]), says="and its arctangent is 45.19 degrees.")
    bread = lambda t, m: 90 - 0.01 * (t - 220) ** 2 - 0.01 * (m - 45) ** 2
    a("example 3", _near(_grad(bread, (200.0, 30.0)), (0.4, 0.3), 1e-6) and _near([0.3 / 60, 0.3 * 60, 0.4 * 10, 0.3 * 5, 4 * 0.005 / 0.4, 4 * 18 / 0.4, 5 * 1.5 / 4], [0.005, 18, 4, 1.5, 0.05, 180, 1.875]) and all(bread(220, 45) > bread(220 + i, 45 + j) for i, j in ((5, 0), (-3, 2), (0, -4))), says="so for every 10 degrees go up by 0.375 notches of time, that is 1.9 minutes.")

    a(1, all(_near(_grad(f, p), want, 1e-5) for f, p, want in ((lambda x, y: x * x * y, (1.0, 3.0), (6, 1)), (lambda x, y: math.log(x * x + y * y), (3.0, 4.0), (0.24, 0.32)), (lambda x, y: math.exp(x - 2 * y), (2.0, 1.0), (1, -2)), (lambda x, y, z: x * y * z, (1.0, 2.0, 3.0), (6, 3, 2)), (lambda x, y: 3 * x - 5 * y + 7, (9.0, -2.0), (3, -5)))) and close(_len((0.24, 0.32)), 0.4), says="(a) (6, 1). (b) (0.24, 0.32). (c) (1, −2). (d) (6, 3, 2). (e) (3, −5).")
    f = lambda x, y: x * x + 3 * x * y
    p = (1.0, 2.0)
    a(2, _near(_grad(f, p), (8, 3), 1e-5) and _all([(_toward(f, p, (3, 4)), "7.2"), (_toward(f, p, (1, -1)), "3.54"), (73**0.5, "8.54"), (f(1.006, 2.008), "7.0722")]) and _dot((8, 3), (3, -8)) == 0, says="(a) 7.2. (b) 3.54. (c) 8.54 in the direction (8, 3). (d) (3, −8) and (−3, 8).")
    ring = lambda x, y: 100 - 10 * (-30 * x + math.sqrt(900 * x * x + 4000 * (x * x + y * y))) / 2000
    a(3, _near(_grad(ring, (-40.0, 0.0)), (0.5, 0), 1e-5) and _near(_grad(ring, (100.0, 0.0)), (-0.2, 0), 1e-5) and rounds_to(_grad(ring, (30.0, 70.0))[1], "-0.29") and all(close(ring(*v), 80) for v in ((-40, 0), (100, 0), (30, 70))) and rounds_to(70 - math.sqrt(35**2 - 15**2), "38"), says="P: east, 0.5. Q: west, 0.2. R: south, about 0.25 to 0.3. The water runs to the east.")
    a(4, _len((3, 4)) == 5 and _dot((3, 4), (4, -3)) == 0, says="(a) False. (b) True. (c) True. (d) False. (e) False.")
    y = 3 * 2**0.5 - 2
    a(5, _all([(3 * 2**0.5, "4.243"), (y, "2.243"), (_len((2, y)), "3.005"), (deg(y / 2), "48.3")]) and rounds_to(3.005 * math.cos(math.radians(3.3)), "3.000"), says="3.0 per cent, at 48 degrees from east towards north.")
    tan = lambda t: math.tan(math.radians(t))
    a(6, _all([(20 / tan(30), "34.6"), (20 / tan(30) / 25, "1.39"), (20 / tan(45) / 25, "0.80"), (deg(0.8), "38.7"), (20 / 62.5, "0.32"), (20 / 31.25, "0.64")]) and close(1.25 / 2.5, 0.5), says="(a) 1.39 and 0.8 millimetres. (b) 38.7 degrees. (c) 0.32, at 60 degrees to the gradient. (d) Steps between two lines do not show.")
    a(7, _near([(13.2 - 14) / 0.1, (14.6 - 14) / 0.1, _len((-8, 6)), 2 * _len((-8, 6)), 14 - 8 * 0.16 - 6 * 0.12, 14 - 0.8 + 0.6 - 13.5], [-8, 6, 10, 20, 12, 0.3]), says="(a) (−8, 6) degrees per metre. (b) (16, −12), 20 W/m². (c) 20 cm away, in the direction (0.8, −0.6). (d) The field bends, and (c) is only an estimate.")
    g = (0.3, -0.1, 0.2)
    s = [0.05, -0.05, 0.05]
    a(8, close(_dot(g, s), 0.03) and all(_dot(g, (i, j, k)) <= 0.03 + 1e-12 for i in (-0.05, 0, 0.05) for j in (-0.05, 0, 0.05) for k in (-0.05, 0, 0.05)) and _all([(_len(s), "0.0866"), (_len(g), "0.374"), (0.0866 * _len(g), "0.0324")]) and _all([(0.0866 / _len(g) * v, w) for v, w in zip(g, ("0.069", "-0.023", "0.046"))]), says="(a) (0.05, −0.05, 0.05), rise 0.030. (b) (0.069, −0.023, 0.046), rise 0.0324; one pixel changes by more than 0.05. (c) Both, it depends on the measure of a step. (d) εnγ.")
    shine = lambda u, v: (0.5 * u - 0.5 * v + 0.5**0.5) / math.sqrt(1 + u * u + v * v)
    a(9, _all([(shine(0, 0), "0.707"), (shine(0.5, -0.5), "0.986"), (shine(-0.5, 0.5), "0.169"), (1.5**0.5, "1.225")]) and shine(-1, 1) < 0, says="(a) See above. (b) 0.707. (c) A faces the light: 0.986. B: 0.169. (d) The eye expects light from above.")
    cable = lambda v: 2 * math.hypot(4, v) + 10 - v
    best = 4 / 3**0.5
    unit = lambda x, y: [x / math.hypot(x, y), y / math.hypot(x, y)]
    a(10, _all([(best, "2.309"), (4 / math.sin(math.radians(60)), "4.619"), (10 - best, "7.691"), (cable(best), "16.928"), (cable(0), "18"), (cable(10 / 3), "17.08"), (cable(2.2), "16.930"), (cable(2.4), "16.930")]) and _near(_plus([unit(4, best)], [unit(-4, best)], [unit(0, best - 10)])[0], (0, 0)), says="(a) Three arrows of length 1, away from the farms. (b) 120 degrees between any two. (c) (4, 2.31), 16.93 km. (d) 18 and 17.08 km.")
    u, w = unit(6, 3.2), unit(0, 3.2)
    a(11, close(9 / 25 + 3.2**2 / 16, 1) and close(math.hypot(6, 3.2) + 3.2, 10) and _all([(u[0], "0.882"), (u[1], "0.471"), (u[0] / (u[1] + w[1]), "0.600"), (0.24 / 0.4, "0.600")]), says="(a) The sum of two unit arrows halves the angle. (b) It meets in the other focus. (c) Both have the quotient 0.6.")
    crumple = lambda x, y: x * x * y / (x * x + y * y)
    a(12, all(close(crumple(1e-3 * math.cos(t), 1e-3 * math.sin(t)) / 1e-3, math.cos(t) ** 2 * math.sin(t)) for t in (0.3, 1.0, 2.5)) and rounds_to(math.cos(math.pi / 4) ** 3, "0.354") and close(crumple(0.1, 0.1), 0.05), says="(a) cos²θ sin θ. (b) (0, 0). (c) They disagree; f is not differentiable. (d) Yes.")
    a(13, close(2 / 16, 1 / 8) and all(close(2 * (x * x / 8) / x, x / 4) for x in (1, 2, 4)) and _all([(deg(0.5), "26.6"), (45 - deg(0.5), "18.4")]), says="(a) 4y/(2x). (b) y = kx², and the y-axis. (c) y = x²/8, 18.4 degrees. (d) Along the x-axis, the direction of the smaller curvature.")

    sure = lambda i, j, k: 4 * i - j * j + 0.01 * k
    stripes = [_toward(sure, (1.0, b, 1.0), (0.6, 0.8, 0)) for b in (0, 1, 1.4, 2)]
    a("paper, stripes", _all(list(zip(stripes, ("2.40", "0.80", "0.16", "-0.80")))) and sum(v > 0 for v in stripes) / 4 == 0.75, says="Three of four are positive, and the score is 0.75.")
    a("paper, work it", all(rounds_to(_toward(sure, (1.0, b, 1.0), (0, 0, 1)), "0.010") for b in (0, 1, 1.4, 2)) and _near([_toward(sure, (1.0, b, 1.0), (0, 1, 0)) for b in (0, 1, 1.4, 2)], (0, -2, -2.8, -4), 1e-5), says="S = −2b: 0, −2, −2.8, −4.")


# ----- 13.4 the chain rule in several variables -----


def _rate(f, t, h=1e-5):
    """The slope of a function of one letter, by a step to each side."""
    return (f(t + h) - f(t - h)) / (2 * h)


def _roads(arrows, start, end):
    """Multiply along each road from start to end, and add over the roads. arrows: {(from, to): rate}."""
    if start == end:
        return 1.0
    return sum(rate * _roads(arrows, there, end) for (here, there), rate in arrows.items() if here == start)


@page(S + "chain-rule-in-several-variables/")
def _(a):
    a("problem", close(-0.6 + 0.05 * 20, 0.4), says="so ∂T/∂t = +0.4.")
    a("step 2", close(_rate(lambda t: (3 * t) ** 2 * (t * t + 1), 1), 54, abs_=1e-4) and 12 * 3 + 9 * 2 == 54, says="At t = 1 that is 54 as well.")
    a("step 4", all(close(_rate(lambda x: x**x, x), x**x * (1 + math.log(x)), abs_=1e-5) for x in (0.5, 1, 2)), says="There it was")
    a("proof", close(0.01**3 / (2 * 0.01**2) / 0.01, 0.5), says="But f(t, t) = t/2, and its derivative is ½.")

    price = {("p", "R"): 300, ("p", "n"): -120, ("p", "q"): 20, ("q", "n"): 4, ("n", "R"): 2, ("q", "K"): 1.5, ("n", "K"): 0.5}
    old = {k: v for k, v in price.items() if k != ("p", "q")}
    a("example 1", _roads(price, "p", "R") == 220 and _roads(old, "p", "R") == 60 and _roads(price, "p", "K") == 10 and close(2.1 * 296, 621.6), says="so 21.60 more than 600.")
    v = 0.5 * math.pi / 4 * 0.09 * 25
    worth = lambda t: 0.5 * math.pi / 4 * (0.3 + 0.004 * t) ** 2 * (25 + 0.3 * t) * (85 + 0.6 * t)
    a("example 2", _all([(v, "0.8836"), (0.8836 * 0.02667, "0.02357"), (v / 25 * 0.3, "0.0106"), (85 * 0.02357, "2.00"), (85 * 0.0106, "0.90"), (0.6 * v, "0.53"), (_rate(worth, 0, 1e-3), "3.43"), (v * 85, "75.1"), (_rate(worth, 0, 1e-3) / worth(0) * 100, "4.57"), (100 * 0.6 / 85, "0.71")]), says="It grows by")
    layer = lambda t: 2000 * (1 - math.exp(-0.1 * t))
    added = lambda t, n=4000: sum(200 * math.exp(-0.1 * (t - (i + 0.5) * t / n)) * t / n for i in range(n))
    a("example 3", _all([(layer(1), "190"), (_rate(layer, 1), "181"), (200 - 0.1 * layer(1), "181"), (layer(2), "363"), (0.1 * layer(2), "36")]) and close(added(2), layer(2), abs_=1e-3), says="The rule gives 200 − 19.0 = 181.")

    a(1, close(_rate(lambda t: (3 * math.cos(t)) ** 2 + (3 * math.sin(t)) ** 2, 0.7), 0, abs_=1e-6) and close(_rate(lambda t: t * t * (1 - t) ** 2, 2), 12, abs_=1e-5) and close(_rate(lambda t: math.log(3 * math.exp(t)), 0.4), 1, abs_=1e-6), says="(a) 0. (b) 12. (c) 1.")
    a(2, close(_rate(lambda x: x * x**2, 1.3), 3 * 1.3**2, abs_=1e-5) and _roads({("t", "x"): 2, ("x", "z"): 3, ("x", "y"): 5, ("y", "z"): 7, ("t", "y"): 11}, "t", "z") == 3 * 2 + 7 * 5 * 2 + 7 * 11, says=r"(a) $$f_{x}$$ x′ + $$f_{y}$$ y′ + $$f_{z}$$ z′. (b) $$f_{x}$$ $$x_{v}$$ + $$f_{y}$$ $$y_{v}$$. (c) $$f_{x}$$ + $$f_{y}$$ g′. (d) $$f_{x}$$ h′ + $$f_{y}$$ $$g_{x}$$ h′ + $$f_{y}$$ $$g_{t}$$.")
    a(3, _near(_times([[3, -2]], [[1, 2], [4, -1]])[0], (-5, 8)) and close(-5 * 0.01 + 8 * 0.03, 0.19) and -5 * 8 + 8 * 5 == 0, says="(a) −5 and 8. (b) 0.19. (c) 8 : 5.")
    root = lambda x: x ** (1 / x)
    a(4, all(close(_rate(root, x), root(x) * (1 - math.log(x)) / x**2, abs_=1e-5) for x in (0.7, 2, 5)) and close(_rate(lambda x: math.sin(x) ** math.cos(x), math.pi / 2), 0, abs_=1e-5) and _all([(root(math.e), "1.4447"), (root(2), "1.4142"), (root(3), "1.4422")]) and close(_rate(lambda x: x * math.exp(x) * math.cos(x), 0.8), math.exp(0.8) * (math.cos(0.8) + 0.8 * math.cos(0.8) - 0.8 * math.sin(0.8)), abs_=1e-5), says="(a) $$x^{1/x}(1 - \\ln x)/x^2$$. (b) 0. (c) eˣ(cos x + x cos x − x sin x).")
    a(5, close(0.4 - 0.05 * 8, 0) and 0.5 * 0.5 < 0.5, says="(a) False. (b) False. (c) True, without a direct road. (d) False.")
    a(6, _near([0.3 * (w - 40) for w in (0, 20, -20)], [-12, -6, -18]) and _near([20 / (40 - w) * 60 for w in (0, 20, -20)], [30, 60, 20]), says="(a) 0.3 degrees per km. (b) −12 per hour, half an hour. (c) −6 per hour, one hour. (d) −18 per hour, 20 minutes; the one who rides towards it.")
    cone = lambda t: math.pi * (2 - 0.1 * t) ** 2 * (30 - 2 * t) / 3
    a(7, _all([(_rate(cone, 0), "-20.9"), (20.9 / 0.05 / 60, "7"), (cone(0), "125.7"), (cone(1), "105.9"), (cone(0) - cone(1), "19.8"), (100 * 20.944 / cone(0), "16.7")]), says="(a) −20.9 cm³ per hour. (b) The radius. (c) 7 drops. (d) 16.7 per cent.")
    a(8, _all([(1.01 * 0.98 * 1.04, "1.0294"), (1.03 / 1.025, "1.00488"), (100 * math.log(2) / 0.5, "139")]) and 1.5 * 0.5 == 0.75, says="(a) By the logarithm. (b) +3 per cent. (c) 0.5 per cent, about 140 years. (d) They leave out the products of the changes.")
    f = lambda x, y: x * x * y + 3 * y
    polar = lambda r, t: f(r * math.cos(t), r * math.sin(t))
    r, t = 1.4, 0.6
    g, q = _grad(f, (r * math.cos(t), r * math.sin(t))), _grad(polar, (r, t))
    a(9, close(_dot(g, g), q[0] ** 2 + q[1] ** 2 / r**2, abs_=1e-4) and close(math.hypot(0.3, 8 / 20), 0.5), says="(a) See above. (b) Squares and cos² + sin² = 1. (c) The square of the steepest slope; a radian is r long. (d) 0.5 degrees per kilometre.")
    bus = {("G", "F"): 8, ("H", "F"): 40, ("B", "S"): 1, ("F", "S"): 1, ("S", "Q"): 1 / 40, ("N", "Q"): -920 / 1600, ("Q", "P"): 1, ("L", "P"): 1}
    fare = lambda b, g, h, n, lunch: (b + g * h) / n + lunch
    slopes = [_roads(bus, name, "P") for name in "BGHNL"]
    a(10, _near(slopes, [0.025, 0.2, 1, -0.575, 1]) and _near(_grad(fare, (600.0, 40.0, 8.0, 40.0, 12.0)), slopes, 1e-5) and fare(600, 40, 8, 40, 12) == 35 and rounds_to(fare(600, 40, 8, 41, 12), "34.44") and len(bus) == 8 and 4 + 4 + 3 + 2 + 1 == 14, says="(b) L 1, N −0.575, B 0.025, G 0.20, H 1.00. (c) 1 euro; 0.58 euros. (d) 8 against 14.")
    a(11, all(close(math.sin(x) * math.cos(c * s), (math.sin(x - c * s) + math.sin(x + c * s)) / 2) for x, c, s in ((0.3, 2, 0.7), (1.9, 0.5, 3))), says=r"(a) $$u_{x}$$ = $$u_{\xi}$$ + $$u_{\eta}$$, $$u_{t}$$ = c($$u_{\eta}$$ − $$u_{\xi}$$). (b) See above. (c) $$u_{\xi \eta}$$ = 0. (d) All solutions are F(x − ct) + G(x + ct).")
    odd = lambda x, p: (x**p - 1) / math.log(x)
    n = 20000
    a(12, _all([(math.log(3), "1.0986"), (odd(0.25, 2), "0.676"), (odd(0.75, 2), "1.521"), ((odd(0.25, 2) + odd(0.75, 2)) / 2, "1.099"), (odd(0.5, 1), "0.72")]) and close(sum(odd((i + 0.5) / n, 2) for i in range(n)) / n, math.log(3), abs_=1e-4), says="(a) $$x^a\\ln x$$. (b) 1/(a + 1). (c) 0, and ln(a + 1). (d) ln 3 = 1.099.")
    hill = lambda x, y: x * x * y - y**3
    path = lambda s: (s * s + 1, 2 - s)
    d2 = lambda k, s, h=1e-3: (k(s + h) - 2 * k(s) + k(s - h)) / h**2
    x, y = path(0.5)
    a(13, close(d2(lambda s: hill(*path(s)), 0.5), 2 * y * 1**2 + 2 * 2 * x * 1 * -1 - 6 * y * 1 + 2 * x * y * 2, abs_=1e-2) and close(-0.02 * 400, -8) and rounds_to((9.8 / 0.02) ** 0.5, "22") and rounds_to(3.6 * (9.8 / 0.02) ** 0.5, "80"), says="(a) See above. (b) The ground bends; the path bends or speeds up. (c) −8 m/s², the driver feels nearly weightless. (d) At 22 m/s.")

    one, two = [[100, 103], [104, 107]], [[98, 101], [102, 105]]
    ex = sum(m[j][1] - m[j][0] for m in (one, two) for j in (0, 1)) / 4
    ey = sum(m[1][i] - m[0][i] for m in (one, two) for i in (0, 1)) / 4
    et = sum(two[j][i] - one[j][i] for j in (0, 1) for i in (0, 1)) / 4
    a("paper, count along", (ex, ey, et) == (3, 4, -2) and all(ex * u + ey * w + et == 0 for u, w in ((2, -1), (0, 0.5), (-2, 2))) and close(-et / math.hypot(ex, ey), 0.4), says="it is 2 : 5 = 0.4 cells per picture.")
    fix = lambda u, w, soft: (u - ex * (ex * u + ey * w + et) / (soft + ex**2 + ey**2), w - ey * (ex * u + ey * w + et) / (soft + ex**2 + ey**2))
    a("paper, work it", _near(fix(0, 0, 0), (0.24, 0.32)) and _near(fix(1, 0, 0), (0.88, -0.16)) and _near(fix(1, 0, 25), (0.94, -0.08)) and 4 * 2 - 3 * -1 == 11, says="it goes only half the way: (0.94, −0.08).")
    a("code, solution", 3 * 9 + 2 * 3 == 33 and close(_rate(lambda x: x**3 + x**2, 3), 33, abs_=1e-4), says="The slope is 3 · 9 + 2 · 3 = 33.")


# ----- 13.5 Jacobians, Hessians and second-order approximation -----


def _table(f, p, h=1e-5):
    """The Jacobian of a map with several results, by a step to each side."""
    columns = []
    for i in range(len(p)):
        up, low = list(p), list(p)
        up[i] += h
        low[i] -= h
        columns.append([(u - v) / (2 * h) for u, v in zip(f(*up), f(*low))])
    return [list(row) for row in zip(*columns)]


def _bend(f, p, h=1e-3):
    """The Hessian of a function at p, by the four corners."""
    n = len(p)
    at = lambda i, s, j, t: f(*[v + (s * h if k == i else 0) + (t * h if k == j else 0) for k, v in enumerate(p)])
    return [[(at(i, 1, j, 1) - at(i, 1, j, -1) - at(i, -1, j, 1) + at(i, -1, j, -1)) / (4 * h * h) for j in range(n)] for i in range(n)]


def _same(a, b, eps=1e-4):
    """Two tables agree entry by entry."""
    return all(_near(list(r), list(s), eps) for r, s in zip(a, b)) and len(a) == len(b)


@page(S + "jacobians-hessians-and-second-order-approximation/")
def _(a):
    lengths = lambda x, y: (math.hypot(x, y), math.hypot(125 - x, y))

    def pen(p, q):
        x = (p * p - q * q + 125**2) / 250
        return x, math.sqrt(p * p - x * x)

    def belly(n, x0=50, x1=90, y=120):
        worst = 0
        for i in range(n):
            one, two = lengths(x0 + (x1 - x0) * i / n, y), lengths(x0 + (x1 - x0) * (i + 1) / n, y)
            worst = max(worst, max(pen(*(u + t / 200 * (v - u) for u, v in zip(one, two)))[1] - y for t in range(201)))
        return worst

    a("problem", _all([(lengths(50, 120)[0], "130.0"), (lengths(50, 120)[1], "141.5"), (lengths(90, 120)[0], "150.0"), (lengths(90, 120)[1], "125.0")]) and 1.3 < belly(1) < 1.33, says="In the middle it hangs more than a centimetre too low.")
    a("step 1", _same(_table(lengths, (90.0, 120.0)), [[0.6, 0.8], [-0.28, 0.96]]), says="The left motor gives out 0.6 centimetres, the right motor takes in 0.28.")
    a("step 2", _same(_table(pen, (150.0, 125.0)), [[1.2, -1], [0.35, 0.75]]) and close(_len((1.2, 0.35)), 1.25) and rounds_to(_det(_table(lengths, (62.5, 5.0))), "0.16") and rounds_to(pen(*(v + 1 for v in lengths(62.5, 5)))[1] - 5, "7"), says="the pen drops by 7.")
    left = lambda x, y: math.hypot(x, y)
    truth = lambda h: left(90 - h, 120) - 150
    a("step 4", _all([(truth(40), "-20.00"), (truth(20), "-11.08"), (truth(10), "-5.778"), (truth(5), "-2.946"), (truth(20) + 12, "0.92"), (truth(10) + 6, "0.222"), (truth(5) + 3, "0.054")]), says="*Half the step, a quarter of the error.*")
    second = lambda h: -0.6 * h + 0.5 * 0.64 / 150 * h * h
    a("step 5", _same(_bend(left, (90.0, 120.0)), [[0.64 / 150, -0.48 / 150], [-0.48 / 150, 0.36 / 150]], 1e-6) and _all([(second(40), "-20.59"), (second(20), "-11.147"), (second(10), "-5.7867"), (truth(20), "-11.076"), (truth(10), "-5.7779"), (truth(40) - second(40), "0.59"), (truth(20) - second(20), "0.071"), (truth(10) - second(10), "0.0087"), (0.32 / 150 * 1600, "3.41")]), says="Now half the step brings an eighth of the error.")
    a("step 6", rounds_to(100 / 300, "0.3") and rounds_to(math.hypot(150, 10) - 150, "0.33"), says="that is a third of a centimetre.")
    p, q = 120**2 / lengths(70, 120)[0] ** 3, 120**2 / lengths(70, 120)[1] ** 3
    mean = [(u + v) / 2 for u, v in zip(lengths(50, 120), lengths(90, 120))]
    drop = _apply(_inverse(_table(lengths, (70.0, 120.0))), (200 * p, 200 * q))
    a("step 7", _all([(p, "0.00537"), (q, "0.00626"), (200 * p, "1.07"), (200 * q, "1.25"), (drop[0], "-0.13"), (drop[1], "1.32"), (10 * belly(4), "0.9"), (10 * belly(10), "0.14")]) and _near([u - v for u, v in zip(mean, lengths(70, 120))], [200 * p, 200 * q], 0.01), says="0.13 to the left and 1.32 down.")

    picture = lambda x, y, z: (x / z, y / z)
    J = _table(picture, (2.0, 1.0, 10.0))
    a("example 1", _same(J, [[0.1, 0, -0.02], [0, 0.1, -0.01]]) and _near([_dot(r, (-1, -0.5, -5)) for r in J], [0, 0], 1e-6) and _near([_dot(r, (-1, 0, -5)) for r in J], [0, 0.05], 1e-6), says="In the picture the gull does not move at all.")
    stop = lambda v, t: v * t + v * v / 16
    a("example 2", _near(_grad(stop, (20.0, 1.0)), (3.5, 20), 1e-5) and _same(_bend(stop, (20.0, 1.0)), [[0.125, 1], [1, 0]]) and stop(20, 1) == 45 and stop(24, 1.5) == 72 and 3.5 * 4 + 20 * 0.5 + 0.5 * (0.125 * 16 + 4) == 27, says="s(24, 1.5) = 36 + 36 = 72, and 45 + 27 = 72.")
    arm = lambda r, t: (r * math.cos(t), r * math.sin(t))
    back = _inverse(_table(arm, (20.0, math.pi / 3)))
    turned = math.pi / 3 - 0.0433
    a("example 3", _same(back, [[0.5, 0.866], [-0.0433, 0.025]], 1e-3) and _all([(2 * math.sin(math.pi / 3), "1.73"), (math.degrees(0.0433), "2.5"), (math.degrees(turned), "57.52"), (arm(20.5, turned)[0], "11.01"), (arm(20.5, turned)[1], "17.29"), (arm(20, math.pi / 3)[1], "17.32")]), says="give x = 11.01 and y = 17.29.")

    a(1, _same(_table(lambda x, y: (x * x * y, x + y**3), (2.0, 1.0)), [[4, 4], [1, 3]]) and _same(_table(lambda x, y, z: (x * y * z, x + y + z), (1.0, 2.0, 3.0)), [[6, 3, 2], [1, 1, 1]]) and _same(_table(lambda t: (t * t, t**3, 2 * t), (1.0,)), [[2], [3], [2]]) and _same(_table(lambda x, y: (x * x - 3 * y,), (5.0, 1.0)), [[10, -3]]) and close(2.01**2, 4.0401), says="(a) (4, 4), (1, 3). (b) (6, 3, 2), (1, 1, 1). (c) A column 2, 3, 2. (d) The row (10, −3). (e) A.")
    a(2, _same(_bend(lambda x, y: x**3 + x * y * y, (1.0, 2.0)), [[6, 4], [4, 2]]) and _same(_bend(lambda x, y: math.exp(x * y), (0.0, 0.0)), [[0, 1], [1, 0]]) and _same(_bend(lambda x, y: x * x - 4 * x * y + 5 * y * y, (0.3, 0.8)), [[2, -4], [-4, 10]]) and _same(_bend(lambda x, y, z: x * x * y + z * z, (1.0, 2.0, 3.0)), [[4, 2, 0], [2, 0, 0], [0, 0, 2]]), says="(a) (6, 4), (4, 2). (b) (0, 1), (1, 0). (c) (2, −4), (−4, 10). (d) (4, 2, 0), (2, 0, 0), (0, 0, 2).")
    c = lambda x, y: 1 / ((1 - x) * (1 - y))
    a(3, _all([(1 + 0.15 - 0.09 / 8, "1.13875"), (1.3**0.5, "1.14018"), (1 - 0.05 / 2, "0.975"), (math.cos(0.1) * math.cos(0.2), "0.97517"), (1 + 0.3 + 0.01 + 0.02 + 0.04, "1.37"), (c(0.1, 0.2), "1.3889")]) and _same(_bend(c, (0.0, 0.0)), [[2, 1], [1, 2]]), says="(a) 1 + ½(x + y) − ⅛(x + y)². (b) 1 − ½(x² + y²). (c) 1 + x + y + x² + xy + y².")
    first, then = (lambda u, v: (u + v, u * v)), (lambda x, y: (x * x, x * y))
    K, L = [[1, 1], [2, 1]], [[6, 0], [2, 3]]
    a(4, _same(_table(first, (1.0, 2.0)), K) and _same(_table(then, (3.0, 2.0)), L) and _same(_table(lambda u, v: then(*first(u, v)), (1.0, 2.0)), _times(L, K)) and _same(_times(L, K), [[6, 6], [8, 5]]) and _same(_times(K, L), [[8, 3], [14, 3]]) and _det([[6, 6], [8, 5]]) == -18 == _det([[8, 3], [14, 3]]), says="(a) (6, 6), (8, 5). (b) The same. (c) They multiply: −18. (d) (8, 3), (14, 3), wrong.")
    a(5, close(0.01 / 4, 0.0025), says="(a) False. (b) False. (c) False. (d) True. (e) True.")
    back = _inverse([[0.9, 0.3], [0.2, 0.4]])
    a(6, _all([(back[0][0], "1.33"), (back[1][0], "-0.67"), (15 * back[0][0], "20"), (15 * back[1][0], "-10")]), says="(a) (0.9, 0.3), (0.2, 0.4), columns. (b) +1.33 and −0.67. (c) 0.3 and 0.2 go to 0. (d) Much too far for a first-order formula.")
    cos = lambda d: math.cos(math.radians(d))
    a(7, _all([(1 / cos(25), "1.10"), (1 / cos(45), "1.41"), (1 / cos(25) ** 3, "1.34"), (1 / cos(45) ** 3, "2.83")]) and close(_slope(math.tan, 0.4), 1 / math.cos(0.4) ** 2, abs_=1e-5), says="(a) 1/cos²α. (b) 1/cos α. (c) 1.10 and 1.41 times. (d) 1/cos³α: 1.34 and 2.83. (e) In the middle, or further away.")
    a(8, (120 * 9 + 80 * 7) / 2 == 820 and (120 * 7 + 80 * 9) / 2 == 780 and 100 * 8 == 800, says="(a) 100, 8, 800. (b) 820. (c) The mixed derivative times the mean of dg · ds. (d) 780. (e) When the mean of dg · ds is 0.")
    roof = lambda x, y: 3 + x * y / 12
    a(9, [roof(6, 6), roof(-6, 6), roof(-6, -6), roof(6, -6)] == [6, 0, 6, 0] and _same(_bend(roof, (1.0, 2.0)), [[0, 1 / 12], [1 / 12, 0]]) and close(_form([[0, 1 / 12], [1 / 12, 0]], (0.5**0.5, 0.5**0.5)), 1 / 12) and close(_form([[0, 1 / 12], [1 / 12, 0]], (0.5**0.5, -(0.5**0.5))), -1 / 12) and _near(_grad(roof, (3.0, 6.0)), (0.5, 0.25), 1e-6), says="(a) 6, 0, 6, 0. (b) 1/12 and −1/12, a saddle. (c) Along the axes. (d) z is linear in x and in y; two. (e) Along (−2, −1).")
    near = [15.2, 14.4, 13.4, 14.2]
    a(10, close(sum(near) / 4, 14.3) and close(4 * (sum(near) / 4 - 14), 1.2) and close(15.2 - 28 + 13.4, 0.6) and close(14.4 - 28 + 14.2, 0.6), says="(a) The slopes cancel. (b) 1.2 per km². (c) 0.6 and 0.6; not $$f_{xy}$$. (d) No. (e) Each place moves towards the mean of its neighbours.")
    miss = lambda w, z: (w * w - 4, w * z - 1, math.sin(z))
    E = lambda w, z: 0.5 * sum(r * r for r in miss(w, z))
    spot = (1.3, 0.7)
    J = _table(miss, spot)
    JT = [list(r) for r in zip(*J)]
    H = _times(JT, J)
    for k in range(3):
        extra = _bend(lambda w, z, k=k: miss(w, z)[k], spot)
        H = [[H[i][j] + miss(*spot)[k] * extra[i][j] for j in (0, 1)] for i in (0, 1)]
    a(11, _near(_grad(E, spot), _apply(JT, miss(*spot)), 1e-5) and _same(_bend(E, spot), H, 1e-3) and all(close((2 * w) ** 2 + (w * w - 4) * 2, 6 * w * w - 8) for w in (1, 2, 3)), says="(a) and (b) By chain and product rule. (c) For small deviations or nearly linear ones. (d) No second derivatives, and never a saddle.")
    step = _apply(_inverse([[4.2, 2.2], [1.1, 2.1]]), (0.62, 0.31))
    a(12, _near([2.1**2 + 1.1**2 - 5, 2.1 * 1.1 - 2], [0.62, 0.31]) and _near(list(step), [0.0969, 0.0969], 1e-4) and rounds_to(2.1 - step[0], "2.0031") and rounds_to(1.1 - step[1], "1.0031") and (2 + 1, 2 - 1) == (3, 1), says="(a) **d** = −J⁻¹F. (b) (2.0031, 1.0031). (c) (2, 1); from 0.1 to 0.003. (d) On the lines x = y and x = −y, where the curves touch or run side by side.")
    square = lambda x, y: ((x * x - y * y), 2 * x * y)
    turn = (complex(1.5, -0.8) * 2) * complex(0.3, 0.7)
    a(13, _same(_table(square, (1.5, -0.8)), [[3, 1.6], [-1.6, 3]]) and _near(_apply([[3, 1.6], [-1.6, 3]], (0.3, 0.7)), (turn.real, turn.imag)), says="(a) (2x, −2y), (2y, 2x): it turns and stretches. (b) The same as multiplying by 2z. (c) It mirrors. (d) $$p_{x}$$ = $$q_{y}$$ and $$p_{y}$$ = −$$q_{x}$$. (You meet these two again in Stage 18.)")

    grad = lambda w, z: ((w * z - 3) * z, (w * z - 3) * w)
    a("paper, count along", _same(_table(grad, (2.0, 1.0)), [[1, 1], [1, 4]]) and _apply([[1, 1], [1, 4]], (1, -1)) == (0, -3), says="The last one is H**v** = (0, −3).")
    six = lambda v: float(f"{v:.5e}")

    def rough(r):
        def g(w, z):
            e = six(six(w * z) - 3)
            return six(e * z), six(e * w)
        return [six(six(u - v) / r) for u, v in zip(g(six(2 + r), six(1 - r)), g(2, 1))]

    a("paper, six digits", _near(rough(0.1), (0.01, -3.31)) and _near(rough(0.001), (0.001, -3)) and _near(rough(0.000001), (1, 0)), says="The step is lost before the calculation starts")
    m = 3 / 7
    w = (2 + m, 1 + m)
    a("paper, work it", _all([(m, "0.43"), (w[0], "2.43"), (w[1], "1.43"), (w[0] * w[1], "3.47"), ((w[0] * w[1] - 3) ** 2 / 2, "0.11"), (22 / 5, "4.4"), (95 / 22, "4.32"), ((5 + 13**0.5) / 2, "4.303")]) and [_apply([[1, 1], [1, 4]], v) for v in ((1, 1), (2, 5), (7, 22))] == [(2, 5), (7, 22), (29, 95)], says="They approach the largest eigenvalue")


# ----- 13.6 implicit and inverse functions -----


def _answer(G, given, unknown):
    """The table of the implicit function theorem: how the unknown letters answer to the given ones."""
    n, k = len(given), len(unknown)
    J = _table(lambda *p: G(p[:n], p[n:]), [*given, *unknown])
    A = [row[n:] for row in J]
    B = [row[:n] for row in J]
    back = [[1 / A[0][0]]] if k == 1 else _inverse(A)
    return [[-sum(back[i][m] * B[m][j] for m in range(k)) for j in range(n)] for i in range(k)]


def _zero(f, lo, hi):
    """A zero of f between two places with different signs."""
    up = f(hi) > 0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if (f(m) > 0) == up else (m, hi)
    return (lo + hi) / 2


@page(S + "implicit-and-inverse-functions/")
def _(a):
    old = lambda h, c: ((h * (10 + 300 / h) + 10 * c) / (h + c), h + c)
    new = lambda h, c: ((60 * h + 10 * c) / (h + c), h + c)
    a("opening", rounds_to(21000 * 60 / 4186, "301") and all(close(old(h, 10 - h)[0], 40) for h in (10, 8, 6)) and close((8 * 40 + 20) / 10, 34), says="The thermometer shows 40.")
    a("step 2 old", _same(_table(old, [8, 2]), [[-3, -3], [1, 1]]), says=r"\begin{pmatrix} -3 & -3 \\ 1 & 1 \end{pmatrix}")
    a("step 2 new", _near(new(5.6, 4.4), (38, 10), 1e-9) and _same(_table(new, [5.6, 4.4]), [[2.2, -2.8], [1, 1]]) and _same(_inverse([[2.2, -2.8], [1, 1]]), [[0.2, 0.56], [-0.2, 0.44]]), says=r"\begin{pmatrix} 0.2 & 0.56 \\ -0.2 & 0.44 \end{pmatrix}")
    shower = lambda g, u: (g[0] * u[0] + 10 * u[1] - 380, u[0] + u[1] - 10)
    a("step 5", _same(_answer(shower, [60], [5.6, 4.4]), [[-0.112], [0.112]]) and rounds_to(5.6 + 1.12, "6.7") and close(new(5.6, 4.4)[0], 38) and close((50 * 7 + 30) / 10, 38), says="The exact answer is 7.0.")
    a("step 5 end", _det([[38, 10], [1, 1]]) == 28 and close(38 * 10 + 0, 380), says="although the determinant is still 28")
    a("step 6", _near(_apply(_inverse([[1, -0.5], [-0.4, 1]]), [3, 0]), [3.75, 1.5], 1e-9) and close(3 / (1 - 0.2), 3.75), says="3.75 decibels for A and 0.4 · 3.75 = 1.5 for B")

    ride = lambda v, w=0.0, s=0.0: 0.2 * (v + w) ** 2 * v + 800 * (s + 0.005) * v
    speed = lambda P, w=0.0, s=0.0: _zero(lambda v: ride(v, w, s) - P, 0, 60)
    rates = _answer(lambda g, u: (ride(u[0], g[1], g[2]) - g[0],), [240, 0, 0], [10])[0]
    a("example 1", _near(rates, [1 / 64, -0.625, -125], 1e-3) and rounds_to(20 / 64, "0.31") and rounds_to(1 / 64, "0.0156"), says=r"&= \frac{1}{64} = 0.0156")
    a("example 1 close", _all([(speed(260), "10.30"), (speed(240, s=0.01), "8.77"), (speed(240, w=1), "9.39"), (speed(240, s=0.08), "3.41")]) and rounds_to(0.6 * 3.41**2 + 68, "75") and rounds_to(0.4 * 3.41**2 / 75, "0.06"), says="10.30 with 260 watts, 8.77 on one per cent, 9.39 against the wind")
    trees = lambda g, u: (u[0] * u[1] - 3600, u[1] - 400 * u[0] * (1 - g[0]))
    a("example 2", _same(_answer(trees, [0], [3, 1200]), [[1.5], [-600]], 1e-3), says="dp/dr = 1.5 euros and dq/dr = −600 kilograms")
    a("example 2 exact", _all([(10**0.5, "3.162"), (360 * 10**0.5, "1138.4"), (100 * (10**0.5 / 3 - 1), "5"), (100 * (1 - 360 * 10**0.5 / 1200), "5")]), says="p = √10 = 3.162 and q = 1,138.4")
    x = lambda t: 5 * math.cos(t) + math.sqrt(625 - 25 * math.sin(t) ** 2)
    a("example 3", rounds_to(50 / (10 * 30 * math.sin(0.001)), "167") and abs(x(0.1) - (30 - 3 * 0.01)) < 2e-4 and rounds_to((0.1 / 3) ** 0.5, "0.183") and rounds_to(math.degrees((0.1 / 3) ** 0.5), "10.5") and abs(x(0.183) - 29.9) < 1e-3, says="θ = ±0.183 radians, or 10.5 degrees")

    slope = lambda F, p: -_grad(F, p)[0] / _grad(F, p)[1]
    e1 = lambda x, y: x * x + x * y + y * y - 7
    a(1, _near([slope(e1, (1, 2)), slope(lambda x, y: x**3 + y**3 - 9, (1, 2)), slope(lambda x, y: y * math.exp(y) - x, (0, 0))], [-0.8, -0.25, 1], 1e-5) and rounds_to((7 / 3) ** 0.5, "1.53") and rounds_to(2 * (7 / 3) ** 0.5, "3.06") and rounds_to((9 - 1.01**3) ** (1 / 3), "1.99747"), says="(a) −0.8. (b) −0.25. (c) 1. (d) At (−3.06, 1.53) and (3.06, −1.53).")
    three = [(lambda x, y, z: x * x + y * y + z * z, (1, 2, 3)), (lambda x, y, z: x * y * z, (1, 2, 3)), (lambda x, y, z: z**3 + x * z - y, (1, 0, 2))]
    got = [[-_grad(F, p)[i] / _grad(F, p)[2] for i in (0, 1)] for F, p in three]
    a(2, _same(got, [[-1 / 3, -2 / 3], [-3, -1.5], [-2 / 13, 1 / 13]]), says="(a) −1/3, −2/3. (b) −3, −1.5. (c) −2/13, 1/13.")
    J = _table(lambda x, y: (x + y, x * y), [3, 2])
    a(3, _same(J, [[1, 1], [2, 3]]) and _same(_inverse(J), [[3, -1], [-2, 1]]) and _near(_apply(_inverse(J), [0.1, 0]), [0.3, -0.2], 1e-5) and rounds_to(3.3 * 1.8, "5.94"), says="(b) +0.3 and −0.2.")
    G4 = lambda g, u: (g[0] ** 2 + u[0] ** 2 + u[1] ** 2 - 14, g[0] + u[0] + u[1] - 6)
    a(4, _same(_answer(G4, [1], [2, 3]), [[-2], [1]]) and rounds_to(1.01**2 + 1.98**2 + 3.01**2, "14.0006"), says="(b) −2 and 1. (c) 14.0006.")
    a(5, (1 + 1j) ** 2 == (-1 - 1j) ** 2 == 2j, says="(a) False. (b) False. (c) False. (d) Not decided by the number alone.")
    tilt = math.tan(math.radians(23.4))
    rise = lambda lat: math.degrees(math.acos(-math.tan(math.radians(lat)) * tilt))
    more = lambda lat: 8 * (rise(lat + 1e-4) - rise(lat - 1e-4)) / 2e-4
    by = lambda lat: 8 * tilt / (math.cos(math.radians(lat)) ** 2 * math.sin(math.radians(rise(lat))))
    a(6, _all([(rise(50), "121.0"), (2 * rise(50) / 15, "16.1"), (more(50), "9.8"), (more(60), "20.9"), (rise(60), "138.5"), (2 * rise(49.5) / 15, "16.06"), (2 * rise(50.5) / 15, "16.22"), (300 / 111 * more(50), "26"), (math.degrees(math.atan(1 / tilt)), "66.6")]) and _near([by(50), by(60)], [more(50), more(60)], 1e-4), says="(a) 16.1 hours. (b) 9.8 and 20.9 minutes. (c) About 26 minutes. (d) At 66.6° north")
    milk = lambda h, k: 5 * math.sqrt(h) + 6 * math.sqrt(k)
    hay = lambda k: ((32 - 6 * math.sqrt(k)) / 5) ** 2
    rate = lambda h, k: _grad(milk, [h, k])[1] / _grad(milk, [h, k])[0]
    a(7, milk(16, 4) == 32 and close(rate(16, 4), 2.4, rel=1e-6) and _all([(hay(3), "18.68"), (hay(3) - 16, "2.68"), (rate(hay(3), 3), "2.99"), (0.4 / 0.15, "2.67"), (3 * 0.15, "0.45")]), says="(d) 2.68 kg; 2.99; stop where the rate is 2.67.")
    sides = lambda area: (10 + math.sqrt(100 - area), 10 - math.sqrt(100 - area))
    a(8, _same(_table(lambda x, y: (x * y, 2 * x + 2 * y), [7, 4]), [[4, 7], [2, 2]]) and [sides(v) for v in (96, 99, 100)] == [(12, 8), (11, 9), (10, 10)], says="(b) 12 and 8, 11 and 9, 10 and 10. (c) 10 per cent; with 101 there is no such field.")
    cubic = lambda a1, c: [_zero(lambda x: x**3 - 6 * x * x + a1 * x + c, *w) for w in ((0.7, 1.3), (1.7, 2.3), (2.7, 3.3))]
    a(9, _near(cubic(11, -6.01), [1.005, 1.990, 3.005], 1.5e-4) and _near(cubic(11.01, -6), [0.995, 2.02, 2.985], 7e-4) and abs(1.005**3 - 6 * 1.005**2 + 11 * 1.005 - 6.01) < 8e-5, says="(b) 1.005, 1.990, 3.005. (c) 0.995, 2.02, 2.985.")
    warm = lambda k: 1.2 / (1 - k)
    a(10, _all([(warm(0.6), "3.0"), (1.2 * (1 + 0.6 + 0.36 + 0.216), "2.61"), (warm(0.5), "2.4"), (warm(0.7), "4.0"), (1.2 / 0.25, "4.8"), (1.2 / 0.09, "13.3"), (1.2 / 0.16, "7.5")]), says="(c) 2.4 to 4.0, longer upwards. (d) 4.8 and 13.3.")
    F11 = lambda x, y, z: x**2 * y + math.sin(z) + y * z + x * z
    r = _grad(F11, [0.7, 1.3, 0.4])
    a(11, close((-r[1] / r[0]) * (-r[2] / r[1]) * (-r[0] / r[2]), -1), says="(a) −1. (b) Different letters are held. (c) +1.")
    a(12, rounds_to(0.01 * 1.01**0.5, "0.01005") and _same(_bend(lambda x, y: y * y - x * x * (x + 1), [0, 0]), [[-2, 0], [0, 2]], 1e-2) and _same(_bend(lambda x, y: y * y - x**3, [0, 0]), [[0, 0], [0, 2]], 1e-2), says="(a) A crossing with the slopes ±1. (b) A tip. (c) One point. (d) The Hessian.")
    seen, spot = [], [5.6, 4.4]
    for _ in range(3):
        off = [w - v for w, v in zip((40, 12), new(*spot))]
        spot = [s + d for s, d in zip(spot, _apply([[0.2, 0.56], [-0.2, 0.44]], off))]
        seen.append((*spot, new(*spot)[0]))
    a(13, _all([(seen[0][0], "7.12"), (seen[0][1], "4.88"), (seen[0][2], "39.667"), (seen[1][0], "7.187"), (seen[1][1], "4.813"), (seen[1][2], "39.944"), (7.2 - seen[2][0], "0.0022")]) and close(new(7.2, 4.8)[0], 40) and close(1 - (50 / 12) / 5, 1 / 6), says="(a) (7.12, 4.88) with 39.667; (7.187, 4.813) with 39.944.")
    best = lambda lam: 4 / (1 + lam)
    a("paper", best(1) == 2 and close(_slope(best, 1), -1, rel=1e-6) and close(_slope(lambda m: 0.5 * (best(m) - 3) ** 2, 1), 1, rel=1e-5), says=r"\frac{dL_V}{d\lambda} = (-1)\cdot(-1) = 1")
    a("paper work", close(_slope(lambda m: 0.5 * (best(m) - 3) ** 2, 0), -4, rel=1e-5) and rounds_to(best(0.4), "2.857") and rounds_to(0.5 * (best(0.4) - 3) ** 2, "0.0102") and close(best(1 / 3), 3), says="At λ = 0.4: w\\* = 4/1.4 = 2.857")
    v = p = q = 1.0
    for _ in range(60):
        v -= 0.25 * 2 * v
        p, q = p - v, q + v
    a("paper recipe", abs(p) < 1e-9 and close(q, 2) and close(0.25 * q, 0.5), says="Now **p** goes to 2, and ¼ · 2 = ½. ✓")


# ----- 13.7 maxima, minima and saddles -----


def _flat(f, p, eps=1e-6):
    """The gradient is 0 at p."""
    return all(abs(g) < eps for g in _grad(f, p))


def _kind(f, p):
    """hollow, summit, saddle or silent, from the signs of the pivots of the measured Hessian."""
    H = _bend(f, p)
    D = _det(H)
    if abs(D) < 1e-3:
        return "silent"
    return "saddle" if D < 0 else "hollow" if H[0][0] > 0 else "summit"


@page(S + "maxima-minima-and-saddles/")
def _(a):
    h = lambda x, y: 12 + 4 * x * y * (x * x + y * y - 4)
    want = {(1, 1): (4, "hollow"), (-1, -1): (4, "hollow"), (1, -1): (20, "summit"), (-1, 1): (20, "summit"), (0, 0): (12, "saddle")}
    a("step 1", all(_flat(h, p) and close(h(*p), v[0]) and _kind(h, p) == v[1] for p, v in want.items()) and _flat(h, (2, 0)) and _flat(h, (0, 2)), says="There are five flat places on the map:")
    s = 0.2 / math.sqrt(2)
    a("step 2", _same(_bend(h, (0, 0)), [[0, -16], [-16, 0]], 1e-3) and rounds_to(s, "0.141") and rounds_to(100 * (12 - h(s, s)), "32") and rounds_to(100 * (h(s, -s) - 12), "32") and h(0.04, 0) == h(0, 0.04) == 12, says="so by 32 metres. One kilometre to the northwest it is 32 metres higher.")
    a("step 3", _kind(lambda x, y: x * x + 3 * x * y + y * y, (0, 0)) == "saddle", says="so D = 4 − 9 < 0")
    a("step 4", all(h(t / 100, t / 100) <= 12 + 1e-12 and close(h(t / 100, t / 100), 12 + 8 * (t / 100) ** 2 * ((t / 100) ** 2 - 2)) for t in range(-140, 141)), says="has the height 12 + 8x²(x² − 2), which on our map is never above 12")
    edge = [h(1.4, t / 1000) for t in range(-1400, 1401)]
    a("step 5", _all([(min(edge), "5.7"), (max(edge), "18.3"), (h(1.4, 1.4), "11.4"), (h(1.4, -1.4), "12.6"), ((2.04 / 3) ** 0.5, "0.825")]), says="y = ±0.825, with the heights 5.7 and 18.3. The corners have 11.4 and 12.6")

    A = lambda x, t: (30 - 2 * x + x * math.cos(t)) * x * math.sin(t)
    third = (10, math.pi / 3)
    H = _bend(A, third)
    a("example 1", _flat(A, third, 1e-5) and _same(H, [[-2.598, -15], [-15, -259.8]], 0.02) and rounds_to(A(*third), "129.9") and close(1.5 * 3**0.5 * 150 * 3**0.5, 675) and max(A(15, k / 1000) for k in range(3142)) < 112.5001, says="D = 2.598 · 259.8 − 225 = 675 − 225 = 450 > 0")
    R = lambda p, q: p * (104 - 10 * p + 4 * q) + q * (160 - 10 * q + 4 * p)
    a("example 2", _flat(R, (10, 12), 1e-5) and R(10, 12) == 1480 and _kind(R, (10, 12)) == "summit" and R(8, 9) == 1398 and 0.5 * (-20 * 4 - 20 * 9 + 96) == -82, says="R(10, 12) = 10 · 52 + 12 · 80 = 520 + 960 = 1,480 euros.")
    p, q = 680 / 96, 5 * 680 / 96 - 26
    a("example 2 managers", close(104 - 20 * p + 4 * q, 0, abs_=1e-9) and close(160 - 20 * q + 4 * p, 0, abs_=1e-9) and _all([(p, "7.08"), (q, "9.42"), (p * (104 - 10 * p + 4 * q), "502"), (q * (160 - 10 * q + 4 * p), "887"), (R(p, q), "1388"), (_grad(R, [p, q])[0], "37.67")]), says="The takings are 502 and 887 euros, together 1,388.")
    plaster = lambda x, y: (y - x * x) * (y - 3 * x * x)
    a("example 3", all(close(plaster(x, 2 * x * x), -(x**4)) for x in (0.1, 0.5)) and all(close(plaster(x, m * x), x * x * (m - x) * (m - 3 * x)) for x in (0.05, 0.3) for m in (0.3, -1)) and plaster(0.099, 0.0297) > 0 > plaster(0.101, 0.0303) and _kind(plaster, (0, 0)) == "silent", says="On the curve y = 2x² the height is x² · (−x²) = −x⁴")

    one = [(lambda x, y: x * x + x * y + y * y - 3 * x, (2, -1), "hollow", -3), (lambda x, y: x**3 + y**3 - 3 * x * y, (0, 0), "saddle", 0), (lambda x, y: x**3 + y**3 - 3 * x * y, (1, 1), "hollow", -1)]
    bell = lambda x, y: x * math.exp(-(x * x + y * y) / 2)
    a(1, all(_flat(f, at) and _kind(f, at) == k and close(f(*at), v, abs_=1e-12) for f, at, k, v in one) and _kind(bell, (1, 0)) == "summit" and _kind(bell, (-1, 0)) == "hollow" and rounds_to(bell(1, 0), "0.607") and rounds_to(1.331 + 1 - 3.3, "-0.969"), says="(a) (2, −1), hollow, −3. (b) (0, 0), saddle, 0; (1, 1), hollow, −1. (c) (1, 0), summit, 0.607")
    form = lambda t: lambda x, y: 0.5 * (t[0] * x * x + 2 * t[1] * x * y + t[2] * y * y)
    kinds = [_kind(form(t), (0, 0)) for t in ((4, 2, 3), (1, 3, 4), (-2, 1, -1), (1, 2, 4), (0, 5, 0))]
    a(2, kinds == ["hollow", "saddle", "summit", "silent", "saddle"] and form((1, 3, 4))(3, -1) == -2.5, says="A hollow, B saddle, C summit, D silent, E saddle. A, B and D.")
    ground = lambda x, y: math.exp(-((x + 1.4) ** 2 + (y - 0.5) ** 2) / 1.3) + 0.9 * math.exp(-((x - 1.4) ** 2 + (y - 0.5) ** 2) / 1.3) - 0.75 * math.exp(-(x**2 + (y + 1.5) ** 2) / 0.9)
    a(3, _kind(ground, (-1.396, 0.503)) == _kind(ground, (1.395, 0.503)) == "summit" and _kind(ground, (0.001, -1.533)) == "hollow" and _kind(ground, (0.036, 0.55)) == "saddle" and _bend(ground, (0.036, 0.55))[0][0] > 0, says="A, B summits; C hollow; D pass; E, F slope.")
    T = lambda x, y: x * x + 2 * y * y - x
    rim = [(T(math.cos(k / 1000), math.sin(k / 1000)), math.cos(k / 1000)) for k in range(6284)]
    a(4, T(0.5, 0) == -0.25 and abs(max(rim)[0] - 2.25) < 1e-5 and abs(max(rim)[1] + 0.5) < 1e-2 and min(rim)[0] > -0.25 and rounds_to(0.75**0.5, "0.866"), says="Coldest (½, 0) with −¼, hottest (−½, ±0.866) with 2.25.")
    a(5, _kind(lambda x, y: x**4 + y**4, (0, 0)) == "silent", says="(a) True. (b) False. (c) False. (d) False. (e) True.")
    box = lambda x, y: x * y + 64 / x + 64 / y
    a(6, _flat(box, (4, 4)) and _kind(box, (4, 4)) == "hollow" and box(4, 4) == 48 and rounds_to(100 * (box(5, 4) / 48 - 1), "1.7") and _same(_bend(box, (4, 4)), [[2, 1], [1, 2]], 1e-3), says="(b) 4 by 4, height 2, a hollow, 48 dm².")
    days, grams = (1, 2, 4), (200, 180, 130)
    E = lambda m, b: sum((m * x + b - y) ** 2 for x, y in zip(days, grams))
    m = -330 / 14
    a(7, _flat(E, (m, 225), 1e-3) and _all([(m, "-23.6"), (225 / 23.57, "9.5"), (m + 225, "201.4"), (2 * m + 225, "177.9"), (4 * m + 225, "130.7")]) and close(_det(_bend(E, (m, 225))), 56, rel=1e-3), says="(b) −23.6 and 225; after 9.5 evenings. (c) D = 56 > 0")
    St = lambda u, v: 74 + 2 * u + 2 * v - 5 * u * u + 8 * u * v - 5 * v * v
    a(8, _flat(St, (1, 1)) and St(1, 1) == 76 and _kind(St, (1, 1)) == "summit" and St(2, 1) == 71 and rounds_to(St(2, 1.8), "74.2") and close(St(1, 1) - St(1 + 0.5**0.5, 1 + 0.5**0.5), 1) and close(St(1, 1) - St(1 + 0.5**0.5 / 3, 1 - 0.5**0.5 / 3), 1), says="(b) −2 along (1, 1), −18 along (1, −1). (c) 1 and ⅓. (d) 5; with b = 1.8 only 1.8.")
    V = lambda x, y, z: x * x + y * y - 2 * z * z
    a(9, _same(_bend(V, (0, 0, 0)), [[2, 0, 0], [0, 2, 0], [0, 0, -4]], 1e-3), says="H has 2, 2, −4: a saddle.")
    passes = {"AB": 900, "AC": 1100, "BC": 1000, "BD": 1400, "CD": 1300, "CE": 1500, "DE": 800}
    lake, used = {v: v for v in "ABCDE"}, []
    for name, top in sorted(passes.items(), key=lambda kv: kv[1]):
        one1, two1 = lake[name[0]], lake[name[1]]
        if one1 != two1:
            used.append(top)
            lake = {k: (one1 if v == two1 else v) for k, v in lake.items()}
    a(10, used == [800, 900, 1000, 1300], says="(a) DE, AB, ABC, all at 1,300. (b) An island forms. (c) 1,300, by way of B, C and D. (d) n − 1.")
    lone = lambda x, y: 3 * x * math.exp(y) - x**3 - math.exp(3 * y)
    a(11, _flat(lone, (1, 0)) and _kind(lone, (1, 0)) == "summit" and lone(1, 0) == 1 and lone(-3, 0) == 17, says="(a) (1, 0). (b) A summit with the height 1. (c) (−3, 0) with 17.")
    a(12, 2 - 1 + 0 == 1 and 4 - 4 + 1 == 1, says="4 − P + 1 = 1 gives P = 4")
    f13 = lambda x, y: 0.5 * x * x - 0.5 * y * y + 0.25 * y**4
    y, n = 0.01, 0
    while y <= 0.5:
        y, n = y + 0.1 * (y - y**3), n + 1
    t1 = 2 * 0.3**3 / (3 * 0.09 - 1)
    a(13, _kind(f13, (0, 0)) == "saddle" and _kind(f13, (0, 1)) == "hollow" and f13(0, 1) == -0.25 and n == 43 and rounds_to(math.log(50) / math.log(1.1), "41") and rounds_to(t1, "-0.074") and rounds_to(2 * t1**3 / (3 * t1 * t1 - 1), "0.0008"), says="(c) Only with y = 0. (d) (0, −0.074), (0, 0.0008): the saddle.")

    net = lambda x, y: 4 * (1 - x * x) ** 2 + (1 - y * y) ** 2 + 5 * x * x * y * y

    def error(out, inn):
        total = 0
        for v in ((2, 0), (0, 1)):
            s1 = inn[0] * v[0] + inn[1] * v[1]
            total += sum((v[i] - out[i] * s1) ** 2 for i in (0, 1))
        return total

    a("paper", close(net(0.3, 0.7), error((0.3, 0.7), (0.3, 0.7))) and close(net(-1.1, 0.4), error((-1.1, 0.4), (-1.1, 0.4))), says=r"E(x, y) = 4(1 - x^2)^2 + (1 - y^2)^2 + 5x^2y^2")
    a("paper work", all(_flat(net, p1) for p1 in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))) and (net(0, 0), net(1, 0), net(0, 1)) == (5, 1, 4) and [_kind(net, p1) for p1 in ((0, 0), (1, 0), (0, 1))] == ["summit", "hollow", "saddle"], says="At (±1, 0): 32 and 6, hollows. At (0, ±1): −6 and 8, saddles. At (0, 0): −16 and −4, a summit.")
    a("paper read", close(error((0.1, 0), (-0.1, 0)), 4 * 1.01**2 + 1) and rounds_to(1 - (1 - 0.01) ** 2, "0.02") and rounds_to(1 - (1 - 0.001) ** 2, "0.002"), says="the error has fallen by 0.02 with two layers, and by 0.002 with three")


# ----- 13.8 constraints and Lagrange multipliers -----


def _twist(f, g, p, eps=1e-5):
    """The gradients of f and g are parallel at p, and that of g is not 0: returns the multiplier."""
    F, G = _grad(f, p), _grad(g, p)
    if max(abs(y) for y in G) < 1e-6:
        return None
    lam = sum(x * y for x, y in zip(F, G)) / sum(y * y for y in G)
    return lam if all(abs(x - lam * y) < eps * (1 + abs(x)) for x, y in zip(F, G)) else None


def _share(wishes, total, low, high):
    """The price at which the wishes add up to the total."""
    up = sum(w(high) for w in wishes) > sum(w(low) for w in wishes)
    for _ in range(200):
        m = (low + high) / 2
        if (sum(w(m) for w in wishes) > total) == up:
            high = m
        else:
            low = m
    return (low + high) / 2


@page(S + "constraints-and-lagrange-multipliers/")
def _(a):
    P = lambda x, y: 12 * math.sqrt(x) + 16 * math.sqrt(y)
    total = lambda *p: sum(p)
    a("problem", P(0, 25) == 80 and rounds_to(P(12.5, 12.5), "99"), says="That makes 16 · 5 = 80 points")
    a("step 1", rounds_to(_slope(P, 12.5, 12.5), "1.70") and rounds_to(_grad(P, (12.5, 12.5))[1], "2.26") and max(range(1, 250), key=lambda k: P(k / 10, 25 - k / 10)) == 90 and P(9, 16) == 100, says="a = 9 and b = 16. The points are 12 · 3 + 16 · 4 = 100")
    a("step 3", close(_twist(P, total, (9, 16)), 2, rel=1e-6), says="At the best place, λ = 6/√9 = 8/√16 = 2.")
    a("step 4", _all([(20 * math.sqrt(26), "101.98"), (P(9.36, 16.64), "101.98"), (P(10, 16), "101.95"), (P(9, 17), "101.97")]), says="With 26 hours the same proportions give a = 9.36 and b = 16.64")
    up, down = 6 / math.sqrt(13), 8 / math.sqrt(12)
    a("step 5", _all([(P(13, 12), "98.7"), (up, "1.66"), (down, "2.31"), (down - up, "0.65")]) and max(range(0, 121), key=lambda k: P(25 - k / 10, k / 10)) == 120, says="So the price of the library limit is 2.31 − 1.66 = 0.65.")
    a("step 6", 1000 * -999 == -999000 and close(_twist(lambda x, y: x * y, total, (0.5, 0.5)), 0.5, rel=1e-6), says="x = 1,000 and y = −999 gives almost minus a million")
    v = lambda c: P(9 / 25 * c, 16 / 25 * c)
    a("price is the slope", close(_slope(v, 25), 2, rel=1e-6), says="How* the plan changes is d**x**/dc, and it has dropped out.")

    cost = lambda x, y, z: 20 * x + 0.05 * x * x + 10 * y + 0.1 * y * y + 50 * z + 0.05 * z * z
    plants = [lambda p: max(0, 10 * p - 200), lambda p: max(0, 5 * p - 50), lambda p: max(0, 10 * p - 500)]
    for load, lam, plan in ((500, 50, (300, 200, 0)), (560, 52.4, (324, 212, 24)), (440, 46, (260, 180, 0))):
        got = _share(plants, load, 0, 1000)
        a(f"ex1 {load}", close(got, lam, rel=1e-9) and _near([w(got) for w in plants], plan, 1e-6), says={500: "λ = 50, a = 300 and b = 200", 560: "λ = 52.4 and a = 324, b = 212, c = 24", 440: "λ = 46, a = 260, b = 180"}[load])
    a("ex1 close", close(cost(300, 200, 0), 16500) and close(cost(250, 250, 0), 16875), says="500 megawatts cost 16,500 euros. If A and B shared equally, 250 each, it would be 16,875.")

    E = lambda u, v, w: u * u + 4 * v * v + 4 * w * w
    best = (2 / 3, 1 / 6, 1 / 6)
    a("ex2 a", close(E(1 / 3, 1 / 3, 1 / 3), 1), says="(1 + 4 + 4)/9 = 1.")
    a("ex2 b", _twist(E, total, best) is not None and close(sum(best), 1), says="u = ⅔, v = w = ⅙")
    a("ex2 c", rounds_to(E(*best), "0.667") and rounds_to(math.sqrt(E(*best)), "0.82"), says="The root is 0.82 degrees.")
    a("ex2 d", close(E(*best), 1 / (1 + 0.25 + 0.25)), says="1/(1 + ¼ + ¼) = ⅔")
    a("ex2 e", close(_dot(best, (18.6, 19.5, 18.0)), 18.65) and rounds_to(0.65**2 + 4 * 0.183**2 + 4 * 0.167**2, "0.668"), says="= 12.4 + 3.25 + 3.0 = 18.65 degrees")
    a("ex3", _near(_grad(lambda x, y: (x + y - 25) ** 2, (9, 16)), (0, 0), 1e-6) and _near(_grad(lambda x, y: y * y - x**3, (0, 0)), (0, 0), 1e-6) and _twist(P, lambda x, y: (x + y - 25) ** 2, (9, 16)) is None, says="On the limit the bracket is 0, so ∇g = (0, 0).")
    a("pitfall far", rounds_to(20 * math.sqrt(50) - 100, "41"), says="For 25 more hours not 50 points, but 41.")

    a(1, close(_twist(lambda x, y: x * y, lambda x, y: 2 * x + y, (3, 6)), 3, rel=1e-6) and close(_twist(lambda x, y: x * x + y * y, lambda x, y: 3 * x + 4 * y, (3, 4)), 2, rel=1e-6) and close(_twist(lambda x, y: x + 2 * y, lambda x, y: x * x + y * y, (1, 2)), 0.5, rel=1e-6) and close(_twist(lambda x, y: x + 2 * y, lambda x, y: x * x + y * y, (-1, -2)), -0.5, rel=1e-6), says="(a) 18 at (3, 6). (b) 25 at (3, 4). (c) 5 at (1, 2) and −5 at (−1, −2).")
    a(2, rounds_to(12.5**2 / 8, "19.53") and 18 + 3 * 0.5 == 19.5, says="(a) 19.5, exactly 19.53.")
    road = lambda x, y: y - 0.5 * x * x
    hill = lambda x, y: -x * x - y * y
    r = math.sqrt(2)
    on = lambda x: hill(x, 0.5 * x * x - 2)
    a(3, all(_twist(hill, road, p) is not None for p in ((-r, -1), (0, -2), (r, -1))) and _twist(hill, road, (2.9, 2.205)) is None and max(on(k / 1000) for k in range(-2900, 2901)) <= on(r) + 1e-9 and on(0) < on(0.1) and on(0) < on(-0.1) and on(2.8) > on(2.9), says="(a) B, C, D. (b) Highest at B and D; C is a lowest place in between.")
    d2 = lambda x, y, z: x * x + y * y + z * z
    a(4, close(_twist(d2, lambda x, y, z: 2 * x + 2 * y + z, (4, 4, 2)), 4, rel=1e-6) and 8 + 8 + 2 == 18 and _near(_grad(d2, (3, 1, 2)), [4 * p + 2 * q for p, q in zip((1, 1, 1), (1, -1, 0))], 1e-6) and d2(3, 1, 2) == 14, says="(a) (4, 4, 2), distance 6.")
    a(5, close(_twist(P, lambda x, y: 2 * x + 2 * y, (9, 16)), 1, rel=1e-6) and close(_twist(total, P, (9, 16)), 0.5, rel=1e-6), says="(c) False: λ is halved. (d) True, with the multiplier ½.")

    milk = lambda h, k: 5 * math.sqrt(h) + 6 * math.sqrt(k)
    mu = 32 / (12.5 / 0.15 + 18 / 0.4)
    h, k = (2.5 * mu / 0.15) ** 2, (3 * mu / 0.4) ** 2
    m2 = 0.25 / 0.875
    low, high = 0.1, 8.0
    for _ in range(100):
        mid = (low + high) / 2
        low, high = (mid, high) if milk(mid, 20 - mid) < 32 else (low, mid)
    a(6, _all([(mu, "0.2494"), (h, "17.3"), (k, "3.5"), (0.15 * h + 0.4 * k, "3.99"), (m2, "0.2857"), (m2 * 2.5 / 4 - 0.15, "0.029"), (h + k, "20.8")]) and close(milk(h, k), 32) and milk(16, 4) == 32 and close(0.15 * 16 + 0.4 * 4, 4) and 0.15 * low + 0.4 * (20 - low) > 7 and low < 3, says="(a) 17.3 kg of hay and 3.5 kg of grain, 3.99 euros.")
    joy = lambda x, y, z: 0.5 * math.log(x) + 0.3 * math.log(y) + 0.2 * math.log(z)
    a(7, close(_twist(joy, total, (3000, 1800, 1200), eps=1e-6), 1 / 6000, rel=1e-4) and close(3187.5 / 1912.5, 5 / 3) and 3187.5 + 1912.5 + 900 == 6000 and joy(3187.5, 1912.5, 900) > max(joy(5100 - q, q, 900) for q in range(100, 5000, 100)) and joy(2900, 1800, 1300) < joy(3000, 1800, 1200) and max((L * w * (150 - L / 2 - w), L, w) for L in range(2, 299, 2) for w in range(1, 150) if 150 - L / 2 - w > 0)[1:] == (100, 50), says="(b) 3,000, 1,800 and 1,200 euros. (c) 3,187.50, 1,912.50 and 900. (d) 100 cm by 50 cm by 50 cm.")
    heat = lambda x, y: 2 * x * x + 3 * y * y
    a(8, close(_twist(heat, total, (3, 2)), 12, rel=1e-6) and heat(3, 2) == 30 and heat(2.5, 2.5) == 31.25 and _all([(5 / 3, "1.67"), (5 / 6, "0.83")]) and close(2 * 2.5, 6 * 5 / 6), says="(a) 3 and 2 amperes, 30 watts.")
    bits = lambda *p: sum(math.log2(1 + q / n) for q, n in zip(p, (1, 2, 5)))
    waves = [lambda p, n=n: max(0, 1 / p - n) for n in (1, 2, 5)]
    lam = _share(waves, 6, 1e-3, 1)
    a(9, close(1 / lam, 4.5) and _near([w(lam) for w in waves], (3.5, 2.5, 0), 1e-6) and _all([(bits(3.5, 2.5, 0), "3.34"), (bits(2, 2, 2), "3.07"), (bits(6, 0, 0), "2.81"), (bits(3.4, 2.5, 0.1), "3.336"), (bits(3.5, 2.5, 0), "3.340")]) and close(1 / _share(waves, 7, 1e-3, 1), 5), says="(b) 3.5, 2.5 and 0. (c) 3.34 against 3.07 and 2.81. (d) From a power of 7.")
    p, seen = 40.0, [40.0]
    for _ in range(4):
        p += 0.4 * (100 - 1.25 * p)
        seen.append(p)
    make = lambda x, y: 2 * x * x + y * y / 2
    a(10, close(_twist(make, total, (20, 80)), 80, rel=1e-6) and make(20, 80) == 4000 and make(50, 50) == 6250 and _near(seen, (40, 60, 70, 75, 77.5), 1e-9), says="(c) 40, 60, 70, 75, 77.5, towards 80.")
    q = lambda x, y: 5 * x * x + 4 * x * y + 2 * y * y
    unit = lambda x, y: x * x + y * y
    r5 = math.sqrt(5)
    a(11, close(_twist(q, unit, (2 / r5, 1 / r5)), 6, rel=1e-6) and close(_twist(q, unit, (1 / r5, -2 / r5)), 1, rel=1e-6) and close(q(2 / r5, 1 / r5), 6) and close(q(1 / r5, -2 / r5), 1), says="(b) 6 in the direction (2, 1), and 1 in the direction (1, −2).")
    grow = 1.6 * 0.6 * 1.05
    a(12, close(grow, 1.008) and rounds_to(grow ** (1 / 3), "1.0027") and rounds_to(3.25 / 3, "1.083") and rounds_to(1.0027**3, "1.0081"), says="The true growth is 0.27 per cent a year.")
    things = ((10, 60), (20, 100), (30, 120))
    picks = [[t for i, t in enumerate(things) if n >> i & 1] for n in range(8)]
    fits = {n: sum(v for _, v in s) for n, s in enumerate(picks) if sum(w for w, _ in s) <= 50}
    bound = lambda w: 50 * w + sum(max(0, v - k * w) for k, v in things)
    a(13, max(fits.values()) == 220 and fits[3] == 160 and fits[5] == 180 and fits[6] == 220 and bound(4) == 240 and bound(4.5) == 250 and bound(3) == 250 and min(bound(k / 100) for k in range(0, 800)) == 240, says="(a) 220. (b) 60, 160, and all three (too heavy). (d) 240, so at most 80 are missing.")

    a("paper band", _all([(1 / 3, "0.333"), (10 / 21, "0.476"), (100 / 201, "0.498"), (2 * (2 / 3 - 1), "-0.667"), (20 * (20 / 21 - 1), "-0.952"), (200 * (200 / 201 - 1), "-0.995")]), says="it is −0.667, −0.952 and −0.995")
    s, z, path = 0.0, 0.0, []
    u, y, wrong = 0.0, 0.0, []
    for _ in range(6):
        s, z = -z, z + 0.5 * (s - 1)
        u, y = -y, y - 0.5 * (u - 1)
        path.append((s, z))
        wrong.append((u, y))
    a("paper steps", path == [(0, -0.5), (0.5, -1), (1, -1.25), (1.25, -1.25), (1.25, -1.125), (1.125, -1)] and wrong == [(0, 0.5), (-0.5, 1), (-1, 1.75), (-1.75, 2.75), (-2.75, 4.125), (-4.125, 6)], says="| 6 | 1.125 | −1 | −4.125 | 6 |")


# ----- 13.9 convexity and gradient descent -----


def _search(f, p, k, n, grad=None):
    """The places of n steps of gradient descent."""
    way = [tuple(p)]
    for _ in range(n):
        g = grad(*way[-1]) if grad else _grad(f, way[-1])
        way.append(tuple(x - k * y for x, y in zip(way[-1], g)))
    return way


def _need(q, share=1000):
    """Steps with the factor q until the error is 1/share."""
    n = 1
    while abs(q) ** n > 1 / share * (1 + 1e-12):
        n += 1
        if n > 5000:
            return math.ceil(math.log(share) / -math.log(abs(q)))
    return n


def _above(f, places, eps=1e-9):
    """Every string between two of the places lies on or above the graph, at nine points of it."""
    for p in places:
        for q in places:
            for t in range(1, 10):
                s = t / 10
                if f(*[(1 - s) * x + s * y for x, y in zip(p, q)]) > (1 - s) * f(*p) + s * f(*q) + eps:
                    return False
    return True


@page(S + "convexity-and-gradient-descent/")
def _(a):
    E = lambda x, y: 0.5 * (x * x + 9 * y * y)
    down = lambda x, y: (x, 9 * y)
    w1, w2, w3 = (_search(E, (9, 1), k, 6, down) for k in (0.1, 0.2, 0.23))
    a("step 1", _all([(w1[3][0], "6.56"), (w1[3][1], "0.001"), (w2[3][0], "4.61"), (w2[3][1], "-0.51"), (w3[2][0], "5.34"), (w3[2][1], "1.14"), (w3[3][0], "4.11"), (w3[3][1], "-1.23"), (E(*w3[1]), "29.2"), (E(*w3[2]), "20.1"), (E(*w3[3]), "15.2")]) and E(9, 1) == 45, says="and the blur falls: 45, 29.2, 20.1, 15.2")
    a("step 2", _all([(2 / 9, "0.222"), (_need(0.9) / _need(0.8), "2")]) and [_need((c - 1) / (c + 1)) for c in (9, 100, 10000)] == [31, 346, 34539] and all(rounds_to((c - 1) / (c + 1), s) for c, s in ((9, "0.8"), (100, "0.98"), (10000, "0.9998"))), says="For large κ it is about 3.5 times κ.")
    grid = [(x / 2, y / 2) for x in range(-4, 5) for y in range(-4, 5)]
    a("step 5", _above(lambda x, y: (2 * x - 3 * y + 1) ** 2, grid) and _above(lambda x, y: math.exp(x + 2 * y), grid) and not _above(lambda x, y: x * y, grid) and not _above(lambda x, y: x * x - y * y, grid), says="Differences and products are not allowed")
    a("step 6", _near(_search(None, (9, 3), 1, 1, lambda x, z: (x, z))[1], (0, 0), 1e-12), says="with k = 1 *one single step* is enough")
    a("bound", all(E(x - k * x, y - 9 * k * y) <= E(x, y) - k * (1 - 9 * k / 2) * (x * x + 81 * y * y) + 1e-9 for k in (0.05, 0.1, 0.2, 0.22) for x, y in grid), says="The bracket is positive exactly when k < 2/L.")

    nests = (4, 7, 8, 11, 15)
    mean = lambda v: sum(v) / len(v)
    clocks = {"A": range(2021, 2026), "B": range(1, 6), "C": range(-2, 3)}
    facts = {n: (mean(t), mean([x * x for x in t])) for n, t in clocks.items()}
    trace = 1 + facts["A"][1]
    a("ex1 A", facts["A"] == (2023, 4092531) and 4092531 - 2023**2 == 2 and trace == 4092532 and rounds_to(2 / trace * 1e8, "49") and rounds_to(trace * trace / 2 / 1e12, "8.4") and rounds_to(math.log(1000) / 2 * trace * trace / 2 / 1e13, "2.9") and rounds_to(2.9e13 / 1e6 / 86400 / 30.4, "11"), says="The condition number is 8.4 · 10¹²")
    root = math.sqrt(34)
    a("ex1 B", facts["B"] == (3, 11) and _all([(6 + root, "11.83"), (6 - root, "0.169"), ((6 + root) / (6 - root), "70")]) and _need((69.986 - 1) / 70.986) == 242, says="so κ = 70, and the best k is 2/12 = 1/6. About 240 steps.")
    path = _search(None, (0, 0), 2 / 3, 3, lambda u, v: (u - 9, 2 * v - 5.2))
    a("ex1 C", facts["C"] == (0, 2) and _need(1 / 3) == 7 and close(mean([t * y for t, y in zip(clocks["C"], nests)]), 5.2) and _all([(path[1][1], "3.47"), (path[2][1], "2.31"), (path[3][1], "2.70"), (path[3][0], "8.67")]) and mean(nests) == 9, says="| 3 | 8.67 | 2.70 |")
    form = lambda b: lambda x, y: x * x + b * x * y + y * y
    a("ex2 a", _above(form(1), grid) and not _above(form(4), grid) and form(4)(1, -1) == -2, says="Look along (1, −1): t² − 4t² + t² = −2t².")
    a("ex2 b", _above(math.hypot, grid), says="Convex. The graph is a cone.")
    a("ex2 c", _above(lambda x, y: max(x, y, -x - y), grid), says="the largest of convex functions is convex")
    a("ex2 d", _above(lambda x, y: -math.log(x) - math.log(y), [(x / 4, y / 4) for x in range(1, 9) for y in range(1, 9)]), says="The Hessian is diagonal with 1/x² and 1/y², both positive.")
    ring = lambda x, y: (x * x + y * y - 1) ** 2
    a("ex2 e", ring(1, 0) == ring(-1, 0) == 0 and ring(0, 0) == 1 and _same(_bend(ring, (0, 0)), [[-4, 0], [0, -4]], 1e-3), says="In the middle, at (0, 0), it is 1.")
    bowl = lambda x, y: 0.25 * (x * x + y * y) ** 2
    push = lambda x, y: ((x * x + y * y) * x, (x * x + y * y) * y)
    way = _search(None, (4, 3), 0.1, 3, push)
    half = _search(None, (4, 3), 0.05, 1, push)[1]
    a("ex3", _near(way[1], (-6, -4.5), 1e-9) and _near(way[2], (27.75, 20.8125), 1e-9) and _near(way[3], (-3311, -2483), 1) and _all([(bowl(4, 3), "156"), (bowl(*way[1]), "791"), (bowl(*half), "0.61"), (2 / 75, "0.027")]) and _near(half, (-1, -0.75), 1e-9) and _search(None, (4, 1), 0.1, 400, push)[-1][0] ** 2 < 0.1, says="and leads to (−1, −0.75), with E = 0.61. Accepted.")

    two = lambda x, y: (2 * x, 4 * y)
    s = _search(None, (4, 2), 0.1, 2, two)
    t = _search(None, (4, 2), 1 / 3, 1, two)[1]
    a(1, _near(s[1], (3.2, 1.2), 1e-9) and _near(s[2], (2.56, 0.72), 1e-9) and _all([(t[0], "1.33"), (t[1], "-0.67")]) and _search(None, (4, 2), 0.5, 2, two)[1:] == [(0, -2), (0, 2)], says="(a) (3.2, 1.2) and (2.56, 0.72). (b) k < 0.5. (c) k = ⅓, factor ⅓, (1.33, −0.67).")
    slant = lambda x, y: 1.5 * x * x + x * y + 1.5 * y * y
    a(2, _same(_bend(slant, (0, 0)), [[3, 1], [1, 3]], 1e-3) and _near(_search(slant, (3, 1), 0.25, 1)[1], (0.5, -0.5), 1e-6) and slant(3, 1) == 18 and slant(0.5, -0.5) == 0.5 and _need(1 / 3) == 7, says="(a) 4 and 2, convex. (b) k < 0.5, best ⅓. (c) (0.5, −0.5). (d) 7.")
    circle = lambda x, y: x * x + y * y
    a(3, _above(circle, grid) and all(circle(*[(x + y) / 2 for x, y in zip(p, q)]) <= 4 for p in grid for q in grid if circle(*p) <= 4 and circle(*q) <= 4), says="(a) Disc, half-plane, point.")
    a(4, not _above(lambda x, y: x * y, grid) and _above(lambda x, y: (x - y) ** 2, grid) and E(*w3[1]) < 45 and E(*w3[2]) < E(*w3[1]), says="(a) True, for a landscape with fixed bends. (b) False.")
    price = [70.0]
    for _ in range(3):
        price.append(price[-1] + 2 * (100 - 1.25 * price[-1]))
    a(5, price == [70, 95, 57.5, 113.75] and 2 / 1.25 == 1.6 and 1 - 0.8 * 1.25 == 0 and close(1 - 1.2 * 1.25, -0.5) and close(1 - 1.2 * 2, -1.4), says="(c) Above 1.6; 70, 95, 57.5, 113.75. (d) The factor is −1.4")
    logs = {"B": lambda n: 95 * 0.6**n + 5 * 0.965**n, "C": lambda n: 100 * 0.8**n + 0.0008 * 1.27**n, "D": lambda n: 90 * 0.72**n + 10}
    a(6, logs["C"](20) < logs["C"](5) < 100 < logs["C"](60) and close(logs["B"](60) / logs["B"](59), 0.965, rel=1e-6) and close(logs["D"](60), 10, rel=1e-3), says="(a) C. (b) B. (c) D")
    wish = lambda u, v, w: 0.5 * ((u - 6) ** 2 + (v - 16) ** 2 + (w - 2) ** 2 + (v - u) ** 2 + (w - v) ** 2)
    H = [[2, -1, 0], [-1, 3, -1], [0, -1, 2]]
    a(7, _flat(wish, (8, 10, 6), 1e-6) and _same(_bend(wish, (0, 0, 0)), H, 1e-3) and _apply(H, (1, 1, 1)) == (1, 1, 1) and _apply(H, (1, 0, -1)) == (2, 0, -2) and _apply(H, (1, -2, 1)) == (4, -8, 4) and _mix((8, 2, -4), ((1, 1, 1), (1, 0, -1), (1, -2, 1))) == (6, 16, 2), says="(b) (8, 10, 6). (c) Bends 1, 2 and 4, k < 0.5, best 0.4.")
    a(8, _need(99 / 101) == 346 and _need(9 / 11) == 35 and _need(9999 / 10001) == 34539 and _need(999 / 1001) == 3454 and _need(0.2) == 5 and _all([(_need(999999 / 1000001) * 0.02 / 3600, "19"), (3454 * 0.02, "69"), ((9 / 11) ** 34, "0.0011"), ((9 / 11) ** 35, "0.0009")]), says="(a) 346. (b) 35. (c) 34,539 against 346: κ becomes √κ.")
    miss = lambda x, y: (math.hypot(x + 3, y) - 5) ** 2 + (math.hypot(x - 3, y) - 5) ** 2
    ends = [_search(miss, p, 0.2, 200)[-1] for p in ((1, 1), (1, -0.1), (1, 0))]
    a(9, miss(0, 4) == miss(0, -4) == 0 and miss(0, 0) == 8 and _near(ends[0], (0, 4), 1e-3) and _near(ends[1], (0, -4), 1e-3) and _near(ends[2], (0, 0), 1e-3) and rounds_to(miss(0, 1), "6.75"), says="(a) (0, 4) and (0, −4), with E = 8 between them. (b) (0, 4) and (0, −4). (c) The saddle (0, 0).")
    talk = lambda *x: [2 * x[i] - x[i - 1] - x[(i + 1) % 4] for i in range(4)]
    r = _search(None, (10, 40, 20, 50), 0.25, 2, talk)
    q = _search(None, (10, 40, 20, 50), 0.5, 2, talk)
    a(10, r[1] == (27.5, 27.5, 32.5, 32.5) and r[2] == (28.75, 28.75, 31.25, 31.25) and q[1] == (45, 15, 45, 15) and q[2] == (15, 45, 15, 45) and talk(1, -1, 1, -1) == [4, -4, 4, -4] and talk(1, 0, -1, 0) == [2, 0, -2, 0], says="(a) 27.5, 27.5, 32.5, 32.5, then 28.75, 28.75, 31.25, 31.25.")
    soft = lambda T: lambda x, y: T * math.log(math.exp(x / T) + math.exp(y / T))
    share = lambda T, x, y: 1 / (1 + math.exp((y - x) / T))
    ok = all(_same(_bend(soft(T), (x, y)), [[c, -c], [-c, c]], 1e-3) for T in (0.7, 1, 2) for x, y in ((2, 1), (0, 0.5)) for c in [share(T, x, y) * (1 - share(T, x, y)) / T])
    a(11, ok and _above(soft(1), grid) and rounds_to(soft(1)(2, 1), "2.313") and rounds_to(2 + math.log(2), "2.693") and close(sum(_grad(soft(1), (2, 1))), 1, rel=1e-6), says="(c) At most 1/(2T), so k < 4T.")
    gap = lambda u, v: 0.5 * mean([(u + v * t - y) ** 2 for t, y in zip(clocks["B"], nests)])
    tail = _search(gap, (0, 0), 0.08, 100)[-1]
    a(12, _all([(8.2 / 16, "0.51"), (1 / (6 + root), "0.0845"), (gap(0, 0), "47.5"), (gap(1.2, 2.6), "0.24")]) and close(1.2**2 + 2.6**2, 8.2) and gap(*tail) - gap(1.2, 2.6) <= 8.2 / 16, says="(c) At most d²/(2kn). (d) At most 0.51.")
    f2 = lambda x, y: 0.5 * (x * y - 1) ** 2
    d2 = lambda x, y: ((x * y - 1) * y, (x * y - 1) * x)
    a(13, _same(_bend(f2, (3, 1 / 3)), [[1 / 9, 1], [1, 9]], 1e-3) and rounds_to(9 + 1 / 9, "9.11") and f2(0, 0) == 0.5 and f2(1, 1) == f2(-1, -1) == 0, says="(b) x² + y² across the valley and 0 along it. (c) Where x² + y² is at most 8, or at most 10. (d) For k > 1.")

    a("paper factors", close(1 - 20 * 0.09, -0.8) and close(1 - 20 * 0.11, -1.2) and _all([(1.2**10, "6.2"), (1.2**40, "1470")]), says="after 10 steps six times, after 40 steps 1,470 times")
    way = _search(None, (3, 0.3), 0.25, 64, d2)
    a("paper steps", _all([(1 - 0.25 * (9 + 1 / 9), "-1.28"), (way[1][0], "3.0075"), (way[1][1], "0.375"), (way[2][0], "2.9955"), (way[2][1], "0.2789"), (way[3][0], "3.0070"), (way[3][1], "0.4021"), (way[3][0] * way[3][1] - 1, "0.209")]), says="The gap grows and changes its sign each time: −0.1, 0.128, −0.165, 0.209.")
    a("paper end", _all([(way[-1][0], "2.55"), (way[-1][1], "0.39"), (_dot(way[-1], way[-1]), "6.66")]) and all(close(q[0] ** 2 - q[1] ** 2, (p[0] ** 2 - p[1] ** 2) * (1 - (0.25 * (p[0] * p[1] - 1)) ** 2), rel=1e-9) for p, q in zip(way, way[1:])), says="at (2.55, 0.39), with the bend 6.66")


# ----- 13.10 derivatives with respect to vectors and matrices -----


def _turn(A):
    return [list(c) for c in zip(*A)]


def _outer(u, v):
    return [[x * y for y in v] for x in u]


def _mgrad(f, M, t=1e-5):
    """All partial derivatives of f by the entries of the table M."""
    rows = []
    for i, row in enumerate(M):
        rows.append([])
        for j in range(len(row)):
            up, down = [list(r) for r in M], [list(r) for r in M]
            up[i][j] += t
            down[i][j] -= t
            rows[-1].append((f(up) - f(down)) / (2 * t))
    return rows


@page(S + "derivatives-with-respect-to-vectors-and-matrices/")
def _(a):
    X, y = [[1, 0], [0, 1], [1, 1]], (15, 13, 31)
    gap = lambda w: [p - q for p, q in zip(_apply(X, w), y)]
    E = lambda *w: _dot(gap(w), gap(w))
    back = lambda w: [2 * v for v in _apply(_turn(X), gap(w))]
    a("step 4", all(_near(_grad(E, w), back(w), 1e-4) for w in ((15, 13), (16, 13), (3.3, 8.1))) and _near(back((16, 14)), (0, 0), 1e-12), says="Each letter collects the gaps of all weighings in which it took part.")
    R = lambda W: [p - q for r, s in zip(_times(W, [[1, 0, 2], [0, 1, 1]]), [[1, 2, 3], [0, 1, 5]]) for p, q in zip(r, s)]
    W0 = [[0.5, 1.0], [2.0, -1.0]]
    want = _times([[2 * v for v in R(W0)[:3]], [2 * v for v in R(W0)[3:]]], _turn([[1, 0, 2], [0, 1, 1]]))
    a("step 5", _same(_mgrad(lambda W: _dot(R(W), R(W)), W0), want, 1e-5) and _outer((-4, -2), (1, 0, 3)) == [[-4, 0, -12], [-2, 0, -6]], says="*gap times input.*")
    M = [[2.0, 1.0], [0.5, 3.0]]
    dM = [[1e-6, 2e-6], [-1e-6, 3e-6]]
    N = [[p + q for p, q in zip(r, s)] for r, s in zip(M, dM)]
    inv = _inverse(M)
    first = _times(_times(inv, dM), inv)
    a("inverse", _same([[p - q for p, q in zip(r, s)] for r, s in zip(_inverse(N), inv)], [[-v for v in r] for r in first], 1e-10) and _same(_mgrad(lambda T: math.log(abs(_det(T))), M), _turn(inv), 1e-6), says="For tables the small change stands *between* the two inverses.")

    a("ex1", gap((15, 13)) == [0, 0, -3] and back((15, 13)) == [-6, -6] and _times(_turn(X), X) == ((2, 1), (1, 2)) and _apply(_turn(X), y) == (46, 44) and gap((16, 14)) == [1, 1, -1], says="The solution is a = 16, b = 14.")
    w = (15.0, 13.0)
    way = []
    for _ in range(3):
        w = tuple(p - q / 4 for p, q in zip(w, back(w)))
        way.append(w)
    a("ex1 steps", way == [(16.5, 14.5), (15.75, 13.75), (16.125, 14.125)], says="From (15, 13): (16.5, 14.5), (15.75, 13.75), (16.13, 14.13)")
    a("ex2 a", _near(_grad(lambda x, z: 0.5 * (2 * x * x + 2 * x * z + 3 * z * z) - 5 * x - 5 * z, (1, 2)), (-1, 2), 1e-6), says="So ∇f = A**x** − **b**.")
    a("ex2 b", _near(_grad(math.hypot, (3, 4)), (0.6, 0.8), 1e-6), says="the arrow of length 1 in the direction of **x**")
    a("ex2 c", _flat(lambda p, q: E(p, q) + (p - 14) ** 2 + (q - 14) ** 2, (15.25, 14.25), 1e-6), says="So a = (180 − 58)/8 = 15.25 and b = (174 − 60)/8 = 14.25.")
    a("ex2 d", _same(_mgrad(lambda T: _dot((1, 2), _apply(T, (3, -1))), W0), [[3, -1], [6, -2]], 1e-6), says=r"So the gradient is the table $$\mathbf{a}\mathbf{b}^{\mathsf T}$$")
    quotient = lambda x, z: (5 * x * x + 4 * x * z + 2 * z * z) / (x * x + z * z)
    a("ex2 e", _flat(quotient, (2, 1), 1e-6) and _flat(quotient, (1, -2), 1e-6) and close(quotient(2, 1), 6), says="The flat places are the eigenvectors, and the values there are the eigenvalues.")
    lop = lambda x, z: x * x + 4 * x * z + z * z
    a("ex3", _near(_grad(lop, (1, 1)), (6, 6), 1e-6) and _apply([[1, 4], [0, 1]], (1, 1)) == (5, 1) and rounds_to(lop(1.1, 1), "6.61") and rounds_to(lop(1, 1.1), "6.61"), says="(A + Aᵀ)**x** with A + Aᵀ = (2, 4; 4, 2) gives (6, 6).")

    a(1, len(_apply(_turn([[0] * 3] * 5), [0] * 5)) == 3, says="(a) Only the second, and the fourth as a row.")
    f2 = lambda x, z: 0.5 * (2 * x * x + 2 * x * z + 3 * z * z) - 5 * x - 5 * z
    a(2, _near(_grad(f2, (1, 2)), (-1, 2), 1e-6) and _flat(f2, (2, 1), 1e-6) and f2(1, 2) == -6 and f2(2, 1) == -7.5, says="(a) (−1, 2). (b) At (2, 1), the lowest place. (c) −6 against −7.5.")
    bi = lambda T: _dot((1, 2), _apply(T, (3, -1)))
    a(3, close(bi([[0.5, 1], [2.1, -1]]) - bi(W0), 0.6) and _same(_mgrad(lambda T: T[0][0] + T[1][1], W0), [[1, 0], [0, 1]], 1e-6), says="(a) (3, −1; 6, −2). (b) 0.6, exact. (c) I and 2X.")
    q = lambda t: abs((math.exp(1 + t) - math.exp(1 - t)) / (2 * t) - math.e)
    a(4, rounds_to(E(15.01, 13), "8.9402") and rounds_to(E(14.99, 13), "9.0602") and back((16, 13)) == [-2, -4] and gap((16, 13)) == [1, 0, -2] and 2 * gap((16, 13))[2] == -4 and q(0.01) > 1e-5 > q(1e-5) < q(1e-10), says="(a) It should be −6. (b) A missing 2.")
    a(5, gap((16, 14)) != [0, 0, 0] and _near(back((16, 14)), (0, 0), 1e-12), says="(a) True. (b) False. (c) False. (d) True. (e) False.")
    heavy = lambda p, r: (p - 15) ** 2 + (r - 13) ** 2 + 4 * (p + r - 31) ** 2
    a(6, _flat(heavy, (147 / 9, 129 / 9), 1e-5) and _all([(147 / 9, "16.33"), (129 / 9, "14.33"), (147 / 9 - 15, "1.33"), (276 / 9 - 31, "-0.33")]), says="(c) 16.33 and 14.33 kg. (d) 1.33, 1.33 and −0.33.")
    seen, true = [[1, 0, 1], [0, 1, 1]], [[1.5, 0.3, 2.1], [0.1, 1.0, 0.8]]
    fix = _times(_times(true, _turn(seen)), _inverse(_times(seen, _turn(seen))))
    left = [[p - v for p, v in zip(r, s)] for r, s in zip(_times(fix, seen), true)]
    a(7, _same(fix, [[1.6, 0.4], [0, 0.9]], 1e-9) and _same(left, [[0.1, 0.1, -0.1], [-0.1, -0.1, 0.1]], 1e-9), says="(b) (1.6, 0.4; 0, 0.9).")

    def net(U, V, x=(1, 2)):
        h = [max(v, 0) for v in _apply(U, x)]
        return h, _dot(V[0], h)

    U, V = [[1, 0], [-1, 1]], [[2, 1]]
    h, z = net(U, V)
    loss = lambda U, V: 0.5 * (net(U, V)[1] - 5) ** 2
    gV, gU = _mgrad(lambda T: loss(U, T), V), _mgrad(lambda T: loss(T, V), U)
    U2 = [[p - 0.05 * g for p, g in zip(r, s)] for r, s in zip(U, [[-4, -8], [-2, -4]])]
    V2 = [[2.1, 1.1]]
    a(8, h == [1, 1] and z == 3 and _same(gV, [[-2, -2]], 1e-5) and _same(gU, [[-4, -8], [-2, -4]], 1e-5) and rounds_to(net(U2, V2)[1], "5.85") and rounds_to(loss(U2, V2), "0.36") and rounds_to(loss([[1, 0.01], [-1, 1]], V), "1.9208"), says="(b) −2; (−2, −2); (−4, −2); (−4, −8; −2, −4). (c) z = 5.85, E = 0.36.")
    powers = [math.exp(v) for v in (2, 1, 0)]
    p = [v / sum(powers) for v in powers]
    miss = lambda *s: -s[1] + math.log(sum(math.exp(v) for v in s))
    a(9, _all([(p[0], "0.665"), (p[1], "0.245"), (p[2], "0.090"), (p[1] - 1, "-0.755"), (sum(powers), "11.107"), (miss(2, 1, 0), "1.408"), (miss(2, 1.01, 0), "1.4001")]) and _near(_grad(miss, (2, 1, 0)), (p[0], p[1] - 1, p[2]), 1e-6), says="(b) (0.665, −0.755, 0.090).")
    a(10, _near(_apply([[4, 2], [2, 4]], (1, 1)), (6, 6)) and _near(_apply([[4, 2], [2, 4]], (1, -1)), (2, -2)), says="(b) k < ⅓. (c) It is n times as large.")
    iA = _inverse([[2, 1], [1, 1]])
    new = _apply(_inverse([[2.01, 1], [1, 1]]), (3, 2))
    a(11, _same(iA, [[1, -1], [-1, 2]], 1e-12) and _apply(iA, (3, 2)) == (1, 1) and _all([(new[0], "0.9901"), (new[1], "1.0099"), (_len((1, -1)), "1.41"), (_len((-1, 2)), "2.24")]), says="(c) (0.99, 1.01), exactly (0.9901, 1.0099).")
    C = [[2, 1], [1, 2]]
    fit = lambda T: math.log(_det(T)) - sum(_times(T, C)[i][i] for i in (0, 1))
    third = [[2 / 3, -1 / 3], [-1 / 3, 2 / 3]]
    a(12, _same(_mgrad(fit, third), [[0, 0], [0, 0]], 1e-5) and rounds_to(fit(third), "-3.10") and rounds_to(2 * math.log(0.5) - 2, "-3.39"), says="(c) ⅓(2, −1; −1, 2), f = −3.10. (d) At most −3.39 on this line.")
    low = lambda a1, a2, b1, b2: sum((p - q) ** 2 for r, s in zip(_outer((a1, a2), (b1, b2)), ((3, 0), (0, 1))) for p, q in zip(r, s))
    a(13, _flat(low, (3, 0, 1, 0), 1e-5) and _flat(low, (0, 1, 0, 1), 1e-5) and low(3, 0, 1, 0) == 1 and low(0, 1, 0, 1) == 9 and low(0, 0, 0, 0) == 10 and low(0.1, 1, 0.1, 1) < 9, says="with f = 1 and (0, 0; 0, 1) with f = 9. (d) Not convex.")

    B, v = [[1, 0], [1, 1], [0, 1]], (3, 5, 1)

    def ring(h):
        q, p = _apply(_turn(B), v), _apply(_turn(B), _apply(B, h))
        return tuple(s * m / n for s, m, n in zip(h, q, p))

    loud = lambda h: sum((m - n) ** 2 for m, n in zip(_apply(B, h), v))
    path = [(1, 1)]
    for _ in range(4):
        path.append(ring(path[-1]))
    a("paper", _apply(_turn(B), v) == (8, 6) and _all([(path[1][0], "2.67"), (path[2][0], "2.91"), (path[2][1], "1.80"), (path[3][0], "3.05"), (path[3][1], "1.66"), (path[4][0], "3.15"), (path[4][1], "1.56"), (loud(path[1]), "1.22"), (loud(path[2]), "0.73"), (loud(path[3]), "0.52"), (loud(path[4]), "0.42"), (loud((10 / 3, 4 / 3)), "0.33")]) and loud((1, 1)) == 13, says="with the errors 0.73, 0.52, 0.42")
    a("paper stuck", ring((0, 1)) == (0, 3) and ring((0, 3)) == (0, 3) and loud((0, 3)) == 17 and _near(_grad(lambda *h: loud(h), (0, 3)), (-10, 0), 1e-5), says="The gradient is 2 · (3 − 8, 6 − 6) = (−10, 0).")


# ----- 13.11 double and triple integrals -----


def _twice(f, a, b, low, high, n=300):
    """Outer letter from a to b, inner letter from low to high: Gauss points inside, the middle rule outside."""
    s, total = math.sqrt(0.6), 0.0
    h = (b - a) / n
    for i in range(n):
        u = a + (i + 0.5) * h
        p, q = low(u), high(u)
        m, r = (p + q) / 2, (q - p) / 2 / 12
        for k in range(12):
            c = m + (2 * k - 11) * r
            total += h * r * (5 * f(u, c - s * r) + 8 * f(u, c) + 5 * f(u, c + s * r)) / 9
    return total


def _const(v):
    return lambda u: v


@page(S + "double-and-triple-integrals/")
def _(a):
    q = lambda x, y: 60 + 5 * x * y
    turn = lambda f: lambda v, u: f(u, v)
    six = [4 * q(x, y) for y in (3, 1) for x in (1, 3, 5)]
    a("step 1", six == [300, 420, 540, 260, 300, 340] and sum(six) == 2160, says="Together they are 2,160 kg.")
    a("step 2", close(_twice(q, 0, 6, _const(0), _const(4)), 2160) and close(_twice(turn(q), 0, 4, _const(0), _const(6)), 2160), says="*It is the same snow.*")
    a("step 2 beams", close(_twice(q, 5, 6, _const(0), _const(4)), 460) and close(_twice(q, 0, 1, _const(0), _const(4)), 260), says="The last metre at the east wall carries 460 kg")
    a("step 3", close(_twice(q, 0, 6, _const(0), lambda x: 2 * x / 3), 1080, rel=1e-5) and close(_twice(turn(q), 0, 4, lambda y: 1.5 * y, _const(6)), 1080, rel=1e-5), says="The same number, from limits that look completely different.")
    e2 = lambda x, y: math.exp(y * y)
    a("step 4", close(_twice(e2, 0, 1, lambda x: x, _const(1)), (math.e - 1) / 2, rel=1e-5) and rounds_to((math.e - 1) / 2, "0.859"), says="And this y is just what the substitution of lesson 10.5 needs.")
    mx, my = _twice(lambda x, y: x * q(x, y), 0, 6, _const(0), _const(4)) / 2160, _twice(lambda x, y: y * q(x, y), 0, 6, _const(0), _const(4)) / 2160
    a("step 5", _all([(mx, "3.33"), (my, "2.22")]) and 2160 / 24 == 90, says="divided by 2,160 this is x = 3.33. In the same way y · q gives 4,800, so y = 2.22")
    tank = _twice(lambda x, y: 2 * (1 - x / 6 - y / 3), 0, 6, _const(0), lambda x: 3 * (1 - x / 6))
    sheets = _twice(lambda z, y: 6 * (1 - z / 2 - y / 3), 0, 2, _const(0), lambda z: 3 * (1 - z / 2))
    a("step 6", close(tank, 6, rel=1e-4) and close(sheets, 6, rel=1e-4), says="In general such a corner has the volume abc/6.")
    F = lambda u, v: 60 * u * v + 1.25 * u * u * v * v
    a("step 7", (F(4, 3), F(2, 3), F(4, 1), F(2, 1)) == (900, 405, 260, 125) and close(_twice(q, 2, 4, _const(1), _const(3)), 360), says="Check: 4 square metres with 90 in the middle. ✓")

    lead = lambda x, y: 6 * y
    high = _twice(turn(lambda x, y: 1), 5 / 6, 2, lambda y: y * y, _const(4))
    a("ex1", close(_twice(lead, 0, 4, _const(0), math.sqrt), 24, rel=1e-5) and close(_twice(turn(lead), 0, 2, lambda y: y * y, _const(4)), 24, rel=1e-5) and close(24 / (16 / 3), 4.5), says="So the average is 24/(16/3) = 4.5 kg per hectare.")
    a("ex1 above", _all([(4 * (2 - 5 / 6), "4.667"), ((8 - (5 / 6) ** 3) / 3, "2.474"), (high, "2.193"), (100 * high * 3 / 16, "41")]), says="These are 2.19 of 5.33 hectares, 41 per cent of the field.")
    one = lambda u, v: 1
    a("ex2 a", close(_twice(one, 0, 2, lambda x: x * x, lambda x: 2 * x), 4 / 3, rel=1e-4) and close(_twice(one, 0, 4, lambda y: y / 2, math.sqrt), 4 / 3, rel=1e-3), says="The first is 4 − 8/3 = 4/3. The second is 16/3 − 4 = 4/3. ✓")
    a("ex2 b", close(_twice(lambda y, x: math.exp(x * x), 0, 1, lambda y: 3 * y, _const(3)), (math.exp(9) - 1) / 6, rel=1e-4) and rounds_to(math.exp(9), "8103"), says="That is about 1,350.")
    late = lambda x, y: 2 * y
    first = _twice(turn(late), 0, 0.75, _const(0), lambda y: 0) + _twice(late, 0, 0.75, lambda x: x + 0.25, _const(1))
    last = _twice(late, 0.25, 1, _const(0), lambda x: x - 0.25)
    a("ex2 c", close(first, 27 / 64, rel=1e-4) and close(last, 9 / 64, rel=1e-4) and 1 - 0.75**2 == 7 / 16, says="*The chance to meet is 7/16 again.*")
    a("ex2 d", close(_twice(turn(lambda x, y: y), 0, 1, lambda y: y, lambda y: 2 - y), 1 / 3, rel=1e-4), says="The area is 1, so the average height is ⅓.")
    a("ex2 e", close(sum((math.exp(-x) - math.exp(-3 * x)) / x for x in ((k + 0.5) / 200 for k in range(8000))) / 200, math.log(3), rel=1e-4) and rounds_to(math.log(3), "1.10"), says="About 1.10.")
    heat = lambda s, t: 4 * (t - s)
    a("ex3", close(_twice(heat, 0, 10, lambda s: s, _const(10)), 2000 / 3, rel=1e-4) and close(_twice(turn(heat), 0, 10, _const(0), lambda t: t), 2000 / 3, rel=1e-4), says="And the first plan: ∫₀¹⁰ 2(10 − s)² ds = 2000/3. ✓")
    a("ex3 wrong", all(close(_twice(turn(heat), s, 10, _const(0), _const(10)), 200 * s - 20 * s * s, abs_=1e-6) for s in (0, 2, 7.5)), says="20(100 − s²) − 200(10 − s) = 200s − 20s²")

    a(1, close(_twice(lambda x, y: x + 2 * y, 0, 2, _const(0), _const(3)), 24) and close(_twice(lambda x, y: 12 * x * y, 0, 1, _const(0), lambda x: x), 1.5, rel=1e-4) and close(_twice(one, 1, math.e, _const(0), lambda x: 1 / x), 1, rel=1e-4) and close(_twice(lambda x, y: y * math.sin(x), 0, math.pi, _const(0), _const(1)), 1, rel=1e-4) and 0.5 * 2 * 4.5 == 4.5 and close(_twice(one, 0, 1, lambda y: y * y, lambda y: y), 1 / 6, rel=1e-4), says="(a) 24. (b) 1.5. (c) 1. (d) 1. (e) 4.5. (f) 1/6.")
    g = lambda x, y: 1 + x + 3 * y * y
    pairs = (
        (_twice(g, 0, 2, _const(0), lambda x: x), _twice(turn(g), 0, 2, lambda y: y, _const(2)), _twice(one, 0, 2, _const(0), lambda x: x), 2),
        (_twice(g, 0, 1, lambda x: x * x, _const(1)), _twice(turn(g), 0, 1, _const(0), math.sqrt), _twice(one, 0, 1, lambda x: x * x, _const(1)), 2 / 3),
        (_twice(turn(g), 0, 4, lambda y: y / 2, _const(2)), _twice(g, 0, 2, _const(0), lambda x: 2 * x), _twice(one, 0, 4, lambda y: y / 2, _const(2)), 4),
        (_twice(g, -1, 1, _const(0), lambda x: 1 - x * x), _twice(turn(g), 0, 1, lambda y: -math.sqrt(1 - y), lambda y: math.sqrt(1 - y)), _twice(one, -1, 1, _const(0), lambda x: 1 - x * x), 4 / 3),
    )
    a(2, all(close(p, r, rel=1e-3) and close(u, v, rel=1e-3) for p, r, u, v in pairs), says="The areas are 2, 2/3, 4 and 4/3.")
    a(3, close(_twice(lambda x, y: x, 0, 1, _const(0), lambda x: x), 1 / 3, rel=1e-4) and close(_twice(turn(lambda x, y: x), 0, 1, _const(0), lambda y: y), 1 / 6, rel=1e-4), says="(a) True. (b) False. (c) False. (d) True. (e) False. (f) False.")
    a(4, _all([(_twice(one, -1, 2, lambda x: x * x, lambda x: x + 2), "4.5"), (_twice(lambda x, y: 1 + x, 0, 4, _const(0), lambda x: 2 - x / 2), "9.33"), (_twice(lambda x, y: 4 - x * x, 0, 2, _const(0), _const(2)), "10.67"), (_twice(math.hypot, 0, 1, _const(0), _const(1)), "0.765")]), says="and 4 · 7/3 = 9.33. ✓")
    deep = [1.2, 1.8, 2.1, 1.5, 2.0, 3.1, 3.4, 2.3, 1.6, 2.4, 2.7, 1.9]
    mud = 100 * sum(max(0, 2.5 - d) for d in deep)
    a(5, close(sum(deep), 26) and rounds_to(sum(deep) / 12, "2.17") and close(mud, 570) and close(100 * sum(max(0, d - 2.5) for d in deep), 170) and close(1200 * (2.5 - 26 / 12), 400), says="(a) About 2,600 m³, 2.17 m. (b) About 570 m³.")
    ground = lambda x, y: 0.05 * x + 0.1 * y
    dug = lambda L: _twice(lambda x, y: max(0, ground(x, y) - L), 0, 40, _const(0), _const(20))
    filled = lambda L: _twice(lambda x, y: max(0, L - ground(x, y)), 0, 40, _const(0), _const(20))
    a(6, close(dug(2), 800 / 3, rel=1e-3) and close(filled(2), 800 / 3, rel=1e-3) and abs(0.9 * dug(1.965) - filled(1.965)) < 0.5, says="(b) About 267 m³. (c) Lower, by about 3.5 cm.")
    pay = lambda s, t: 1800 * math.exp(-(t - s) / 10)
    month = _twice(turn(pay), 0, 12, _const(0), lambda t: t)
    person = _twice(pay, 0, 12, lambda s: s, _const(12))
    there = 2000 * (1 - math.exp(-1.2))
    a(7, close(month, person, rel=1e-4) and close(month, 90215, rel=1e-3) and rounds_to(there, "1398") and close(216000 - month, 90 * there, rel=1e-3), says="(c) About 125,800 euros.")
    a(8, _all([(30 * 0.81 / 3, "8.1"), (30 * 0.81 / 12, "2.025"), (20 / 0.96 * _twice(lambda x, y: x * x + y * y, -0.6, 0.6, _const(-0.4), _const(0.4)), "3.47")]) and close(2.025 + 30 * 0.45**2, 8.1), says="(a) 8.1 kg m². (b) Four times as easy, 2.025. (c) 3.47 kg m².")
    dust = 8000 * _twice(lambda x, z: 60 * math.exp(-z / 200), -600, 600, lambda x: abs(x) / 2, _const(300))
    a(9, close(dust, 3.396e10, rel=1e-3) and rounds_to(40000 * (1 - 2.5 * math.exp(-1.5)), "17687") and rounds_to(dust / 1.44e9, "23.6") and rounds_to(60 * 1.44, "86"), says="(a) 34 kg. (b) 23.6 against 60.")
    edge = lambda x: 3 - x / 2
    over = lambda f: _twice(f, 0, 6, _const(0), edge)
    vol = over(lambda x, y: 0.4 + 0.1 * x)
    hook = over(lambda x, y: x * (0.4 + 0.1 * x)) / vol, over(lambda x, y: y * (0.4 + 0.1 * x)) / vol
    a(10, all(close(over(f), v, rel=1e-4) for f, v in ((lambda x, y: x, 18), (lambda x, y: y, 9), (lambda x, y: x * x, 54), (lambda x, y: x * y, 13.5))) and _all([(vol, "5.4"), (2.7 * vol, "14.6"), (hook[0], "2.33"), (hook[1], "0.92"), (10 * math.dist(hook, (2, 1)), "3.4")]), says="(a) 5.4 dm³ and 14.6 kg. (b) At (2.33, 0.92). (c) About 3.4 cm away.")
    a(11, close(_twice(lambda s, t: 6 * t, 0, 2, _const(0), lambda s: s), 8, rel=1e-4) and _all([(0.02 * (60 - 0.5), "1.19"), (0.02 * 0.5, "0.01")]), says="(d) 1.19 m and 0.01 m.")
    odd = lambda x, y: (x * x - y * y) / (x * x + y * y) ** 2
    loans = 100
    a(12, close(_twice(odd, 1, 2, _const(0), _const(1)), math.atan(2) - math.atan(1), rel=1e-4) and close(_slope(lambda y, x: y / (x * x + y * y), 0.7, 0.4), odd(0.4, 0.7), rel=1e-5) and sum([1] + [0] * (loans - 1) + [-1]) == 0, says="(a) π/4. (b) −π/4.")
    volume = _twice(lambda x, y: 1 - x - y, 0, 1, _const(0), lambda x: 1 - x)
    a(13, close(volume, 1 / 6, rel=1e-4) and close(sum(1 / math.factorial(n) for n in range(20)), math.e), says="(a) ½. (b) 1/6. (c) 1/n!. (d) e.")

    face = [[7, 8, 7, 9, 8, 7], [2, 1, 3, 2, 1, 2], [8, 9, 8, 7, 9, 8]]
    I = [[sum(sum(row[: c + 1]) for row in face[: r + 1]) for c in range(6)] for r in range(3)]
    a("paper", I == [[7, 15, 22, 31, 39, 46], [9, 18, 28, 39, 48, 57], [17, 35, 53, 71, 89, 106]] and I[1][4] - I[0][4] - I[1][0] + I[0][0] == 7 and I[2][4] - I[1][4] - I[2][0] + I[1][0] == 33, says="The feature is 33 − 7 = 26.")
    places = lambda k: sum(25 - k * w for w in range(1, 24 // k + 1))
    two, three, four = places(2) * places(1), places(3) * places(1), places(2) ** 2
    a("paper count", (places(2), places(1), two, three, four) == (144, 300, 43200, 27600, 20736) and 2 * two + 2 * three + four == 162336, says="The sum is 162,336.")
    a("paper variance", 2**2 - (1 + 9) / 2 == -1, says="So σ² would be −1.")


# ----- 13.12 changing variables -----


def _factor(go, u, v, h=1e-5):
    """The Jacobian determinant of a map (u, v) to (x, y) by small steps."""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = go(u + h, v), go(u - h, v), go(u, v + h), go(u, v - h)
    return ((x1 - x2) * (y3 - y4) - (x3 - x4) * (y1 - y2)) / (4 * h * h)


def _box(f, go, us, vs, n=200):
    """Add f over the image of a box, with the size of the measured factor."""
    du, dv = (us[1] - us[0]) / n, (vs[1] - vs[0]) / n
    total = 0.0
    for i in range(n):
        for j in range(n):
            u, v = us[0] + (i + 0.5) * du, vs[0] + (j + 0.5) * dv
            total += f(*go(u, v)) * abs(_factor(go, u, v))
    return total * du * dv


def _sum(f, a, b, n=20000):
    """The middle rule for one letter."""
    h = (b - a) / n
    return h * math.fsum(f(a + (i + 0.5) * h) for i in range(n))


def _polar(r, t):
    return r * math.cos(t), r * math.sin(t)


@page(S + "changing-variables/")
def _(a):
    pi, turn = math.pi, (0, 2 * math.pi)
    one = lambda x, y: 1
    ash = lambda r, t: 20 * math.exp(-r / 5) * (1 + 0.8 * math.cos(t))
    a("ash", _all([(ash(5, 0), "13"), (ash(5, pi), "1.5")]), says="Five kilometres to the east lie 13 cm, five kilometres to the west 1.5 cm.")
    whole = _box(lambda x, y: ash(math.hypot(x, y), math.atan2(y, x)), _polar, (0, 80), turn, 400)
    a("step 1", close(whole, 1000 * pi, rel=1e-3) and rounds_to(1000 * pi, "3142") and close(20 * _sum(lambda r: math.exp(-r / 5), 0, 200) * 2 * pi, 628, rel=1e-3), says="So about 31 million cubic metres of ash have come down.")
    a("step 2", close(_box(lambda x, y: 4 - x * x - y * y, _polar, (0, 2), turn), 8 * pi, rel=1e-3), says="In x and y you would need limits with √(4 − x²) and a page of roots.")
    a("step 2 table", close(_twice(lambda t, r: r, -pi / 2, pi / 2, _const(0), lambda t: 2 * 3 * math.cos(t)), 9 * pi, rel=1e-4), says="The ray in the direction θ leaves this disc at r = 2a cos θ.")
    tip = lambda u, v: ((u + v) / 2, (u - v) / 2)
    a("step 4", close(_box(lambda x, y: (x + y) ** 2, tip, (-1, 1), (-1, 1)), 2 / 3, rel=1e-3) and close(_box(one, tip, (-1, 1), (-1, 1)), 2) and close(_factor(lambda x, y: (x + y, x - y), 0.3, 0.2), -2, rel=1e-6), says="and a square with the diagonal 2 has the area 2. ✓")
    ball = lambda r, p, t: (r * math.sin(p) * math.cos(t), r * math.sin(p) * math.sin(t), r * math.cos(p))
    spot = (1.7, 0.8, 2.1)
    h = 1e-5
    cols = []
    for k in range(3):
        up, down = list(spot), list(spot)
        up[k] += h
        down[k] -= h
        cols.append([(p - q) / (2 * h) for p, q in zip(ball(*up), ball(*down))])
    a("step 5", close(abs(_det(_flip(cols))), 1.7**2 * math.sin(0.8), rel=1e-6) and all(abs(_dot(cols[i], cols[j])) < 1e-6 for i, j in ((0, 1), (0, 2), (1, 2))) and close(_len(cols[2]), 1.7 * math.sin(0.8), rel=1e-6), says="So the small box has the volume")
    a("proof cell", close((2.1**2 - 2**2) / 2 * 0.1, 2.05 * 0.1 * 0.1), says="So the exact factor is the *middle* radius.")

    lux = lambda x, y: 80 / (x * x + y * y + 0.64) ** 1.5
    lit = _box(lux, _polar, (0, 0.6), turn)
    a("ex1", close(lit, 40 * pi, rel=1e-4) and _all([(lux(0, 0), "156"), (lux(0.6, 0), "80"), (40 * pi, "126"), (lit / (pi * 0.36), "111"), (pi * 0.36, "1.13")]) and close(lit / (400 * pi), (1 - 0.8) / 2, rel=1e-4), says="So one tenth of the light reaches the table.")
    a("ex2 a", close(_box(lambda x, y: x * y, _polar, (0, 2), (0, pi / 2)), 2, rel=1e-3) and rounds_to(2 / pi, "0.64"), says="Check with the average: 2/π = 0.64 for xy.")
    oval = lambda r, t: (3 * r * math.cos(t), 2 * r * math.sin(t))
    a("ex2 b", close(_box(one, oval, (0, 1), turn), 6 * pi, rel=1e-4) and close(_box(lambda x, y: x * x, oval, (0, 1), turn) / (6 * pi), 2.25, rel=1e-3), says="So the average of x² is 9 · ¼ = 2.25.")
    curved = lambda u, v: (math.sqrt(u / v), math.sqrt(u * v))
    a("ex2 c", close(_box(one, curved, (1, 3), (1, 4)), math.log(4), rel=1e-4) and rounds_to(math.log(4), "1.39") and close(_factor(curved, 2, 3), 1 / 6, rel=1e-5), says="So dx dy = du dv/(2v), and the area is")
    a("ex2 d", close(3 * _sum(lambda s: s**3, 0, 1), 0.75, rel=1e-6) and close(2 * _sum(lambda s: s * s, 0, 1), 2 / 3, rel=1e-6), says="Three quarters, not one half. In a disc it is ⅔R, on a line ½R.")
    c20 = math.cos(math.radians(20))
    a("ex2 e", _all([(1000 / 3 * (1 - c20) * 2 * pi, "126"), (1 - c20, "0.0603"), (10 * math.tan(math.radians(20)), "3.64"), (10 / c20, "10.6"), (pi * 3.64**2 * 10 / 3, "139")]), says="About 126 cubic centimetres.")
    rnd = random.Random(4)
    seeds = [rnd.random() for _ in range(40000)]
    a("ex3", abs(sum(u < 0.5 for u in seeds) / 4e4 - 0.5) < 0.01 and abs(sum(math.sqrt(u) < 0.5 for u in seeds) / 4e4 - 0.25) < 0.01 and rounds_to(400 * math.sqrt(0.5), "283"), says="Half of them now lie inside 400 · √½ = 283 m.")

    ring = pi * (2.1**2 - 2**2)
    a(1, close(0.5 * (2.1**2 - 4) * 0.1, 0.0205) and rounds_to(ring, "1.288") and rounds_to(62.83 * 0.0205, "1.288") and rounds_to(2 * pi / 0.1, "62.8") and close(math.cos(pi / 3), 0.5), says="(a) 0.0200 against 0.0205. (b) 1 to 5, and 1 to 25. (c) Half as large.")
    a(2, close(_box(lambda x, y: x * x + y * y, _polar, (0, 2), turn), 8 * pi, rel=1e-3) and close(_box(math.hypot, _polar, (0, 1), (0, pi / 2)), pi / 6, rel=1e-3) and close(_box(lambda x, y: y, _polar, (1, 2), (0, pi)), 14 / 3, rel=1e-3) and close(_twice(lambda t, r: r, -pi / 2, pi / 2, _const(0), lambda t: 2 * math.cos(t)), pi, rel=1e-4), says="(a) 8π. (b) π/6. (c) 14/3. (d) π.")
    u, v = 0.7, 1.3
    maps = ((lambda u, v: (3 * u, 2 * v), 6), (lambda u, v: (u + v, u - v), 2), (lambda u, v: (u / v, u * v), 2 * u / v), (lambda u, v: (math.exp(u) * math.cos(v), math.exp(u) * math.sin(v)), math.exp(2 * u)), (lambda x, y: (x * x - y * y, 2 * x * y), 4 * (u * u + v * v)))
    a(3, all(close(abs(_factor(go, u, v)), want, rel=1e-5) for go, want in maps), says="(a) 6. (b) 2. (c) 2u/v. (d) $$e^{2u}$$.")
    a(4, close(_factor(lambda u, v: (u + v * v, v), 0.4, 0.8), 1, rel=1e-6) and close(_box(one, lambda u, v: (u + v * v, v), (0, 1), (0, 1)), 1, rel=1e-6) and close(_box(lambda x, y: x + 1, lambda v, u: (u, v), (0, 2), (0, 1)), _box(lambda x, y: x + 1, lambda u, v: (u, v), (0, 1), (0, 2)), rel=1e-6), says="(a) False. (b) True. (c) False. (d) True. (e) False.")
    a(5, close(2 * pi * _sum(lambda r: 6 * (1 - r / 2) * r, 0, 2), pi * 4 * 6 / 3, rel=1e-5) and close(2 * pi * _sum(lambda r: (8 - 2 * r * r) * r, 0, 2), 16 * pi, rel=1e-5) and close(_sum(lambda s: s**3, 0, 1) * _sum(lambda p: math.cos(p) * math.sin(p), 0, pi / 2) * 2 * pi / (2 * pi / 3), 3 / 8, rel=1e-5), says="(a) πR²h/3. (b) 16π. (c) ⅜R.")
    cups, at = (8, 7, 6, 4, 2), (1, 3, 5, 7, 9)
    fair = _dot(cups, at) / sum(at)
    a(6, close(sum(cups) / 5, 5.4) and close(fair, 4.2) and all(close(pi * ((r + 1) ** 2 - (r - 1) ** 2), 4 * pi * r) for r in at) and _all([(fair * 100 * pi, "1319"), (5.4 * 100 * pi, "1696")] + [(4 / 3 * c, w) for c, w in zip(cups, ("10.7", "9.3", "8", "5.3", "2.7"))]), says="(a) 4.2 mm and not 5.4. (b) 1,319 litres. (c) 4/3 of each value.")
    m = math.log(0.5) / math.log(math.cos(pi / 6))
    beam = lambda q: 2 * pi * _sum(lambda p: math.cos(p) ** q * math.sin(p), 0, pi / 2)
    a(7, close(beam(1), pi, rel=1e-5) and close(beam(m), 2 * pi / (m + 1), rel=1e-4) and _all([(60 / pi, "19.1"), (m, "4.82"), (60 / beam(m), "55.6")]), says="(a) 19.1 cd. (b) m = 4.82, 55.6 cd.")
    dense = lambda s: 13 - 10 * s
    mean = _sum(lambda s: dense(s) * 3 * s * s, 0, 1)
    turnable = 2 / 3 * _sum(lambda s: dense(s) * 3 * s**4, 0, 1) / mean
    a(8, close(mean, 5.5, rel=1e-6) and rounds_to(turnable, "0.339") and close(_sum(lambda p: math.sin(p) ** 3, 0, pi), 4 / 3, rel=1e-6) and close(1 - 0.5**3, 7 / 8), says="(c) 0.339. The real Earth has more mass near the centre.")
    lift = lambda w: w * w * 0.01 / (4 * 9.81)
    most = math.sqrt(0.03 * 4 * 9.81 / 0.01)
    a(9, _all([(4 * pi, "12.57"), (100 * lift(4 * pi), "4.0"), (12 + 100 * lift(4 * pi), "16.0"), (most, "10.8"), (most / (2 * pi), "1.7"), (2 * lift(4 * pi), "0.0805"), (16 * pi * pi, "157.9")]) and close(2 * pi * _sum(lambda r: (0.12 - lift(9) + 81 / 19.62 * r * r) * r, 0, 0.1), pi * 0.01 * 0.12, rel=1e-6), says="(b) Yes, the edge would be at 16.0 cm. (c) At most 1.7 turns a second.")
    warm, cuts = (-25, 8, 25, 26, 9, -12), [math.sin(math.radians(b)) for b in range(-90, 91, 30)]
    shares = [(q - p) / 2 for p, q in zip(cuts, cuts[1:])]
    a(10, _all([(sum(warm) / 6, "5.2"), (_dot(warm, shares), "13.4"), (100 * shares[0], "6.7"), (100 * shares[1], "18.3"), (100 * shares[2], "25"), (_dot(warm, shares) - sum(warm) / 6, "8.2"), (0.067 * -37, "-2.48"), (0.183 * 17, "3.11")]), says="(c) 13.4 °C, the program is 8.2 degrees too low.")
    s60 = math.sin(pi / 3)
    belt = 2 * pi * _sum(math.sin, math.acos(0.7), math.acos(0.2))
    a(11, close(belt, 2 * pi * 0.5, rel=1e-6) and _all([(100 / 6, "16.7"), (50 * (1 - s60), "6.7")]) and close(math.acos(1 - 2 * 0.5), pi / 2), says="(c) 16.7 instead of 6.7 per cent.")
    bent = lambda u, v: (math.sin(u) / math.cos(v), math.sin(v) / math.cos(u))
    x, y = bent(0.5, 0.9)
    odd = math.fsum(1 / (2 * k + 1) ** 2 for k in range(200000))
    a(12, close(_factor(bent, 0.5, 0.9), 1 - x * x * y * y, rel=1e-6) and 0 < x < 1 and 0 < y < 1 and close(math.sin(0.5) ** 2, x * x * (1 - y * y) / (1 - x * x * y * y)) and close(odd, pi * pi / 8, rel=1e-5) and _all([(sum(1 / k**2 for k in (1, 3, 5, 7, 9)), "1.184"), (pi * pi / 8, "1.234")]), says="(a) The sum of 1/(2k + 1)². (c) W = π²/8. (d) π²/6.")
    V = {1: 2, 2: pi}
    for n in range(3, 11):
        V[n] = 2 * pi / n * V[n - 2]
    peel = lambda n: 100 * (1 - 0.9**n)
    a(13, close(V[3], 4 * pi / 3) and close(V[10], pi**5 / 120) and close(V[8], pi**4 / 24) and _all([(V[4], "4.93"), (V[6], "5.17"), (V[10], "2.55"), (100 * V[2] / 4, "79"), (100 * V[3] / 8, "52"), (100 * V[10] / 1024, "0.25"), (peel(2), "19"), (peel(3), "27"), (peel(10), "65"), (peel(100), "99.997")]), says="(b) 4.93, 5.17 and 2.55. (c) 79, 52 and 0.25 per cent. (d) 19, 27, 65 and 99.997 per cent.")

    layer = lambda p, q: (p, q * math.exp(p / 2) + 1 - p * p)
    y1, y2 = layer(2, 1)
    cloud = math.exp(-(y1 * y1 + y2 * y2) / 2) / (2 * pi)
    a("paper", _all([(y2, "-0.282"), (cloud, "0.0207"), (cloud * math.e, "0.0563"), (y2 * y2, "0.079"), (1 / (2 * pi), "0.1592")]) and close(_factor(layer, 2, 1), math.e, rel=1e-6) and close((y2 + 3) / math.e, 1), says="Times the factor 2.718: 0.0563.")
    a("paper cost", 3 * 32 * 32 == 3072 and 9e9 < 3072**3 / 3 < 1e10, says="takes about 3,072³/3 multiplications")
    A, B = [[1, 0], [1, 1]], [[1, 1], [0, 1]]
    a("paper order", _times(B, A) == ((2, 1), (1, 1)) and _times(A, B) == ((1, 1), (1, 2)) and close(_det(_times(A, B)), 1) and close(_det(_times(B, A)), 1), says="*Whoever copies formula (10) for another purpose gets a wrong table.*")


# ----- 13.13 the gaussian integral -----


def _left(z):
    """The share of a bell to the left of z."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


@page(S + "the-gaussian-integral/")
def _(a):
    pi, root = math.pi, math.sqrt(math.pi)
    line = lambda f, reach=12.0: _sum(f, -reach, reach)
    half = lambda f, reach=12.0: _sum(f, 0, reach)
    bell = lambda x, m, s: math.exp(-(((x - m) / s) ** 2) / 2) / (s * math.sqrt(2 * pi))
    a("problem", close(half(lambda r: math.exp(-r * r) * 2 * pi * r), pi, rel=1e-6) and close(line(lambda x: math.exp(-x * x)), root, rel=1e-9) and rounds_to(root, "1.7725"), says="And √π = 1.7725. ✓ This is the **Gaussian integral**.")
    a("step 2", close(line(lambda x: bell(x, 1, 0.7)), 1, rel=1e-9) and _all([(math.sqrt(2 * pi), "2.5066"), (1 / math.sqrt(2 * pi), "0.3989"), (bell(0, 0, 0.1), "3.99")]), says="For σ = 0.1 the top is at 3.99. Only areas are shares.")
    a("step 3", close(line(lambda z: z * z * bell(z, 0, 1)), 1, rel=1e-9) and close(_slope(lambda z: _slope(lambda w: math.exp(-w * w / 2), z, h=1e-4), 1.0, h=1e-3), 0, abs_=1e-4), says="It is 0 at z = ±1. So the curve changes its bend one σ away from the middle.")
    table = {0: "0.5000", 0.5: "0.6915", 1: "0.8413", 1.28: "0.8997", 1.5: "0.9332", 1.64: "0.9495", 2: "0.9772", 2.05: "0.9798", 2.5: "0.9938", 3: "0.9987"}
    a("step 4", _all([(_left(z), w) for z, w in table.items()] + [(1 - _left(1), "0.1587")] + [(100 * (2 * _left(k) - 1), w) for k, w in ((1, "68"), (2, "95"), (3, "99.7"))]), says="- within three σ: 99.7 per cent")
    both = lambda s, p, q: line(lambda x: bell(x, 0, p) * bell(s - x, 0, q), 30)
    a("step 5", all(close(both(s, 3, 4), bell(s, 0, 5), rel=1e-6) for s in (0, 2.5, 8)) and close(both(1.5, 1, 1), bell(1.5, 0, math.sqrt(2)), rel=1e-8) and rounds_to(math.sqrt(10), "3.16"), says="With 3 and 4 minutes you get 5 minutes and not 7.")
    low, high = math.sqrt(pi * (1 - math.exp(-9))), math.sqrt(pi * (1 - math.exp(-18)))
    a("proof edge", low < root * math.erf(3) < high < root and _all([(low, "1.77234"), (high, "1.77245")]), says="*Three units are nearly the whole line.*")
    a("proof letter", close(line(lambda x: x * x * math.exp(-1.7 * x * x)), root / (2 * 1.7**1.5), rel=1e-8) and close(line(lambda x: math.exp(-1.7 * x * x)), math.sqrt(pi / 1.7), rel=1e-8), says="*One formula with a letter in it is a whole family, and its derivatives are free.*")

    walk = math.hypot(3, 1.5)
    a("ex1", _all([(4 / 3, "1.33"), (_left(4 / 3), "0.9088"), (1 - _left(4 / 3), "0.0912"), (1 + 2.05 * 3, "7.2"), (4.15 + 3 + 3, "10.2"), (walk, "3.35"), (4 / walk, "1.19"), (100 * (1 - _left(4 / walk)), "11.7"), (1e5 * (1 - _left(4)), "3")]), says="*You miss it on 9 days out of 100.*")
    a("ex2 a", rounds_to(math.sqrt(pi / 3), "1.02"), says="a = 3, so √(π/3) = 1.02.")
    a("ex2 b", _all([(math.sqrt(50 * pi), "12.53"), (math.sqrt(50 * pi) / 2, "6.27")]) and close(half(lambda x: math.exp(-x * x / 50), 60), math.sqrt(50 * pi) / 2, rel=1e-6), says="Half of it is 6.27.")
    a("ex2 c", close(line(lambda x: math.exp(-x * x + 4 * x)), math.exp(4) * root, rel=1e-8) and _all([(math.exp(4), "54.60"), (math.exp(4) * root, "96.8")]), says=r"$$e^4\sqrt\pi$$ = 54.60 · 1.7725 = 96.8.")
    a("ex2 d", close(math.gamma(0.5), root) and close(math.gamma(1.5), root / 2) and rounds_to(root / 2, "0.886"), says="*That is why the circle turned up in ½!.*")
    tilt = lambda x, y: math.exp(-(x * x + x * y + y * y))
    a("ex2 e", close(_box(tilt, lambda u, v: (u, v), (-7, 7), (-7, 7)), 2 * pi / math.sqrt(3), rel=1e-6) and rounds_to(2 * pi / math.sqrt(3), "3.63"), says="A little more than π. ✓")
    true = root / 2 * math.erf(1)
    a("ex3", _all([(pi / 4 * (1 - math.exp(-1)), "0.4965"), (math.sqrt(0.4965), "0.7046"), (pi / 4 * (1 - math.exp(-4 / pi)), "0.5655"), (true, "0.7468"), ((1 + 4 * math.exp(-0.25) + math.exp(-1)) / 6, "0.7472"), (4 * 0.7788, "3.1152"), (2 / root, "1.128"), (100 * (0.7521 / true - 1), "0.7")]) and 0.7046 < true < math.sqrt(pi / 4 * (1 - math.exp(-4 / pi))) < 0.7521, says="So 0.7046 < I < 0.7521")

    a(1, _all([(math.sqrt(pi / 5), "0.793"), (math.sqrt(9 * pi), "5.317"), (math.sqrt(9 * pi) / 2, "2.66"), (root, "1.77")]) and close(line(lambda x: x * math.exp(-x * x)), 0, abs_=1e-9) and close(half(lambda x: x * math.exp(-x * x)), 0.5, rel=1e-6), says="(a) 0.793. (b) 2.66. (c) 1.77. (d) 0. (e) ½.")
    a(2, _all([(bell(20, 20, 4), "0.0997"), (bell(28, 20, 4), "0.0135"), (1 / math.sqrt(2 * pi) / 2, "0.199"), (12 * 3 * 2.5066, "90.2"), (math.sqrt(2 * math.log(2)), "1.177"), (2 * math.sqrt(2 * math.log(2)), "2.355")]), says="(a) 0.0997 and 0.0135. (b) 0.199. (c) 90.2. (d) 2.355 σ.")
    a(3, _all([(100 * _left(1.5), "93.3"), (100 * (_left(2) - _left(-1)), "81.9"), (100 * _left(-0.5), "30.9"), (200 * (1 - _left(2.5)), "1.24"), (400 * _left(-1.5), "27")]) and abs(_left(1.64) - 0.95) < 1e-3 and abs(_left(1.28) - 0.9) < 1e-3, says="(c) 1.64, and ±1.28. (d) About 27.")
    a(4, bell(0, 0, 0.1) > 1 and rounds_to((root / 2) ** 2, "0.785") and math.hypot(3, 4) == 5 and close(bell(0, 0, 2), bell(0, 0, 1) / 2), says="(a) True. (b) False. (c) False. (d) True. (e) True. (f) False.")
    a(5, close(line(lambda x: math.exp(2 * x - x * x)), math.e * root, rel=1e-8) and close(line(lambda x: math.exp(-2 * x * x - 8 * x)), math.exp(8) * math.sqrt(pi / 2), rel=1e-8) and close(line(lambda x: math.exp(-((x - 1) ** 2) - (x - 3) ** 2)), math.exp(-2) * math.sqrt(pi / 2), rel=1e-8) and _all([(math.e * root, "4.82"), (math.exp(8) * math.sqrt(pi / 2), "3736"), (math.exp(-2) * math.sqrt(pi / 2), "0.170")]), says="(a) 4.82. (b) 3736. (c) At 2, narrower by √2, area 0.170.")
    a(6, _all([(1 / (18 * pi), "0.0177"), (0.3989 / 3, "0.133"), (3 * math.sqrt(2 * pi), "7.52")]) and 41 * 41 == 1681 and 41 + 41 == 82 and 20 < 1681 / 82 < 21, says="(a) 0.0177, with 0.133 the picture is 7.5 times too bright.")
    hill = lambda x, y: math.exp(-(x * x + y * y) / 32) / (32 * pi)
    a(7, close(_box(hill, _polar, (0, 6), (0, 2 * pi)), 1 - math.exp(-1.125), rel=1e-4) and _all([(100 * (1 - math.exp(-1.125)), "67.5"), (4 * math.sqrt(2 * math.log(2)), "4.7"), (4 * math.sqrt(2 * math.log(20)), "9.8"), (math.sqrt(2 * math.log(20)), "2.448"), (100 * (2 * _left(1.5) - 1), "87"), (100 * (2 * _left(1.5) - 1) ** 2, "75")]), says="(b) 67.5 per cent. (c) 4.7 m and 9.8 m.")
    salt = lambda x, t: 2000 * bell(x, 0, math.sqrt(0.1 * t))
    peak = salt(100, 1e5)
    a(8, max(salt(100, 1e5 * k / 50) for k in range(1, 400)) <= peak * (1 + 1e-12) and _all([(peak, "4.8"), (1e5 / 3600, "28"), (salt(50, 25000), "9.7"), (salt(97, 97**2 / 0.1), "5.0"), (math.exp(-0.5), "0.6065")]) and 1.05 * peak > 5 > peak, says="(b) After 28 hours, 4.8 g per m³. (c) Earlier, but not worse. (d) Yes, just.")
    jam = lambda p, q, gap=2: 100 * _left(-gap / math.hypot(p, q))
    a(9, _all([(jam(0.8, 0.6), "2.3"), (jam(0.4, 0.6), "0.28"), (jam(0.8, 0.3), "0.96"), (jam(0.8, 0.6, 2.3), "1.1"), (math.hypot(0.4, 0.6), "0.721"), (math.hypot(0.8, 0.3), "0.854"), (2 / math.hypot(0.4, 0.6), "2.77"), (2 / math.hypot(0.8, 0.3), "2.34")]), says="(a) 2.3 per cent. (b) The machine for the drawers. (c) About 1.1 per cent, with more play.")
    r = math.sqrt(-2 * math.log(0.1))
    x, y = _polar(r, 0.4 * pi)
    a(10, _all([(r, "2.146"), (x, "0.663"), (y, "2.041"), (40 + 5 * x, "43.3"), (40 + 5 * y, "50.2"), (math.sqrt(64 * math.log(2)), "6.66"), (2 * math.log(10), "4.605")]) and 4e9 < 2**32 < 4.5e9, says="(c) 0.663 and 2.041, then 43.3 and 50.2. (d) ln 0, and the largest r is 6.66.")
    a(11, close(line(lambda z: z**4 * bell(z, 0, 1)), 3, rel=1e-8) and close(line(lambda z: math.exp(0.6 * z) * bell(z, 0, 1)), math.exp(0.18), rel=1e-8) and rounds_to(0.5**-2.5, "5.657") and abs(30000 * math.exp(0.18) - 35900) < 50 and rounds_to(100 * _left(0.3), "62"), says="(a) 3. (c) 30,000 and about 35,900. (d) About 62 per cent.")
    form = lambda x, y: math.exp(-(2 * x * x + 2 * x * y + 3 * y * y) / 2)
    a(12, close(_box(form, lambda u, v: (u, v), (-9, 9), (-9, 9)), 2 * pi / math.sqrt(5), rel=1e-6) and rounds_to(2 * pi / math.sqrt(5), "2.81"), says="(b) 2.81. (c) Infinite. (d) From the constant that makes the volume 1.")
    V = lambda n: pi ** (n / 2) / math.gamma(n / 2 + 1)
    a(13, close(V(3), 4 * pi / 3) and close(V(10), pi**5 / 120) and _all([(V(5), "5.26"), (V(20), "0.026"), (math.gamma(3.5), "3.323"), (pi**2.5, "17.493"), (math.sqrt(99), "9.95")]), says=r"(a) $$\pi^{n/2}$$. (c) 5.26 and 0.026. (d) At about 10.")

    al = 417
    speed = lambda v: 4 / (al**3 * root) * v * v * math.exp(-v * v / al**2)
    a("paper mean", close(half(speed, 6000), 1, rel=1e-8) and close(half(lambda v: v * speed(v), 6000), 2 * al / root, rel=1e-8) and close(half(lambda v: v * v * speed(v), 6000), 1.5 * al**2, rel=1e-8) and _all([(2 * al / root, "471"), (4 / pi, "1.27"), (100 * _sum(speed, 1000, 6000), "0.9"), (math.sqrt(2 * 8.314 * 293.15 / 0.028), "417")]), says="The mean is 2 · 417/1.7725 = 471 m/s, faster than sound.")
    fast = lambda molar: math.sqrt(2 * 8.314 * 1000 / molar)
    a("paper escape", _all([(fast(0.028), "771"), ((11200 / fast(0.028)) ** 2, "211"), ((11200 / fast(0.002016)) ** 2, "15.2")]) and abs(fast(0.002016) - 2870) < 5 and 3.8e6 < math.exp(15.2) < 4.2e6, says="one part in four million.")
    k = math.sqrt(287.055 * 288.706) / 0.3048
    a("paper count", _all([(2 * 930 * math.sqrt(2 / pi), "1484"), (math.sqrt(2 / pi), "0.7979"), (k, "944"), (2 * k * math.sqrt(2 / pi), "1507"), (1505 * 0.3048, "459")]), says="The two numbers do not belong together.")


# ----- Stage 13 mixed practice -----


@page(S + "mixed-practice/")
def _(a):
    turn = math.radians
    # 1 seven quick questions
    pass1 = lambda x, y: 2 * x * x - 3 * x * y + y * y / 2
    a(1, close(math.hypot(0.05, -0.12), 0.13) and close(0.05 * 12 - 0.12 * 5, 0, abs_=1e-12) and 4 * 1 - 9 == -5 and _same(_bend(pass1, (0, 0)), ((4, -3), (-3, 1)), 1e-3) and pass1(1, 1) == -0.5 and close(_sum(lambda r: math.exp(-r * r / 8) * 2 * math.pi * r, 0, 40), 8 * math.pi, rel=1e-6), says="(a) 13 per cent, level along (12, 5). (b) No, a pass. (c) y from 0 to 1, x from 0 to √y. (d) No to the first, some of the second. (e) Never lower, possibly equal. (f) 1/3. (g) 8π.")
    # 2 two hoses
    both = lambda x, y: x * y / (x + y)
    dx, dy = _grad(both, (6, 3))
    a(2, both(6, 3) == 2 and close(dx, 1 / 9, rel=1e-6) and close(dy, 4 / 9, rel=1e-6) and _all([(both(5.5, 3), "1.941"), (both(6, 2.5), "1.765"), (60 * (2 - both(5.5, 3)), "3.5"), (60 * (2 - both(6, 2.5)), "14"), (both(5, 3), "1.875")]) and close(6 * dx + 3 * dy, 2, rel=1e-6) and close(3 / 1.2, 2.5), says="(a) xy/(x + y), 2 hours. (b) The thick one: 14 minutes against 3.5. (c) The thick one. (d) If somebody has to wait. (e) Both 1 per cent slower, the whole 1 per cent slower.")
    # 3 tilted glass
    water = _twice(lambda th, r: 14 / 3 * r * math.cos(th) * r, -math.pi / 2, math.pi / 2, lambda th: 0, lambda th: 3)
    cuts = _sum(lambda y: 14 / 6 * (9 - y * y), -3, 3)
    a(3, close(water, 84, rel=1e-4) and close(cuts, 84, rel=1e-6) and _all([(math.pi * 9 * 14, "396"), (100 * 84 / (math.pi * 126), "21")]), says="(b) Half a disc, depth hx/r. (c) ⅔r²h = 84 cm³, 21 per cent. (d) The cuts are triangles. (e) Until it just covers the whole bottom.")
    # 4 heat pump
    bill = lambda out, room=20: 0.2 * (room - out) / (4 + 0.1 * out)
    a(4, bill(0) == 1 and close(bill(-10), 2) and close(_rate(lambda t: bill(t), 0), -0.075, rel=1e-6) and close(bill(0) - bill(0, 19), 0.05) and rounds_to((bill(-10) - bill(-10, 19)) / 2 * 100, "3.3") and close(bill(10), 0.4) and close((bill(-10) + bill(10)) / 2, 1.2) and all(close(bill(t), (40 - 2 * t) / (40 + t)) for t in (-7, 3, 12)), says="(a) 1 and 2 kW. (b) 75 W: 50 from the need, 25 from the yield. (c) Need times 1.5, yield times 0.75. (d) 5 per cent at 0, 3.3 per cent at −10. (e) No, 20 per cent more.")
    # 5 school
    ways = lambda x, y, n=60: n * math.hypot(x, y) + 30 * math.hypot(x - 8, y) + 40 * math.hypot(x, y - 6)
    ring = [(0.01 * math.cos(turn(g)), 0.01 * math.sin(turn(g))) for g in range(360)]
    a(5, ways(0, 0) == 480 and rounds_to(ways(240 / 130, 240 / 130), "531") and rounds_to(240 / 130, "1.85") and rounds_to(ways(0.1, 0), "483.03") and all(ways(*p) >= 480 + 0.0999 for p in ring) and min(ways(p[0], p[1], 49) for p in ring) < 480 <= min(ways(p[0], p[1], 50) for p in ring) and all(ways(x / 4, y / 4) >= 480 for x in range(-8, 41) for y in range(-8, 33)) and math.hypot(4, 3) == math.hypot(4, -3) == 5, says="(b) 531 against 480 km. (c) 60 is more than the pull of 50. (d) From 49 on. (e) For the sum of the squares; for the longest way.")
    # 6 valley
    a(6, close(0.8 * 3, 0.6 * 4) and close(0.8 * 3 / 5, 0.48) and close(0.8 * 0.6, 0.6 * 0.8) and close(1 / 0.64 + 1 / 0.36, 1 / 0.48**2) and _all([(1 / 0.64 + 1 / 0.36, "4.3403")]) and 0.48 < 0.5 < 0.6, says="(a) Along (3, 4). (b) 0.48. (d) No, not in the valley. (e) The valley is always flatter than both roofs.")
    # 7 blue circle
    within = lambda r, s: 1 - math.exp(-r * r / (2 * s * s))
    s = 15 / math.sqrt(-2 * math.log(0.32))
    hill = [r / 100 for r in range(1, 4000)]
    a(7, _all([(s, "9.9"), (s * math.sqrt(-2 * math.log(0.05)), "24.3"), (100 * within(30, s), "99"), (100 * within(1, 1), "39"), (within(15, 9.94), "0.680")]) and close(within(30, s), 1 - 0.32**4) and close(max(hill, key=lambda r: r * math.exp(-r * r / (2 * s * s))), s, rel=1e-2) and close(_sum(lambda r: r / s / s * math.exp(-r * r / 2 / s / s), 0, 15), 0.68, rel=1e-6), says="(b) 9.9 m; that rule is for one direction. (c) 24.3 m; 99 per cent. (d) At the point; at the distance σ, about 10 m. (e) No, since the errors hang together.")
    # 8 parcel
    box = lambda x, z: x * ((300 - 4 * z) / 2 - x) * z
    a(8, box(50, 25) == 62500 == max(box(x, z) for x in range(1, 150) for z in range(1, 75)) and 50 * 50 / 4 == 625 and round(4 * (310 / 12) ** 3) == 68961 and box(55, 20) == 60500 == max(box(x, 20) for x in range(1, 110)) and 55 * 20 / 2 == 550 and 55 * 55 - 4 * 550 == 825 and 54 * 54 * 21 == 61236, says="(a) 50 by 50 by 25 cm, 62.5 litres. (b) 625 cm³; 6.25 against 6.46 litres. (c) 55 by 55 by 20; 550 and 825 cm³. (d) 0. (e) The empty boxes.")
    # 9 breathing
    air = lambda n, v, d=0.15: n * (v - d)
    a(9, close(air(12, 0.5), 4.2) and _near(list(_grad(air, (12, 0.5))), [0.35, 12], 1e-6) and close(air(13.2, 0.5) - 4.2, 0.42) and close(air(12, 0.55) - 4.2, 0.6) and close(air(24, 0.25), 2.4) and close(air(12, 0.5, 0.35), 1.8) and close(air(12, 0.7, 0.35), 4.2) and close(air(28, 0.5, 0.35), 4.2), says="(a) 6 and 4.2 L. (b) 0.35 L, 12 and −12 per minute. (c) Deeper: 0.6 against 0.42. (d) 2.4 L for the same 6. (e) 1.8 L; 0.7 L deep or 28 breaths. (f) The work of stretching.")
    # 10 crowd
    crowd = lambda r, b=10: _sum(lambda t: 4 * math.exp(-t / b) * math.pi * t, 0, r)
    a(10, round(0.5 * math.pi * 2500 * 4) == 15708 and round(crowd(400)) == 1257 and round(crowd(10)) == 332 and close(crowd(16.78), crowd(400) / 2, rel=1e-3) and round(4 * math.pi * 81) == 1018 and round(4 * math.pi * 121) == 1521 and max(range(1, 100), key=lambda r: r * math.exp(-r / 10)) == 10, says="(a) Half a disc, all full. (b) 1,257. (c) 332; 17 m. (d) At the stage; at 10 m. (e) About 20 per cent.")
    # 11 biscuit
    mark = lambda s, t: 70 + 10 * s + 11 * t - 2 * s * s - 3 * s * t - 2 * t * t
    root = math.sqrt(0.5)
    a(11, mark(1, 2) == 86 and _flat(mark, (1, 2), 1e-4) and _kind(mark, (1, 2)) == _kind(lambda x, y: -x * x - y * y, (0, 0)) and mark(0, 2.75) == 85.125 and rounds_to(mark(0.4375, 2.75), "85.5") and close(mark(1 + math.sqrt(2) * root, 2 - math.sqrt(2) * root), 85) and rounds_to(math.sqrt(2 / 7), "0.53") and close(mark(1 + math.sqrt(2 / 7) * root, 2 + math.sqrt(2 / 7) * root), 85) and mark(2, 1) == 85 and mark(2, 3) == 79 and mark(0.25, 3) == 85.125 and mark(1, 3) == 84, says="(a) 110 g, 14 min, 86. (b) At s = 0.44, t = 2.75 with 85.5. (c) 1.41 along (1, −1), 0.53 along (1, 1). (d) More sugar with less time forgives, more of both burns. (e) Take less sugar: 85.1 against 84.")
    # 12 masts
    better = lambda x, y, k=1: (x * x + y * y) ** -k - 4 * ((x - 3) ** 2 + y * y) ** -k
    small = [(-1 + 2 * math.cos(turn(g)), 2 * math.sin(turn(g))) for g in range(0, 360, 7)]
    large = [(-3 + math.sqrt(18) * math.cos(turn(g)), math.sqrt(18) * math.sin(turn(g))) for g in range(0, 360, 7)]
    a(12, all(abs(better(*p)) < 1e-9 for p in small) and all(abs(better(*p, 2)) < 1e-9 for p in large) and better(-4, 0) < 0 < better(-4, 0, 2) and better(1, 0.5) < 0 and _all([(1 / 16, "0.063"), (4 / 49, "0.082"), (4 / 4.25, "0.94"), (math.sqrt(18), "4.24")]) and 18 / 4 == 4.5, says="(a) The circle around (−1, 0) with the radius 2, a disc. (b) B. (c) B. (d) The circle around (−3, 0) with the radius 4.24; for the weak mast. (e) The straight line halfway.")
    # 13 dew point
    g = lambda t: 17.62 * t / (243.12 + t)
    dew = lambda t, h: 243.12 * (g(t) + math.log(h)) / (17.62 - g(t) - math.log(h))
    slope = lambda t: 17.62 * 243.12 / (243.12 + t) ** 2
    D = dew(20, 0.5)
    kept = 0.5 * math.exp(g(20) - g(22))
    a(13, _all([(D, "9.26"), (slope(D), "0.0673"), (slope(20), "0.0619"), (0.01 / (0.5 * slope(D)), "0.30"), (slope(20) / slope(D), "0.92"), (math.exp(g(11) - g(20)), "0.562"), (g(11), "0.7627"), (g(20), "1.3393"), (kept, "0.44")]) and close(dew(22, kept), D, rel=1e-9) and close(_rate(lambda h: dew(20, h), 0.5), 1 / (0.5 * slope(D)), rel=1e-5) and close(_rate(lambda t: dew(t, 0.5), 20), slope(20) / slope(D), rel=1e-5), says="(a) 1/(H g′(D)) and g′(T)/g′(D). (b) 0.30 and 0.92 degrees. (c) About 56 per cent. (d) The first is nearer to the truth: with the same water D stays where it is, and only the pane gets warmer.")
    # 14 round park
    gate = _twice(lambda th, r: r * r, -math.pi / 2, math.pi / 2, lambda th: 0, lambda th: 2 * math.cos(th)) / math.pi
    square = lambda c: _twice(lambda th, r: ((r * math.cos(th) - c) ** 2 + (r * math.sin(th)) ** 2) * r, 0, 2 * math.pi, lambda th: 0, lambda th: 1) / math.pi
    a(14, close(gate, 32 / (9 * math.pi), rel=1e-4) and round(300 * gate, -1) == 340 and all(close(square(c), 0.5 + c * c, rel=1e-3) for c in (0, 0.4, 1)) and round(300 * math.sqrt(1.5)) == 367 and 100 * (gate / (2 / 3) - 1) > 69.5, says="(a) 200 m. (b) 340 m. (c) The term with x has the mean 0. (d) The visitors choose their places.")
    # 15 caravan
    tilt = lambda x, y: ((x + y) / 6) ** 2 + ((x - y) / 2) ** 2
    jack = [0.0, 10.0]
    for k in range(10):
        jack[k % 2] = 0.8 * jack[1 - k % 2]
    a(15, all(close(36 * tilt(x, y), 10 * x * x - 16 * x * y + 10 * y * y, abs_=1e-9) for x, y in ((3, 1), (-2, 5), (0, 10))) and min(range(-20, 21), key=lambda x: tilt(x, 10)) == 8 and rounds_to(jack[1], "1.07") and rounds_to(jack[0], "1.34") and tilt(0, 0) == 0 and _axes(((20, -16), (-16, 20))) in ((4, 36), (36, 4)), says="(b) It moves it from 0 to 8. (c) At 0.8 of it; 1.07 and 1.34 cm. (d) Both opposite, then both together. (e) If the jacks stood twice as far apart as they are behind the axle.")
    # 16 oval pond
    pond = lambda shape: 150 * 2.4 * _sum(lambda r: shape(r) * 2 * math.pi * r, 0, 1)
    a(16, close(pond(lambda r: 1 - r * r), 180 * math.pi, rel=1e-6) and round(180 * math.pi) == 565 and rounds_to(2 * 180 * math.pi / 1000, "1.13") and close(pond(lambda r: 1 - r), 120 * math.pi, rel=1e-6) and round(120 * math.pi) == 377 and round(150 * math.pi) == 471 and close(2.4 * 0.75, 1.8) and _factor(lambda u, v: (15 * u, 10 * v), 0.3, 0.2) > 149.9, says="(a) x = 15u, y = 10v, factor 150. (b) 565 m³, 1.13 kg. (c) 1.2 m; no. (d) 377 m³. (e) The depth halfway: 1.8 or 1.2 m.")
    # 17 hiking
    tours, old = ((6, 3), (3, 6)), (12, 10)
    table = _plus(_times(_flip(tours), tours), ((9, 0), (0, 9)))
    more = _apply(_inverse(table), _apply(_flip(tours), (135 - 102, 126 - 96)))
    error = lambda p, q: sum((r[0] * p + r[1] * q - m) ** 2 for r, m in zip(tours, (135, 126))) + 9 * ((p - 12) ** 2 + (q - 10) ** 2)
    a(17, _apply(tours, (16, 13)) == (135, 126) and _apply(tours, old) == (102, 96) and _near(list(map(float, more)), [3.4, 2.9]) and _flat(error, (15.4, 12.9), 1e-3) and round(9 * 15.4 + 4 * 12.9) == 190 and 9 * 12 + 4 * 10 == 148 and close(3.15, 0.9 * 3.5) and close(0.25, 0.5 * 0.5) and close(3.15 - 0.25, 2.9), says="(a) 16 and 13 min. (c) (15.4, 12.9). (d) (16, 13) and (12, 10). (e) 90 per cent of the sum is kept, 50 per cent of the difference.")
    # 18 pizza
    centre = lambda al: 32 / 3 * math.sin(al) / al
    a(18, rounds_to(centre(math.pi / 8), "10.4") and close(_sum(lambda t: 16**3 / 3 * math.cos(t), -math.pi / 8, math.pi / 8) / (128 * math.pi / 4), centre(math.pi / 8), rel=1e-6) and close(centre(math.pi / 2), 4 * 16 / (3 * math.pi)) and rounds_to((256 - 196) / 256, "0.2344") and rounds_to((4096 - 2744) / 4096, "0.3301") and rounds_to(10.39 * 1.3301 / 1.2344, "11.2") and rounds_to(10.39 * 0.3301 / 0.2344, "14.6"), says="(b) (2R/3) sin α/α, here 10.4 cm. (c) ⅔R, 0. (d) 11.2 cm.")
    # 19 tug
    late = lambda p: 12 / p + 12 / math.sqrt((6 - 0.02 * p * p) / 0.16)
    a(19, close(12 * (0.02 * 100 + 0.16 * 25), 72) and close(late(10), 3.6) and all(late(10 + e) > 3.6 for e in (-2, -0.5, -0.1, 0.1, 0.5, 2)) and rounds_to(late(9.5), "3.607") and rounds_to(math.sqrt(72 / 2.16), "5.77") and rounds_to(24 / math.sqrt(72 / 2.16), "4.16") and close(60 / (0.04 * 1000), 1.5) and close(0.02 * 1000, 20) and close(0.16 * 125, 20), says="(a) 10 and 5 km/h. (b) 3.6 against 4.16 hours. (c) 1.5 minutes. (d) 20 litres an hour both times: equal power. (e) If other forces than drag count.")
    # 20 one street
    apart = _twice(lambda x, y: 2 * (x - y), 0, 1.2, lambda x: 0, lambda x: x) / 1.44
    three = [abs(p - q) for p in (0.2, 0.6, 1.0) for q in (0.2, 0.6, 1.0)]
    a(20, close(apart, 0.4, rel=1e-4) and round(1200 * 0.5214) == 626 and round(800 / math.sqrt(2)) == 566 and rounds_to(sum(three) / 9, "0.356") and close(1.2 / 2, 0.6), says="(a) A mean of distances is not a distance of means. (b) L/3 = 400 m. (c) 800 m. (d) 626 m, between 566 and 800. (e) 600 m.")
    # 21 sunlight
    light = _sum(lambda t: 1361 * math.cos(t) * math.sin(t) * 2 * math.pi, 0, math.pi / 2)
    a(21, close(light, 1361 * math.pi, rel=1e-6) and round(1361 / 4) == 340 and close(1 - math.cos(turn(60)), 0.5) and rounds_to((0.7 * 340.25 / 5.67e-8) ** 0.25, "254.6") and rounds_to(0.7 * 340.25 / 5.67e-8 / 1e9, "4.201"), says="(a) 1,361 πR², the shadow. (b) 340 W/m². (c) Half. (d) 255 K. (e) The air holds heat back; how much each part does is not said.")
    # 22 two students
    x, W = (1, 2), ((1, 0), (1, 1))
    wrong = lambda t: tuple(p - q for p, q in zip(_apply(W, x), t))
    E = lambda M: sum((p - q) ** 2 for p, q in zip(_apply(M, x), (0, 2))) / 2
    a(22, wrong((0, 1)) == (1, 2) and _outer((1, 2), x) == _outer(x, (1, 2)) and wrong((0, 2)) == (1, 1) and close((E(((1, 0.01), (1, 1))) - E(((1, -0.01), (1, 1)))) / 0.02, 2) and _same(_mgrad(E, W, 1e-4), _outer((1, 1), x), 1e-6) and not _same(_mgrad(E, W, 1e-4), _outer(x, (1, 1)), 0.5), says="(a) W is square. (b) Both (1, 2; 2, 4), since **e** = **x**. (c) The slope is 2: $$\\mathbf e\\mathbf x^{\\mathsf T}$$. (e) Random and crooked numbers, tables that are not square.")
    # 23 two eyes
    eyes = lambda p, q: (math.atan((p + 3.2) / q), math.atan((p - 3.2) / q))
    s = 40 * 40 + 3.2 * 3.2
    a(23, _same(_table(eyes, (0, 40)), ((40 / s, -3.2 / s), (40 / s, 3.2 / s)), 1e-6) and _all([(s / 6.4 * 1e-3, "0.25"), (200 * 200 / 6.4 * 1e-3, "6"), (100 * 100 / 0.064 * 1e-4, "16"), (0.064 * 1e4, "640")]), says="(a) (1/s)(y, −a; y, a). (b) dy = s/(2a) · (dβ − dα). (c) 0.25 mm, 6 mm, 16 m. (d) 640 m. (e) The distance is lost, unless you move.")
    # 24 potato bin
    cost = lambda side, p: p * side * side + 320 / side
    best = lambda p: cost((160 / p) ** (1 / 3), p)
    a(24, cost(2, 20) == 240 and close(best(20), 240) and cost(2, 22) == 248 and rounds_to(best(22), "247.75") and rounds_to((160 / 22) ** (1 / 3), "1.937") and close(_rate(best, 20), 4, rel=1e-5) and all(best(p) <= 4 * p + 160 + 1e-9 for p in range(1, 60)) and cost(2, 40) == 320 and round(best(40)) == 302, says="(a) x = h = 2 m, 240 euros. (b) 248, 247.75, 25 cents. (c) The road over x, since C has no slope there. (d) The old bin is always allowed. (e) Large changes, edges, a second valley.")


# ----- Stage 13 paper lab -----


@page(S + "paper-lab/")
def _(a):
    exp, ln, sqrt = math.exp, math.log, math.sqrt
    v = lambda x, y: x * x + y - 3
    w = lambda x, y: x + y * y - 5
    u = lambda x, y: v(x, y) ** 2 + w(x, y) ** 2
    G = lambda x, y: (4 * x * v(x, y) + 2 * w(x, y), 2 * v(x, y) + 4 * y * w(x, y))
    # 1 from two equations to a landscape
    X, Y = G(1, 1)
    a(1, _near(list(_grad(u, (1, 1))), [X, Y], 1e-4) and (X, Y) == (-10, -14) and u(1, 1) == 10 and 2**4 - 40 + 2 + 22 == 0 and all(close((5 - y * y) ** 2 + y - 3, y**4 - 10 * y * y + y + 22) for y in (-1.3, 0.4, 2.2)) and close(10 - 0.01 * 296, 7.04) and _all([(u(1.1, 1.14), "7.18"), (10 - 29.6, "-19.6"), (u(2, 2.4), "19.2"), (v(2, 2.4), "3.4"), (w(2, 2.4), "2.76")]), says="(a) y⁴ − 10y² + y + 22 = 0; y = 2, x = 1. (b) X = 4xv + 2w, Y = 2v + 4yw; −1, −3, 10, −10, −14. (c) 7.04 promised, 7.18 true. (d) −19.6 is impossible for a sum of squares; the truth is 19.2. (e) It is the steepest way down, and the change to first order has a sure sign.")
    # 2 another unit
    loud = _grad(lambda x, y: v(x, y) ** 2 + 100 * w(x, y) ** 2, (1, 1))
    a(2, _near(list(loud), [-604, -1202], 1e-2) and _all([(1202 / 604, "1.99"), (14 / 10, "1.4")]), says="(a) The solutions no, the landscape yes. (b) (604, 1,202) against (10, 14). (c) An equation with large numbers makes the gradient almost alone. (d) Divide each equation by its expected error.")
    # 3 dough with rule (5)
    dough = lambda x, y: (2 * x - y) ** 2 + (x + y - 3) ** 2
    x, y, old, seen = 0.0, 0.0, None, []
    for k in range(12):
        p, q = 2 * (2 * (2 * x - y) + x + y - 3), 2 * (x + y - 3 - 2 * x + y)
        best = min((k / 9000 for k in range(1, 9000)), key=lambda t: dough(x - t * p, y - t * q))
        t = (p * p + q * q) / (2 * ((2 * p - q) ** 2 + (p + q) ** 2))
        seen.append((x, y, dough(x, y), t, abs(best - t) < 2e-4 and (old is None or abs(old[0] * p + old[1] * q) < 1e-9)))
        old, (x, y) = (p, q), (x - t * p, y - t * q)
    a(3, all(s[4] for s in seen[:6]) and [k for k, s in enumerate(seen) if max(abs(s[0] - 1), abs(s[1] - 2)) < 0.0005][:1] == [11] and _near([s[2] for s in seen[:4]], [9, 1.8, 0.36, 0.072], 1e-9) and _near([*seen[1][:2], *seen[2][:2], *seen[3][:2]], [1.2, 1.2, 0.8, 1.6, 1.04, 1.84], 1e-9) and close(seen[0][3], 0.2) and close(seen[1][3], 1 / 9) and 5**5 < 4000 < 5**6 and dough(1, 2) == 0, says="(a) 9, −6, −6; Θ = 180θ² − 72θ + 9; θ = 0.2; (1.2, 1.2). (b) θ = 1/9, (0.8, 1.6), u = 0.36. (c) (1.04, 1.84), 0.072; u is divided by 5 each time, right angles. (d) 11. (e) The derivative of Θ is minus the dot product of the two gradients.")
    # 4 rule (6)
    half = 9 / 72
    a(4, half == 0.125 and dough(0.75, 0.75) == 2.8125 and rounds_to(100 * 2.8125 / 9, "31") and dough(1.5, 1.5) == 2.25 and close(180 * 81 / 5184, 2.8125) and all(close(-z * z / (2 * z) ** 2 * 2 * z, -z / 2) for z in (0.3, 2)) and all(dough(px, py) == 0 or dough(px - dough(px, py) / sum(g * g for g in gr) * gr[0], py - dough(px, py) / sum(g * g for g in gr) * gr[1]) >= dough(px, py) / 4 - 1e-6 for px in range(-4, 5) for py in range(-4, 5) for gr in [_grad(dough, (px, py))]), says="(a) (0.75, 0.75), 31 per cent. (b) −v/(2v′), half of Newton's step. (c) It falls to a quarter. (d) See the solution. (e) Twice the step; it gives 25 per cent, and it needs a zero straight ahead.")
    # 5 the trap
    c = lambda x: x**3 - 3 * x + 3
    walk = [2.0]
    for _ in range(12):
        z = walk[-1]
        walk.append(z - c(z) / (2 * (3 * z * z - 3)))
    a(5, [c(z) for z in range(-3, 3)] == [-15, 1, 5, 3, 1, 5] and _all([(c(z) ** 2, s) for z, s in zip(walk, ("25", "8.65", "3.16", "1.33", "1.18", "2.31"))]) and rounds_to(walk[10], "1.021") and rounds_to(walk[11], "-2.93") and abs(c(-2.1038)) < 1e-4 and all((2 * c(z) * (3 * z * z - 3) > 0) == (-2.1038 < z < -1 or z > 1) for z in (-3, -2.5, -2, -1.2, -0.8, 0, 0.9, 1.1, 2)) and min(c(z / 100) for z in range(0, 300)) == 1, says="(a) One, between −3 and −2. (b) At x = 1 with u = 1. (c) From every start to the left of −1. (d) 25, 8.65, 3.16, 1.33, 1.18, then 2.31, so up again; there is no zero in this hollow. (e) det J = 0.")
    # 6 smaller and smaller
    steps = [1 + 1 / k for k in range(1, 400)]
    three = lambda x, y: (2 * x - y) ** 2 + (x + y - 3) ** 2 + (x + y - 3.6) ** 2
    a(6, all(p > q > 1 for p, q in zip(steps, steps[1:])) and (2 - 4) ** 2 == 4 and (2 - 0.5 * 4) ** 2 == 0 and 4 >= 8 / 3 and close(three(1.1, 2.2), 0.18) and _near(list(_grad(three, (1.1, 2.2))), [0, 0], 1e-6), says='(a) u approaches 1. (b) Only that the values have a limit. (c) Steps that shrink too quickly; the "sufficiently small value". (d) θ = ½, and one step. (e) (1.1, 2.2) with u = 0.18; compare what is left with the error of the measurements.')
    # 7 Newton
    J = lambda x, y: ((2 * x, 1), (1, 2 * y))
    arrow = lambda x, y: _apply(_inverse(J(x, y)), (-v(x, y), -w(x, y)))
    s = arrow(1.3, 1.5)
    n1 = (1.3 + s[0], 1.5 + s[1])
    n2 = tuple(p + q for p, q in zip(n1, arrow(*n1)))
    n3 = tuple(p + q for p, q in zip(n2, arrow(*n2)))
    far = arrow(0.5, 0.6)
    part = lambda k: u(0.5 + k * far[0], 0.6 + k * far[1])

    def rule(times, x=1.0, y=1.0, n=4):
        out = [u(x, y)]
        for _ in range(n):
            g = G(x, y)
            t = times * u(x, y) / (g[0] ** 2 + g[1] ** 2)
            x, y = x - t * g[0], y - t * g[1]
            out.append(u(x, y))
        return out

    a(7, _all([(s[0], "-0.2971"), (s[1], "0.5824"), (n1[0], "1.0029"), (n1[1], "2.0824"), (u(*n1), "0.12"), (u(*n2), "0.000042"), (u(*n3), "0.000000000012"), (u(1.3, 1.5), "2.14"), (part(1), "13503"), (part(0.5), "714"), (part(0.25), "14.3"), (u(0.5, 0.6), "21.8")]) and _near(list(far), [-7.8, 9.95], 1e-9) and _all(list(zip(rule(1), ("10", "2.30", "0.79", "0.22", "0.073")))) and _all(list(zip(rule(2), ("10", "3.29", "0.69", "0.52", "0.10")))) and close(_dot(G(1.3, 1.5), s), -2 * u(1.3, 1.5)) and _det(J(0.5, 0.5)) == 0 and u(-0.7729, 2.4027) < 1e-6, says="(a) (1.0029, 2.0824). (b) The three downhill walks are slow, Newton doubles the digits. (c) The slope is −2u for a whole step. (d) No step at all; a leap to u = 13,503. (e) Halve Newton's step until u falls; it finds (−0.7729, 2.4027).")
    # 8 two streets
    ones, sevens = ((1, 3), (3, 1), (1, 1)), ((4, 4), (6, 3), (5, 6))
    says = lambda q, z, b: q[0] * z[0] + q[1] * z[1] + b
    a(8, [says((0.5, 0.5), z, -3) for z in ones + sevens] == [-1, -1, -2, 1, 1.5, 2.5] and rounds_to(2 / sqrt(0.5), "2.83") and all(says((2, 0), z, -7) <= -1 for z in ones) and all(says((2, 0), z, -7) >= 1 for z in sevens) and rounds_to(2 / sqrt(50), "0.28") and sqrt(2) > 1.3 > 0.5, says="(a) All hold; P, Q and R. (b) 2 divided by the length of **w**; 2.83. (c) (2, 0), −7, width 1. (d) 0.28, the distance of two lines that touch nothing. (e) A reads it as a one, B as a seven.")

    def widest(minus, plus):
        """The widest street, by turning its direction."""
        best = None
        for k in range(36000):
            p, q = math.cos(k * math.pi / 18000), math.sin(k * math.pi / 18000)
            low, high = max(p * z[0] + q * z[1] for z in minus), min(p * z[0] + q * z[1] for z in plus)
            if best is None or high - low > best[0]:
                best = (high - low, 2 * p / (high - low), 2 * q / (high - low), -(high + low) / (high - low))
        return best

    A = widest(ones, sevens)
    # 9 prices
    a(9, _near(list(A), [2 * sqrt(2), 0.5, 0.5, -3], 1e-3) and says((0.6, 0.2), (3, 1), -2.2) > -1 and close(says((0.6, 0.2), (3, 1), -2.2), -0.2) and _near([4 / 4 - 1 / 8 - 3 / 8, 4 / 4 - 3 / 8 - 1 / 8], [0.5, 0.5], 1e-12) and says((0.5, 0.5), (4, 2), -3) == 0, says="(a) **w** is the sum of the $$\\alpha_i y_i \\mathbf x_i$$, and the sum of the $$\\alpha_i y_i$$ is 0. (b) (0.6, 0.2) and −2.2; Q breaks it. (c) (½, ½), −3; ⅛, ⅛, ¼. (d) Nothing, nothing, everything. (e) The prices are the pressures of the digits on the street.")
    # 10 they are prices

    def least(room):
        """Half w·w when P, Q and R demand room[0], room[1], room[2]."""
        p, q, r = room
        m = _apply(_inverse(((3, 1), (1, 3))), (r + p, r + q))
        return _dot(m, m) / 2

    a(10, close(least((1, 1, 1)), 0.25) and close((least((1, 1, 1 + 1e-6)) - 0.25) / 1e-6, 0.25, rel=1e-4) and close((least((1 + 1e-6, 1, 1)) - 0.25) / 1e-6, 0.125, rel=1e-4) and close(least((1, 1, 1.1)), 0.275625) and close(0.525**2, 0.275625), says="(a) ε/4. (b) ε/8. (c) 0. (d) A rare true case or a wrong label.")
    # 11 leave one out
    noQ, noP, noR = widest(((1, 3), (1, 1)), sevens), widest(((3, 1), (1, 1)), sevens), widest(ones, sevens[1:])
    a(11, _near(list(noQ[1:]), [0.6, 0.2, -2.2], 2e-3) and _near(list(noP[1:]), [2 / 7, 4 / 7, -17 / 7], 2e-3) and _near(list(noR[1:]), [6 / 13, 4 / 13, -35 / 13], 2e-3) and close((2 + 12 - 17) / 7, -3 / 7) and close(says((0.6, 0.2), (3, 1), -2.2), -0.2) and _all([(100 * 200 / 7300, "2.7"), (100 * 127 / 7300, "1.7"), (100 * 190 / 7300, "2.6")]) and all(says(widest(*[[z for z in side if z != out] for side in (ones, sevens)])[1:3], out, widest(*[[z for z in side if z != out] for side in (ones, sevens)])[3]) * (1 if out in sevens else -1) > 0 for out in ones + sevens), says="(a) They are read correctly. (b) −0.2 and −3/7, both right. (c) (6, 4)/13, −35/13; R gets 5/13, right. (d) None of at most three. (e) 2.7, 1.7 and 2.6 per cent; not the number of measurements; no promise for one single collection.")

    def behind(prices, points, labels, kernel):
        return sum(prices) - sum(prices[i] * prices[j] * labels[i] * labels[j] * kernel(points[i], points[j]) for i in range(len(points)) for j in range(len(points))) / 2

    # 12 the view from behind
    six, sign = ones + sevens, (-1, -1, -1, 1, 1, 1)
    three6 = lambda p, q: behind((p, p, 0, q, 0, 0), six, sign, _dot)
    a(12, close(three6(1 / 8, 1 / 4), 0.25) and close(three6(0.1, 0.2), 0.24) and rounds_to(sqrt(2 / 0.24), "2.89") and all(three6(t / 100, t / 50) <= 0.25 + 1e-12 for t in range(0, 60)) and close(three6(0.5, 1), -2) and min(behind((*z[:3], *z[3:]), six, sign, _dot) for z in itertools.product((0, 1), repeat=6) if sum(z[:3]) == sum(z[3:])) == behind((1,) * 6, six, sign, _dot) == -76 and all(behind((p, q, r, p + q + r, 0, 0), six, sign, _dot) <= 0.25 + 1e-12 for p in (0, 0.05, 0.125, 0.3) for q in (0, 0.1, 0.125) for r in (0, 0.02, 0.2)), says="(a) ¼, three times. (b) Limits kept and prices not negative make L smaller than the cost, and W is the lowest L. (c) At most 2.89. (d) Street A is the widest. (e) −2 with the prices t, t, 2t, and −76 at the very bottom (for C = 1); no end at all; the two words are exchanged.")
    # 13 trespassing
    pay = lambda q, b, C: q * q / 2 + C * (sum(max(0, 1 + q * z + b) for z in (0, 1, 4)) + sum(max(0, 1 - q * z - b) for z in (5, 5, 6)))
    grid = [(q / 40, b / 40) for q in range(0, 101) for b in range(-500, 41)]
    lowest = lambda C: min(grid, key=lambda z: pay(*z, C))
    a(13, lowest(0.25) == (0.5, -1.5) and pay(1 / 3, -1, 0.05) < 0.1723 < pay(0.5, -1.5, 0.05) and lowest(0.12) == (0.5, -1.5) and lowest(0.75) == (0.75, -2.75) and lowest(1.5) == (1.5, -6.5) and lowest(4) == (2, -9) and pay(2, -9, 9) == 2 and close(pay(0.5, -1.5, 0.3), 1 / 8 + 0.45) and 4 * 0.75 - 2.75 > 0 > 4 * 1.5 - 6.5, says="(a) 2, −9, width 1, cost 2. (b) ½, −1.5, width 4, ξ = 1.5, cost ⅛ + 1.5C. (c) ξ = 2 − w; ½w² + C(2 − w); w = C. (d) Width 4 below ½ (down to 0.1), width 1 above 2, 2/C between. (e) For C > 1; α = C up to C = 2, then 2. (f) With digits that did not take part.")
    # 14 table 3
    vectors = (1379, 989, 1958, 1900, 1224, 2024, 1527, 2064, 2332, 2765)
    trained, tested = (7, 16, 8, 11, 2, 4, 8, 16, 4, 1), (19, 14, 35, 35, 36, 49, 32, 43, 48, 63)
    a(14, sum(trained) == 77 and rounds_to(7.7 / 600, "0.013") and 0.0002 * 60000 == 12 and sum(tested) == 374 and 0.011 * 10000 <= 374 and _all([(vectors[0] / 600, "2.3"), (vectors[9] / 600, "4.6"), (tested[0] / 100, "0.19"), (tested[9] / 100, "0.63")]) and 10 / 0.63 > 15 and all(s / 60000 > t / 10000 for s, t in zip(vectors, tested)), says='(a) 77 errors, so 7.7 per class and 0.013%. (b) 110 against 374; the comparison repairs many. (c) No wrong winner without a wrong machine, so at most 374. (d) No, "always no" has 10% errors. (e) 2.3 against 0.19 and 4.6 against 0.63 per cent.')
    # 15 the lamp
    lamp, on = ((1, 1), (-1, -1), (1, -1), (-1, 1)), (1, 1, -1, -1)
    K = lambda p, q: (_dot(p, q) + 1) ** 2
    lift = lambda p: (p[0] ** 2, p[1] ** 2, sqrt(2) * p[0] * p[1], sqrt(2) * p[0], sqrt(2) * p[1], 1)
    f = lambda z: sum(s * K(p, z) for p, s in zip(lamp, on)) / 8
    a(15, all(close(K(p, q), _dot(lift(p), lift(q)), abs_=1e-9) for p in ((0.3, -2), (1.5, 0.7)) for q in lamp) and sorted(K(lamp[0], p) for p in lamp) == [1, 1, 1, 9] and all(close(behind((t, t, t, t), lamp, on, K), 4 * t - 16 * t * t) for t in (0.05, 0.125, 0.3)) and close(behind((1 / 8,) * 4, lamp, on, K), 0.25) and all(close(f(z), z[0] * z[1], abs_=1e-12) for z in ((0.4, 3), (-2, 0.7), (0, 5))) and close(2 / (2 * sqrt(2)) ** 2, 0.25), says="(a) b would have to be at least 1 and at most −1. (b) (x², y², √2 xy, √2 x, √2 y, 1). (c) 9 with itself, else 1. (d) 4a − 16a², a = ⅛. (e) f = xy. (f) xy = 1 and xy = −1; 2√2.")
    # 16 counting
    many = lambda d: math.comb(256 + d, d) - 1
    a(16, 256 + 256 + 256 * 255 // 2 == 33152 == many(2) and many(3) == 2862208 and _all([(many(3) / 1e6, "2.86"), (many(5) / 1e9, "9.7"), (many(7) / 1e13, "1.6"), (many(7) / many(3) / 1e6, "5.6"), (256**4 / 1e9, "4"), (256**5 / 1e12, "1.1"), (256**6 / 1e14, "3"), (256**7 / 1e16, "7"), (1e16 / many(7) / 100, "6"), (1e12 / many(5) / 100, "1")]), says="(a) 33,152. (b) 2.86 · 10⁶, 9.7 · 10⁹, 1.6 · 10¹³. (c) The first two; the others count each order extra. (d) 5.6 million. (e) No.")
    # 17 cars
    H = lambda *p: -sum(q * ln(q) for q in p if q > 0)
    cars = lambda t: (0.6 + t, 0.4 - 2 * t, t)
    r = (-0.6 + sqrt(0.36 + 2.56)) / 3.2
    best = [x / (1 + r + r * r) for x in (1, r, r * r)]
    top = max(range(0, 2001), key=lambda k: H(*cars(k / 10000)))
    a(17, _all([(H(*cars(0)), "0.673"), (H(*cars(0.1)), "0.802"), (H(*cars(0.2)), "0.500"), (r, "0.3465"), (1 + r + r * r, "1.4666"), (100 * best[0], "68.2"), (100 * best[1], "23.6"), (100 * best[2], "8.2"), (H(*best), "0.8069")]) and abs(top / 10000 - best[2]) < 1e-4 and close(best[0] + 2 * best[1] + 3 * best[2], 1.4) and close(0.8 - 12 * 0.8 / 12, 0, abs_=1e-12) and rounds_to(-80 / 12, "-6.7"), says="(a) 0.6 + t, 0.4 − 2t, t from 0 to 0.2; between 60 and 80 per cent. (b) 0.673, 0.802, 0.500. (c) 68.2, 23.6, 8.2 per cent. (d) No, the guess that adds nothing. (e) −6.7 per cent of the cars.")
    # 18 composition
    keys = ln(9) - (3 * ln(3) + 4 * ln(4) + 2 * ln(2)) / 9
    a(18, _all([(H(1 / 2, 1 / 3, 1 / 6), "1.0114"), (H(2 / 3, 1 / 3), "0.6365"), (keys, "1.0609"), (1 - 14 / 36, "0.6111"), (0.5 + 0.5 * 4 / 9, "0.7222")]) and close(H(1 / 2, 1 / 3, 1 / 6), H(1 / 2, 1 / 2) + H(2 / 3, 1 / 3) / 2) and close(keys, H(3 / 9, 4 / 9, 2 / 9)), says="(a) 1.0114 on both sides. (b) H = ln 9 − (3 ln 3 + 4 ln 4 + 2 ln 2)/9 = 1.0609. (c) −Σp ln p. (d) No, 0.6111 against 0.7222.")
    # 19 the ceiling
    Z = lambda m, z=(1, 2, 3): sum(exp(-m * n) for n in z)
    mu = -ln(r)
    a(19, _all([(mu, "1.0599"), (ln(Z(mu)), "-0.6770"), (Z(mu), "0.5082")]) and close(ln(Z(mu)) + 1.4 * mu, H(*best)) and all(ln(Z(m)) + 1.4 * m >= H(*cars(t)) - 1e-12 for m in (-1, 0, 0.5, 1.0599, 2, 5) for t in (0, 0.05, 0.08187, 0.1, 0.2)) and all(ln(z) >= 1 - 1 / z for z in (0.01, 0.5, 1, 2, 90)), says="(a) Put 1/x into the known one. (b) Each term is at least p − q; only for p = q. (c) λ + μF. (d) q has the largest entropy, and no other shares have it. (e) A ceiling: H ≤ λ + μF for every μ.")
    # 20 prices in the exponent
    r2 = (-0.5 + sqrt(0.25 + 3)) / 3
    p2 = [x / (1 + r2 + r2 * r2) for x in (1, r2, r2 * r2)]
    a(20, close(-_slope(lambda m: ln(Z(m)), mu), 1.4, rel=1e-6) and rounds_to(_slope(lambda m: _slope(lambda q: ln(Z(q)), m, h=1e-3), mu, h=1e-3), "0.404") and close(p2[0] + 2 * p2[1] + 3 * p2[2], 1.5) and _all([(r2, "0.4343"), (-ln(r2), "0.8341"), (H(*p2), "0.9012"), (0.9012 - 0.8069, "0.0943"), ((1.0599 + 0.8341) / 20, "0.0947")]), says="(a) The derivative of the exponential brings down −f. (b) 0.404; never negative. (c) 0.0943 against 0.0947. (d) 0; negative. (e) 1/(kT).")
    # 21 the air and the bell
    a(21, rounds_to(exp(-8.85 / 8.4), "0.349") and close(_sum(lambda h: h * exp(-h / 8.4) / 8.4, 0, 400), 8.4, rel=1e-5) and close(_sum(lambda x: x * x * exp(-x * x / 8), -40, 40) / _sum(lambda x: exp(-x * x / 8), -40, 40), 4, rel=1e-6) and rounds_to(100 * (1 - exp(-1)), "63"), says="(a) An exponential with the mean 8.4 km; 35 per cent. (b) The bell, with μ = 1/(2σ²). (c) The list of what counts as equally possible.")
    # 22 the die
    line = [(12 * n - 7) / 210 for n in range(1, 7)]
    die = range(1, 7)
    m, path = 0.0, []
    for _ in range(4):
        share = [exp(-m * n) / Z(m, die) for n in die]
        mean = sum(n * p for n, p in zip(die, share))
        path.append((m, mean))
        m += (mean - 4.5) / (sum(n * n * p for n, p in zip(die, share)) - mean**2)
    a(22, close(sum(line), 1) and close(_dot(list(die), line), 4.5) and rounds_to(3.5 + 7 / 6, "4.67") and _all([(path[1][0], "-0.343"), (path[1][1], "4.434"), (path[2][0], "-0.3706"), (path[3][0], "-0.3710"), (Z(m, die), "26.66"), (H(*share), "1.6136"), (H(*line), "1.5953")]) and _all([(100 * p, q) for p, q in zip(share, ("5.4", "7.9", "11.4", "16.5", "24.0", "34.7"))]), says="(a) 1 and 4.5. (b) 4.67. (c) 4.5 − ⟨n⟩; positive; one valley. (d) −0.343. (e) 5.4, 7.9, 11.4, 16.5, 24.0, 34.7 per cent. (f) The walk, the second landscape, the aim.")
    # 23 the sign
    level = lambda lam: -ln(1 + exp(-lam))
    crowd = exp(-0.7) / (1 + exp(-0.7))
    a(23, close(_slope(level, 0.7), crowd, rel=1e-6) and close(_slope(lambda z: level(-z), -0.7), -crowd, rel=1e-6), says="(a) +kTλ₁. (b) Right with the plus, −⟨n⟩ with the minus. (c) One plus in (3-6), or a minus in both others; the second is usual. (d) A number of molecules must be positive.")
    # 24 the sharp peak
    peak = lambda n, m: [_sum(lambda x: x ** (n + k) * exp(-m * x), 0, 60) for k in (0, 1, 2)]
    ok = True
    for n, m in ((0, 1.3), (3, 0.9), (7, 1.1)):
        z0, z1, z2 = peak(n, m)
        ok = ok and close(z0, math.factorial(n) / m ** (n + 1), rel=1e-4) and close(z1 / z0, (n + 1) / m, rel=1e-4) and close(z2 / z0 - (z1 / z0) ** 2, (z1 / z0) ** 2 / (n + 1), rel=1e-3)
    a(24, ok and sqrt(1 / 100) == 0.1 and rounds_to(1e12 / sqrt(1e23 + 1), "3"), says="(a) (n + 1)/μ. (b) ⟨x⟩²/(n + 1). (c) 100 per cent, 10 per cent, 3 · 10⁻¹² of the mean. (d) The number of the possibilities makes the peak sharp. (e) Three possibilities, far apart.")
    # 25 three visitors
    a(25, rounds_to(sqrt(40000 / 3), "115") and 80 / 200 == 0.4 and rounds_to(exp(20) / 1e6, "485") and exp(-20) < 2.1e-9, says="(a) Compare 115 metres with the error of the phone, try other starts, look for the one bad distance. (b) Support vectors, another forest, unequal costs. (c) The knowledge about rare great damages is missing.")
