"""Figures of Stage 7, Complex numbers."""

from __future__ import annotations

import math

from . import Axes, Fig, figure, show


def _at(cx, cy, r, deg):
    """The point at the distance r from (cx, cy) in the direction deg, counter-clockwise from the right."""
    return cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg))


# -- 7.1 why i had to be invented ---------------------------------------------


@figure("whyi-ball")
def _():
    f = Fig(660, 280, "A ball of radius 1 floats in water, seen from the side. The water line runs a little above the centre of the ball. The depth h reaches from the water line down to the lowest point of the ball. The length y reaches from the centre up to the water line. The part of the ball under water is shaded.")
    cx, cy, r = 300, 140, 108
    y = 0.1341
    top = cy - y * r
    a = math.degrees(math.asin(y))
    f.rect(16, top, 628, 270 - top, "path", "path", 0)
    pts = [_at(cx, cy, r, 180 - a + (180 + 2 * a) * i / 60) for i in range(61)]
    f.poly(pts, "compare", "compare", 0, closed=True)
    f.circle(cx, cy, r, "ink", None, 2)
    f.line(16, top, 644, top, "path", 2.2)
    f.text(28, top - 13, "water line", "path", 13, "start", bold=True)
    f.dot(cx, cy, "ink", 4)
    f.text(cx - 10, cy + 15, "centre", "ink", 12.5, "end")
    f.line(cx, cy, *_at(cx, cy, r, 58), "ink", 1.4)
    f.text(cx + 24, cy - 56, "1", "ink", 14, "end", bold=True)
    # the depth h, to the right of the ball
    hx = cx + r + 46
    f.line(hx, top, hx, cy + r, "warn", 2, arrow=True)
    f.line(hx, cy + r, hx, top, "warn", 2, arrow=True)
    f.line(cx, cy + r, hx + 8, cy + r, "muted", 1, dash=True)
    f.text(hx + 14, (top + cy + r) / 2, "*h*, the depth", "warn", 14, "start", bold=True)
    # y, to the left of the centre
    yx = cx - r - 34
    f.line(yx, cy, cx, cy, "muted", 1, dash=True)
    f.line(yx + 8, cy, yx + 8, top, "done", 2.6)
    f.text(yx - 2, cy + 14, "*y*, from the centre up", "done", 13, "end", bold=True)
    return f


@figure("whyi-hill")
def _():
    f = Fig(660, 300, "The curve x times 10 minus x, for x from 0 to 10. It rises from 0 to its highest point, 25 at x equal to 5, and falls back to 0. A horizontal line at 40 runs far above the curve and never meets it.")
    ax = Axes(f, (90, 40, 470, 220), (0, 10), (0, 45), grid=(1, 5), ticks=(1, 10), xname="", yname="")
    f.text(325, 290, "one part, *x*", "ink", 13)
    f.text(90, 16, "product of the two parts", "ink", 13)
    ax.plot(lambda x: x * (10 - x), "path", 2.8)
    ax.seg(0, 40, 10, 40, "warn", 2.4)
    ax.label(10, 40, "40", "warn", 14, "start", dx=10, bold=True)
    ax.dot(5, 25, "path")
    ax.label(5, 25, "5 · 5 = 25, the largest", "path", 13, dy=-15, bold=True)
    ax.seg(1.2, 25.8, 1.2, 39.2, "muted", 1.3, arrow=True)
    ax.seg(1.2, 39.2, 1.2, 25.8, "muted", 1.3, arrow=True)
    ax.label(1.2, 32.5, "15 missing", "muted", 12.5, "start", dx=9)
    return f


@figure("whyi-two-cubics")
def _():
    f = Fig(660, 310, "Two graphs. On the left the cubic x cubed plus 6x minus 20 rises all the way and crosses the axis once, at 2. On the right the cubic x cubed minus 15x minus 4 rises to a hill, falls into a valley and rises again. It crosses the axis three times, at minus 3.73, at minus 0.27 and at 4.")
    left = Axes(f, (40, 48, 250, 210), (-5, 5), (-60, 60), grid=(1, 20), ticks=(1, 0), xname="", yname="")
    left.plot(lambda x: x**3 + 6 * x - 20, "path", 2.6)
    left.dot(2, 0, "warn")
    left.label(2, 0, "2", "warn", 14, dx=-10, dy=-14, bold=True)
    f.text(165, 22, "*x*³ + 6*x* − 20", "path", 14, bold=True)
    f.text(165, 284, "one crossing", "ink", 13)
    right = Axes(f, (370, 48, 250, 210), (-5, 5), (-60, 60), grid=(1, 20), ticks=(1, 0), xname="", yname="")
    right.plot(lambda x: x**3 - 15 * x - 4, "compare", 2.6)
    s3 = math.sqrt(3)
    for x, s, dx in ((-2 - s3, "−3.73", -26), (-2 + s3, "−0.27", 32), (4, "4", -13)):
        right.dot(x, 0, "warn")
        right.label(x, 0, s, "warn", 13, dx=dx, dy=-13, bold=True)
    f.text(495, 22, "*x*³ − 15*x* − 4", "compare", 14, bold=True)
    f.text(495, 284, "three crossings", "ink", 13)
    return f


@figure("whyi-ball-cubic")
def _():
    f = Fig(660, 320, "The graph of h cubed minus 3 h squared plus 2.4 for h from minus 1.3 to 3.2. It crosses the axis at minus 0.795, at 1.134 and at 2.661. The band between 0 and 2 is shaded and marked as possible depths. Only the crossing at 1.134 lies in it.")
    unit = 520 / 4.5
    f.rect(60 + 1.3 * unit, 40, 2 * unit, 250, "done", "done", 0)
    ax = Axes(f, (60, 40, 520, 250), (-1.3, 3.2), (-2.5, 3), grid=(0.5, 1), ticks=(1, 1), xname="*h*", yname="")
    ax.label(1, 3, "possible depths, 0 to 2", "done", 13, dy=13, bold=True)
    ax.plot(lambda h: h**3 - 3 * h**2 + 2.4, "path", 2.8)
    for h, s, dx, dy, c in ((-0.7952, "−0.795", -30, -13, "muted"), (1.1341, "1.134", 26, -13, "warn"), (2.6611, "2.661", -28, -13, "muted")):
        ax.dot(h, 0, c)
        ax.label(h, 0, s, c, 13, dx=dx, dy=dy, bold=True)
    f.text(320, 308, "*h*³ − 3*h*² + 2.4", "path", 14, bold=True)
    return f


@figure("whyi-bridge")
def _():
    f = Fig(660, 270, "A path from an equation to its solution. At the bottom left stands the equation x cubed equals 15 x plus 4, at the bottom right the solution 4, both on a line marked real numbers. The formula's path goes up from the equation to two plus and minus 11 times the root of minus 1, across to the cube roots 2 plus and minus the root of minus 1, and down to 4, where the two roots cancel. A dashed line runs straight from the equation to 4 along the bottom, and it is marked as a way that the formula does not take.")
    lo, hi = 214, 66
    f.line(24, lo + 32, 636, lo + 32, "ink", 1.4)
    f.text(330, lo + 47, "real numbers", "muted", 12.5)

    def box(cx, cy, w, s, colour):
        f.rect(cx - w / 2, cy - 21, w, 42, colour, colour, 1.6, r=7)
        f.text(cx, cy, s, "ink", 14.5, bold=True)

    box(110, lo, 150, "*x*³ = 15*x* + 4", "path")
    box(556, lo, 130, "*x* = 4", "done")
    box(170, hi, 190, "2 ± 11√−1", "warn")
    box(490, hi, 190, "2 ± √−1", "warn")
    f.line(118, lo - 24, 154, hi + 25, "warn", 2, arrow=True)
    f.text(148, 141, "square root of −121", "ink", 12.5, "start")
    f.line(269, hi, 391, hi, "warn", 2, arrow=True)
    f.text(330, hi - 14, "cube root", "ink", 12.5)
    f.line(506, hi + 25, 546, lo - 25, "warn", 2, arrow=True)
    f.text(516, 141, "add: the roots cancel", "ink", 12.5, "end")
    f.line(190, lo, 487, lo, "muted", 1.4, dash=True)
    f.text(330, lo - 14, "the formula does not go this way", "muted", 12.5)
    f.text(330, 18, "numbers with a part that is a multiple of √−1", "muted", 12.5)
    return f


@figure("whyi-cycle")
def _():
    f = Fig(660, 250, "Four boxes in a ring: 1, i, minus 1 and minus i. An arrow marked times i leads from each box to the next and from the last back to the first. Beside each box stand the exponents that lead to it: 0, 4, 8 at the 1, 1, 5, 9 at i, 2, 6, 10 at minus 1, and 3, 7, 11 at minus i.")
    cx, cy, r = 330, 125, 88
    spots = ((0, "1", "0, 4, 8, …", "start"), (90, "*i*", "1, 5, 9, …", "start"), (180, "−1", "2, 6, 10, …", "end"), (270, "−*i*", "3, 7, 11, …", "start"))
    for deg, s, powers, anchor in spots:
        x, y = _at(cx, cy, r, deg)
        f.arc(cx, cy, r, deg + 17, deg + 73, "path", 2)
        p, q = _at(cx, cy, r, deg + 68), _at(cx, cy, r, deg + 73.5)
        f.head(*p, *q, "path", 9)
        tx, ty = _at(cx, cy, r - 26, deg + 45)
        f.text(tx, ty, "· *i*", "path", 13)
        f.circle(x, y, 20, "ink", "compare", 1.6)
        f.text(x, y, s, "ink", 16, bold=True)
        f.text(x + (30 if anchor == "start" else -30), y + {90: -11, 270: 11}.get(deg, 0), "exponent " + powers, "muted", 12.5, anchor)
    return f


@figure("whyi-chase")
def _():
    f = Fig(660, 310, "The gap in metres between a runner and the door of a bus, for 0 to 12 seconds. It starts at 20 metres, falls to its lowest value of 2 metres after 6 seconds and rises again. It never reaches zero. The time 6 is marked as the real part of the solutions. The height 2 is marked as one half times the square of the imaginary part.")
    ax = Axes(f, (80, 40, 480, 215), (0, 12), (0, 22), grid=(1, 2), ticks=(2, 4), xname="", yname="")
    f.text(320, 290, "time *t* in seconds", "ink", 13)
    f.text(80, 16, "gap in metres", "ink", 13)
    ax.plot(lambda t: 20 + 0.5 * t * t - 6 * t, "path", 2.8)
    ax.dot(6, 2, "warn")
    ax.seg(6, 2, 6, 0, "warn", 2.6)
    ax.seg(6, 11, 6, 2.9, "muted", 1.2, dash=True)
    ax.label(6, 19.1, "real part 6", "ink", 13, bold=True)
    ax.label(6, 17.1, "the moment of the smallest gap", "ink", 13)
    ax.label(6, 14.1, "imaginary part 2", "warn", 13, bold=True)
    ax.label(6, 12.1, "smallest gap 0.5 · 2² = 2", "warn", 13)
    return f


@figure("whyi-three")
def _():
    f = Fig(660, 330, "A circle of radius 2 around the origin of a horizontal axis. Three points on it are a third of a turn apart, in the directions 33.8, 153.8 and 273.8 degrees. A line falls from each point to the axis. The feet are at 1.661, minus 1.795 and 0.134. The stretch from minus 1 to 1, the ball, is marked, and only the foot at 0.134 lies in it.")
    cx, cy, u = 330, 165, 68
    f.circle(cx, cy, 2 * u, "muted", None, 1.4)
    f.line(cx - 2.6 * u, cy, cx + 2.6 * u, cy, "ink", 1.5, arrow=True)
    f.text(cx + 2.6 * u + 14, cy, "*y*", "ink", 14)
    f.line(cx - u, cy, cx + u, cy, "done", 6)
    for v in (-2, -1, 1, 2):
        f.line(cx + v * u, cy - 4, cx + v * u, cy + 4, "ink", 1.2)
        f.text(cx + v * u + 6 * v * (abs(v) == 2), cy + (15 if abs(v) == 1 else -12), show(v), "muted", 12)
    f.text(cx - 32, cy + 17, "the ball", "done", 13, bold=True)
    for deg, c, s, dx, dy, anchor in ((33.846, "muted", "1.661", 0, 16, "middle"), (153.846, "muted", "−1.795", 0, 16, "middle"), (273.846, "warn", "0.134", 9, 17, "start")):
        x, y = _at(cx, cy, 2 * u, deg)
        f.line(cx, cy, x, y, "path", 1.6)
        f.line(x, y, x, cy, c, 1.6, dash=True)
        f.dot(x, y, "path", 5)
        f.dot(x, cy, c, 5)
        f.text(x + dx, cy + (dy if c == "warn" else 17), s, c if c == "warn" else "ink", 13, anchor, bold=True)
    x, y = _at(cx, cy, 2 * u + 12, 33.846)
    f.text(x, y, "33.8°", "path", 13, "start", bold=True)
    x, y = _at(cx, cy, 2 * u + 12, 153.846)
    f.text(x, y, "153.8°", "path", 13, "end", bold=True)
    x, y = _at(cx, cy, 2 * u + 14, 273.846)
    f.text(x + 14, y + 2, "273.8°", "path", 13, "start", bold=True)
    return f
