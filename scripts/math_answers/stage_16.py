"""Answer checks of Stage 16, Vector calculus."""

from __future__ import annotations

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
    a("step 6, the hyperbolas", all(close(x * y, 2, rel=1e-4) for x, y in [_along(lambda x, y: (x, -y), 0.5, 4.0, lambda x, y, e=e: x > e) for e in (1, 2, 3)]), says="They are hyperbolas, one for each c.")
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
    a(5, keeps(lambda x, y: (1, 2 * x), lambda x, y: y - x * x, 0.5, 3) and keeps(lambda x, y: (y, x), lambda x, y: y * y - x * x, 0.5, 2) and keeps(lambda x, y: (x, 2 * y), lambda x, y: y / x**2, 1, 3) and keeps(lambda x, y: (y, -4 * x), lambda x, y: 4 * x * x + y * y, 1, 1), says="(a) y = x² + c. (b) y² − x² = c. (c) y = c x². (d) 4x² + y² = c.")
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
    a(1, 60 * 20 == 1200 and 60 * -30 == -1800 and close(_total(even, _legs((0, 0), (20, 80), (-10, 120))), -3600, rel=1e-6) and close(_total(even, _legs((0, 0), (20, 80), (-10, 120), (0, 0))), 0, abs_=1e-6), says="(a) 1,200 and −1,800, in all −600 J. (b) The constant arrow can be taken out of the sum. (c) −3,600 J, and 0 there and back. (d) No: the air resistance depends on one's own movement and is not a field.")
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
