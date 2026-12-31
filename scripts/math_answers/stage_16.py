"""Answer checks of Stage 16, Vector calculus."""

from __future__ import annotations

import cmath
import math

from . import close, page, rounds_to
from .stage_12 import _all
from .stage_14 import _area
from .stage_15 import _follow, _where

S = "/math/vector-calculus/"


# ----- 16.1 vector fields -----


def _along(field, x, y, stop, step=0.01):
    """Walk along the arrows of a field in steps of one length until stop(x, y) is true. Gives the last place."""
    for _ in range(400000):
        if stop(x, y):
            return x, y
        p, q = field(x, y)
        size = math.hypot(p, q)
        p, q = field(x + step / 2 * p / size, y + step / 2 * q / size)
        size = math.hypot(p, q)
        x, y = x + step * p / size, y + step * q / size
    return x, y


def _grad(height, x, y, h=1e-5):
    return (height(x + h, y) - height(x - h, y)) / (2 * h), (height(x, y + h) - height(x, y - h)) / (2 * h)


def _alike(a, b, rel=1e-6, abs_=1e-6):
    return all(close(p, q, rel=rel, abs_=abs_) for p, q in zip(a, b, strict=True))


@page(S + "vector-fields/")
def _(a):
    sea = lambda x: 1.2 * (1 - x * x / 100)  # noqa: E731
    a("step 1, the channel", _all([(sea(5), "0.9"), (sea(9), "0.23"), (sea(0), "1.2")]), says="near the edge, nearly still")
    a("step 2, straight to the beach", close((1.2 - 0.8) * 60, 24), says="24 metres in a minute")
    carried = lambda s: _area(sea, 0, 10) / s  # noqa: E731
    a("step 2, along the beach", close(carried(0.8), 10, rel=1e-6) and close(carried(0.5), 16, rel=1e-6) and close(10 / 0.8, 12.5) and close(40 / 0.8, 50), says="is carried out 16 metres and is free after 20 seconds")
    took = lambda deg, s: (10 / math.cos(math.radians(deg)) + 30 + 8 / s / math.cos(math.radians(deg)) - 10 * math.tan(math.radians(deg))) / s  # noqa: E731
    best = lambda s: min(range(0, 90), key=lambda d: took(d, s))  # noqa: E731
    a("step 2, try it", all(59 < took(d, 0.8) < 66 for d in range(0, 61)) and took(80, 0.8) > 80 and best(0.8) == 30 and best(0.4) in (19, 20), says="From 0 to 60 degrees the time stays near one minute.")
    a("step 6, the hyperbolas", all(close(x * y, 2, rel=1e-4) for x, y in [_along(lambda x, y: (x, -y), 0.5, 4.0, lambda x, y, e=e: x > e) for e in (1, 2, 3)]), says="They are hyperbolas, one for each c except 0.")
    a("step 7, the pass", _alike(_grad(lambda x, y: x * x / 2 - y * y / 2, 1.3, 0.7), (1.3, -0.7)), says="V = ½x² − ½y²")
    inward = 200 / (2 * math.pi * 10)
    a("example 1, the time", rounds_to(inward, "3.18") and rounds_to(inward / 40, "0.08") and rounds_to(2 * inward, "6.37") and rounds_to(1600 / (2 * inward), "251"), says="after 1600/6.37 = 251 seconds")
    turn = lambda n: 40 * math.exp(-inward / 40 * 2 * math.pi * n)  # noqa: E731
    a("example 1, the turns", _all([(turn(1), "24.3"), (turn(2), "14.7"), (turn(3), "8.9"), (turn(4), "5.4"), (turn(5), "3.3"), (turn(6), "2.0")]) and rounds_to(math.exp(-0.5), "0.61"), says="multiplies the distance by $$e^{-0.5} = 0.61$$")
    a("example 1, the pace", rounds_to((1600 - turn(1) ** 2) / (2 * inward), "159") and rounds_to((turn(2) ** 2 - turn(6) ** 2) / (2 * inward), "33") and rounds_to(math.degrees(math.atan(inward / 40)), "4.5"), says="159 seconds for the first turn, but only 33 for the last four")
    c = 12 / (2 * math.pi)
    a("example 2, still water", rounds_to(c, "1.91") and rounds_to(c / 0.2, "9.55") and close(0.2 + c / (c / 0.2), 0.4), says="x = 1.91/0.2 = 9.55")
    pump = lambda x, y: (0.2 - c * x / (x * x + y * y), -c * y / (x * x + y * y))  # noqa: E731
    done = lambda x, y: x > 100 or math.hypot(x, y) < 0.5  # noqa: E731
    rim = 30 - 9.549 * math.atan(30 / 2000)
    a("example 2, the width", close(12 / 0.2, 60) and _along(pump, -2000, rim - 0.4, done, 0.2)[0] < 1 and _along(pump, -2000, rim + 0.4, done, 0.2)[0] > 99, says="It is 30 metres on each side of the well.")
    a("example 2, less water", close(0.2 * 40 * 10, 80) and close(0.2 * 5 * 10, 10) and close(0.2 * 70 * 10, 140), says="one would have to pump 140")
    a("example 3, the broom", close(10 * (1 - 0.4), 6) and close(10 * (1.5 - 1), 5) and close(0.6 * 60, 36), says="The first puff comes by after 0.6 hours, at 12:36.")

    f1 = lambda x, y: (x - 2 * y, x * y)  # noqa: E731
    a(1, _alike(f1(1, 1), (-1, 1)) and _alike(f1(4, 1), (2, 4)) and _alike(f1(-1, 2), (-5, -2)) and _all([(math.sqrt(2), "1.41"), (math.sqrt(20), "4.47"), (math.sqrt(29), "5.39")]) and _alike(f1(4.2, 1.4), (1.4, 5.88)) and all(f1(2 * y, y)[1] > 0 for y in (-3, -1, 0.5, 4)), says="(a) (−1, 1), (2, 4), (−5, −2) with 1.41, 4.47, 5.39. (b) At the origin only. (c) On the line x = 2y without the origin. (d) At about (4.2, 1.4).")
    six = {"(x, 0)": lambda x, y: (x, 0), "(0, x)": lambda x, y: (0, x), "(y, 0)": lambda x, y: (y, 0), "(-x, -y)/r": lambda x, y: (-x / math.hypot(x, y), -y / math.hypot(x, y)), "(y, -x)": lambda x, y: (y, -x), "(1, y)": lambda x, y: (1, y)}
    drawn = [k for want in (((1, 2), (0, 1)), ((3, 4), (-0.6, -0.8)), ((1, 2), (2, -1)), ((1, 2), (1, 0))) for k, g in six.items() if _alike(g(*want[0]), want[1])]
    a(2, drawn == ["(0, x)", "(-x, -y)/r", "(y, -x)", "(x, 0)"], says="(a) 1 is (0, x), 2 is (−x, −y)/r, 3 is (y, −x), 4 is (x, 0). (b) Sliding layers, and a trumpet to the right. (c) In 4.")
    f3 = lambda x, y: (x - y, 1 - x * x)  # noqa: E731
    a(3, f3(1, 1) == (0, 0) == f3(-1, -1) and f3(0, 0) == (0, 1) and f3(2, 0) == (2, -3) and f3(0, 2) == (-2, 1) and f3(-2, 0) == (-2, -3), says="(a) (1, 1) and (−1, −1). (b) Upright on y = x, flat on x = ±1. (c) Right below y = x, left above it; up for x between −1 and 1, down outside. (d) (0, 1), (2, −3), (−2, 1), (−2, −3).")
    f4 = lambda x, y: (5 * y / math.hypot(x, y), -5 * x / math.hypot(x, y))  # noqa: E731
    a(4, _alike(f4(0, 2), (5, 0)) and close(math.hypot(*f4(3, -7)), 5) and close(1 / (0 - 2), -0.5) and close(7 * 3 / 3**3, 7 / 3**2), says="(a) (3 − x, 1 − y). (b) (1/(x − 2), 0). (c) 5(y, −x)/r. (d) −7(x, y, z)/r³.")
    keeps = lambda field, kept, x, y: all(close(kept(*_along(field, x, y, lambda u, v, w=w: math.dist((u, v), (x, y)) > w)), kept(x, y), rel=1e-4) for w in (0.5, 1, 1.5))  # noqa: E731
    a(5, keeps(lambda x, y: (1, 2 * x), lambda x, y: y - x * x, 0.5, 3) and keeps(lambda x, y: (y, x), lambda x, y: y * y - x * x, 0.5, 2) and keeps(lambda x, y: (x, 2 * y), lambda x, y: y / x**2, 1, 3) and keeps(lambda x, y: (y, -4 * x), lambda x, y: 4 * x * x + y * y, 1, 1), says="(a) y = x² + c. (b) y² − x² = c. (c) y = c x², and the y-axis. (d) 4x² + y² = c.")
    wire = lambda r: 0.2 * 10 / r  # noqa: E731
    lean = lambda b: math.degrees(math.atan(b / 20))  # noqa: E731
    a(6, close(wire(0.05), 40) and rounds_to(lean(40), "63") and rounds_to(2 / (20 * math.tan(math.radians(5))), "1.143") and lean(wire(1.15)) < 5 and rounds_to(wire(0.05) - wire(0.06), "6.7") and rounds_to(lean(wire(0.05) - wire(0.06)), "18") and rounds_to(wire(1) - wire(1.01), "0.02"), says="(a) 40 microtesla, to the east or the west. (b) By 63 degrees. (c) At least 1.15 metres. (d) By 18 degrees. Lay both wires side by side, or twist them.")
    a(7, _all([(10 * math.log10(2), "3.0"), (10 * math.log10(4), "6.0"), (70 - 10 * math.log10(8), "61"), (70 - 20 * math.log10(8), "52"), (10 * math.log10(8), "9.03"), (20 * math.log10(8), "18.06")]), says="(a) 1/r and 1/r². (b) 3 and 6 decibels. (c) 61 and 52 decibels. (d) A point. Losses on the way.")
    root = math.sqrt(81.3)
    pull = lambda x: 81.3 / x**2 - 1 / (384400 - x) ** 2  # noqa: E731
    a(8, rounds_to(root, "9.017") and rounds_to(384400 * root / (root + 1) / 1000, "346") and pull(345000) > 0 > pull(347000) and rounds_to(81.3 / 326000**2 * 58400**2, "2.6") and rounds_to(81.3 / 346000**2 * 1e10, "6.79") and rounds_to(1 / 38400**2 * 1e10, "6.78"), says="(a) 346,000 km. (b) A saddle: away along the line, back from the sides. (c) One cannot rest there. (d) The Earth's, 2.6 times. The surplus keeps the craft on its circle.")
    wind = lambda origin, s: (s * math.sin(math.radians(origin + 180)), s * math.cos(math.radians(origin + 180)))  # noqa: E731
    u, v = wind(250, 20), wind(290, 20)
    mean = ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2)
    n1, n2 = wind(350, 10), wind(10, 10)
    a(9, _all([(u[0], "18.8"), (u[1], "6.8"), (v[1], "-6.8"), (mean[0], "18.8"), (mean[0] * math.cos(math.radians(30)), "16.3"), (mean[0] * 0.5, "9.4"), (n1[0], "1.7"), (n1[1], "-9.8"), (n2[0], "-1.7"), (n2[1], "-9.8")]) and close(mean[1], 0, abs_=1e-9) and close((350 + 10) / 2, 180), says="(a) (18.8, 6.8) and (18.8, −6.8). (b) 18.8 knots, from 270 degrees. (c) 16.3 against, 9.4 across from the right. (d) It says from the south, right is from the north with 9.8 knots. (e) Zero, but between the stations the wind turns round.")
    rows = (".....", ".###.", "...#.", "...#.")
    steps, edge = {(2, 4): 0}, [(2, 4)]
    while edge:
        r, k = edge.pop(0)
        for s in ((r + 1, k), (r - 1, k), (r, k + 1), (r, k - 1)):
            if 0 <= s[0] < 4 and 0 <= s[1] < 5 and rows[s[0]][s[1]] == "." and s not in steps:
                steps[s] = steps[r, k] + 1
                edge.append(s)
    choice = [s for s in steps if sum(steps.get((s[0] + i, s[1] + j), 99) == steps[s] - 1 for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))) == 2]
    a(10, steps[2, 2] == 10 and steps[3, 2] == 11 and steps[0, 0] == 6 and steps[1, 0] == 7 and steps[3, 0] == 9 and steps[3, 1] == 10 and sorted(choice) == [(3, 1), (3, 2)], says="(a) It stands at the wall for ever. (b) C3 has 10, D3 has 11, A1 has 6. (c) At D2 and D3. (d) Each number n has a neighbour with n − 1. (e) One field serves all.")
    one = lambda x, y: (x / (x * x + y * y), y / (x * x + y * y))  # noqa: E731
    two = lambda x, y: tuple(p - q for p, q in zip(one(x - 1, y), one(x + 1, y)))  # noqa: E731
    far = lambda x, y: (2 * (x * x - y * y) / (x * x + y * y) ** 2, 4 * x * y / (x * x + y * y) ** 2)  # noqa: E731
    a(11, rounds_to(two(10, 0)[0], "0.0202") and rounds_to(two(0, 10)[0], "-0.0198") and close(two(0, 10)[1], 0, abs_=1e-12) and _alike(two(300, 200), far(300, 200), rel=1e-4, abs_=1e-9) and close(math.hypot(*far(3, 4)), 2 / 25), says="(a) (0.0202, 0) and (−0.0198, 0). (b) Like 2/r². (c) It is −2 times the derivative of the single field along x. (d) 2/r² long, at the angle 2θ.")
    kept = lambda x, y: y - c / 0.2 * math.atan2(y, x)  # noqa: E731
    way = [_along(pump, -60, 40, lambda x, y, e=e: x > e, 0.02) for e in (-20, 0, 50)]
    a(12, all(close(kept(*w), kept(-60, 40), rel=1e-4) for w in way) and rounds_to(c / 0.2 * math.pi, "30.0") and rounds_to(c / 0.2 * math.pi / 2, "15.0") and close(40 - 30 + 15, 25), says="(a) (y − aφ)′ = 0. (b) y = 9.55φ, and 30 metres. (c) 30 metres. (d) At 25 metres, and in the end 10 metres north of the line.")
    a(13, _alike(_grad(lambda x, y: x * x / 2 + x * y - y * y, 1.7, 0.4), (1.7 + 0.4, 1.7 - 0.8)) and (1 + 0, 1 + 2, 1 - 2, -2 + 0) == (1, 3, -1, -2), says="(a) S = (1, 1; 1, −2), W = (0, 2; −2, 0). (b) V = ½x² + xy − y². (c) A wheel that turns with the clock. (d) For the symmetric ones only.")

    push = lambda rho, eta=1.125: eta * (1 / rho - 1) / rho**2  # noqa: E731
    hill = lambda rho: 0.5 * 1.125 * (1 / rho - 1) ** 2  # noqa: E731
    a("paper, the force", all(close(-(hill(r + 1e-6) - hill(r - 1e-6)) / 2e-6, push(r), rel=1e-6) for r in (0.2, 0.5, 0.9)) and close(push(1), 0, abs_=1e-12) and close(push(0.5), 4.5) and close(push(0.25), 54), says="At 0.25: 1.125 · (4 − 1) · 16 = 54.")
    a("paper, wall and pillar", close(push(0.5), 4 + 0.5) and close(4.5 / 1.5, 3), says="4.5 · y/1.5 = 3y")
    a("paper, goal near a wall", rounds_to(_where(lambda r: push(r) - (r - 0.5), 0.5, 0.99), "0.83") and close(0.83 - 0.5, 1 / 3, rel=0.02), says="this is at ρ = 0.83, a third of a metre from the goal")
    a("paper, two boxes", rounds_to(_where(lambda r: push(r, 2.25) - (4 + r), 0.3, 0.99), "0.59"), says="the robot stops at 0.59 metres instead of 0.5")
    a("code, the gap", rounds_to(6 / (math.pi * 0.2), "9.55") and rounds_to(2 * 31.2 - 60, "2.4"), says="= 6/(0.2π) = 9.55 metres")


# ----- 16.2 line integrals -----


def _total(field, path, n=4000):
    """The line integral of a field along path(t), t from 0 to 1, by the middle rule."""
    s, (x, y) = 0.0, path(0.0)
    for k in range(1, n + 1):
        u, v = path(k / n)
        p, q = field((x + u) / 2, (y + v) / 2)
        s, x, y = s + p * (u - x) + q * (v - y), u, v
    return s


def _legs(*places):
    """The path along straight lines from place to place, for _total with n a multiple of the number of legs."""
    m = len(places) - 1

    def path(t):
        k = min(int(t * m + 1e-9), m - 1)
        w = t * m - k
        return tuple(a + w * (b - a) for a, b in zip(places[k], places[k + 1], strict=True))

    return path


def _gain(field, x, y, h=1e-5):
    """The profit of a small round trip per area: dQ/dx - dP/dy."""
    return (field(x + h, y)[1] - field(x - h, y)[1] - field(x, y + h)[0] + field(x, y - h)[0]) / (2 * h)


@page(S + "line-integrals/")
def _(a):
    lake = lambda x, y: (10 + 0.2 * y, 0.0)  # noqa: E731
    o, b, c, d = (0, 0), (400, 300), (400, 0), (0, 300)
    straight, shore, far = (_total(lake, _legs(*w)) for w in ((o, b), (o, c, b), (o, d, b)))
    a("step 2, three ways", close(straight, 16000, rel=1e-6) and close(shore, 4000, rel=1e-6) and close(far, 28000, rel=1e-6) and close(sum(100 * (10 + 0.2 * y) for y in (37.5, 112.5, 187.5, 262.5)), 16000), says="Three ways between the same two places, and three answers: 4,000, 16,000, 28,000.")
    a("step 3, two clocks", all(close(_total(lake, lambda t, k=k: (400 * t**k, 300 * t ** (2 * k))), 12000, rel=1e-5) for k in (1, 2)), says="Its integral is 4,000 + 8,000 again.")
    a("step 5, a height", all(close(_total(lambda x, y: (y, x), w), 6, rel=1e-5) for w in (_legs((0, 0), (2, 3)), _legs((0, 0), (2, 0), (2, 3)), lambda t: (2 * t * t, 3 * t))), says="for 3 metres: 6.")
    a("step 6, the profit", close(_gain(lake, 7, 9), -0.2, rel=1e-6) and close(_total(lake, _legs(o, c, b, d, o)), -24000, rel=1e-6), says="−0.2 · 120,000 = −24,000")
    a("step 7, the height", _alike(_grad(lambda x, y: x * x + x * y + y**3, 1.2, 0.7), (2 * 1.2 + 0.7, 1.2 + 3 * 0.49), abs_=1e-6), says="V = x^2 + xy + y^3")
    wheel = lambda x, y: (-y / (x * x + y * y), x / (x * x + y * y))  # noqa: E731
    ring = lambda x0, y0, w, h: lambda t: (x0 + w * math.cos(2 * math.pi * t), y0 + h * math.sin(2 * math.pi * t))  # noqa: E731
    a("step 8, the hole", close(_gain(wheel, 1.3, -0.4), 0, abs_=1e-7) and close(_total(wheel, ring(0, 0, 1, 1)), 2 * math.pi, rel=1e-5) and close(_total(wheel, ring(0.5, 0.2, 2, 1)), 2 * math.pi, rel=1e-5) and close(_total(wheel, ring(3, 0, 2, 2)), 0, abs_=1e-6), says="The total is **2π**, and not zero.")
    steep, road = math.hypot(600, 150), math.hypot(2400, 150)
    a("the hut", close(400 * 150, 60000) and close(20 * (600 / steep) * steep, 12000) and close(60000 + 20 * 2400, 108000) and rounds_to(72000 / steep, "116") and rounds_to(108000 / road, "45"), says="Runa pulled with 116 newtons, more than twice as hard as Ivo with 45.")
    hot, cold = 12.05 * math.log(1.1), 10 * math.log(1.1)
    a("example 1, the engine", rounds_to(10 * 353 / 293, "12.05") and rounds_to(hot, "1.148") and rounds_to(cold, "0.953") and close(1.148 - 0.953, 0.195) and rounds_to(hot - cold, "0.195") and rounds_to(0.195 * 4, "0.8") and rounds_to(12050 / 110 - 10000 / 110, "18.6") and close(12.05e4 - 1e5, 20500), says="*The round:* 1.148 − 0.953 = **0.195 joules**.")
    slope = lambda x, y: (0.3 - 0.002 * x + 0.001 * y, 0.001 * x - 0.0015 * y)  # noqa: E731
    z = lambda x, y: 0.3 * x - 0.001 * x * x + 0.001 * x * y - 0.00075 * y * y  # noqa: E731
    a("example 2, the corner", _alike(_grad(z, 40, 20), slope(40, 20)) and close(z(100, 50), 23.125) and close(_total(slope, _legs((0, 0), (0, 50), (100, 50))), 23.125, rel=1e-6), says="**Answer:** 23.125 metres.")
    worn = lambda x, y: (0.3 - 0.002 * x + 0.0014 * y, slope(x, y)[1])  # noqa: E731
    shifted = lambda x, y: (slope(x, y)[0] + 0.01, slope(x, y)[1])  # noqa: E731
    field = _legs((0, 0), (100, 0), (100, 50), (0, 50), (0, 0))
    a("example 2, the worn sensor", close(_total(worn, field), -2, rel=1e-6), says="So the round brings −0.0004 · 5000 = −2 metres.")
    a("example 2, the tilted sensor", close(_total(shifted, field), 0, abs_=1e-7) and close(_total(shifted, _legs((0, 0), (100, 50))) - 23.125, 1, rel=1e-5), says="the corner comes out 0.01 · 100 = 1 metre too high")
    a("example 3, the clamp", rounds_to(1000 / 230, "4.35") and rounds_to(4e-7 * math.pi * 1e6, "1.257") and rounds_to(2 * 4.35, "8.7"), says="lead one wire through the jaw twice, and the meter shows 8.7 amperes")

    even = lambda x, y: (60, -25)  # noqa: E731
    a(1, 60 * 20 == 1200 and 60 * -30 == -1800 and close(_total(even, _legs((0, 0), (20, 80), (-10, 120))), -3600, rel=1e-6) and close(_total(even, _legs((0, 0), (20, 80), (-10, 120), (0, 0))), 0, abs_=1e-6), says="(a) 1,200 and −1,800, in all −600 J. (b) The constant arrow can be taken out of the sum. (c) −3,600 J, and 0 there and back. (d) No: (c) is about joules and not about minutes, and the air resistance depends on one's own movement and is not a field.")
    ways = (_legs((0, 0), (1, 1)), lambda t: (t, t * t), _legs((0, 0), (1, 0), (1, 1)), _legs((0, 0), (0, 1), (1, 1)))
    a(2, all(close(_total(lambda x, y: (x * y, x * x), w), v, rel=1e-5) for w, v in zip(ways, (2 / 3, 3 / 4, 1, 1 / 2), strict=True)) and all(close(_total(lambda x, y: (2 * x * y, x * x), w), 1, rel=1e-5) for w in ways), says="(a) 2/3. (b) 3/4. (c) 1. (d) 1/2. (e) Qₓ = 2x, $$P_{y}$$ = x. With (2xy, x²) all give 1.")
    three = ((lambda x, y: (2 * x + 3, 4 * y - 1), lambda x, y: x * x + 3 * x + 2 * y * y - y), (lambda x, y: (y * y, 2 * x * y + 1), lambda x, y: x * y * y + y), (lambda x, y: (x / (x * x + y * y), y / (x * x + y * y)), lambda x, y: math.log(math.hypot(x, y))))
    tall = lambda x, y, z: x * y * z + z * z  # noqa: E731
    space = (tall(1.3, 0.4, 2.1) - tall(1.3 - 1e-6, 0.4, 2.1), tall(1.3, 0.4, 2.1) - tall(1.3, 0.4 - 1e-6, 2.1), tall(1.3, 0.4, 2.1) - tall(1.3, 0.4, 2.1 - 1e-6))
    a(3, all(_alike(_grad(v, 1.3, -0.6), g(1.3, -0.6)) for g, v in three) and close(_gain(lambda x, y: (y * y, x * x), 1.3, -0.6), 2 * 1.3 + 1.2, rel=1e-6) and all(close(q / 1e-6, w, rel=1e-5) for q, w in zip(space, (0.4 * 2.1, 1.3 * 2.1, 1.3 * 0.4 + 4.2), strict=True)), says="(a) x² + 3x + 2y² − y. (b) xy² + y. (c) None. (d) ln r. (e) xyz + z².")
    spin = lambda x, y: (-y, x)  # noqa: E731
    arc = lambda u: (2 * math.cos(math.pi * u / 2), 2 * math.sin(math.pi * u / 2))  # noqa: E731
    a(4, close(_total(spin, arc), 2 * math.pi, rel=1e-6) and close(_total(spin, lambda s: arc(s * s)), 2 * math.pi, rel=1e-6) and close(_total(spin, lambda s: arc(1 - s)), -2 * math.pi, rel=1e-6) and close(_total(spin, _legs((2, 0), (0, 2))), 4, rel=1e-6) and close(2 * math.pi - 4, 2 * (math.pi - 2)), says="(a) 2π. (b) 2π, without a calculation. (c) −2π and π. (d) 4, less by twice the area in between.")
    layers = lambda x, y: (y, 0.0)  # noqa: E731
    one = _total(layers, _legs((0.4, 4.5), (0.4, 5.6), (1.5, 5.6), (1.5, 4.5), (0.4, 4.5)))
    two = _total(layers, _legs((2.9, 3.6), (5.1, 3.6), (5.1, 5.8), (2.9, 5.8), (2.9, 3.6)))
    eight = _total(layers, _legs((1.9, 1.5), (1.9, 2.6), (3.0, 2.6), (3.0, 1.5), (1.9, 1.5), (0.8, 1.5), (0.8, 0.4), (1.9, 0.4), (1.9, 1.5)))
    a(5, one > 0 and close(two, -4 * one, rel=1e-6) and close(eight, 0, abs_=1e-6) and 40 - 10 == 30 and 0 - 10 == -10 and 50 - 10 == 40, says="(a) 30 each. (b) The upper path falls to −10, the lower one rises to 40. (c) 1 positive, 2 negative, 3 zero. (d) Four times as large.")

    first, second = (4218, -1536, 2907, -6131, 554), (4216, -1540, 3009, -6133, 553)
    a(6, sum(first) == 12 and rounds_to(8 * math.sqrt(6), "19.6") and sum((2, 3, 1, 4, 2)) == 12 and 100000 + 4218 - 2 - 1536 - 3 == 102677 and sum(second) == 105 and 4216 - 1540 - 2675 == 1 and 2675 + 3009 - 6133 + 553 == 104, says="(a) 0, and it is +12 mm. Allowed are 19.6 mm, so yes. (b) 102.677 m. (c) In C to D, D to E or E to A. (d) A staff with a wrong scale.")
    at_wire = lambda r: 2000 / (r * math.log(3e-3 / r)) / 1e6  # noqa: E731
    best = min((k * 1e-6 for k in range(100, 2900)), key=at_wire)
    a(7, _all([(math.log(6), "1.792"), (2000 / 1.792, "1116"), (at_wire(0.5e-3), "2.23"), (at_wire(1e-4), "5.9"), (best * 1e3, "1.10"), (at_wire(best), "1.81"), (at_wire(2e-3), "2.47")]), says="(a) c ln 6 = 1.792c, along any way. (b) 2.23 million V/m. (c) No, the field at a thinner wire is stronger. (d) 1.10 mm.")
    a(8, close(0.5 * 0.02 * 0.25**2 * 1000, 0.625), says="(a) 0.625 mJ, from the magnets. (b) Zero from weight and magnets, minus the friction. (c) It needs at least 0.625 mJ to get back, so it stops before the start. (d) No. (e) Its field changes with time, and the power station pays.")
    beat = lambda p, q, r: 7.5 * 70 - (p + q) / 2 * 30 - (q + r) / 2 * 40  # noqa: E731
    a(9, close(beat(80, 120, 100), -6875) and rounds_to(6875 * 1.333e-4, "0.92") and rounds_to(6875 * 1.333e-4 * 70 / 60, "1.07") and close(beat(120, 160, 140), -9675) and rounds_to(9675 / 6875, "1.41"), says="(a) 525, 0, −3,000, −4,400, 0. (b) −6,875: the heart does this work on the blood. (c) 0.92 J, 1.07 W. (d) By 41 per cent.")
    price = lambda r: 5 - 0.08 * r  # noqa: E731
    a(10, close(2 * _area(price, 0, 50), 300, rel=1e-6) and rounds_to(price(50) * 50 * math.pi, "157") and rounds_to(2 * _area(price, 30, 50) + price(30) * 30 * math.pi, "317") and rounds_to((50 * math.pi - 100) / 50, "1.14"), says="(a) 300. (b) 157. (c) 317. (d) The same again. (e) From k = 1.14 on.")
    heat = lambda t, v: (20.8, 8.31 * t / v)  # noqa: E731
    order = (_legs((300, 1), (600, 1), (600, 2)), _legs((300, 1), (300, 2), (600, 2)))
    a(11, all(rounds_to(_total(heat, w), s) for w, s in zip(order, ("9696", "7968"), strict=True)) and all(rounds_to(_total(lambda t, v: (20.8 / t, 8.31 / v), w), "20.2") for w in order), says="(a) R/V and 0, not equal. (b) 9,696 J and 7,968 J. (c) S = c ln T + R ln V. (d) 20.2 J per degree. (e) There is no such number, because heat has no height.")
    mixed = lambda x, y: tuple(3 / (2 * math.pi) * p - 2 / (2 * math.pi) * q for p, q in zip(wheel(x + 1, y), wheel(x - 1, y), strict=True))  # noqa: E731
    knot = lambda t: (-1.9 * math.sin(2 * math.pi * t), -1.2 * math.sin(4 * math.pi * t))  # noqa: E731
    a(12, close(_total(mixed, ring(0, 0, 3, 2)), 1, rel=1e-5) and close(abs(_total(mixed, knot)), 5, rel=1e-4) and close(_total(mixed, ring(4, 0, 1, 1)), 0, abs_=1e-6) and 3 * 2 - 2 * 3 == 0 and close(7.4 - 4.4, 3), says="(a) 1, 5 and 0. (b) All whole numbers, 3m − 2n. (c) Twice round the first and three times round the second. (d) The loop of both ways gives 3, so at least one hole lies between them. (e) 3/(2π) times the first wheel minus 2/(2π) times the second.")
    turn = lambda g: lambda x, y: (-y * g(math.hypot(x, y)) / math.hypot(x, y), x * g(math.hypot(x, y)) / math.hypot(x, y))  # noqa: E731
    r = math.hypot(1.2, 0.9)
    a(13, close(_gain(turn(lambda s: s**-0.5), 1.2, 0.9), 0.5 * r**-1.5, rel=1e-5) and close(_gain(turn(lambda s: 3 * s), 1.2, 0.9), 6, rel=1e-6) and close(_gain(turn(lambda s: 2 / s), 1.2, 0.9), 0, abs_=1e-6) and close(_total(turn(math.exp), ring(0, 0, 1.4, 1.4)), 2 * math.pi * 1.4 * math.exp(1.4), rel=1e-5), says="(a) V is the antiderivative of f. (b) 2πr g(r), only the round part. (c) (r g)′/r. (d) Test: g = c/r. Height: only g = 0. (e) Positive in both, constant in the eye and falling outside.")

    a("paper, money", rounds_to(0.6869 * 0.6974 * 2.0875, "1.0000") and _all([(math.log(0.6869), "-0.3756"), (math.log(0.6974), "-0.3604"), (math.log(2.0875), "0.7360"), (2.4890 / 1.7097, "1.4558")]), says="0.6869 · 0.6974 · 2.0875 = 1.0000.")
    a("paper, three films", close(3 + 2 - 2, 3) and close(3 / 17, 0.176, rel=0.005) and 4 + 1 + 9 + 3 == 9 + 4 + 4 and _alike((-(3 + 2) / 3, -(-3 + 2) / 3, -(-2 - 2) / 3), (-5 / 3, 1 / 3, 4 / 3)), says="4 + 1 + 9 = 14, and 14 + 3 = 17")
    edges = {"AB": 1, "BC": 1, "AC": 2, "CD": 1, "DE": 1, "EF": 1, "FA": 1, "EA": 2}
    round_ = {"AB": 0.6, "BC": 0.6, "AC": 1.2, "CD": 1.8, "DE": 1.8, "EF": 0.6, "FA": 0.6, "EA": 1.2}
    score = dict(zip("ABCDEF", (0, 0.4, 0.8, 0, -0.8, -0.4), strict=True))
    left = lambda flow, dot: sum(v for e, v in flow.items() if e[1] == dot) - sum(v for e, v in flow.items() if e[0] == dot)  # noqa: E731
    a("paper, figure 1", all(close(edges[e], round_[e] + score[e[1]] - score[e[0]]) for e in edges) and all(close(left(round_, s), 0, abs_=1e-9) for s in "ABCDEF") and left(edges, "C") == 2 and close(round_["AB"] + round_["BC"] - round_["AC"], 0, abs_=1e-9), says="So y = 0.6 and q = 1.8.")
    a("paper, the yen", rounds_to(239.3791 * 0.0042, "1.0054"), says="The product is 1.0054.")


# ----- 16.3 divergence, curl and the laplacian -----


def _spread(field, *at, h=1e-5):
    """The divergence of a field in the plane or in space, by differences."""
    s = 0.0
    for k in range(len(at)):
        up, down = list(at), list(at)
        up[k] += h
        down[k] -= h
        s += (field(*up)[k] - field(*down)[k]) / (2 * h)
    return s


def _whirls(field, *at, h=1e-5):
    """The curl of a field in space, by differences."""

    def slope(i, k):
        up, down = list(at), list(at)
        up[k] += h
        down[k] -= h
        return (field(*up)[i] - field(*down)[i]) / (2 * h)

    return slope(2, 1) - slope(1, 2), slope(0, 2) - slope(2, 0), slope(1, 0) - slope(0, 1)


def _lap(v, *at, h=1e-3):
    """The Laplacian of a height: the neighbours minus the middle, over h squared."""
    s = 0.0
    for k in range(len(at)):
        up, down = list(at), list(at)
        up[k] += h
        down[k] -= h
        s += v(*up) + v(*down) - 2 * v(*at)
    return s / h**2


def _repaired(w):
    """One projection step of Stam 1999, Appendix B, on a ring of cells of width 1 (solved wave by wave)."""
    n = len(w)
    out = [(w[(i + 1) % n] - w[i - 1]) / 2 for i in range(n)]
    q = [0.0] * n
    for k in range(1, n):
        c = sum(v * cmath.exp(-2j * math.pi * k * i / n) for i, v in enumerate(out)) / n / (2 * math.cos(2 * math.pi * k / n) - 2)
        q = [v + (c * cmath.exp(2j * math.pi * k * i / n)).real for i, v in enumerate(q)]
    assert all(close(q[(i + 1) % n] + q[i - 1] - 2 * q[i], out[i], abs_=1e-9) for i in range(n))
    return [w[i] - (q[(i + 1) % n] - q[i - 1]) / 2 for i in range(n)], out, q


@page(S + "divergence-curl-and-the-laplacian/")
def _(a):
    gulf = lambda x, y: (0.10 - 0.0002 * x - 0.0004 * y, 0.05 + 0.0006 * x - 0.0001 * y)  # noqa: E731
    area = (100 - 0.02 * 10) * (100 - 0.01 * 10) + 0.4 * 0.6
    a("step 1, the area", close(area, 9970.26) and close(10000 - area, 29.74) and close((0.0002 + 0.0001) * 10, 0.003), says="&= 9970.26 \\end{aligned}$$")
    a("step 2, the sea", close(_spread(gulf, 30, -20, h=1), -0.0003) and rounds_to(math.exp(-1.08), "0.34") and rounds_to(math.exp(-3.24) * 25, "1.0"), says="$$e^{-1.08} = 0.34$$")
    out, saddle, side, wheel = (lambda x, y: (x, y)), (lambda x, y: (x, -y)), (lambda x, y: (y, 0.0)), (lambda x, y: (-y, x))
    spring = lambda x, y: (x / (x * x + y * y), y / (x * x + y * y))  # noqa: E731
    whirl = lambda x, y: (-y / (x * x + y * y), x / (x * x + y * y))  # noqa: E731
    a("step 2, five fields", all(close(_spread(f, 1.2, -0.7), v, abs_=1e-6) for f, v in ((out, 2), (saddle, 0), (side, 0), (wheel, 0), (spring, 0))), says="Only in the first one does the area change.")
    a("step 3, the water sinks", close(0.0003 * 20, 0.006), says="At a depth of 20 metres the water sinks at 6 millimetres a second.")
    a("step 4, the turning", close(_gain(gulf, 5, 5), 0.001, rel=1e-6) and rounds_to(2 * math.pi / 0.0005, "12566") and rounds_to(2 * math.pi / 0.0005 / 3600, "3.5") and all(close(_gain(f, 1.2, -0.7), v, abs_=1e-6) for f, v in ((side, -1), (wheel, 2), (whirl, 0))), says="One full turn needs 2π/0.0005 = 12,566 seconds, three and a half hours.")
    parts = (((-0.15, 0), (0, -0.15)), ((0, -0.5), (0.5, 0)), ((-0.05, 0.1), (0.1, 0.05)))
    a("step 5, three parts", all(close(sum(m[i][k] for m in parts), ((-0.2, -0.4), (0.6, -0.1))[i][k]) for i in (0, 1) for k in (0, 1)), says="It has no divergence and no curl.")
    a("step 7, the neighbours", 12 + 8 + 11 + 13 - 40 == 4 and (12 + 8 + 11 + 13) / 4 - 10 == 1 and (14 + 6 + 9 + 11) / 4 == 10 and (9 + 7 + 8 + 8) / 4 == 8, says="is four times the difference between their *mean* and the middle")
    psi = lambda x, y: math.sin(1.3 * x) * y + x * y * y  # noqa: E731
    made = lambda x, y: (_grad(psi, x, y)[1], -_grad(psi, x, y)[0])  # noqa: E731
    a("step 8, no sources", close(_spread(made, 0.4, 0.9, h=1e-3), 0, abs_=1e-5), says="whatever you took")
    ring = lambda v, x, y, h, n=720: sum(v(x + h * math.cos(2 * math.pi * k / n), y + h * math.sin(2 * math.pi * k / n)) for k in range(n)) / n  # noqa: E731
    a("the circle", close((ring(psi, 0.4, 0.9, 0.01) - psi(0.4, 0.9)) * 4 / 0.01**2, _lap(psi, 0.4, 0.9), rel=1e-3), says="It is the same as with four neighbours.")

    west, east, south, north = (6, 1), (-2, 5), (1, 4), (-3, -2)
    px, qx, qy, py = (east[0] - west[0]) / 4e4, (east[1] - west[1]) / 4e4, (north[1] - south[1]) / 4e4, (north[0] - south[0]) / 4e4
    a("example 1, the storm", close(px, -2e-4) and close(qy, -1.5e-4) and close(px + qy, -3.5e-4) and close(qx - py, 2e-4) and close(3.5e-4 * 1000, 0.35) and rounds_to(1000 / 0.35, "2857") and rounds_to(1000 / 0.35 / 60, "48") and (6 - 2 + 1 - 3) / 4 == 0.5 and (1 + 5 + 4 - 2) / 4 == 2 and close(2 / 1e4, 2 * 1 / 1e4), says="it rises with 3.5 · 10⁻⁴ · 1000 = **0.35 metres per second**")
    lap = (68 + 72 + 71 + 69 - 4 * 74) / 0.005**2
    a("example 2, the chip", close((72 - 68) / 0.01, 400) and close((71 - 69) / 0.01, 200) and rounds_to(math.hypot(400, 200), "447.2") and close(150 * 447.2, 67080) and close(lap, -640000) and close(-150 * lap, 9.6e7) and close(9.6e7 * 0.005 * 0.005 * 0.0005, 1.2) and (63 + 60 + 65 + 64) / 4 == 63 and close(0.4 / 0.005**2, 16000), says="**Answer:** 9.6 · 10⁷ watts per cubic metre, and 1.2 watts in the piece.")
    one, two = (lambda x, y: (5 + 1e-4 * x, -1e-4 * y)), (lambda x, y: (5 - 1e-4 * x, 0.0))
    a("example 3, two maps", close(_spread(one, 300, 200, h=1), 0, abs_=1e-12) and close(_spread(two, 300, 200, h=1), -1e-4, rel=1e-6) and close(1e-4 * 1000, 0.1), says="The clouds are on day B.")

    far = lambda x, y: math.hypot(x, y)  # noqa: E731
    six = (
        (lambda x, y: (3 * x, -2 * y), lambda x, y: (1, 0)),
        (lambda x, y: (x * x, x * y), lambda x, y: (3 * x, y)),
        (lambda x, y: (-(y**3), x**3), lambda x, y: (0, 3 * x * x + 3 * y * y)),
        (lambda x, y: (math.sin(y), math.sin(x)), lambda x, y: (0, math.cos(x) - math.cos(y))),
        (lambda x, y: (math.exp(x) * math.cos(y), math.exp(x) * math.sin(y)), lambda x, y: (2 * math.exp(x) * math.cos(y), 2 * math.exp(x) * math.sin(y))),
        (lambda x, y: (x / far(x, y), y / far(x, y)), lambda x, y: (1 / far(x, y), 0)),
    )
    a(1, all(_alike((_spread(f, x, y), _gain(f, x, y)), g(x, y), abs_=1e-6) for f, g in six for x, y in ((0.7, -1.1), (-0.8, 0.3))), says="(a) 1 and 0. (b) 3x and y. (c) 0 and 3r². (d) 0 and cos x − cos y. (e) $$2e^x\\cos y$$ and $$2e^x\\sin y$$. (f) 1/r and 0. (g) for x < 0.")
    a(2, close(0.8 * 0.9, 0.72) and rounds_to(10 * math.log(0.72), "-3.29") and rounds_to(10 * math.log(0.8), "-2.23") and rounds_to(10 * math.log(0.9), "-1.05") and close(1.25 * 0.8, 1) and close(0.3 / 0.1, 3), says="(a) A: 0 and positive. B: negative and 0. C: 0 and negative. D: 0 and 0. (b) D. (c) −3.29 per second. (d) −3 per second, so 1.5 radians per second with the clock.")
    ball = lambda x, y, z: (2 * z - 2 * y, 2 * x - z, y - 2 * x)  # noqa: E731
    five = ((lambda x, y, z: (x, y, z), 3, (0, 0, 0)), (lambda x, y, z: (-y, x, 5), 0, (0, 0, 2)), (lambda x, y, z: (y * z, x * z, x * y), 0, (0, 0, 0)), (lambda x, y, z: (z, x, y), 0, (1, 1, 1)), (ball, 0, (2, 4, 4)))
    a(3, all(close(_spread(f, 0.3, -0.8, 1.7), d, abs_=1e-6) and all(close(u, v, abs_=1e-6) for u, v in zip(_whirls(f, 0.3, -0.8, 1.7), c, strict=True)) for f, d, c in five) and _alike(ball(1, 0, 0), (0, 2, -2)) and math.hypot(1, 2, 2) == 3, says="(a) 3 and (0, 0, 0). (b) 0 and (0, 0, 2). (c) 0 and (0, 0, 0). (d) 0 and (1, 1, 1). (e) **ω** = (1, 2, 2), the field is (2z − 2y, 2x − z, y − 2x), the curl is (2, 4, 4) = 2**ω**.")
    heights = ((lambda x, y: x * x + y * y, 4), (lambda x, y: x * x - y * y, 0), (lambda x, y: math.exp(x) * math.sin(y), 0), (lambda x, y: math.log(far(x, y)), 0), (lambda x, y: math.sin(3 * x), -9 * math.sin(3 * 0.7)))
    a(4, all(close(_lap(v, 0.7, -1.1), w, rel=1e-4, abs_=1e-4) for v, w in heights) and (44 + 52 + 47 + 61) / 4 == 51 and (44 + 52 + 47 + 61 - 200) / 4 == 1, says="(a) 4. (b) 0. (c) 0. (d) 0. (e) −k² sin(kx). (f) 1.")
    lift = lambda x, y, z: x * x * y + z * z * x - y  # noqa: E731
    slopes = lambda x, y, z: (2 * x * y + z * z, x * x - 1, 2 * z * x)  # noqa: E731
    curled = lambda x, y, z: _whirls(lambda u, v, w: (v * w * w, u * v, math.sin(u * v)), x, y, z, h=1e-3)  # noqa: E731
    walk = lambda t: (0.3 + 0.5 * t, -0.8 + 0.2 * t, 1.7 - t)  # noqa: E731
    a(5, all(close(v, 0, abs_=1e-5) for v in _whirls(slopes, 0.3, -0.8, 1.7)) and close(_spread(curled, 0.3, -0.8, 1.7, h=1e-3), 0, abs_=1e-5) and close((lift(*walk(1e-5)) - lift(*walk(-1e-5))) / 2e-5, sum(p * q for p, q in zip((0.5, 0.2, -1), slopes(0.3, -0.8, 1.7), strict=True)), rel=1e-6), says="Nonsense are (c) and (g). Numbers are (b), (d), (h). Arrows are (a), (e), (f). Always 0 are (d) and (e). (h) is how fast the drifting fish feels the water get warmer.")

    factor, week = (20000 / 60) ** 2, 7 * 86400
    rate = math.log(factor) / week
    a(6, week == 604800 and _all([(factor, "111111"), (math.log(factor), "11.62"), (rate * 1e5, "1.92"), (math.exp(-math.log(factor) / 7) * 100, "19"), (rate * 20 * 86400, "33"), (math.log(2) / 5e-4, "1386"), (math.log(2) / 5e-4 / 60, "23"), (5e-4 / rate, "26"), (math.exp(6.048), "423"), (math.exp(6.05), "424"), (1000 / 424, "2.4"), (424 * 2.36, "1001")]) and close(0.01 / 20, 5e-4), says="(a) 111,111. (b) −1.92 · 10⁻⁵ per second, 19 per cent. (c) 33 metres a day. (d) −5 · 10⁻⁴ per second, 23 minutes. (e) The area stays, but the patch is 424 kilometres long and 2.4 metres wide.")
    shear = lambda x, y: (0.12 * y, 0.0)  # noqa: E731
    lie, dt = math.pi / 2, 1e-3
    when = {}
    for k in range(500000):
        lie += dt * -0.12 * math.sin(lie) ** 2
        for goal in (10, 1):
            if goal not in when and math.degrees(lie) < goal:
                when[goal] = (k + 1) * dt
    a(7, close(_gain(shear, 1, 2), -0.12, rel=1e-6) and rounds_to(2 * math.pi / 0.06, "105") and rounds_to(1 / math.tan(math.radians(10)), "5.671") and rounds_to(1 / math.tan(math.radians(1)), "57.29") and close(when[10], 5.671 / 0.12, rel=2e-3) and close(when[1], 57.29 / 0.12, rel=2e-3) and rounds_to(when[10], "47") and rounds_to(when[1], "477"), says="(a) (0.12y, 0), divergence 0, curl −0.12 per second. (b) 105 seconds, with the clock. (c) −0.12 sin²α, fastest across, not at all along. (d) 47 seconds, 477 seconds. (e) It turns fast across and slowly along, so it is mostly along.")
    stay = 25 * math.log(1.3 / 0.5)
    a(8, close((0.5 - 1.3) / 20, -0.04) and rounds_to(stay, "23.9") and rounds_to(math.log(2.6), "0.9555") and rounds_to(math.exp(-0.9555), "0.3846") and close(1.5 * 2.6, 3.9) and close(1.3 * 1.5 / 0.5, 3.9) and close(1.95 / 5, 0.39) and close(4 * 2.6, 10.4) and close(1.3 / 0.04 * (1 - math.exp(-0.04 * stay)), 20), says="(a) −0.04 per second. (b) 23.9 s. (c) 3.9 per square metre. (d) The same. (e) 0.39 m/s. (f) It has to widen to 10.4 metres.")
    dead, fixed = (((4 * p + q) / 15, (p + 4 * q) / 15) for p, q in ((66, 84), (66, 86)))
    up, down = 25.0, 25.0
    rounds = []
    for _ in range(2):
        up = (66 + down) / 4
        down = (84 + up) / 4
        rounds.append((up, down))
    a(9, _alike(dead, (23.2, 26.8)) and rounds_to(rounds[0][0], "22.75") and rounds_to(rounds[0][1], "26.69") and rounds_to(rounds[1][0], "23.17") and rounds_to(rounds[1][1], "26.79") and round(rounds[1][0], 1) == 23.2 and round(rounds[1][1], 1) == 26.8 and (20 + 24 + 22 + 30 + 28 + 26) / 6 == 25 and rounds_to(fixed[0] - dead[0], "0.13") and rounds_to(fixed[1] - dead[1], "0.53"), says="(a) A = 23.2, B = 26.8. (b) Two rounds. (c) A mean cannot be the highest or the lowest. (d) It ignores the slope from left to right. (e) A by 0.13, B by 0.53.")
    tea = lambda x, y: (-0.2 * x - 3 * y, 3 * x - 0.2 * y)  # noqa: E731
    leaf = _follow(lambda t, u: list(tea(*u)), 0, [3, 0], math.log(6) / 0.2)
    a(10, close(math.hypot(*leaf), 0.5, rel=1e-6) and close(_spread(tea, 1, 1), -0.4, rel=1e-6) and close(_gain(tea, 1, 1), 6, rel=1e-6) and rounds_to(2 * math.pi / 3, "2.1") and rounds_to(math.log(6), "1.792") and rounds_to(math.log(6) / 0.2, "9.0") and rounds_to(3 * 8.96, "26.9") and rounds_to(26.9 / 2 / math.pi, "4.3") and close(0.4 * 0.2 * 10, 0.8), says="(a) Straight in, and a wheel. (b) −0.4 and 6 per second, 2.1 s. (c) 9.0 s, 4.3 rounds. (d) Up, at 0.8 mm/s. (e) They sink faster than the water rises. At the surface it flows outwards.")

    olds = ((lambda x, y: x * y, lambda x, y: (x, -y)), (lambda x, y: -(x * x + y * y) / 2, lambda x, y: (-y, x)), (lambda x, y: math.log(far(x, y)), lambda x, y: (y / (x * x + y * y), -x / (x * x + y * y))))
    swirl = lambda v: lambda x, y: (_grad(v, x, y)[1], -_grad(v, x, y)[0])  # noqa: E731
    thick = lambda x, y: x * x + 3 * y  # noqa: E731
    any_ = lambda x, y: (x * y, y + math.sin(x))  # noqa: E731
    both = lambda x, y: tuple(thick(x, y) * v for v in any_(x, y))  # noqa: E731
    x, y = 0.7, 1.3
    a(11, all(_alike(swirl(v)(x, y), g(x, y), abs_=1e-6) for v, g in olds) and close(_gain(swirl(psi), x, y, h=1e-3), -_lap(psi, x, y), rel=1e-3) and close(_spread(both, x, y), sum(p * q for p, q in zip(any_(x, y), _grad(thick, x, y), strict=True)) + thick(x, y) * _spread(any_, x, y), rel=1e-6), says="(a) The two mixed derivatives cancel. (b) −∇²ψ. (c) The saddle, the wheel, and the whirl 1/r with the clock. (d) ∇ψ stands across the wind; give ψ one value along the wall. (e) 3 m³ per second for each metre of height. (f) **u** · ∇c.")
    free = []
    for dim in (2, 3):
        for n in (-3, -2, -1, 0, 1, 2):
            straight = lambda *at, n=n: tuple(c * math.hypot(*at) ** (n - 1) for c in at)  # noqa: E731
            free.append((dim, n, close(_spread(straight, *(0.7, -1.1, 0.6)[:dim]), 0, abs_=1e-6)))
    powers = [n for n in (-3, -2, -1, 0, 1, 2) if close(_lap(lambda *at, n=n: math.hypot(*at) ** n, 0.7, -1.1, 0.6), 0, abs_=1e-4)]
    a(12, [(d, n) for d, n, zero in free if zero] == [(2, -1), (3, -2)] and powers == [-1, 0], says="(a) By the product rule. (b) 1/r in the plane, 1/r² in space. (c) Flow through a ring or shell, compared with the next one. (d) n = 0 and n = −1. (e) The energy of each charge is k/r, its Laplacian is 0, and sums of such energies have the Laplacian 0 as well.")
    J = ((3, -1), (5, 1))
    seen, grown = [], []
    for k in range(3600):
        c, s = math.cos(math.pi * k / 3600), math.sin(math.pi * k / 3600)
        R = ((c, -s), (s, c))
        K = [[sum(R[m][i] * J[m][n] * R[n][k2] for m in (0, 1) for n in (0, 1)) for k2 in (0, 1)] for i in (0, 1)]
        seen.append((K[0][0] + K[1][1], K[1][0] - K[0][1], ((K[0][0] - K[1][1]) / 2) ** 2 + ((K[0][1] + K[1][0]) / 2) ** 2))
        grown.append(K[0][0])
    small, large = 2 - math.sqrt(5), 2 + math.sqrt(5)
    a(13, all(close(d, 4) and close(c, 6) and close(s, 5) for d, c, s in seen) and rounds_to(large, "4.24") and rounds_to(small, "-0.24") and close(max(grown), large, rel=1e-5) and close(min(grown), small, rel=1e-5) and close(large + small, 4) and close(large * small, -1), says="(a) 4 and 6; the three matrices above. (b) Growing and turning are not changed by a rotation of the axes, and the third part has no divergence and no curl. (c) Other entries, but the same a² + b² = 5. (d) 4.24 and −0.24 per second. (e) Together 4, the divergence.")

    w = lambda x, y: (x - y, x + y)  # noqa: E731
    a("paper, two splits", close(_spread(w, 1, 2), 2, rel=1e-6) and close(_spread(lambda x, y: (-x - y, x + y), 1, 2), 0, abs_=1e-6) and close(_lap(lambda x, y: x * x, 1, 2), 2, rel=1e-4) and close(_lap(lambda x, y: (x * x + y * y) / 2, 1, 2), 2, rel=1e-4), says="So this is a correct split as well.")
    first, out4, q4 = _repaired([4, 0, 0, 0])
    second = _repaired(first)[0]
    third = _repaired(second)[0]
    a("paper, the ring", all(close(p, q, abs_=1e-9) for row, want in ((out4, (0, -2, 0, 2)), (q4, (0, 1, 0, -1)), (first, (3, 0, 1, 0)), (_repaired(first)[1], (0, -1, 0, 1)), (second, (2.5, 0, 1.5, 0)), (third, (2.25, 0, 1.75, 0))) for p, q in zip(row, want, strict=True)), says="The divergence of (3, 0, 1, 0) is (0, −1, 0, 1). *Half of it is still there.*")
    left = {}
    for n in (4, 8, 16):
        wave = [math.cos(2 * math.pi * i / n) for i in range(n)]
        left[n] = sum(p * q for p, q in zip(wave, _repaired(wave)[0], strict=True)) / sum(p * p for p in wave)
    a("paper, what is left", all(close(v, math.sin(math.pi / n) ** 2, rel=1e-6) for n, v in left.items()) and rounds_to(left[4] * 100, "50") and rounds_to(left[8] * 100, "15") and rounds_to(left[16] * 100, "4"), says="50 per cent for four cells, 15 for eight, 4 for sixteen")


# ----- 16.4 surface integrals and flux -----


def _cloth(surface, us, vs, n=60, m=None):
    """The middle and the area arrow of each small piece of a surface."""
    (u0, u1), (v0, v1), m = us, vs, m or n
    du, dv = (u1 - u0) / n, (v1 - v0) / m
    for i in range(n):
        for j in range(m):
            u, v = u0 + (i + 0.5) * du, v0 + (j + 0.5) * dv
            p, q, r, s = surface(u + du / 2, v), surface(u - du / 2, v), surface(u, v + dv / 2), surface(u, v - dv / 2)
            yield surface(u, v), _times([a - b for a, b in zip(p, q)], [a - b for a, b in zip(r, s)])


def _times(a, b):
    """The cross product."""
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def _through(field, *surface, **more):
    """The flux of a field through a surface, in the direction of its area arrows."""
    return sum(sum(f * w for f, w in zip(field(*place), arrow)) for place, arrow in _cloth(*surface, **more))


def _skin(*surface, **more):
    """The area of a surface."""
    return sum(math.hypot(*arrow) for _, arrow in _cloth(*surface, **more))


def _crumpled(m, n):
    """The triangles of a crumpled cylinder with the radius 1 and the height 1: m rings, n points on each circle."""
    at = lambda i, k: (math.cos((2 * k + i) * math.pi / n), math.sin((2 * k + i) * math.pi / n), i / m)  # noqa: E731
    for i in range(m):
        for k in range(n):
            yield at(i, k), at(i, k + 1), at(i + 1, k)
            yield at(i + 1, k), at(i, k + 1), at(i + 1, k + 1)


@page(S + "surface-integrals-and-flux/")
def _(a):
    deg, tau = math.radians, 2 * math.pi
    a("step 1, the net", close(0.25 * 480, 120) and rounds_to(18400 / 120, "153") and rounds_to(0.25 * math.cos(deg(40)), "0.1915") and rounds_to(0.1915 * 480, "91.9") and rounds_to(18400 / 91.9, "200") and 0.23 < 1 - 153 / 200 < 0.25, says="So there are 18,400/91.9 = 200 animals in a cubic metre, and not 153.")
    sail = [v / 2 for v in _times((4, 0, 1), (0, 3, 2))]
    a("step 2, the sail", _alike(sail, (-1.5, -4, 6)) and rounds_to(math.hypot(*sail), "7.37") and close(-2 * sail[2], -12) and close(4 * 3 / 2, sail[2]), says="So 12 grams a second.")
    wall = sum(1 / (1 + ((k + 0.5) / 500 - 1) ** 2) / 500 for k in range(1000))
    a("step 3, the wall", close(wall, math.pi / 2, rel=1e-5) and close(wall / tau, 0.25, rel=1e-5), says="**A quarter of the water reaches the wall.**")
    dome = lambda r: ((lambda u, v: (r * math.sin(u) * math.cos(v), r * math.sin(u) * math.sin(v), r * math.cos(u))), (0, math.pi / 2), (0, tau))  # noqa: E731
    even = lambda x, y, z: (0.0, 0.0, 1.0)  # noqa: E731
    place, arrow = next(iter(_cloth(dome(2)[0], (0.7, 0.7001), (0.4, 0.4001), n=1)))
    a("step 4, the dome", close(_through(even, *dome(2)), 4 * math.pi, rel=1e-3) and all(close(w, 4 * math.sin(0.70005) * p / 2 * 1e-8, rel=1e-3) for w, p in zip(arrow, place)), says="But the wind through it is exactly the wind through the floor.")
    net = lambda h: ((lambda u, v: (u * math.cos(v), u * math.sin(v), h(u))), (0, 1), (0, tau))  # noqa: E731
    growing = lambda x, y, z: (0.0, 0.0, 0.7 + 0.4 * z)  # noqa: E731
    bowl, bag = net(lambda u: 0.5 * (1 - u * u)), net(lambda u: 3 * (1 - u * u))
    a("step 5, two nets", rounds_to(0.7 * math.pi, "2.199") and rounds_to(2.199 + 0.4 * math.pi / 4, "2.513") and rounds_to(2.199 + 0.4 * 3 * math.pi / 2, "4.084") and close(_through(growing, *bowl), 2.513, rel=2e-3) and close(_through(growing, *bag), 4.084, rel=2e-3) and rounds_to(0.1915 / 3, "0.064"), says="= 4.084.")
    a("step 6, the area", close(_skin(*dome(1.5)), tau * 1.5**2, rel=1e-3), says="fold the cloth")
    lamp = lambda h: lambda x, y, z: tuple(v / math.hypot(x, y, z - h) ** 3 for v in (x, y, z - h))  # noqa: E731
    ball = (dome(2)[0], (0, math.pi), (0, tau))
    a("step 7, inside and outside", close(_through(lamp(0.9), *ball, n=120, m=60), 4 * math.pi, rel=2e-3) and close(_through(lamp(3.5), *ball, n=120, m=60), 0, abs_=0.02) and rounds_to(4 * math.pi, "12.566"), says="*through every closed surface round the spring goes 4π*")
    a("step 7, the thumb", 0.0005 < 0.02 * 0.02 / 0.65**2 < 0.0015, says="covers about 0.001")

    film = (lambda u, y: (4 * math.cos(u), y, 4 * math.sin(u)), (0, math.pi), (0, 30))
    sun = [-800 * math.cos(deg(30)), 0, -800 * math.sin(deg(30))]
    parts = [sum(f * w for f, w in zip(sun, arrow)) for _, arrow in _cloth(*film, n=720, m=1)]
    a("example 1, the tunnel", rounds_to(sun[0], "-692.8") and close(sum(p for p in parts if p > 0), 144000, rel=1e-4) and close(sum(p for p in parts if p < 0), -48000, rel=1e-4) and close(sum(parts), 8 * 30 * 400, rel=1e-4) and close(4 / math.sin(deg(30)), 8) and 12 * 30 * 400 == 144000, says="So **144 kilowatts come in** through the sunny side.")
    k = math.sqrt(2 * 9.81 * 20 / 283)
    a("example 2, the door", rounds_to(k, "1.18") and rounds_to(1.18 * 2 / 3, "0.787") and rounds_to(0.787 * 0.6, "0.47") and close(1.2 * 20, 24) and rounds_to(24 * 0.47, "11") and rounds_to(0.5**1.5, "0.354"), says="(c) About 11 kilowatts. (d) Half the height: 35 per cent of the loss remains, against 50.")
    lean = 8 * math.sin(deg(20)), 6 * math.cos(deg(20))
    a("example 3, the rain", math.hypot(6, 8) == 10 and close(10 * 0.6, 6) and rounds_to(math.degrees(math.atan(8 / 6)), "53") and close(9 / 0.6, 15) and 119 < 9 * math.hypot(80, 6) / 6 < 121 and rounds_to(sum(lean), "8.37") and rounds_to(2.74 + 5.64, "8.38") and rounds_to(100 * 8.38 / 6 - 100, "40") and rounds_to(5.64 - 2.74, "2.90") and 2.9 < 3, says="*The can shows 9 millimetres because 9 millimetres have fallen.*")

    s = _times((2, 0, 0), (0, 3, 4))
    a(1, s == (0, -8, 6) and math.hypot(*s) == 10 and -16 + 30 == 14 and rounds_to(math.sqrt(30), "5.48") and rounds_to(5.48 * 10, "54.8") and 3 * -8 + 4 * 6 == 0 and rounds_to(math.degrees(math.acos(14 / 54.8)), "75"), says="(a) (0, −8, 6), 10 square metres. (b) 14 cubic metres per second, along the arrow. (c) Only the sign. (d) 54.8. (e) For example (1, 0, 0). (f) 6 square metres.")
    small = lambda f, u, v: [w / 1e-6 for w in next(iter(_cloth(f, (u - 5e-4, u + 5e-4), (v - 5e-4, v + 5e-4), n=1)))[1]]  # noqa: E731
    u, v = 0.7, 1.9
    a(2, _alike(small(lambda x, y: (x, y, 6 - 2 * x - 3 * y), u, v), (2, 3, 1), rel=1e-5) and _alike(small(lambda u, v: (3 * math.cos(u), 3 * math.sin(u), v), u, v), (3 * math.cos(u), 3 * math.sin(u), 0), rel=1e-5, abs_=1e-6) and _alike(small(lambda u, v: (u * math.cos(v), u * math.sin(v), u), u, v), (-u * math.cos(v), -u * math.sin(v), u), rel=1e-5) and _alike(small(lambda x, y: (x, y, x * y), u, v), (-v, -u, 1), rel=1e-5), says="(a) (2, 3, 1), up. (b) (3 cos u, 3 sin u, 0), out. (c) (−u cos v, −u sin v, u), up and in. (d) (−y, −x, 1), up. (e) It looks inwards. (f) At the tip.")
    hat = (lambda u, v: (u * math.cos(v), u * math.sin(v), 12 * u / 9), (0, 9), (0, tau))
    cup = net(lambda u: u * u)
    a(3, rounds_to(3 * math.sqrt(14), "11.22") and close(_skin(*hat), 135 * math.pi, rel=1e-3) and rounds_to(135 * math.pi, "424") and close(9 / 15 * math.pi * 225, 135 * math.pi) and close(_skin(*cup), math.pi / 6 * (5 * math.sqrt(5) - 1), rel=1e-3) and rounds_to(math.pi / 6 * (5 * math.sqrt(5) - 1), "5.33") and rounds_to(5.33 / math.pi, "1.70"), says="(a) 3√14 = 11.22. (b) 135π = 424 square centimetres. (c) 5.33, which is 1.70 times the shadow. (d) The level one.")
    sides = []
    for k in range(3):
        for end in (0, 1):
            put = lambda p, q, k=k, end=end: tuple([p, q][:k] + [float(end)] + [p, q][k:])  # noqa: E731
            sides.append((put, k, 1 if end else -1))
    cube = lambda f: sum(sign * f(*put((i + 0.5) / 20, (j + 0.5) / 20))[k] / 400 for put, k, sign in sides for i in range(20) for j in range(20))  # noqa: E731
    fields = [lambda x, y, z: (x, y, z), lambda x, y, z: (-y, x, 0), lambda x, y, z: (x * x, 0, 0), lambda x, y, z: (x * y, 0, 0)]
    grown = [sum(_spread(f, (i + 0.5) / 10, (j + 0.5) / 10, 0.5) / 100 for i in range(10) for j in range(10)) for f in fields]
    a(4, _alike([cube(f) for f in fields], (3, 0, 1, 0.5), abs_=1e-9) and _alike(grown, (3, 0, 1, 0.5), rel=1e-6, abs_=1e-6), says="(a) 3. (b) 0. (c) 1. (d) ½. (e) The divergence, added up over the cube, gives the same.")
    a(5, close(_through(lamp(0.3), *ball, n=120, m=60), _through(lamp(-1.1), *ball, n=120, m=60), rel=3e-3) and close(math.hypot(0, 0, math.pi), tau / 2), says="True are (b), (d), (e) and (g).")
    deep, fast = (0.5, 1.2, 1.6, 1.4, 0.6), (0.3, 0.7, 0.9, 0.8, 0.4)
    flow = 3 * sum(d * v for d, v in zip(deep, fast))
    a(6, rounds_to(flow, "11.37") and rounds_to(flow, "11.4") and rounds_to(flow * math.cos(deg(20)), "10.7") and rounds_to((7 / 8) ** 7, "0.393") and close(3 * sum(deep), 15.9) and rounds_to(100 * 15.9 / 11.4 - 100, "39") and 7 / 8 == 0.875, says="(a) 11.4 cubic metres per second. (b) 10.7. (c) ⅞ of the surface speed, at 0.39 of the depth above the ground. (d) It gives 15.9, about 40 per cent too much.")
    c = 10000 / 3600 / 6
    wet = lambda v, w=0.0: (c * 6 * 0.15 + c * abs(v - w) * 0.7) * 120 / v  # noqa: E731
    a(7, rounds_to(c, "0.463") and rounds_to(c * 0.9, "0.417") and rounds_to(c * 1.5 * 0.7, "0.486") and rounds_to(wet(1.5), "72") and rounds_to(wet(6), "47") and rounds_to(84 * 0.463, "38.9") and rounds_to(wet(3, 3), "16.7") and rounds_to(wet(6, 3), "27.8") and all(wet(3, 3) < wet(v, 3) for v in (1, 2, 2.9, 3.1, 4, 9)), says="(a) 0.463 grams. (b) 33 from above and 39 from the front, 72 grams. (c) 47 grams. (d) 38.9 grams, the rain in the air that your front sweeps. (e) 3 metres a second, with 16.7 grams.")
    q = tau * 0.81 * 40
    cone = tau * (1 - math.cos(deg(60)))
    a(8, rounds_to(q, "204") and rounds_to(204 / 500, "0.41") and rounds_to(tau * 0.64 * 40, "161") and rounds_to(161 / 500, "0.32") and rounds_to(100 - 100 * 0.64 / 0.81, "21") and close(cone, math.pi) and rounds_to(q / 2, "102") and rounds_to(102 / 500, "0.20") and close(120 / 180, 2 / 3), says="(a) 204 cubic centimetres a second. (b) 0.41 square centimetres. (c) 0.32: the rule would no longer call it severe. (d) One half, 0.20 square centimetres. (e) Two thirds.")
    b = 200 / tau / 0.27
    a(9, rounds_to(200 / tau, "31.8") and rounds_to(b, "117.9") and rounds_to(117.9 * (1 / 1.5 - 1 / 1.8), "13.1") and rounds_to(-20 + 13.1, "-7") and rounds_to(200 * 0.3 / (0.27 * tau * 2.25), "15.7") and rounds_to(200 * 0.3 / (0.27 * tau * 3.24), "10.9") and close(b * (1 / 1.5 - 1 / 1.8), 200 * 0.3 / (0.27 * tau * 1.5 * 1.8)) and rounds_to(117.9 / 1.5, "78.6"), says="(a) 200 watts, 31.8/r² watts per square metre. (b) 13.1 degrees, so −7 °C. (c) 15.7 and 10.9; the right area is 2π times the product of both radii. (d) At most 78.6 degrees more than outside, if the snow did not melt long before; a flat wall has no limit.")
    w = tau * (1 - math.cos(deg(0.2666)))
    hot = 1361 / math.sin(deg(0.2666)) ** 2
    a(10, rounds_to(w * 1e5, "6.80") and rounds_to(tau / 6.80e-5 / 1000, "92.4") and rounds_to(math.sin(deg(0.2666)), "0.0046530") and rounds_to(hot / 1e7, "6.29") and rounds_to(6.29e7 / 5.67e-8 / 1e15, "1.109") and rounds_to((hot / 5.67e-8) ** 0.25 / 10, "577") and rounds_to(1361 / w / 1e7, "2.00") and rounds_to(2.00 * math.pi, "6.28") and rounds_to(1361 / w * math.pi / 1e7, "6.29"), says="(a) 6.80 · 10⁻⁵, 92,400 Suns. (b) 6.29 · 10⁷ watts. (c) 5,770 kelvins. (d) 6.29 · 10⁷ watts, as much as leaves the Sun's surface.")
    square = sum(1 / (1 + ((i + 0.5) / 100 - 1) ** 2 + ((j + 0.5) / 100 - 1) ** 2) ** 1.5 / 1e4 for i in range(200) for j in range(200))
    far = sum(1 / (1 + ((i + 0.5) / 200) ** 2 + ((j + 0.5) / 200) ** 2) ** 1.5 / 4e4 for i in range(200) for j in range(200))
    a(11, close(square, 4 * math.pi / 6, rel=1e-4) and rounds_to(square, "2.09") and close(far / (4 * math.pi), 1 / 24, rel=1e-4) and math.hypot(12, 5) == 13 and close(0.5 * (1 - 12 / 13), 1 / 26), says="(a) ⅙. (b) 1/24. (c) 1/26. (d) ½ and ½. (e) The lit area grows as fast as the brightness falls.")
    size = lambda m, n: sum(math.hypot(*_times([q - p for p, q in zip(x, y)], [q - p for p, q in zip(x, z)])) / 2 for x, y, z in _crumpled(m, n))  # noqa: E731
    rule = lambda m, n: 2 * m * n * math.sin(math.pi / n) * math.sqrt(1 / m**2 + (1 - math.cos(math.pi / n)) ** 2)  # noqa: E731
    flux = lambda m, n: sum(sum(t * (x[i] + y[i] + z[i]) / 3 for i, t in enumerate(_times([q - p for p, q in zip(x, y)], [q - p for p, q in zip(x, z)])[:2])) / 2 for x, y, z in _crumpled(m, n))  # noqa: E731
    out = lambda n: 2 / 3 * n * math.sin(math.pi / n) * (1 + 2 * math.cos(math.pi / n))  # noqa: E731
    table = [(6, "7.70", "29.6"), (12, "6.71", "31.1"), (24, "6.40", "31.5")]
    a(12, all(close(size(m, n), rule(m, n)) for m, n in ((3, 6), (12, 6), (7, 9))) and all(rounds_to(rule(n, n), p) and rounds_to(rule(n * n, n), q) for n, p, q in table) and rounds_to(tau * math.sqrt(1 + math.pi**4 / 4), "31.6") and all(close(flux(m, n), out(n)) for m, n in ((3, 6), (30, 6), (5, 11))) and rounds_to(out(6), "5.46") and rounds_to(out(24), "6.23") and rounds_to(31.6 / 6.28, "5.0"), says="(a) 2mn triangles, area as above. (b) 7.70, 6.71, 6.40 and 29.6, 31.1, 31.5. (c) The triangles have the wrong direction. (d) ⅔ n sin(π/n)(1 + 2 cos(π/n)), which goes to 2π for every m.")
    at = lambda x, h=(0.4, 0.0, 0.3): [p - q for p, q in zip(x, h)]  # noqa: E731
    pull = [0.0, 0.0, 0.0]
    for place, arrow in _cloth(dome(1)[0], (0, math.pi), (0, tau), n=90, m=60):
        d = at(place)
        pull = [p + math.hypot(*arrow) * q / math.hypot(*d) ** 3 for p, q in zip(pull, d)]
    a(13, all(abs(p) < 0.01 for p in pull) and close((1 / 3) ** 3 / (1 / 3) ** 2, 1 / 3), says="(a) r²dω/cos θ each, with the same θ. (b) They cancel, so the pull is 0. (c) GM/r². (d) Only the inner ball, and the pull is GMr/R³. (e) No.")

    a("paper (a)", close(1000 * 0.01 / 4, 2.5) and close(math.hypot(2, 1.5), 2.5) and rounds_to(1000 * 0.01 * 0.64 / 6.25, "1.02") and rounds_to(0.8**4, "0.41") and close(1000 * 0.01 * 0.64 / 6.25 / 2.5, 0.8**4), says="The factor is 0.41. It is 0.8⁴")
    a("paper (b)", close(_through(even, *dome(1)), math.pi, rel=1e-3), says="So **πi**.")
    a("paper (c)", rounds_to(1 / math.pi, "0.318"), says="**ρ₀ ≤ 1/π = 0.318**")
    a("paper (d)", close(1 / (1 - 0.8), 5) and close((1 + 0.8) / 5, 0.36) and 1 - 0.8**20 < 0.99 < 1 - 0.8**21, says="so **36 per cent**")
    a("the program", rounds_to(0.4 * math.pi / 4, "0.314") and rounds_to(0.4 * 3 * math.pi / 2, "1.885") and rounds_to(tau * (1 - math.cos(deg(45))), "1.840"), says="it is 2π(1 − cos 45°) = 1.840")


# ----- 16.5 the integral theorems -----


_LAKE = [(0, 0), (4, -1), (7, 1), (8, 5), (5, 7), (3, 5), (1, 6), (-1, 3)]


def _acres(corners):
    """The area rule of the app for a list of corners."""
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(corners, [*corners[1:], corners[0]])) / 2


def _balance(corners):
    """Area, and area times the two coordinates of the centre."""
    pairs = [(a, b, a[0] * b[1] - b[0] * a[1]) for a, b in zip(corners, [*corners[1:], corners[0]])]
    return _acres(corners), sum((a[0] + b[0]) * w for a, b, w in pairs) / 6, sum((a[1] + b[1]) * w for a, b, w in pairs) / 6


def _rim(field, corners, n=1000):
    """Add up a field along a closed walk from corner to corner."""
    return _total(field, _legs(*corners, corners[0]), n * len(corners))


def _box(value, xs, ys, n=300):
    """The integral of a number over a rectangle, by midpoints."""
    (a, b), (c, d) = xs, ys
    h, k = (b - a) / n, (d - c) / n
    return sum(value(a + (i + 0.5) * h, c + (j + 0.5) * k) for i in range(n) for j in range(n)) * h * k


@page(S + "the-integral-theorems/")
def _(a):
    pi, tau, deg = math.pi, 2 * math.pi, math.radians
    east, west = [(4, -1), (7, 1), (8, 5), (5, 7), (3, 5)], [(3, 5), (4, -1), (0, 0), (-1, 3), (1, 6)]
    walk = sum(math.dist(p, q) for p, q in zip(_LAKE, [*_LAKE[1:], _LAKE[0]])) / 10
    a("problem, three walks", close(_acres(_LAKE), 47.5) and close(_acres(_LAKE[::-1]), -47.5) and close(_acres(east), 25) and close(_acres(west), -22.5) and close(_acres([*west, (3, 5), *east]), 2.5) and rounds_to(walk, "2.73"), says="so the app shows 25 − 22.5 = 2.5.")
    a("step 2, the lake in winter", close(_rim(lambda x, y: (10 + 0.2 * y, 0), [(0, 0), (400, 0), (400, 300), (0, 300)]), -24000, rel=1e-6), says="and the product is −24,000 joules.")
    a("step 2, the triangle", close(_rim(lambda x, y: (-y * y, 0), [(0, 0), (3, 0), (0, 3)]), 9, rel=1e-5) and close(sum(2 * y * (3 - y) for y in [3 * (k + 0.5) / 3000 for k in range(3000)]) / 1000, 9, rel=1e-5), says="Both sides are 9.")
    a("step 3, the table", _alike([p[0] * q[1] - q[0] * p[1] for p, q in zip(_LAKE, [*_LAKE[1:], _LAKE[0]])], [0, 11, 27, 31, 4, 13, 9, 0], abs_=1e-9), says="The sum is 95, and half of it is **47.5 hectares**.")
    whirl = lambda x, y: (-y / (x * x + y * y), x / (x * x + y * y))  # noqa: E731
    a("step 4, moving a loop", close(_rim(whirl, [(3, -2), (1, 4), (-2, -1)]), tau, rel=1e-4) and close(_rim(whirl, [(1, 1), (4, 1), (2, 5)]), 0, abs_=1e-4) and close(_gain(whirl, 0.7, -1.1), 0, abs_=1e-6), says="And every walk that does not enclose the centre brings 0.")
    a("step 5, stream and ball", rounds_to(4.084 - 2.199, "1.885") and rounds_to(3 * pi / 2, "4.712") and rounds_to(0.4 * 4.712, "1.885"), says="and 0.4 · 4.712 = 1.885.")
    ball = lambda r: ((lambda u, v: (r * math.sin(u) * math.cos(v), r * math.sin(u) * math.sin(v), r * math.cos(u))), (0, pi), (0, tau))  # noqa: E731
    dome = lambda r: (ball(r)[0], (0, pi / 2), (0, tau))  # noqa: E731
    a("step 5, a volume from its skin", close(_through(lambda x, y, z: (x / 3, y / 3, z / 3), *ball(1.7)), 4 / 3 * pi * 1.7**3, rel=2e-3), says="so the volume is R/3 times the skin")
    turn = _whirls(lambda x, y, z: (z, x, y), 0.3, 0.2, 0.9)
    a("step 6, disc and dome", _alike(turn, (1, 1, 1), rel=1e-5) and close(_through(lambda x, y, z: (1, 1, 1), *dome(1.3)), pi * 1.69, rel=2e-3), says="and we get πR² again ✓.")
    far = lambda x, y, z: 1 / math.dist((x, y, z), (1.2, -0.7, 1.9))  # noqa: E731
    around = list(_cloth(*ball(1.5), n=90, m=90))
    mean = sum(far(*p) * math.hypot(*w) for p, w in around) / sum(math.hypot(*w) for _, w in around)
    a("step 8, the mean over a skin", close(mean, far(0, 0, 0), rel=1e-3), says="the mean of V over the skin is exactly the value in the middle.")
    a("example 1", close(1350 / 2700, 0.5) and close(1025 * 0.5, 512.5) and rounds_to(512.5 * 9.81, "5028") and close(1350 - 512.5, 837.5) and rounds_to(350 / 1025, "0.341") and rounds_to(0.341 / 0.5, "0.68") and rounds_to(1025 * 9.81 / 10, "1005.5") and close(1025 * 9.81 * 0.5, 512.5 * 9.81), says="The winch carries 838 kilograms under water")
    wall, hole = _balance([(0, 0), (6, 0), (6, 3), (2, 5), (0, 3)]), _balance([(3.5, 1), (5, 1), (5, 2.5), (3.5, 2.5)])
    net = [p - q for p, q in zip(wall, hole)]
    x, y = net[1] / net[0], net[2] / net[0]
    a("example 2", _alike(wall, (24, 70, 49)) and _alike(hole, (2.25, 9.5625, 3.9375)) and close(net[0] * 480, 10440) and rounds_to(x, "2.779") and rounds_to(y, "2.072") and rounds_to(5 - (x - 2) / 2, "4.61") and rounds_to(math.degrees(math.atan2(x - 2, 5 - y)), "14.9") and rounds_to(6 * math.sin(deg(14.9)), "1.5") and rounds_to(70 / 24, "2.917"), says="(d) At (2.78, 4.61); 14.9° if it is at the top.")
    a("example 3", close(3 * 50, 150) and close((24 - 3) * 50, 1050) and close(1050 + 60, 1110) and close(150 - 24 * 50, -1050) and close(150 - 60, 90), says="= **1,110 grams**.")
    field = lambda x, y: (x - y * y, 3 * x * y)  # noqa: E731
    four = [(0, 0), (3, 0), (3, 2), (0, 2)]
    a(1, close(_rim(field, four), 30, rel=1e-5) and close(_box(lambda x, y: 5 * y, (0, 3), (0, 2)), 30, rel=1e-5) and close(_rim(lambda x, y: (-field(x, y)[1], field(x, y)[0]), four), 33, rel=1e-5) and close(_box(lambda x, y: 1 + 3 * x, (0, 3), (0, 2)), 33, rel=1e-5), says="(a) 30. (b) 5y, 30. (c) 33 both ways. (d) −30; the 33 stays.")
    a(2, close(_acres([(1, 1), (5, 2), (3, 6)]), 9) and close(_acres([(0, 0), (6, 1), (7, 5), (2, 4)]), 20.5) and close(_acres([(0, 0), (7, 5), (6, 1), (2, 4)]), -0.5) and close(_rim(lambda x, y: (0, x), [(1, 1), (5, 2), (3, 6)]), 9), says="(a) 9. (b) 20.5. (c) −0.5: the walk crosses itself. (d) πab. (e) 9.")
    square = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    a(3, close(_rim(whirl, square), tau, rel=1e-4) and close(_rim(lambda x, y: (0, x * x / 2), square), 0, abs_=1e-9), says="(a) false, (b) true, (c) false, (d) true, (e) true, (f) false.")
    ring = [(2 * math.cos(tau * k / 720), 2 * math.sin(tau * k / 720)) for k in range(720)]
    a(4, close(_rim(lambda x, y: (3 * y - math.sin(x * x), 8 * x + math.sqrt(1 + y**4)), ring, 8), 20 * pi, rel=1e-3) and close(_through(lambda x, y, z: (x**3, y**3, z**3), *ball(1)), 12 * pi / 5, rel=2e-3) and close(_through(lambda x, y, z: (y * y, z * z, 3 * z), *dome(2)), 16 * pi, rel=2e-3) and close(_through(lambda x, y, z: (y * z, x * z, x * y), *ball(1.4)), 0, abs_=1e-6) and rounds_to(20 * pi, "62.8") and rounds_to(12 * pi / 5, "7.54") and rounds_to(16 * pi, "50.3") and rounds_to(18 * pi, "56.5"), says="(a) 0. (b) 20π. (c) 12π/5. (d) 0. (e) 16π. (f) 18π.")
    sheet = [[3, -1, 0, 2], [5, 4, 2, 1], [0, -4, 6, -1]]
    a(5, sum(map(sum, sheet)) == 17 and sum(r[0] + r[1] for r in sheet) == 7 and sheet[1][1] + sheet[2][1] == 0 and sheet[1][3] + sheet[2][3] == 0 and close(6 / 0.25, 24), says="(a) 2. (b) 7. (c) −1.5. (d) 24 per square metre, at the 6. (e) The 4 and the −4. (f) Against the clock, about 12 radians per second.")
    lost = lambda ab, d: (500 - ab - 140 - 177, ab - 60 - 118, 140 - 20 - 95, d + 60 + 20 - 278)  # noqa: E731
    a(6, lost(180, 200) == (3, 2, 25, 2) and sum(lost(180, 200)) == 32 == 700 - 668 and lost(220, 200) == (-37, 42, 25, 2) and sum(lost(220, 200)) == 32 and lost(180, 230)[3] == 32 and sum(lost(180, 230)) == 62, says="(a) 32, from the supplies and the houses. (b) 3, 2, 25, 2: dig in C. (c) The meter from A to B shows 40 too much. (d) No. (e) The meters on the rim.")
    spots = [(0, 0), (900, 0), (1200, 800), (200, 1000)]

    def out(winds):
        sides = []
        for k in range(4):
            (p, q), (r, s) = spots[k], spots[(k + 1) % 4]
            u, v = [(winds[k][i] + winds[(k + 1) % 4][i]) / 2 for i in (0, 1)]
            sides.append((u * (s - q) - v * (r - p)) / 1000)
        return sides
    seen = [(160, 40), (170, 60), (130, 50), (120, 30)]
    a(7, _alike(out(seen), (-45, 103.5, 65, -133)) and close(_acres(spots), 880000) and close(sum(out(seen)), -9.5) and rounds_to(9.5e6 * 86400 / 8.8e11, "0.93") and rounds_to(9.1e6 * 86400 / 8.8e11, "0.89") and close(sum(out([*seen[:3], (126, 30)])), -11.9) and rounds_to(11.9e6 * 86400 / 8.8e11, "1.17") and _alike(out([(100, 0)] * 4), (0, 80, 20, -100), abs_=1e-9), says="(a) −45, 103.5, 65, −133; together −9.5. (b) 0.93 mm a day. (c) Rain minus evaporation. (d) 0.89 mm a day. (e) 1.17 mm; a small difference of large numbers.")
    share, gained = 1256 / 20.9e6, 2 * 2.24 / 86400
    a(8, rounds_to(1 / gained / 1e4, "1.9286") and rounds_to(share * 1e5, "6.010") and rounds_to(2.5 * 1.803 / 0.683, "6.6") and rounds_to(2.5 * 3 * share / (2 * share - gained), "6.6") and rounds_to((2 * share - 3 * share * 2.5 / 5.51) * 43200, "1.66") and 1.17 < 6.6 / 5.51 < 1.21, says="(a) By a sphere with the radius r. (b) Shell away, distance shorter. (c) If d < ⅔D. (d) 1/19,286. (e) About 6.6 times water. (f) 1.66 s; half a second of error makes the Earth 20 per cent too heavy.")
    big = 285000 * 9.81 / (1.2 * 75 * 50)
    a(9, rounds_to(big, "621") and rounds_to(big / (tau * 8), "12.4") and rounds_to(big / (tau * 50), "2.0") and 230 < 120 * big / (tau * 50) < 245 and 1 < 200 * 0.3048 / 60 < 1.1 and 2.5 < 500 * 0.3048 / 60 < 2.6, says="(a) 621 m²/s. (b) It can lose its total only over whirling air. (c) 12.4 m/s. (d) Down, 2.0 m/s, 240 m. (e) No: a bag over the end would bring 0.")
    arm = lambda x, y: (-y / 20, math.sqrt(400 - y * y) / 20)  # noqa: E731
    a(10, close(_rim(arm, [(0, 0), (6, 0), (6, 4), (0, 4)]), 1.2, rel=1e-6) and close(_gain(arm, 3, 5), 0.05, rel=1e-5) and close(4.6 * 20 * 6.25, 575), says="(a) (−y, √(400 − y²))/20. (b) 1/20; area = 20 · reading. (c) 1.2, so 24. (d) 575 hectares. (e) The angle of the arm comes back. (f) Ten rounds.")
    star = [(math.cos(deg(144 * k)), math.sin(deg(144 * k))) for k in range(5)]
    a(11, rounds_to(_acres(star), "1.469") and rounds_to(math.sin(deg(144)) / 2, "0.2939") and rounds_to(2.5 * 0.382**2 * math.sin(deg(72)), "0.347") and rounds_to(5 * 0.382 * math.sin(deg(36)), "1.123") and rounds_to(1.469 - 0.347, "1.12"), says="(a) 1.469. (b) 0.347. (c) 1.123; the middle is counted twice. (d) By taking out loops. (e) Three times the area; the difference of the halves; equal parts on the left and on the right.")
    bent = lambda x, y: x * x - y * y  # noqa: E731
    size = lambda f, x, y: sum(v * v for v in _grad(f, x, y))  # noqa: E731
    more = lambda x, y: bent(x, y) + 0.4 * x * (1 - x) * y * (1 - y)  # noqa: E731
    a(12, _box(lambda x, y: size(bent, x, y), (0, 1), (0, 1), 40) < _box(lambda x, y: size(more, x, y), (0, 1), (0, 1), 40) and close(_box(lambda x, y: size(more, x, y) - size(bent, x, y) - size(lambda p, q: more(p, q) - bent(p, q), x, y), (0, 1), (0, 1), 60), 0, abs_=1e-4), says="(a) Product rule. (b) w = 0 on the skin, ∇²w = 0 inside. (c) The total of ∇w · ∇w is 0. (d) One, up to a constant; none if the heaters do not fit to the flow through the skin. (e) The mixed part brings 0.")
    a(13, rounds_to(2.73**2 / (4 * pi) * 100, "59.3") and rounds_to(47.5 / 59.3, "0.80") and rounds_to(9 / (4 * pi) * 100, "71.6") and 47.5 < 59.3, says="(a) Two fields with the bracket 1. (b) Dot product with lengths r and 1. (c) A ≤ L²/(4π). (d) 59.3 hectares; 80 per cent. (e) Impossible: at most 71.6 hectares.")
    slab = lambda f: 12 * _corner(f)  # noqa: E731
    a("paper, the pyramid", close(slab(lambda t: 12.5 * t * t), 12.5, rel=1e-3) and close(slab(lambda t: 125 / 3 * t**3), 25, rel=1e-3) and close(3 * 16 / 6, 8) and close(25 - 10 * (1 + 0.75**2), 9.375) and rounds_to(4.189 - 2.536, "1.653") and rounds_to(4.189 - 4.187, "0.002"), says="Both are in the table ✓.")


def _corner(f, n=400):
    """The integral of f(1 − u − v) over the triangle with the corners (0, 0), (1, 0), (0, 1)."""
    return sum(f((k + 0.5) / n) * (1 - (k + 0.5) / n) for k in range(n)) / n


# ----- 16.6 conservation laws -----


def _border(left, right):
    """The speed of a border between two states, each given as (stock, flow)."""
    return (left[1] - right[1]) / (left[0] - right[0])


def _slopes(u, x, t, h=1e-4):
    """u_t, u_x and u_xx at one place and time."""
    return (u(x, t + h) - u(x, t - h)) / (2 * h), (u(x + h, t) - u(x - h, t)) / (2 * h), (u(x + h, t) - 2 * u(x, t) + u(x - h, t)) / h**2


def _booked(u, flow, dx, dt, steps):
    """A ledger of cells: every border takes from one cell what it gives to the next. Stock and what went in and out."""
    came = went = 0.0
    for _ in range(steps):
        q = flow(u)
        came, went = came + q[0] * dt, went + q[-1] * dt
        u = [v + (q[k] - q[k + 1]) * dt / dx for k, v in enumerate(u)]
    return u, came, went


@page(S + "conservation-laws/")
def _(a):
    pi, exp, root, ln = math.pi, math.exp, math.sqrt, math.log
    behind, jam, ahead = (15, 15 * 90), (140, 0), (20, 20 * 90)
    head, tail = _border(jam, ahead), _border(behind, jam)
    a("step 2, three states", behind[1] == 1350 and ahead[1] == 1800, says="1,800 come out at B")
    a("step 3, the two borders", close(head, -15) and close(tail, -10.8) and close(2.1 / (tail - head), 0.5) and close(62 + head * 0.5, 54.5) and close(62 - 2.1 + tail * 0.5, 54.5), says="The head runs back at 15 and the tail at 10.8 kilometres an hour.")
    a("step 3, the wait", close(2.1 / 15 * 60, 8.4) and close(0.007 / 15 * 3600, 1.68) and close(15 * 140 - 1800, 15 * 20), says="That is **8.4 minutes**.")

    def road(u):
        rule = lambda x, y: min(90 * x, 1800, 15 * (140 - y))  # noqa: E731
        return [rule(x, y) for x, y in zip([15.0, *u], [*u, u[-1]])]

    start = [140.0 if 9.9 <= (k + 0.5) * 0.05 <= 12 else 15.0 for k in range(280)]
    later, came, went = _booked(start, road, 0.05, 1 / 3600, 900)
    middle = lambda u, up: next(((k + 0.5 + (80 - u[k]) / (u[k + 1] - u[k])) * 0.05 for k in range(279) if (u[k + 1] > 80 >= u[k] if up else u[k] > 80 >= u[k + 1])))  # noqa: E731
    a("step 3, a road of cells agrees", close(middle(later, True), 9.9 - 2.7, abs_=0.03) and close(middle(later, False), 12 - 3.75, abs_=0.05) and close(sum(later) - sum(start), (came - went) / 0.05, abs_=1e-6), says="The tail goes back by 1.8 kilometres in every ten minutes")
    cells, flows = [40, 30, 20, 35, 25], [12, 9, 14, 10, 8, 5]
    a("step 4, the ledger", _booked(cells, lambda u: flows, 1, 1, 1)[0] == [43, 25, 24, 37, 28] and sum(cells) == 150 and 150 + 12 - 5 == 157, says="150 before and 157 after")
    bell = lambda x, t: exp(-x * x / (4 * 0.3 * t)) / root(4 * pi * 0.3 * t)  # noqa: E731
    at = _slopes(bell, 0.7, 1.1)
    a("step 6, downhill", close(at[0], 0.3 * at[2], rel=1e-4), says="*There is the diffusion equation.*")
    c = root(9.81 * 25)
    high, fast = (lambda x, t: 0.1 * exp(-((x - c * t) ** 2) / 50)), (lambda x, t: c / 25 * 0.1 * exp(-((x - c * t) ** 2) / 50))
    h, w = _slopes(high, 3, 0.2), _slopes(fast, 3, 0.2)
    a("step 7, two ledgers", close(h[0], -25 * w[1], rel=1e-4) and close(w[0], -9.81 * h[1], rel=1e-4), says="Now you know that the number is 1.")
    m, big = 0.1 / 3600, 0.00002
    deep = root(2 * big * 0.21 / m)
    a("example 1", rounds_to(m * 1e5, "2.78") and rounds_to(2 * big * 0.21 * 1e6, "8.4") and rounds_to(0.302**0.5, "0.55") and rounds_to(2 * deep, "1.1") and close(0.21 - m / big * (deep * deep - deep * deep / 2), 0, abs_=1e-12) and rounds_to(root(1 / 0.21), "2.18"), says="at most **1.1 millimetres** thick")
    q = 30 / 3.3
    a("example 2", close(0.24 / 0.8, 0.3) and close(0.12 / 0.04, 3) and rounds_to(q, "9.1") and close(30 / 0.3, 100) and rounds_to(20 - 0.3 * q, "17.3") and rounds_to(20 - 3 * q, "-7.3") and close(0.24 * 1.5e6 * 15 / 3.6e6, 1.5), says="**Answer:** 17.3 degrees and −7.3 degrees.")
    wet, runs = (200, 300, 400, 500), (240, 470, 760, 1105)
    a("example 3", all(close(240 * (x / 200) ** (5 / 3), y, rel=5e-3) for x, y in zip(wet, runs)) and close(runs[3] / 500, 2.21) and rounds_to(60000 / 2.21 / 3600, "7.5") and close(_border((500, 1105), (400, 760)), 3.45) and rounds_to(60000 / 3.45 / 3600, "4.8") and close(_border((300, 470), (200, 240)), 2.3) and rounds_to(_border((1100, 1400), (500, 1105)), "0.49") and rounds_to(3.45 / 2.21, "1.56"), says="That is 4.8 hours, and it arrives at about 10:50.")
    a("pitfalls, the mean speed", close((10 * 80 + 20 * 110) / 30, 100) and close((800 * 80 + 2200 * 110) / 3000, 102), says="/3,000 = 102.")

    into, out = [240, 310, 180, 160, 330, 260, 70, 10], [20, 130, 250, 210, 190, 240, 300, 212]
    there = [0]
    for x, y in zip(into, out):
        there.append(there[-1] + x - y)
    people = sum((x + y) / 2 for x, y in zip(there, there[1:]))
    a(1, there[1:] == [220, 400, 330, 280, 420, 440, 210, 8] and max(there) == there[6] and sum(into) == 1560 and sum(out) == 1552 and close(people, 2304) and rounds_to(people / 1560, "1.48"), says="(a) 220, 400, 330, 280, 420, 440, 210, 8. (b) At 16 o'clock, with 440 inside, and not in the hour with most arrivals. (c) The exit counter has missed about 8. (d) 1.48 hours, the mean stay.")
    fades = lambda x, t: 3 * exp(-0.4 * x / 1.7)  # noqa: E731
    a(2, close(-1.7 * _slopes(fades, 2, 0)[1] - 0.4 * fades(2, 0), 0, abs_=1e-6), says="as above. In (f) the poison falls like $$e^{-\\lambda x/v}$$.")
    carried = lambda x, t: exp(-((x - 0.8 * t) ** 2))  # noqa: E731
    one = _slopes(carried, 0.3, 0.5)
    a(3, abs(one[0]) > 0.1 and close(one[0] + 0.8 * one[1], 0, abs_=1e-6) and _slopes(bell, 0, 1)[0] < 0, says="(a) false, (b) true, (c) false, (d) true, (e) false, (f) true.")
    pumped = 5000 / 60
    drop = root(0.25 + 2 * 9.81 * 0.2)
    a(4, rounds_to(pumped / 2.5, "33") and rounds_to(pumped / 2500, "0.033") and close(0.1 / (pumped / 2500), 3) and rounds_to(root(2 * 0.00002 * 3), "0.011") and rounds_to(drop, "2.04") and rounds_to(0.5 / drop, "0.245") and rounds_to(root(0.5 / drop), "0.49"), says="(a) 33 cm/s and 0.033 cm/s. (b) 3 seconds. (c) 0.11 mm, enough. (d) It runs four times as fast. (e) The flow is the same at every height; the jet is 0.49 times as thick.")
    fading = lambda x, t: exp(-0.4 * t) * math.sin(x - 1.3 * t)  # noqa: E731
    boat = lambda x, t: bell(x - 1.3 * t, t)  # noqa: E731
    fan = lambda x, t: x / (t + 1)  # noqa: E731
    f1, f2, f3 = _slopes(fading, 0.4, 0.9), _slopes(boat, 1.2, 0.8), _slopes(fan, 0.7, 0.5)
    a(5, close(f1[0] + 1.3 * f1[1], -0.4 * fading(0.4, 0.9), rel=1e-5) and close(f2[0], -1.3 * f2[1] + 0.3 * f2[2], rel=1e-4) and close(f3[0] + fan(0.7, 0.5) * f3[1], 0, abs_=1e-7), says="(a) carried and fading; (b) carried and spreading; (c) moving apart; (d) S through every ball.")
    a(6, close(230000 / 4000, 57.5) and close(57.5 / 10, 5.75) and close(600000 / 10, 60000), says="(a) $$10\\,y_t = -q_x$$. (b) 230,000 cubic metres; 5.75 metres a year. (c) Connected: the same sand. (d) The heat equation with D = 60,000 m² a year. (e) Four times as long; or carry the sand past the wall.")
    a(7, close(90 / 3, 30) and close(90 / 9, 10) and close(400 / 20, 20) and close(600 / 10, 60) and close(600 / (90 / 4.5), 30), says="(a) $$h_t = -q_x$$; it falls on the side of the wind and grows behind the top. (b) q = ch. (c) 30 and 10 metres a year. (d) After 20 years. (e) After 60 years; cut in half it would come after 30. (f) Make q smaller.")
    grows, shrinks = _border((24, 2400), (160, 1500)), _border((9, 900), (160, 1500))
    queue = -1.5 * grows
    a(8, rounds_to(1500 / 160, "9.4") and rounds_to(grows, "-6.6") and rounds_to(queue, "9.93") and rounds_to(shrinks, "3.97") and rounds_to(queue / shrinks, "2.5") and rounds_to(9.93 / 9.375 * 60, "64") and close(1.5 * _border((24, 2400), (80, 1500)), -24.1, abs_=0.02) and close(queue * 160 + (900 - 1500) * queue / shrinks - 9 * queue, 0, abs_=1e-6), says="(a) 9.4 km/h; −6.6 km/h. (b) 9.9 km; about 64 minutes. (c) At 10:30. (d) No; the queue is less than half as long. (e) More flow at the narrow place, or fewer arrivals.")
    a(9, close(5 - 3.2, 1.8) and close(0.003 * 10, 0.03) and close(0.03 / 0.001, 30), says="(a) 1.8 amperes; a joint stores nothing. (b) dQ/dt = 3 mA, 0.03 coulombs. (c) Two plates, two budgets. (d) 30 amperes. (e) 3 mA and 0: the law is incomplete where charge piles up.")
    heights, counted = (5, 35, 65, 95), (100, 47, 22.6, 12)
    fall = 90 / ln(100 / 12)
    force = 4 / 3 * pi * (0.212e-6) ** 3 * 206.7 * 9.81
    warmth = force * fall * 1e-6
    a(10, rounds_to(fall, "42.4") and all(close(100 * exp(-(z - 5) / fall), n, abs_=2.5) for z, n in zip(heights, counted)) and rounds_to(force * 1e17, "8.09") and rounds_to(8.09 * 4.24 / 10, "3.43") and close(warmth * 1e21, 3.43, abs_=0.01) and rounds_to(8.314 * 293 / warmth / 1e23, "7.1") and rounds_to(8.314 * 288 / (0.029 * 9.81) / 1000, "8.4") and rounds_to(7.05 / 6.02, "1.17"), says="(a) $$c = c_0\\,e^{-wz/D}$$. (b) 42.4 µm. (c) L = kT/F, without the friction. (d) $$8.09 \\cdot 10^{-17}$$ N and $$3.43 \\cdot 10^{-21}$$ J. (e) $$7.1 \\cdot 10^{23}$$. (f) 8.4 kilometres.")
    q = lambda s: 100 * s * (1 - s)  # noqa: E731
    news = lambda s: 100 * (1 - 2 * s)  # noqa: E731
    green = lambda x, t: 0.5 - x / (200 * t)  # noqa: E731
    g = _slopes(green, 0.4, 0.02, 1e-5)
    a(11, _alike([news(0.2), news(0.5), news(0.8)], [60, 0, -60], abs_=1e-9) and all(close(x + news(0.2 + 0.2 * x) / 40, 1.5) for x in (0, 0.7, 1.9, 3)) and close(_border((0.2, q(0.2)), (0.8, q(0.8))), 0, abs_=1e-9) and close(g[0] + news(green(0.4, 0.02)) * g[1], 0, abs_=1e-4) and close(140 * q(0.5), 3500) and close(3 + 120 / 60, 5), says="(a) 60, 0, −60 km/h. (b) After 1.5 minutes at kilometre 1.5; it stands still. (c) It spreads, without a wall. (d) s = ½ at the light. (e) 3,500 cars and 100 km/h, both far too much: the rule must be measured.")
    energy = lambda x, t: 0.5 * 9.81 * high(x, t) ** 2 + 0.5 * 25 * fast(x, t) ** 2  # noqa: E731
    stream = lambda x, t: 9.81 * 25 * high(x, t) * fast(x, t)  # noqa: E731
    a(12, close(_slopes(energy, 3, 0.2)[0], -_slopes(stream, 3, 0.2)[1], rel=1e-4) and close(stream(3, 0.2), c * energy(3, 0.2)) and rounds_to(400**0.25, "4.47") and rounds_to(0.5 * 4.47, "2.2") and rounds_to(root(9.81 * 4000) * 3.6, "713") and rounds_to(root(98.1) * 3.6, "36") and rounds_to(root(20), "4.47"), says="(a) $$e_t + (gH\\,hw)_x = 0$$. (b) e = g h², flow c · e. (c) c · e; h grows like $$H^{-1/4}$$. (d) 2.2 metres; 713 and 36 km/h. (e) Steepening, friction, reflection and the form of the coast.")
    young = lambda age, t: exp(0.05 * t) * exp(-0.125 * age)  # noqa: E731
    y = _slopes(young, 4, 2)
    a(13, close(y[0] + y[1], -0.075 * young(4, 2), rel=1e-5) and close(1 / 0.125, 8) and rounds_to(1 / 0.075, "13.3") and rounds_to(1 / 0.045, "22"), says="(a) $$u_t + u_a = -\\mu u$$, speed 1. (b) $$B e^{-\\mu a}$$, B/µ machines, mean age 1/µ = mean life. (c) Mean age 1/(g + µ). (d) 13.3 months. (e) 22 months; count breakdowns per running machine.")

    tall = lambda x, m: exp(-2 * (x - m) ** 2) * 2 / root(2 * pi)  # noqa: E731
    here = tall(0.5, 1.5)
    a("paper, two streams", rounds_to(here, "0.108") and close(here, tall(0.5, -0.5)) and rounds_to(0.027 * 5, "0.135") and rounds_to(-0.081 * 3, "-0.243") and close((0.25 * 5 - 0.75 * 3), -1), says="The speed of both together is flow over stock, −0.108/0.108 = −1.")
    s3, s1 = 0.25 * tall(1, 1.5), 0.75 * tall(1, -0.5)
    a("paper (a)", rounds_to(tall(1, 1.5), "0.484") and rounds_to(tall(1, -0.5), "0.0089") and rounds_to(4 * (s3 - s1), "0.457") and rounds_to(s3 + s1, "0.128") and rounds_to(4 * (s3 - s1) / (s3 + s1), "3.6"), says="and the speed 3.6.")
    a("paper (d)", all(close(0.25 * (v - 5) ** 2 + 0.75 * (v + 3) ** 2, (v + 1) ** 2 + 12) for v in (-4, -1, 0, 2.5)), says="v² + 2v + 13 = (v + 1)² + 12.")
    cloud = lambda x, y: exp(-((x - 2) ** 2 + y * y) / 2)  # noqa: E731
    lost = _spread(lambda x, y: (-y * cloud(x, y), x * cloud(x, y)), 1.3, 0.8)
    a("paper (e)", close(lost, -2 * 0.8 * cloud(1.3, 0.8), rel=1e-5) and close(_spread(lambda x, y: (-y * cloud(x, y), (x - 2) * cloud(x, y)), 1.3, 0.8), 0, abs_=1e-8), says="The cloud does not stay.")


# ----- 16.7 Maxwell's equations -----


def _front(steps, r, size=60):
    """Yee's two lines for a single 1 that runs to the left on a line. E on the marks, H between them."""
    e, h = [0.0] * (size + 1), [0.0] * size
    e[size // 2], h[size // 2 - 1] = 1.0, 1.0
    for _ in range(steps):
        for i in range(1, size):
            e[i] += r * (h[i] - h[i - 1])
        for i in range(size):
            h[i] += r * (e[i + 1] - e[i])
    return e


def _zigzag(s, steps):
    """The size of the wildest pattern of a net: each step gives (2 - s) times the last less the one before."""
    x = [1.0, 1 - s / 2]
    while len(x) <= steps:
        x.append((2 - s) * x[-1] - x[-2])
    return x


@page(S + "maxwells-equations/")
def _(a):
    pi, exp, root, ln, sin, cos = math.pi, math.exp, math.sqrt, math.log, math.sin, math.cos
    eps, mu, c = 8.854e-12, 1.2566e-6, 2.998e8
    point = lambda x, y, z: tuple(3 * v / (4 * pi * eps * (x * x + y * y + z * z) ** 1.5) for v in (x, y, z))  # noqa: E731
    ball = lambda at: (lambda u, v: (at + 2 * sin(u) * cos(v), 1.5 * sin(u) * sin(v), cos(u)))  # noqa: E731
    a("step 2, the count sees only what is inside", close(abs(_through(point, ball(0.4), (0, pi), (0, 2 * pi), n=120)), 3 / eps, rel=2e-3) and close(_through(point, ball(5), (0, pi), (0, 2 * pi), n=120) * eps, 0, abs_=3e-3), says="Strength times area is")
    a("step 2, two plates", rounds_to(1e-6 / eps / 1000, "113"), says="113,000 volts per metre")
    omega = 2 * pi * 80000
    a("step 5, the ring of the brush", rounds_to(omega / 1000, "503") and rounds_to(0.012 * 0.00005 * omega, "0.30"), says="*There are Noor's 0.3 volts.*")
    a("step 6, the new piece in copper", rounds_to(eps * 2 * pi * 50 / 5.8e7 * 1e17, "5"), says="about 5 parts in a hundred thousand million million of the current")
    a("step 8, the speed", rounds_to(eps * mu * 1e17, "1.1126") and rounds_to(root(eps * mu) * 1e9, "3.3356") and rounds_to(1 / root(eps * mu) / 1e6, "299.8"), says="299{,}800{,}000")
    k = 4 * pi * eps
    q = k * 0.0225 * 3e6
    a("example 1", rounds_to(k * 1e10, "1.1126") and rounds_to(q * 1e6, "7.5") and close(q / k / 0.15, 450000) and rounds_to(q * 450000 / 2, "1.7") and close(3e6 * 0.0001, 300), says="The ball holds 7.5 millionths of a coulomb and has 450,000 volts.")
    log = ln(1.9 / 0.3)
    a("example 2", rounds_to(1.9 / 0.3, "6.33") and rounds_to(log, "1.846") and rounds_to(1 / (0.0003 * log) / 10, "181") and rounds_to(log / (2 * pi * eps * c), "110.7") and rounds_to(110.7 / 1.5, "73.8") and rounds_to(1000 / 110.7, "9"), says="with plastic V/I = 74 ohms")
    current = 1 / 1000
    a("example 3", close(100 * current, 0.1) and close(900 * current, 0.9) and close(0.1 - (-0.9), 1) and rounds_to(2 * pi * 50 * 1e-6 * 2, "0.0006"), says="The difference is")
    a(1, True, says="(a) (1), the charge inside. (b) (4), the current. (c) (2), nothing. (d) (3), the rate of the flux. (e) (3) and (4), the two rates.")
    a(2, close(_through(point, ball(5), (0, pi), (0, 2 * pi), n=120) * eps, 0, abs_=3e-3) and max(abs(v) for v in point(3, 0, 0)) > 0 and close(cos(0), 1) and close(sin(0), 0), says="(a) False. (b) True. (c) True. (d) False. (e) False. (f) False.")
    fields = [lambda x, y, z: (200 * x, 0, 0), lambda x, y, z: (-0.3 * y, 0.3 * x, 0), lambda x, y, z: (0, 0.02 * x, 0), lambda x, y, z: (0.1 * x, 0.1 * y, -0.2 * z), lambda x, y, z: (0.1 * x, 0.1 * y, 0.1 * z), lambda x, y, z: (y * z, x * z, x * y)]
    at = (0.7, -0.4, 1.3)
    a(3, rounds_to(_spread(fields[0], *at) * eps * 1e9, "1.77") and rounds_to(_whirls(fields[1], *at)[2] / mu / 1000, "477") and close(_whirls(fields[2], *at)[2], 0.02, rel=1e-6) and close(_spread(fields[3], *at), 0, abs_=1e-8) and _alike(_whirls(fields[3], *at), (0, 0, 0)) and close(_spread(fields[4], *at), 0.3, rel=1e-6) and close(_spread(fields[5], *at), 0, abs_=1e-8) and _alike(_whirls(fields[5], *at), (0, 0, 0)), says="(a) 1.77 · 10⁻⁹ C/m³. (b) 477,000 A/m² along z. (c) Its z-part falls by 0.02 T per second. (d) Yes, and no current here. (e) No. (f) Neither.")
    turn, wide = 3.0, 2.0
    electric = lambda t: (lambda x, y, z: (0, 0, sin(wide * x - turn * t)))  # noqa: E731
    magnetic = lambda t: (lambda x, y, z: (0, -wide / turn * sin(wide * x - turn * t), 0))  # noqa: E731
    h, t = 1e-5, 0.4
    rate = lambda field: tuple((p - q) / (2 * h) for p, q in zip(field(t + h)(*at), field(t - h)(*at)))  # noqa: E731
    a(4, _alike(_whirls(electric(t), *at), tuple(-v for v in rate(magnetic)), abs_=1e-5) and _alike(_whirls(magnetic(t), *at), tuple(v * (wide / turn) ** 2 for v in rate(electric)), abs_=1e-5) and close(_spread(electric(t), *at), 0, abs_=1e-8) and rounds_to(c / 1e8, "3.0") and abs(_spread(lambda x, y, z: (sin(wide * x), 0, 0), *at)) > 0.1, says="(a) Yes. (b) kE₀ = ωB₀. (c) kB₀ = μ₀ε₀ωE₀. (d) c, and E₀ = cB₀. (e) 3.0 metres. (f) Sentence (1).")
    spin = 2 * pi * 50
    flux = lambda t: 100 * 0.1 * 0.02 * cos(spin * t)  # noqa: E731
    most = max(abs(flux(j / 1e5 + 1e-7) - flux(j / 1e5 - 1e-7)) / 2e-7 for j in range(2001))
    a(5, close(flux(0), 0.2) and rounds_to(most, "62.8") and rounds_to(0.2 * spin, "62.8") and close(flux(0.005), 0, abs_=1e-12), says="(a) 0.2 cos(314t). (b) 62.8 volts. (c) Most when edge on, none when straight across. (d) **v** × **B**. (e) They double.")
    ground = 130 * eps
    a(6, rounds_to(ground * 1e9, "1.15") and rounds_to(1.151e-9 * 5.1e14 / 1000, "587") and rounds_to(95 * eps * 1e10, "8.4") and rounds_to(95 / 130 * 100, "73") and rounds_to(1.15e-9 / 2e-12, "575") and rounds_to(1.8 * 130 / 10, "23") and exp(-3600 / 575) < 0.003 and rounds_to(exp(-1), "0.37"), says="(a) Minus, 1.15 · 10⁻⁹ C/m². (b) 587,000 coulombs. (c) 8.4 · 10⁻¹⁰ C/m², plus, 73 per cent. (d) About ten minutes, so it is constantly refilled. (e) The body is a conductor, and the air delivers nearly nothing.")
    fast = 2 * pi * 13.56e6
    reach = 5 * root(5 ** (2 / 3) - 1)
    a(7, rounds_to(fast / 1e6, "85.2") and rounds_to(4 * 0.0028 * 1.9e-6 * fast, "1.8") and rounds_to(fast / omega / 10, "17") and close(0.0028 / 0.00005, 56) and 9400 < 56 * fast / omega < 9550 and rounds_to(5 ** (2 / 3), "2.924") and rounds_to(reach, "6.9") and rounds_to(401**1.5 / 10, "803") and rounds_to(9.5e-6 / 8030 * 1e9, "1.2") and rounds_to(1.9e-6 / (9.5e-6 / 8030) / 100, "16") and 0.012 / 1.9e-6 > 6000, says="(a) 1.8 volts. (b) 170 times faster and 56 times the area. (c) 6.9 centimetres. (d) 1,600 times. (e) Ring currents in the metal keep B out.")
    lost = mu * 0.03
    a(8, rounds_to(lost * 1e8, "3.8") and rounds_to(lost / 0.06 * 1e7, "6.3") and rounds_to(50000 * lost / 0.06, "0.031") and rounds_to(200 * 0.031 * 0.00004 * 314, "0.08"), says="(a) 0. (b) 3.8 · 10⁻⁸ tesla metres. (c) 0.031 tesla, 0.08 volts. (d) It does nothing. (e) The return wire goes past the ring. (f) No, nothing changes.")
    skin = 1e5 / (2 * pi * 0.009)
    small = 10 / (2 * pi * 0.001)
    a(9, rounds_to(skin / 1000, "1768") and rounds_to(mu * skin, "2.22") and rounds_to(1.768 * 2.22 / 2, "1.96") and rounds_to(small, "1592") and rounds_to(mu * small, "0.0020") and rounds_to(mu * small**2 / 2, "1.6") and rounds_to(skin / small / 10, "111") and rounds_to(1.11**2, "1.23"), says="(a) 2.22 tesla and 0. (b) Inwards. (c) 1.96 million newtons per square metre. (d) 1.6 newtons, and a million times. (e) No, always inwards.")
    seep = lambda s, n: root(2 / (mu * s * 2 * pi * n))  # noqa: E731
    a(10, rounds_to(81 * eps * 2 * pi * 76 / 4 * 1e8, "8.6") and rounds_to(1 / (mu * 4) / 1000, "199") and rounds_to(seep(4, 76), "28.9") and rounds_to(seep(4, 20000), "1.78") and rounds_to(ln(1e5), "11.5") and rounds_to(11.5 * seep(4, 76), "332") and rounds_to(11.5 * seep(4, 20000), "20") and rounds_to(seep(5.8e7, 50) * 1000, "9.3") and rounds_to(3e5 / 76 / 100, "39"), says="(a) 8.6 · 10⁻⁸, yes. (b) The diffusion equation. (c) 28.9 and 1.78 metres. (d) 332 and 20 metres. (e) Few words and a huge aerial. (f) 9.3 millimetres; the inside carries nothing.")
    e, b = (lambda x, y, z: (y * z + x, x * x - z, sin(y) + x * z)), (lambda x, y, z: (z * z, x * y, cos(x) - y))  # noqa: E731
    left = _spread(lambda *p: _times(e(*p), b(*p)), *at)
    dot = lambda p, q: sum(v * w for v, w in zip(p, q))  # noqa: E731
    wire = mu * 4.35 / (2 * pi * 0.0002)
    a(11, close(left, dot(b(*at), _whirls(e, *at)) - dot(e(*at), _whirls(b, *at)), rel=1e-6) and close(230 / 5, 46) and rounds_to(wire, "0.00435") and rounds_to(46 * 0.00435 / mu / 100, "1592") and rounds_to(46 * wire / mu * 2 * pi * 0.0002 * 5 / 1000, "1.0") and rounds_to(root(2000 / (eps * c)), "868") and rounds_to(root(2000 / (eps * c)) / c * 1e6, "2.9"), says="(b) Flow **E** × **B**/μ₀, source −**E** · **J**. (c) 46 V/m along the wire, 0.00435 T round it. (d) 159,200 W/m² inwards, in all 1,000 watts. (e) 868 V/m and 2.9 · 10⁻⁶ T.")
    up = lambda x: 0.2 + 3 * x  # noqa: E731
    through = lambda x: 0.05 * _area(up, x, x + 0.04, 200)  # noqa: E731
    a(12, close((up(1.04) - up(1)) * 2 * 0.05, 0.012) and close((through(1 + 2e-5) - through(1 - 2e-5)) / 2e-5, 0.012, rel=1e-5) and close(6 * 0.002, 0.012), says="(a) 0.012 volts. (b) 0.012. (c) Sentence (3), 0.012. (d) Both are ℓv(B(x + a) − B(x)). (e) **E** and **B** belong together.")
    passed = lambda t: 0.5 * (t / root(1 + t * t))  # noqa: E731
    a(13, rounds_to(6.626e-34 / 1.602e-19 * 1e15, "4.14") and close(passed(1e6) - passed(-1e6), 1, rel=1e-9), says="(a) $$0 = -m_t$$. (b) −**M** on the right side. (c) −g. (d) 0. (e) 4.14 · 10⁻¹⁵ volt seconds, a step in the current that stays.")
    two = _front(2, 0.5)
    a("paper (a), two half steps", [two[k] for k in (28, 29, 30, 31)] == [0.125, 0.875, -0.125, 0.125] and _front(1, 1.0)[29] == 1 and sum(_front(1, 1.0)) == 1, says="The top has arrived on mark 4, but only with ⅞.")
    a("paper (c) and (d)", _zigzag(8, 4) == [1, -3, 17, -99, 577] and _zigzag(4, 3) == [1, -1, 1, -1] and _zigzag(2, 4) == [1, 0, -1, 0, 1] and max(map(abs, _zigzag(12 * 0.577**2, 400))) < 1.01 < max(map(abs, _zigzag(12 * 0.58**2, 400))), says="r ≤ 1/√3 = 0.577 in space")
    a("paper, condition (7)", rounds_to(root(3), "1.73") and close(root(3) / (1 / root(3)), 3) and rounds_to(root(2), "1.41") and 17 + 32 == 49 and 33 + 32 == 65, says="You have just found 0.577, *three times less*.")


# ----- 16 mixed practice -----


def _facets(*corners):
    """Area arrows of a body made of triangles, whose corners are given against the clock from outside."""
    out = []
    for p, q, r in corners:
        w = _times([b - a for a, b in zip(p, q)], [b - a for a, b in zip(p, r)])
        out.append((p, [v / 2 for v in w]))
    return out


def _sunk(shape, rounds=4000):
    """How far the nine knots of the net sink if each hangs `shape` below the mean of its neighbours."""
    z = [[0.0] * 5 for _ in range(5)]
    for _ in range(rounds):
        for i in range(1, 4):
            for j in range(1, 4):
                z[i][j] = (z[i - 1][j] + z[i + 1][j] + z[i][j - 1] + z[i][j + 1]) / 4 + shape
    return z


@page(S + "mixed-practice/")
def _(a):
    root, ln, exp, pi, sin, cos = math.sqrt, math.log, math.exp, math.pi, math.sin, math.cos
    mu = 1.2566e-6

    # 1 the shortest way, each one also walked or counted by foot
    snail = lambda s: ((2 * s) * cos(12 * pi * s), 3 * s * cos(8 * pi * s))  # noqa: E731
    ring = lambda r, b=1.0: (lambda s: (r * cos(2 * pi * s), b * r * sin(2 * pi * s)))  # noqa: E731
    whirl = lambda x, y: (-y / (x * x + y * y), x / (x * x + y * y))  # noqa: E731
    ball = lambda u, v: (1 + 0.5 * sin(u) * cos(v), 2 + 0.5 * sin(u) * sin(v), 3 + 0.5 * cos(u))  # noqa: E731
    mean = _area(lambda u: _area(lambda v: (lambda p: p[0] * p[1] + p[2])(ball(u, v)), 0, 2 * pi, 60) * sin(u), 0, pi, 400) / (4 * pi)
    a(1, close(_total(lambda x, y: (y, x), snail), 6, rel=1e-4) and close(_total(lambda x, y: (x * x - y, y * y + x), ring(3)), 18 * pi, rel=1e-5) and close(mean, 5, rel=1e-4) and close(_total(whirl, ring(1, 0.3)), 2 * pi, rel=1e-4) and close(4 * 2 * pi * 2, 16 * pi), says="(a) 6. (b) 18π. (c) 24. (d) The rim, or the flat floor. (e) 5. (f) 4π. (g) 16π. (h) 2π.")
    # 2 the start of the marathon
    a(2, close((0 - 12.5) / (25 - 5), -0.625) and close(300 / 0.625, 480) and close(480 + 300 / 2.5, 600) and close(400 / 0.625 + 400 / 2.5, 800) and close(10000 / 12.5, 800) and close(7500 / 12.5, 600) and rounds_to(10000 / 600, "16.7"), says="(a) 0.625 m/s backwards. (b) After 8 minutes; after 10 minutes. (c) 800 seconds. (d) No; only a larger flow over the line.")
    # 3 six pictures: spreads, turns
    six = [lambda x, y: (x, y), lambda x, y: (-y, x), lambda x, y: (x, -y), lambda x, y: (y, 0), lambda x, y: (x + 2, 0), lambda x, y: (x / (x * x + y * y), y / (x * x + y * y))]
    spread = [_spread(lambda x, y, g=g: g(x, y), 0.7, 0.4) for g in six]
    turn = [_gain(g, 0.7, 0.4) for g in six]
    a(3, _alike(spread, [2, 0, 0, 0, 1, 0]) and _alike(turn, [0, 2, 0, -1, 0, 0]), says="(a) 2, 3, 4, and 6 only without its middle. (b) 1, 3, 5, 6. (c) 2, 3, 4.")
    # 4 the vacuum cleaner
    first = 0.035 / (pi * 0.0175**2)
    a(4, rounds_to(pi * 0.0175**2 * 1e6, "962") and rounds_to(first, "36") and rounds_to(4 * pi * 0.04, "0.503") and rounds_to(0.035 / 0.503, "0.07") and rounds_to(root(0.035 / (8 * pi)), "0.037") and rounds_to(root(0.035 / (4 * pi)) * 100, "5.3") and rounds_to(0.21 * first, "7.6") and rounds_to(400 / 3600, "0.111") and rounds_to(2 * pi * 0.36, "2.26") and rounds_to(11.1 / 2.26, "5") and rounds_to(0.503 / 0.000962, "523") and rounds_to(36.4 / 523, "0.07"), says="(a) 36 and 0.07 m/s. (b) 3.7 cm. (c) Twice the speed, 5.3 cm. (d) No; the total is the same, the shares are not. (e) 5 cm/s; it only collects.")
    # 5 under the tree
    k = 477000
    a(5, rounds_to(100 * 30000 / (2 * pi) / 1000, "477") and close(k / 100, 4770) and rounds_to(k * (1 / 10 - 1 / 10.8) / 10, "353") and rounds_to(k * (1 / 10 - 1 / 11.8) / 10, "728") and close(k / 5, 95400) and close(k / 50, 9540) and rounds_to((95400 - 9540) / 1000, "86") and rounds_to(k / 10.4**2 / 10, "441") and rounds_to(4410 * 0.8 / 10, "353"), says="(a) 477,000/r²; 4,770 V/m. (b) 477,000/r. (c) 3,530 and 7,280 volts. (d) Feet together; across. (e) About 86,000 volts.")
    # 6 five notebooks
    a(6, close(_area(lambda x: 2 * x, 0, 1), 1) and close(3 * 0.5**2, 0.75) and _all([(0.2 * 12**2, "28.8"), (0.2 * 4**2, "3.2"), ((28.8 + 3.2) / 2, "16.0"), (0.2 * 8**2, "12.8")]) and close(16 / 12.8, 1.25) and close(_total(lambda x, y: (0, x), ring(2)) - _total(lambda x, y: (0, x), ring(1)), 3 * pi, rel=1e-5), says="(a) Right. (b) The push is no field of places; it costs 25 % more. (c) The inner rim counts −π. (d) Only closed surfaces. (e) A lamp is a source.")
    # 7 the glacier, the way of the rucksack also walked
    deep = lambda x: 1.2 * x if x < 6000 else 7200 - 2.4 * (x - 6000)  # noqa: E731
    years = _area(lambda x: 120 / deep(x), 3000, 7500, 20000)
    a(7, close(6000 * 1000 * 1.2, 7.2e6) and close(7.2e6 / 120000, 60) and close(7.2e6 / 3e6, 2.4) and close(deep(7500), deep(3000)) and rounds_to(ln(2) / 0.01, "69") and rounds_to(ln(2) / 0.02, "35") and rounds_to(years, "104") and close(3 - 2.4, 0.6), says="(a) 7.2 million m³; 60 m a year. (b) 2.4 metres. (c) 1.5 km below the snow line. (d) After about 104 years. (e) It gets 0.6 m thinner each year.")
    # 8 the roof
    flat = {(i, j): (5 * (4 - i) * (4 - j) + 2 * i * (4 - j) + 5 * i * j + 2 * (4 - i) * j) / 16 for i in range(5) for j in range(5)}
    rest = max(abs(flat[i, j] - (flat[i - 1, j] + flat[i + 1, j] + flat[i, j - 1] + flat[i, j + 1]) / 4) for i in (1, 2, 3) for j in (1, 2, 3))
    down = _sunk(1.0)
    hollow = lambda p: flat[2, 2] - 4.5 * p < min(flat[1, 3] - 2.75 * p, flat[1, 1] - 2.75 * p, flat[1, 2] - 3.5 * p)  # noqa: E731
    a(8, rest < 1e-12 and [flat[1, 1], flat[1, 2], flat[1, 3], flat[2, 2]] == [3.875, 3.5, 3.125, 3.5] and _alike([down[1][1], down[1][2], down[2][2]], [2.75, 3.5, 4.5]) and rounds_to(0.375 / 1.75, "0.21") and hollow(0.25) and not hollow(0.2) and close(3.5 - 1.125, 2.375) and close(3.125 - 0.6875, 2.4375), says="(a) 3.875, 3.5 and 3.125 as drawn. (b) The rain always runs to the rim. (c) As shown. (d) p > 21 cm; the water feeds the hollow. (e) The smallest load makes a puddle.")
    # 9 the torch
    a(9, close(600 * 0.0003 / 0.02, 9) and close(9 * 0.02 - 9 * 0.02, 0) and close(2**2 / 2, 2), says="(a) 9 volts, then −9. (b) 0; no, energy goes with the square. (c) Light in one half only; two lamps or four diodes. (d) Both double. (e) 0. (f) Your arm.")
    # 10 the bust
    o, p, q, r = (0, 0, 0), (6, 0, 0), (0, 6, 0), (0, 0, 3)
    body = _facets((o, q, p), (o, p, r), (o, r, q), (p, q, r))
    sums = [sum(w[i] for _, w in body) for i in range(3)]
    volume = lambda shift, faces: sum(sum((x - s) * v for x, s, v in zip(c, shift, w)) for c, w in faces) / 3  # noqa: E731
    a(10, [w for _, w in body] == [[0, 0, -18], [0, -9, 0], [-9, 0, 0], [9, 9, 18]] and sums == [0, 0, 0] and close(volume((0, 0, 0), body), 18) and close(volume((1, 5, -7), body), 18) and close(volume((0, 0, 10), body[1:]) - volume((0, 0, 0), body[1:]), -60) and close(10 * 12 / 3, 40), says="(a) A constant wind goes out as it comes in. (b) 18 cm³. (c) Below; 12 cm² of shadow. (d) No. (e) −2**a**; look at the edges. (f) The sum of the arrows is not **0**.")
    # 11 the leak
    air = 5 * 1500 * 400
    a(11, close(air * 1.30 / 1e6, 3.90) and close(5 * 800 * 300 * 0.40 / 1e6, 0.48) and close(3.90 + 0.48, 4.38) and rounds_to(0.48 * 360, "173") and close(air * 0.05 / 1e6, 0.15) and rounds_to(15 / 0.48, "31") and rounds_to(5 / 1.30, "4") and close(1500 * 1500 * 400 * 0.03 / 1e6, 27) and rounds_to(172.8 + 2.7, "176"), says="(a) 3.90 and 4.38 kg/s. (b) 1,730 kg/h. (c) 31 % too large. (d) 27 kg/h more. (e) No excess in the highest rounds.")
    # 12 the hurricane
    w = 0.0000249
    spin = lambda w, big, small: w * (big**2 - small**2) / small  # noqa: E731
    a(12, rounds_to(7.292e-5 * sin(math.radians(20)) * 1e5, "2.49") and rounds_to(2 * pi * w * 4e5**2 / 1e6, "25") and rounds_to(25.03e6 / 314159, "79.7") and rounds_to(spin(w, 4e5, 5e4), "78") and rounds_to(7.292e-5 * sin(math.radians(45)) * 1e5, "5.16") and rounds_to(spin(5.16e-5, 0.3, 0.03) * 1000, "0.15") and rounds_to(10 / spin(5.16e-5, 0.3, 0.03) / 1000, "65") and rounds_to(w * 4e5, "9.96"), says="(a) 25 million m²/s. (b) 79.7 and 78 m/s. (c) Friction. (d) Against the clock, with the clock; ω = 0. (e) No: 0.15 against 10 mm/s.")
    # 13 true or false
    flap = lambda x, y: (y * y, 0)  # noqa: E731
    a(13, close(_gain(lambda x, y: (y, 0), 0.3, 0.4), -1, rel=1e-6) and close(_rim(flap, [(-1, -1), (1, -1), (1, 1), (-1, 1)]), 0, abs_=1e-9) and close(_rim(flap, [(-1, 0), (1, 0), (1, 1), (-1, 1)]), -2, rel=1e-6) and 2**3 == 8, says="(a) F. (b) F. (c) T. (d) F, 8 times. (e) F. (f) T. (g) F. (h) F.")
    # 14 the river
    load = lambda x: 2000 * (1 - exp(-x / 20))  # noqa: E731
    slope = lambda x: (load(x + 1e-4) - load(x - 1e-4)) / 2e-4 / 10  # noqa: E731
    a(14, close(slope(0), 10, rel=1e-4) and rounds_to(slope(20), "3.7") and rounds_to(slope(10), "6.07") and rounds_to(30 * 0.0607, "1.82") and rounds_to(4 - 1.82, "2.2") and rounds_to(load(20), "1264") and close(_area(slope, 0, 20) * 10, load(20), rel=1e-5) and rounds_to(1264 / 200, "6.3"), says="(a) $$b_t + q_x = 0$$. (b) 10 cm and 3.7 cm a year. (c) 2.2 m. (d) 1,264 m³ per metre of width. (e) Dump gravel; the coarse stones stay.")
    # 15 the line
    near = lambda d, r2: 200 * d / r2  # noqa: E731
    swap = root((400 * 0.3 - 8 * 2.25) / 7.7)
    a(15, rounds_to(mu / (2 * pi) * 1e7, "2.0") and close(200 / 50, 4) and rounds_to(200 * (1 / 46 - 1 / 54), "0.64") and close(near(8, 2500), 0.64) and close(near(8, 400), 4) and close(near(8, 800), 2) and rounds_to(near(0.3, 2.25), "27") and rounds_to(near(0.3, 402.25), "0.15") and rounds_to(swap, "3.6") and rounds_to(swap**2, "13.2") and rounds_to(2 / 0.15, "13") and rounds_to(8 / 413, "0.0194") and rounds_to(0.3 / 15.2, "0.0197"), says="(a) 4 millionths of a tesla. (b) 0.64. (c) d/r²; a quarter. (d) A total of 0 is no field of 0. (e) Worse up to 3.6 m, better beyond.")
    # 16 the cube, its shadow averaged over the ball
    shade = lambda u, v: abs(sin(u) * cos(v)) + abs(sin(u) * sin(v)) + abs(cos(u))  # noqa: E731
    middle = _area(lambda u: _area(lambda v: shade(u, v), 0, 2 * pi, 200) * sin(u), 0, pi, 300) / (4 * pi)
    a(16, rounds_to(300 / root(3), "173") and rounds_to(100 * root(2), "141") and close(100 * middle, 150, rel=1e-3) and rounds_to(0.0150 * 1361 * 0.28, "5.7"), says="(a) 100 and 173 cm². (b) 150 cm². (c) Half, and each ray counted twice. (d) 5.7 watts. (e) Rays may enter more than once.")
    # 17 the microphone
    e = 48 / 0.00002
    a(17, close(e, 2.4e6) and rounds_to(8.854e-12 * e * 1e5, "2.1") and close(e * 1e-8, 0.024) and close(48 / 2000, 0.024) and close(2 * e * 1e-8, 0.048) and rounds_to(8.854e-12 * (2 * e) ** 2 / 2, "102") and rounds_to(2.1e-5 * 1.2e6, "25"), says="(a) 2.4 million V/m; 2.1 · 10⁻⁵ C/m². (b) The field stays; 0.024 volts. (c) A current flows. (d) True; but the film is pulled four times as strongly. (e) 25 N/m².")
    # 18 the cave: the table made anew from a ball
    G = 6.674e-11
    table = [[7, 12, 16, 12, 7], [12, 31, 53, 31, 12], [16, 53, 116, 53, 16], [12, 31, 53, 31, 12], [7, 12, 16, 12, 7]]
    d2 = 100 / ((116 / 53) ** (2 / 3) - 1)
    pull = lambda m, d, s: G * m * d / (s * s + d * d) ** 1.5 * 1e8  # noqa: E731
    made = [[round(pull(2.5e6, 12, 10 * math.hypot(i, j))) for j in range(-2, 3)] for i in range(-2, 3)]
    a(18, made == table and sum(map(sum, table)) == 640 and rounds_to(0.00064 / (2 * pi * G) / 1e6, "1.53") and rounds_to(root(d2), "12") and rounds_to(d2, "145.8") and rounds_to(116e-8 * 145.8 / G / 1e6, "2.53") and rounds_to(1 - 12 / root(144 + 28.2**2), "0.61") and rounds_to(root(2500 / pi), "28.2") and rounds_to(1.53 / 0.61, "2.5") and rounds_to(2.53e6 / 2500 / 100, "10") and rounds_to(2.53e6 / 1500 / 100, "17") and rounds_to(2 * (3 * 1012 / (4 * pi)) ** (1 / 3), "12.5") and rounds_to(pull(2.53e6, 12.07, 20), "16"), says="(a) The plain is half of the sky. (b) 1.53 million kg. (c) 12 metres; 2.53 million kg. (d) The sum; it misses what lies outside the table. (e) 1,000 m³; 1,700 m³ with water. (f) No.")
    # 19 the drone
    weight, disc = 11.8, 4 * pi * 0.12**2
    v = root(weight / (2 * 1.2 * disc))
    a(19, rounds_to(1.2 * 9.81, "11.8") and rounds_to(disc, "0.181") and rounds_to(1.2 * 0.181, "0.217") and rounds_to(11.8 / 0.434, "27.2") and rounds_to(v, "5.2") and rounds_to(2 * v, "10.4") and rounds_to(11.8 * 5.2, "61") and rounds_to(61 / root(2), "43") and rounds_to(1.5**1.5, "1.84") and close(weight * v, 0.5 * (1.2 * disc * v) * (2 * v) ** 2), says="(a) 11.8 newtons. (b) w = 2v. (c) 5.2 and 10.4 m/s; 61 watts. (d) 43 watts; 1.84 times. (e) The full weight.")
    # 20 one line of a paper
    long = root(0.000002 / 0.0000021)
    gas = lambda z: (1 - exp(-z / long)) / 0.0000021  # noqa: E731
    bend = lambda z: (gas(z + 1e-3) - 2 * gas(z) + gas(z - 1e-3)) / 1e-6  # noqa: E731
    a(20, rounds_to(long, "0.98") and close(0.000002 * bend(0.7) - 0.0000021 * gas(0.7) + 1, 0, abs_=1e-5) and close(0.000002 * (gas(1e-5) - gas(0)) / 1e-5, long, rel=1e-4), says="(a) Stored, carried, spread, lost, made; m²/s, 1/s, amount per m³ and second. (b) As above. (c) ∇ · **v** = 0; the thinning. (d) The ground swallows. (e) $$c = \\tfrac{s}{\\lambda}(1 - e^{-z/\\ell})$$ with ℓ = 0.98 m; from about the uppermost metre.")
    # 21 the big coil
    a(21, rounds_to(1.5 / mu / 1e6, "1.19") and rounds_to(1.5 / mu / 500 / 10, "239") and rounds_to(1.5**2 / 2 / mu / 1000, "895") and rounds_to(pi * 0.45**2 * 1.7, "1.08") and rounds_to(0.895 * 1.08, "0.97") and rounds_to(97000 / 260, "373") and close(0.7 * 0.3, 0.21) and rounds_to(1.7e6 * 1.4 / 77000, "31") and close(_spread(lambda x, y, z: (0.7 * x, 0.7 * y, -1.4 * z), 0.1, 0.2, 0.3), 0, abs_=1e-8), says="(a) 1.19 million A per metre; 2,390 rounds. (b) 0.97 MJ; 370 litres. (c) 0.21 tesla. (d) 31 times the weight; in front of the tube.")
    # 22 two numbers
    hill = lambda x, y, z: x * x * y + 2 * x * z + 3 * y * z * z  # noqa: E731
    push = lambda x, y, z: (2 * x * y + 2 * z, x * x + 3 * z * z, 2 * x + 6 * y * z)  # noqa: E731
    at = (0.4, -0.7, 1.1)
    steep = [(hill(*[c + (1e-5 if i == j else 0) for j, c in enumerate(at)]) - hill(*[c - (1e-5 if i == j else 0) for j, c in enumerate(at)])) / 2e-5 for i in range(3)]
    a(22, _alike(steep, push(*at)) and _alike(_whirls(push, *at), (0, 0, 0)) and hill(2, 1, -1) - hill(1, 0, 0) == 3 and close(_rim(lambda x, z: (z, 0), [(0, 0), (1, 0), (1, 1), (0, 1)]), -1) and close(_spread(push, *at), 8 * at[1], rel=1e-6), says="(a) a = 2, b = 6; x²y + 2xz + 3yz². (b) 3. (c) The square in the plane y = 0 gives −1. (d) 4. (e) Sources for y > 0, sinks for y < 0.")
    # 23 everything evens out
    kept = lambda t: _area(lambda x: (cos(pi * x) * exp(-pi * pi * t)) ** 2, 0, 1)  # noqa: E731
    tilt = lambda t: _area(lambda x: (pi * sin(pi * x) * exp(-pi * pi * t)) ** 2, 0, 1)  # noqa: E731
    a(23, close((kept(0.1 + 1e-5) - kept(0.1 - 1e-5)) / 2e-5, -2 * tilt(0.1), rel=1e-5) and close(kept(0.1), 0.5 * exp(-0.2 * pi * pi), rel=1e-6), says="(a) No flow through the skin. (b) Product rule. (c) Its rate is −2k times the total of the squared slope. (d) The difference stays 0. (e) They grow without control.")
    # 24 the lake, with the step also exactly
    fast = lambda d: root(9.81 * d)  # noqa: E731
    pace = 2 * pi / (69.0 * 60)
    step = lambda w: root(190) * math.tan(w * 56000 / fast(190)) + root(35) * math.tan(w * 17000 / fast(35))  # noqa: E731
    a(24, rounds_to(fast(153), "38.7") and rounds_to(146000 / 38.7 / 10, "377") and rounds_to(146000 / fast(153) / 60, "63") and rounds_to(0.2 * root(9.81 / 153) * 100, "5") and rounds_to(root(9.81 / 153), "0.253") and rounds_to((56 * 190 + 17 * 35) / 73, "154") and rounds_to(fast(190), "43.2") and rounds_to(fast(35), "18.5") and rounds_to(56000 / 43.2, "1296") and rounds_to(17000 / 18.5, "919") and rounds_to(4430 / 60, "74") and step(pace * 1.005) * step(pace * 0.995) < 0, says="(a) $$h_{tt} = g\\,d\\,h_{xx}$$. (b) u = 0; ω = (π/L)√(gd). (c) 63 minutes. (d) In the middle; 5 cm/s. (e) Yes, 154 m; 74 minutes. (f) The n-th part of the time, for n = 2, 3 and so on.")


# ----- Stage 16 paper lab -----


def _mended(rim, sources=None, cells=None, rounds=400):
    """Fill lost pixels: 4 f - neighbours = source. `cells` are the lost ones, `rim` the known ones. A pixel without a partner has fewer neighbours."""
    f = dict.fromkeys(cells or [(1, 1), (1, 2), (2, 1), (2, 2)], 0.0)
    for _ in range(rounds):
        for i, j in f:
            near = [q for q in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)) if q in f or q in rim]
            f[i, j] = (sum(f[q] if q in f else rim[q] for q in near) + (sources or {}).get((i, j), 0)) / len(near)
    return f


def _row(first, last, steps):
    """One row of pixels: follow the steps, and share the misfit equally."""
    give = (last - first - sum(steps)) / len(steps)
    row = [first]
    for v in steps:
        row.append(row[-1] + v + give)
    return row


def _steps(row):
    return [q - p for p, q in zip(row, row[1:])]


def _stronger(old, new):
    return [p if abs(p) > abs(q) else q for p, q in zip(_steps(old), _steps(new))]


@page(S + "paper-lab/")
def _(a):
    pi, root, ln, exp, cos, sin = math.pi, math.sqrt, math.log, math.exp, math.cos, math.sin
    rim = {(0, 1): 60, (0, 2): 90, (1, 3): 110, (2, 3): 130, (3, 1): 100, (3, 2): 150, (1, 0): 40, (2, 0): 80}
    f = _mended(rim)
    # 1 the hole, 2 the torn edge
    a(1, _alike(list(f.values()), [72.5, 97.5, 92.5, 117.5]) and close(sum(f.values()), 380) and sum(rim.values()) == 760 and min(f.values()) > min(rim.values()), says="(a) As above. (b) 380. (c) a = 72.5, b = 97.5, c = 92.5, d = 117.5. (d) All four are right. (e) No. No pixel in the hole can be darker than the rim.")
    torn = _mended({(-1, 0): 50, (0, 1): 70, (1, 1): 100, (2, 0): 90}, cells=[(0, 0), (1, 0)])
    a(2, _alike(list(torn.values()), [68.75, 86.25]), says="(a) u = 68.75, v = 86.25. (b) Nothing. (c) It is 0, as at an insulated wall. (d) Any even grey will do, and one cannot know which.")
    # 3 one answer only: the matrix and its three factors
    push = lambda v: [4 * v[0] - v[1] - v[2], 4 * v[1] - v[0] - v[3], 4 * v[2] - v[0] - v[3], 4 * v[3] - v[1] - v[2]]  # noqa: E731
    a(3, push([1, 1, 1, 1]) == [2] * 4 and push([1, 0, 0, -1]) == [4, 0, 0, -4] and push([1, -1, -1, 1]) == [6, -6, -6, 6] and _alike(list(_mended(dict.fromkeys(rim, 0)).values()), [0] * 4), says="(a) 0 on the rim, and inside the mean of its neighbours. (b) All are equally large. (c) So this value also stands on the rim, and there it is 0. (d) At the end. Without a rim an even grey remains open. (e) No, only if the hole has a rim.")
    # 4 the total of the squares
    pairs = [((1, 1), (1, 2)), ((1, 1), (2, 1)), ((1, 2), (2, 2)), ((2, 1), (2, 2))]
    touch = {(0, 1): (1, 1), (1, 0): (1, 1), (0, 2): (1, 2), (1, 3): (1, 2), (2, 0): (2, 1), (3, 1): (2, 1), (2, 3): (2, 2), (3, 2): (2, 2)}
    total = lambda g, edge: sum((g[p] - g[q]) ** 2 for p, q in pairs) + sum((g[touch[q]] - edge[q]) ** 2 for q in edge)  # noqa: E731
    flat = dict.fromkeys(f, 95.0)
    odd = {p: flat[p] - f[p] for p in f}
    a(4, close(total(f, rim), 4900) and close(total(flat, rim), 9000) and close(total(odd, dict.fromkeys(rim, 0)), 4100) and _alike(list(odd.values()), [22.5, -2.5, 2.5, -22.5]), says="(a) 4,900. (b) 9,000. (c) The derivative is 2(4a − 100 − b − c). (d) 4,100, and 4,900 + 4,100 = 9,000. (e) No.")
    # 5 the row, 6 the loose loop, 7 the smear
    source = [200, 210, 230, 215, 220]
    new = _row(50, 80, _steps(source))
    a(5, _alike(new, [50, 62.5, 85, 72.5, 80]) and close(2 * new[2] - new[1] - new[3], 35) and 2 * 230 - 210 - 215 == 35 and _alike(_steps(new), [12.5, 22.5, -12.5, 7.5]) and (210 - 50, 215 - 80) == (160, 135), says="(a) 160 and 135. (b) 62.5, 85, 72.5. (c) 35 both times. (d) The third one. 20 and 15 before, 22.5 and 12.5 after.")
    a(6, 60 + (90 - 180) == -30 and 250 + (200 - 180) == 270 and 180 - 60 == 90 - (-30), says="(a) It is flat, −90. The feather gets −30. (b) No. (c) 270, which does not exist. It is cut off at 255. (d) If the rim crosses something uneven in one of the two pictures.")
    smear = _mended({**dict.fromkeys(rim, 0), (1, 0): 1})
    wide = _mended({**{(i, 0): (1 if 5 <= i <= 8 else 0) for i in range(1, 13)}, **{(i, 13): 0 for i in range(1, 13)}, **{(0, j): 0 for j in range(1, 13)}, **{(13, j): 0 for j in range(1, 13)}}, cells=[(i, j) for i in range(1, 13) for j in range(1, 13)], rounds=500)
    a(7, _alike(list(smear.values()), [7 / 24, 1 / 12, 1 / 12, 1 / 24]) and [round(200 * v) for v in smear.values()] == [58, 17, 17, 8] and _all([(wide[6, 1], "0.68"), (wide[6, 3], "0.34"), (wide[6, 6], "0.14")]), says="(a) 7e/24, e/12, e/12, e/24. (b) 58, 17, 17 and 8. (c) Over the whole hole, ever weaker. (d) Keep the rim away from other things, or mix the steps.")
    # 8 the mean, 9 the stronger step
    wall, sheet = [100, 120, 100, 120, 100, 120, 100], [250, 250, 250, 170, 250, 250, 250]
    half = _row(100, 100, [(p + q) / 2 for p, q in zip(_steps(wall), _steps(sheet))])
    clone = _row(100, 100, _steps(sheet))
    a(8, _alike(half, [100, 110, 100, 70, 100, 110, 100]) and _alike(half, [(p + q) / 2 for p, q in zip(wall, clone)]) and clone[3] == 20, says="(a) f\\*. (b) The equation is linear, and the rim is the same. (c) h = 100, 100, 100, 20, 100, 100, 100. The mean is 100, 110, 100, 70, 100, 110, 100. (d) Both have half of their steps.")
    board, dot = [100, 100, 130, 130, 130, 100, 100], [50, 50, 50, 50, 50, 110, 50]
    pick = _stronger(board, dot)
    a(9, _alike(_row(100, 100, _stronger(wall, sheet)), [100, 120, 100, 20, 100, 120, 100]) and pick == [0, 30, 0, 0, 60, -60] and _alike(_row(100, 100, pick), [100, 95, 120, 115, 110, 165, 100]), says="(a) 100, 120, 100, 20, 100, 120, 100. (b) At 130. (c) 100, 95, 120, 115, 110, 165, 100. (d) Steps from one picture add up to the difference of its own ends, here 0. Nothing does this for a mixture. In Problem 5 the rim demanded another difference than the source had.")
    # 10 the small square, once round
    ring = _stronger([0, 30, 0, 0, 0], [0, 0, 40, 0, 0])
    a(10, ring == [30, 40, -40, 0] and sum(ring) == 30 and _all([(math.hypot(30, 5), "30.4"), (math.hypot(10, 20), "22.4"), (math.hypot(30, 20), "36.1")]), says="(a) +30. (b) 0. There is no such picture. (c) It takes the one with the nearest steps. (d) (12) takes (30, 5), (13) takes (30, 20). They are two different rules.")
    # 11 flattening and light, 12 the flower
    skin = [100, 104, 99, 102, 160, 163, 158, 161]
    calm = _row(100, 161, [v if abs(v) > 20 else 0 for v in _steps(skin)])
    a(11, [round(v, 1) for v in calm] == [100, 100.4, 100.9, 101.3, 159.7, 160.1, 160.6, 161] and _all([(0.2**0.2, "0.72"), (0.04**0.2, "0.53"), (20**0.2, "1.82"), (ln(1.5), "0.405")]), says="(a) 100, 100.4, 100.9, 101.3, 159.7, 160.1, 160.6, 161. (b) Gone, kept, back again. (c) 0.72, 0.53, 1, 1.82. (d) It stays even. A naive program divides by 0. (e) Equal ratios get equal steps.")
    leaf, petal, seen = (42, 63, 24), (215, 191, 23), (225, 179, 49)
    grey = 0.299 * 42 + 0.587 * 63 + 0.114 * 24
    miss = [grey - c for c in leaf]
    a(12, rounds_to(grey, "52.3") and [round(v) for v in miss] == [10, -11, 28] and [round(p + v) for p, v in zip(petal, miss)] == [225, 180, 51] and [s - p for s, p in zip(seen, petal)] == [10, -12, 26] and close(0.299 * miss[0] + 0.587 * miss[1] + 0.114 * miss[2], 0, abs_=1e-9), says="(a) 52.3. (b) +10, −11, +28. (c) Flat. (225, 180, 51). (d) +10, −12, +26. It fits. (e) The flower has changed its colour, too. (f) Lead the loop through grey places, or cut out exactly.")
    # 13 the rounds by hand
    b, laps = [0.0] * 4, []
    for _ in range(6):
        b[0] = (100 + b[1] + b[2]) / 4
        b[1] = (200 + b[0] + b[3]) / 4
        b[2] = (180 + b[0] + b[3]) / 4
        b[3] = (280 + b[1] + b[2]) / 4
        laps.append(b[:])
    off = [max(abs(t - v) for t, v in zip((72.5, 97.5, 92.5, 117.5), lap)) for lap in laps]
    a(13, laps[0] == [25, 56.25, 51.25, 96.875] and _all([(laps[1][0], "51.88"), (laps[1][1], "87.19"), (laps[1][2], "82.19"), (laps[1][3], "112.34")]) and off[4] > 0.1 > off[5] and close(off[3] / off[4], 4), says="(a) 25, 56.25, 51.25, 96.88. (b) 51.88, 87.19, 82.19, 112.34. (c) A factor of 4 per round. (d) Six.")
    # 14 a large hole
    d = pi / 245
    over = 2 / (1 + sin(d))
    slow, fast = ln(1000) / -ln(cos(d) ** 2), ln(1000) / -ln(over - 1)
    a(14, close(cos(pi / 3), 0.5) and rounds_to(slow / 1000, "42") and rounds_to(fast / 10, "27") and rounds_to(slow * 60000 / 1e9, "2.5") and rounds_to(1.2e9 / (slow * 60000), "0.5") and 73 < 1.2e9 / (270 * 60000) < 75 and rounds_to(over, "1.9747"), says="(a) cos δ. For n = 2 it is ½. (b) ¼. (c) About 42,000. (d) No. It would have half a tick per mean. (e) About 270, with 75 ticks each. (f) 16 times and 8 times.")
    # 15 to 18 his list
    lines = lambda x, y, z: (x * x * y, y * y * z, z * z * x)  # noqa: E731
    at = (0.7, -0.4, 1.3)
    turn = lambda *p: _whirls(lines, *p, h=1e-3)  # noqa: E731
    a(15, close(_spread(turn, *at, h=1e-3), 0, abs_=1e-6) and _alike(_whirls(lambda x, y, z: (2 * x * y + z, x * x, x), *at), (0, 0, 0)) and 6 * 3 + 2 == 20, says="(a) As above. (b) The fourth and the first. (c) A curl has no divergence. (d) A gradient has no curl. (e) All except F, G, H and Ψ.")
    books = lambda t: (lambda x, y, z: (y * t, x * t, 0))  # noqa: E731
    a(16, _alike(_whirls(books(2.5), *at), (0, 0, 0)) and _alike([-(books(1)(*at)[k] - books(0)(*at)[k]) for k in (0, 1)], [-v for v in _grad(lambda x, y: x * y, at[0], at[1])]), says="(a) Both stay the same. (b) **A** = (yt, xt, 0), Ψ = −xy, and both fields are **0**. (c) Not for F, G, H and Ψ. (d) The count says enough, but every x is possible. (e) The brightness. The rim settled it.")
    a(17, all((-r - r == 0) == (r == 0) and -r + r == 0 for r in (-2.0, 0.0, 1.5)), says="(a) It has no divergence. (b) ∇ · **J** = −∂(∇ · **D**)/∂t. (c) ∂ρ/∂t = 0 everywhere. (d) That of (G): ρ = ∇ · **D**. (e) Away; as printed towards it. (f) No, it follows from the others.")
    grow, die = [1.0], [1.0]
    for _ in range(1000):
        grow.append(grow[-1] * 1.001)
        die.append(die[-1] * 0.999)
    a(18, close(grow[-1], exp(1), rel=1e-3) and close(die[-1], exp(-1), rel=1e-3), says="(a) df/dt = (k/ϱ) f. (b) It grows by itself. (c) It dies away as $$e^{-(k/\\varrho)t}$$. (d) That it cools and gives off work. Toasters get hot. (e) No, he calculates with the right sign.")
    # 19 the curl of a curl, 20 the ring
    again = _whirls(turn, *at, h=1e-3)
    heap = lambda x, y, z: 2 * x * y + 2 * y * z + 2 * z * x  # noqa: E731
    slope = [(heap(*[c + (1e-4 if i == j else 0) for j, c in enumerate(at)]) - heap(*[c - (1e-4 if i == j else 0) for j, c in enumerate(at)])) / 2e-4 for i in range(3)]
    laps3 = [_lap(lambda *p, k=k: lines(*p)[k], *at) for k in range(3)]
    a(19, _alike(again, (2 * at[2], 2 * at[0], 2 * at[1]), abs_=1e-4) and _alike([s - q for s, q in zip(slope, laps3)], again, abs_=1e-4), says="(a) Add and subtract $$F_{xx}$$. (b) (2z, 2x, 2y) on both sides. (c) Gradient and Laplacian may be exchanged. (d) Turning, swelling, neighbours.")
    k, m = 4 * pi * 9, 1.0
    wave = lambda x, t: cos(2 * x - 6 * t)  # noqa: E731
    bend = lambda g, x, t: (g(x + 1e-3, t) - 2 * g(x, t) + g(x - 1e-3, t)) / 1e-6  # noqa: E731
    rush = lambda g, x, t: (g(x, t + 1e-3) - 2 * g(x, t) + g(x, t - 1e-3)) / 1e-6  # noqa: E731
    a(20, close(k * bend(wave, 0.3, 0.2), 4 * pi * m * rush(wave, 0.3, 0.2), rel=1e-4), says="(a) k(∇J − ∇²**A**) + 4πμ(∂²**A**/∂t² + ∇ ∂Ψ/∂t) = **0**. (b) The curl. Gradients have none. (c) k∇²**B** = 4πμ ∂²**B**/∂t². (d) It is accelerated towards the neighbours' mean, and beyond. (e) In **C** = ∂**D**/∂t. Without it only ∇²**B** = **0** is left.")
    # 21 the five fields, speeds in units of 10^8
    still = lambda x, t: cos(2 * x) * cos(6 * t)  # noqa: E731
    a(21, close(9 * bend(still, 0.3, 0.2), rush(still, 0.3, 0.2), rel=1e-4) and math.hypot(3, 4) == 5 and 15 / 5 == 3 and 6 / 3 == 2 and close(cos(0.6) * cos(1.2), (cos(0.6 - 1.2) + cos(0.6 + 1.2)) / 2), says="(a) V = √(k/(4πμ)). (b) Every form is allowed. (c) It does not take part. (d) 1, 2 and 4.")
    # 22 a wave of letters
    V, h = 1.7, 1e-5
    F, P = (lambda x, t: cos(x - V * t)), (lambda x, t: V * cos(x - V * t))
    a(22, close(-(F(0.4, 0.3 + h) - F(0.4, 0.3 - h)) / (2 * h) - (P(0.4 + h, 0.3) - P(0.4 - h, 0.3)) / (2 * h), 0, abs_=1e-7), says="(a) kρ = ∇²φ. (b) No, J is free. (c) Both are **0**. (d) Yes, for another reason.")
    # 23 the jar and the coil, 24 the four numbers
    q1, q2 = root(0.506), 7.5e-6 * root(1e-7)
    a(23, _all([(q1, "0.7113"), (root(1e-7) * 1e4, "3.162"), (q2 * 1e9, "2.372"), (q1 / q2 / 1e8, "3.0")]) and close(8.988e9 * 7.5e-6**2, 0.506, rel=2e-3) and close(1 / (4 * pi * 8.854e-12) / 1e-7 / 1e16, 8.988, rel=1e-3), says="(a) Metre · √force and second · √force. v is a speed. (b) 0.711. (c) 2.37 · 10⁻⁹. (d) 3.0 · 10⁸ m/s. (e) V = v.")
    c = 299792458
    a(24, _all([((v / c - 1) * 100, s) for v, s in ((310.74e6, "3.7"), (314.858e6, "5.0"), (298e6, "-0.6"), (308e6, "2.7"))]) and _all([((310.74 / v - 1) * 100, s) for v, s in ((314.858, "-1.3"), (298, "4.3"), (308, "0.9"))]) and rounds_to(math.log10(1.05 / 0.95) / 12 * 100, "0.4") and rounds_to(439.45 / 298, "1.47") and close(310.74 * root(2), 439.45, rel=1e-4) and rounds_to((1 - 299710000 / c) * 100, "0.03") and 2.5 < (c - 299710000) / 29971 < 3 and rounds_to(299710000 * (root(1.0005) - 1) / 1000, "75") and rounds_to((314.858 + 298 + 308) / 3, "307.0"), says="(a) +3.7, +5.0, −0.6, +2.7 per cent. (b) −1.3, +4.3, +0.9 per cent. Yes. (c) About 0.4 per cent. (d) It is 47 per cent above Foucault. (e) 0.03 per cent, nearly three times 1 part in 10,000. The ohm explains almost all of it.")
    # 25 glass and water, 26 gold leaf
    a(25, _all([(1.00029**2, "1.00058"), (1.43**2, "2.04"), (1.52**2, "2.31"), (2.42**2, "5.86"), (1.33**2, "1.77"), (3e8 / 5.5e-7 / 1e14, "5.45"), (2 * 5.45 / 10, "1.1")]), says="(a) k = k₀/D = k₀/i². (b) 1.00058, 2.04, 2.31, 5.86, 1.77. For air, paraffin and diamond. (c) About 10¹⁵ times. (d) The molecules are too heavy to turn so quickly. (e) No, D and i must be measured at the same frequency.")
    p, q, n, r = 0.3, 2.0, 5.0, 1.4
    sway = lambda x, t: exp(-p * x) * cos(q * x + n * t)  # noqa: E731
    mu4 = 2 * p * q * r / n
    kk = mu4 * n * n / (q * q - p * p)
    left = bend(sway, 0.4, 0.3)
    right = mu4 * (rush(sway, 0.4, 0.3) / kk - (sway(0.4, 0.3 + h) - sway(0.4, 0.3 - h)) / (2 * h) / r)
    a(26, close(left, right, rel=1e-4) and rounds_to(50 * ln(10), "115") and rounds_to(377 / 115, "3.3") and _all([(ln(500), "6.2"), (ln(1000), "6.9")]) and rounds_to(115 / 6.9, "17") and rounds_to(115 / 6.2, "19"), says="(a) p = 2πμn/(ϱq). (b) To the left. It becomes weaker to the right, so it grows on its way. (c) From (F). With + before 1/ϱ and qx − nt. p stays. (d) About 3.3 ohms. (e) 17 to 19 times.")
    # 27 sunlight
    W = 83.4 * 1.356 / 0.0929
    E = root(2 * 377 * W)
    far = 149.6e6 / 696000
    a(27, rounds_to(W, "1217") and rounds_to(E, "958") and close(600 * 1.08, 648) and rounds_to(648 / E, "0.68") and rounds_to(far, "215") and rounds_to(far**2 / 100, "462") and rounds_to(13000 / 600, "21.7") and rounds_to(4.13 / 0.193, "21.4") and rounds_to(root(462), "21.5"), says="(a) 1,217 W/m². (b) 958 V/m. (c) 648 V/m, one third too small. (d) 46,200 and 215. (e) No, both are ten times too small.")
