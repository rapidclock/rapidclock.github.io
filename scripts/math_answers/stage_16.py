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
