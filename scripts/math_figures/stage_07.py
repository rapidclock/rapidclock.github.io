"""Figures of Stage 7, Complex numbers."""

from __future__ import annotations

import cmath
import math
from itertools import pairwise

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


# -- 7.2 arithmetic with complex numbers --------------------------------------


def _cells(f, x, y, w, h, tops, sides, cells, hd=34, sd=62):
    """A two by two box of products. tops and sides are the parts, cells = ((text, colour), ...) row by row."""
    for j, s in enumerate(tops):
        f.text(x + w * (j + 0.5), y - hd / 2, s, "ink", 15, bold=True)
    for i, s in enumerate(sides):
        f.text(x - sd / 2, y + h * (i + 0.5), s, "ink", 15, bold=True)
    for k, (first, second, colour) in enumerate(cells):
        cx, cy = x + w * (k % 2), y + h * (k // 2)
        f.rect(cx, cy, w, h, "ink", colour, 1.4)
        if second:
            f.text(cx + w / 2, cy + h / 2 - 10, first, "ink", 14)
            f.text(cx + w / 2, cy + h / 2 + 11, second, "ink", 14, bold=True)
        else:
            f.text(cx + w / 2, cy + h / 2, first, "ink", 15, bold=True)


@figure("ari-plan")
def _():
    f = Fig(660, 370, "A scanned sheet with a gate near its lower left corner. Two arrows start at the gate. The arrow marked east points to the right and somewhat up, and the arrow marked north points up and somewhat to the left. The joint is reached by going 23.5 metres along the east arrow and 13 metres parallel to the north arrow. A second spot, reached by going 18.92 to the right and 19.06 straight up on the site grid, is marked as the wrong spot, 7.6 metres away.")
    gx, gy, k = 170, 330, 11.4  # pixels of the drawing per metre
    a = math.degrees(math.atan2(14, 48))

    def site(x, y):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        return gx + k * (c * x - s * y), gy - k * (s * x + c * y)

    f.rect(70, 18, 500, 336, "muted", None, 1.4)
    f.text(560, 340, "the scan", "muted", 12.5, "end")
    for v in range(5, 26, 5):
        f.line(*site(v, 0), *site(v, 20), "muted", 0.7)
    for v in range(5, 21, 5):
        f.line(*site(0, v), *site(26, v), "muted", 0.7)
    f.line(gx, gy, *site(31, 0), "ink", 2, arrow=True)
    f.line(gx, gy, *site(0, 22.5), "ink", 2, arrow=True)
    x, y = site(31, 0)
    f.text(x + 4, y + 17, "east", "ink", 14, bold=True)
    x, y = site(0, 22.5)
    f.text(x + 9, y - 3, "north", "ink", 14, "start", bold=True)
    f.line(*site(0, 0), *site(23.5, 0), "path", 3)
    f.line(*site(23.5, 0), *site(23.5, 13), "path", 3)
    f.dot(*site(23.5, 13), "path", 6)
    x, y = site(12, 0)
    f.text(x + 6, y + 17, "23.5 m", "path", 13, bold=True)
    x, y = site(23.5, 6)
    f.text(x + 10, y + 2, "13 m", "path", 13, "start", bold=True)
    x, y = site(23.5, 13)
    f.text(x + 12, y, "the joint", "path", 13.5, "start", bold=True)
    f.line(*site(23.5, 13), *site(18.92, 19.06), "warn", 1.6, dash=True)
    f.dot(*site(18.92, 19.06), "warn", 6)
    x, y = site(18.92, 19.06)
    f.text(x + 13, y - 8, "dug here: 7.6 m off", "warn", 13.5, "start", bold=True)
    f.dot(gx, gy, "ink", 5)
    f.text(gx - 10, gy + 12, "gate", "ink", 13, "end", bold=True)
    return f


@figure("ari-box")
def _():
    f = Fig(660, 240, "A box with two rows and two columns. The columns are headed 1 and minus 5i, the rows 3 and 2i. The four cells hold 3, minus 15i, 2i and minus 10 i squared, which is plus 10. To the right, the two real cells are added to 13 and the two cells with i to minus 13i.")
    _cells(f, 110, 56, 130, 74, ("1", "−5*i*"), ("3", "2*i*"), (("3", "", "done"), ("−15*i*", "", "path"), ("2*i*", "", "path"), ("−10*i*²", "= +10", "done")))
    f.text(420, 92, "real part", "done", 13.5, "start", bold=True)
    f.text(420, 114, "3 + 10 = 13", "ink", 14.5, "start")
    f.text(420, 154, "imaginary part", "path", 13.5, "start", bold=True)
    f.text(420, 176, "−15 + 2 = −13", "ink", 14.5, "start")
    f.line(384, 60, 384, 200, "muted", 1)
    f.text(420, 222, "13 − 13*i*", "ink", 16, "start", bold=True)
    return f


@figure("ari-cancel")
def _():
    f = Fig(660, 240, "A box with two rows and two columns. The columns are headed 3 and minus 2i, the rows 3 and 2i. The four cells hold 9, minus 6i, 6i and minus 4 i squared, which is plus 4. The two cells with i add up to zero, and the other two to 13.")
    _cells(f, 110, 56, 130, 74, ("3", "−2*i*"), ("3", "2*i*"), (("9", "", "done"), ("−6*i*", "", "muted"), ("6*i*", "", "muted"), ("−4*i*²", "= +4", "done")))
    f.line(384, 60, 384, 200, "muted", 1)
    f.text(420, 92, "with *i*", "muted", 13.5, "start", bold=True)
    f.text(420, 114, "−6*i* + 6*i* = 0", "ink", 14.5, "start")
    f.text(420, 154, "real", "done", 13.5, "start", bold=True)
    f.text(420, 176, "9 + 4 = 13", "ink", 14.5, "start")
    f.text(420, 222, "(3 + 2*i*)(3 − 2*i*) = 3² + 2²", "ink", 15, "start", bold=True)
    return f


@figure("ari-divide")
def _():
    f = Fig(660, 190, "Three boxes joined by arrows. The first holds 6 plus 8i over 3 plus 2i, with a denominator that is not real. Multiplying top and bottom by 3 minus 2i leads to the second, 34 plus 12i over 13, with a real denominator. Sharing out the 13 leads to the third, 2.615 plus 0.923 i.")

    def frac(cx, top, bottom, colour, w):
        f.rect(cx - w / 2, 48, w, 84, colour, colour, 1.6, r=8)
        f.text(cx, 72, top, "ink", 15.5, bold=True)
        f.line(cx - w / 2 + 14, 90, cx + w / 2 - 14, 90, "ink", 1.5)
        f.text(cx, 109, bottom, "ink", 15.5, bold=True)

    frac(82, "6 + 8*i*", "3 + 2*i*", "warn", 108)
    frac(330, "34 + 12*i*", "13", "path", 118)
    f.rect(508, 48, 142, 84, "done", "done", 1.6, r=8)
    f.text(579, 90, "2.615 + 0.923*i*", "ink", 14.5, bold=True)
    f.line(142, 90, 265, 90, "ink", 1.8, arrow=True)
    f.text(203, 60, "top and bottom", "ink", 12.5)
    f.text(203, 76, "· (3 − 2*i*)", "ink", 13.5, bold=True)
    f.line(395, 90, 502, 90, "ink", 1.8, arrow=True)
    f.text(448, 60, "share out", "ink", 12.5)
    f.text(448, 76, "the 13", "ink", 13.5, bold=True)
    f.text(82, 152, "denominator not real", "warn", 12.5)
    f.text(330, 152, "denominator real", "path", 12.5)
    f.text(579, 152, "two real parts", "done", 12.5)
    return f


def _marks(f, box, xr, yr, pts, title, xl, yl, path=()):
    """A small map: a frame with marks. pts = (x, y, label, colour, dx, dy, anchor)."""
    bx, by, bw, bh = box
    px = lambda x: bx + (x - xr[0]) / (xr[1] - xr[0]) * bw
    py = lambda y: by + bh - (y - yr[0]) / (yr[1] - yr[0]) * bh
    f.rect(bx, by, bw, bh, "muted", None, 1.2)
    f.text(bx + bw / 2, by - 14, title, "ink", 13.5, bold=True)
    f.text(bx + bw / 2, by + bh + 16, xl, "muted", 12)
    f.text(bx + 7, by + 13, yl, "muted", 12, "start")
    for (x1, y1), (x2, y2), colour in path:
        f.line(px(x1), py(y1), px(x2), py(y2), colour, 2, arrow=True)
    for x, y, label, colour, dx, dy, anchor in pts:
        f.dot(px(x), py(y), colour, 5)
        f.text(px(x) + dx, py(y) + dy, label, colour, 13, anchor, bold=True)
    return px, py


@figure("ari-posts")
def _():
    f = Fig(660, 300, "Two maps side by side. On the left the site in metres: post A at 10 east, 5 north, post B at 34 east, 12 north, and the hydrant with a question mark at 25 east, 18 north. On the right the scan in pixels: post A at 635, 930, post B at 1604, 822 and the hydrant at 1370, 1173. The triangle on the scan is the triangle of the site, turned clockwise and enlarged. An arrow from left to right is marked times m, plus c. An arrow back is marked minus c, divided by m.")
    p, q = _marks(f, (24, 40, 240, 210), (0, 40), (-6, 29), ((10, 5, "A", "path", -10, 10, "end"), (34, 12, "B", "path", 6, 15, "start"), (25, 18, "hydrant ?", "warn", 0, -15, "middle")), "the site, in metres", "east", "north")
    f.poly([(p(x), q(y)) for x, y in ((10, 5), (34, 12), (25, 18))], "muted", None, 1.2, closed=True, dash=True)
    p, q = _marks(f, (396, 40, 240, 210), (400, 1800), (520, 1745), ((635, 930, "A", "path", -10, 6, "end"), (1604, 822, "B", "path", 8, 14, "start"), (1370, 1173, "hydrant", "warn", 0, -15, "middle")), "the scan, in pixels", "right", "up")
    f.poly([(p(x), q(y)) for x, y in ((635, 930), (1604, 822), (1370, 1173))], "muted", None, 1.2, closed=True, dash=True)
    f.line(280, 118, 380, 118, "path", 2, arrow=True)
    f.text(330, 102, "· *m*, then + *c*", "path", 13.5, bold=True)
    f.line(380, 182, 280, 182, "done", 2, arrow=True)
    f.text(330, 200, "− *c*, then ÷ *m*", "done", 13.5, bold=True)
    return f


@figure("ari-circuit")
def _():
    f = Fig(660, 250, "On the left a source with two branches side by side: a coil of 8 plus 6i ohms and a capacitor of minus 10i ohms. An arrow leads to the right, where the same source has a single part of 10 minus 5i ohms.")

    def wire(points):
        f.poly(points, "ink", None, 1.8)

    # left circuit
    wire([(60, 95), (60, 45), (300, 45), (300, 95)])
    wire([(60, 155), (60, 205), (300, 205), (300, 155)])
    wire([(180, 45), (180, 95)])
    wire([(180, 205), (180, 155)])
    f.circle(60, 125, 30, "ink", None, 1.8)
    f.text(60, 125, "∼", "ink", 24)
    f.text(60, 228, "amplifier", "muted", 12.5)
    for t in range(4):
        f.arc(180, 102.5 + 15 * t, 7.5, -90, 90, "path", 2.4)
    f.text(196, 118, "coil", "path", 13, "start")
    f.text(196, 136, "8 + 6*i*", "path", 14.5, "start", bold=True)
    f.line(300, 95, 300, 119, "ink", 1.8)
    f.line(300, 131, 300, 155, "ink", 1.8)
    f.line(280, 119, 320, 119, "warn", 3)
    f.line(280, 131, 320, 131, "warn", 3)
    f.text(330, 116, "capacitor", "warn", 13, "start")
    f.text(330, 135, "−10*i*", "warn", 14.5, "start", bold=True)
    f.line(404, 125, 456, 125, "ink", 2, arrow=True)
    f.text(430, 109, "worth", "muted", 12.5)
    # right circuit
    wire([(510, 95), (510, 45), (610, 45), (610, 88)])
    wire([(510, 155), (510, 205), (610, 205), (610, 162)])
    f.circle(510, 125, 30, "ink", None, 1.8)
    f.text(510, 125, "∼", "ink", 24)
    f.rect(572, 88, 76, 74, "done", "done", 2, r=6)
    f.text(610, 125, "10 − 5*i*", "ink", 14.5, bold=True)
    return f


@figure("ari-mirror")
def _():
    f = Fig(660, 300, "Two maps side by side. On the site the path from post A to post B to the shed turns left at B. On the scan the path from A to B to the shed turns right at B, so the triangle is mirrored. A hollow mark on the scan, high up on the right, shows where the first rule had predicted the shed.")
    left = ((10, 5, "A", "path", -10, 10, "end"), (34, 12, "B", "path", 6, 15, "start"), (20, 30, "shed", "warn", 0, -14, "middle"))
    _marks(f, (24, 40, 270, 220), (0, 44), (-1, 35), left, "the site: left turn at B", "east", "north", path=(((10, 5), (33.3, 11.8), "path"), ((34, 12), (20.4, 29.2), "warn")))
    right = ((485, 1170, "A", "path", 0, -14, "middle"), (1244, 558, "B", "path", 8, 12, "start"), (470, 120, "shed", "warn", -9, 1, "end"))
    p, q = _marks(f, (366, 40, 270, 220), (150, 2000), (0, 1580), right, "the scan: right turn at B", "right", "up", path=(((485, 1170), (1220, 577), "path"), ((1244, 558), (500, 137), "warn")))
    f.hollow(p(1508), q(1407), "warn", 5.5)
    f.text(p(1508) - 10, q(1407) + 3, "predicted", "warn", 12.5, "end")
    f.text(p(1508), q(1407) + 18, "by the first rule", "warn", 12.5)
    return f


@figure("ari-orbits")
def _():
    f = Fig(660, 330, "Two small graphs with the real part to the right and the imaginary part up. On the left, for c equal to i, the values go from 0 to i, to minus 1 plus i, to minus i and then back and forth between the last two. On the right, for c equal to 0.5 plus 0.5i, five values move outwards, from 0.5 plus 0.5i over 0.5 plus i, minus 0.25 plus 1.5i and minus 1.69 minus 0.25i to 3.29 plus 1.34i, outside the circle of radius 2.")

    def orbit(ax, c, count, colour):
        z, pts = 0j, []
        for _ in range(count):
            z = z * z + c
            pts.append(z)
        for a, b in pairwise(pts):
            d = (b - a) / abs(b - a)
            ax.seg(a.real + 0.1 * d.real, a.imag + 0.1 * d.imag, b.real - 0.12 * d.real, b.imag - 0.12 * d.imag, colour, 1.6, arrow=True)
        return pts

    left = Axes(f, (36, 52, 230, 230), (-2, 2), (-2, 2), grid=1, ticks=1, xname="", yname="")
    f.text(151, 16, "*c* = *i*", "path", 14.5, bold=True)
    orbit(left, 1j, 4, "path")
    for x, y, s, dx, dy, an in ((0, 1, "1", 12, -8, "start"), (-1, 1, "2, 4, 6, …", 0, -14, "middle"), (0, -1, "3, 5, 7, …", 12, 4, "start")):
        left.dot(x, y, "path")
        left.label(x, y, s, "ink", 12.5, an, dx=dx, dy=dy, bold=True)
    left.dot(0, 0, "muted")
    f.text(151, 312, "stays for ever", "ink", 13)
    right = Axes(f, (330, 52, 290, 230), (-2.05, 3.65), (-2.05, 2.47), grid=1, ticks=1, xname="", yname="")
    f.text(475, 16, "*c* = 0.5 + 0.5*i*", "warn", 14.5, bold=True)
    f.arc(right.X(0), right.Y(0), right.X(2) - right.X(0), 0, 360, "muted", 1.4)
    pts = orbit(right, 0.5 + 0.5j, 5, "warn")
    for k, (z, (dx, dy)) in enumerate(zip(pts, ((0, 15), (11, -5), (-4, -13), (-8, 14), (0, -14)), strict=True), 1):
        right.dot(z.real, z.imag, "warn")
        right.label(z.real, z.imag, str(k), "ink", 12.5, dx=dx, dy=dy, bold=True)
    f.text(475, 312, "leaves at step 5, beyond a² + b² = 4", "ink", 13)
    return f


@figure("ari-circle")
def _():
    f = Fig(660, 340, "The first quarter of a circle with radius the square root of 65, on a grid of whole numbers. Four grid points lie exactly on it: 1, 8 and 4, 7 and 7, 4 and 8, 1.")
    ax = Axes(f, (190, 34, 270, 270), (0, 9), (0, 9), grid=1, ticks=1, xname="*a*", yname="*b*")
    f.arc(ax.X(0), ax.Y(0), math.sqrt(65) * 30, 0, 90, "path", 2.4)
    for x, y in ((1, 8), (4, 7), (7, 4), (8, 1)):
        ax.seg(0, 0, x, y, "muted", 1.2)
        ax.dot(x, y, "warn")
        ax.label(x, y, f"{x}² + {y}² = 65", "warn", 13, "start", dx=10, dy=-9, bold=True)
    return f


@figure("ari-range")
def _():
    f = Fig(660, 190, "A horizontal line of powers of ten from 10 to the minus 100 up to 10 to the 140. The range of a pocket calculator, up to 10 to the 100, is shaded. The results of size 10 to the minus 60, the numbers 1 and the number 10 to the 60 lie inside. The square, 10 to the 120, lies outside.")
    x0, w = 40, 580
    X = lambda e: x0 + (e + 100) / 240 * w
    f.rect(X(-100), 66, X(100) - X(-100), 44, "done", "done", 0)
    f.line(x0 - 10, 110, x0 + w + 18, 110, "ink", 1.6, arrow=True)
    for e in range(-100, 121, 20):
        f.line(X(e), 106, X(e), 114, "ink", 1.2)
        if e % 40 == 20 or e % 40 == -20 or e in (-100, 100):
            f.text(X(e), 127, "10" + str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")), "muted", 12)
    f.text((X(-100) + X(100)) / 2, 54, "what the calculator can hold", "done", 13, bold=True)
    for e, s, colour, y in ((-60, "result", "path", 88), (0, "1", "path", 88), (60, "10⁶⁰, given", "path", 88), (120, "*c*² + *d*²", "warn", 88)):
        f.dot(X(e), 110, colour, 5.5)
        f.text(X(e), y, s, colour, 13.5, bold=True)
    f.line(X(100), 58, X(100), 118, "ink", 2)
    f.text(X(120), 60, "too large", "warn", 13)
    f.text(330, 164, "size of the number", "muted", 12.5)
    return f


# -- 7.3 the complex plane ----------------------------------------------------


def _plane(f, box, xr, yr, grid=1.0, ticks=1.0, labels=True):
    """The complex plane as axes, with the names Re and Im."""
    return Axes(f, box, xr, yr, grid=grid, ticks=ticks, xname="Re", yname="Im", tick_labels=labels)


def _disc(ax, c, r, colour, fill=False, width=2.0, dash=False):
    """A circle around the complex number c. Both axes must have the same scale."""
    k = ax.X(1) - ax.X(0)
    ax.f.circle(ax.X(c.real), ax.Y(c.imag), r * k, colour, colour if fill else None, 0 if fill else width, dash)


def _go(ax, a, b, colour, width=2.2, dash=False):
    """An arrow from the complex number a to b."""
    ax.seg(a.real, a.imag, b.real, b.imag, colour, width, dash, arrow=True)


def _agreed():
    """The sixteen numbers of the satellite example."""
    return [cmath.rect(1, math.radians(45 + 90 * k)) for k in range(4)] + [cmath.rect(2.85, math.radians(15 + 30 * k)) for k in range(12)]


@figure("cpl-points")
def _():
    f = Fig(660, 330, "The plane with a horizontal real axis and a vertical imaginary axis. Six numbers are marked: 3 and minus 2 on the real axis, 2i on the imaginary axis, 3 + 2i to the right and up, minus 2 + i to the left and up, and minus 1 minus 2i to the left and down. Dashed lines lead from 3 + 2i to 3 on the real axis and to the height 2 on the imaginary axis.")
    ax = _plane(f, (90, 40, 480, 260), (-4.6, 4.6), (-2.5, 2.5))
    ax.seg(3, 0, 3, 2, "path", 1.6, dash=True)
    ax.seg(0, 2, 3, 2, "path", 1.6, dash=True)
    for z, s, dx, dy, a, col in ((3 + 0j, "3", 9, -13, "start", "done"), (-2 + 0j, "−2", 0, -14, "middle", "done"), (2j, "2i", 10, -13, "start", "done"), (3 + 2j, "3 + 2i", 10, -10, "start", "path"), (-2 + 1j, "−2 + i", -10, -8, "end", "path"), (-1 - 2j, "−1 − 2i", -10, 4, "end", "path")):
        ax.dot(z.real, z.imag, col)
        ax.label(z.real, z.imag, s, col, 14, a, dx, dy, bold=True)
    return f


@figure("cpl-sixteen")
def _():
    f = Fig(660, 420, "Sixteen dots in the complex plane. Four lie on a small circle of radius 1 around zero, one in each quarter. Twelve lie on a large circle of radius 2.85, evenly spread. A cross at minus 1.35 + 1.60i lies between the two circles, closer to the large one, near the dot minus 2.02 + 2.02i.")
    ax = _plane(f, (150, 40, 360, 350), (-3.6, 3.6), (-3.5, 3.5))
    _disc(ax, 0j, 1, "compare", width=1.4, dash=True)
    _disc(ax, 0j, 2.85, "compare", width=1.4, dash=True)
    for z in _agreed():
        ax.dot(z.real, z.imag, "path")
    x, y = ax.X(-1.35), ax.Y(1.6)
    f.line(x - 7, y - 7, x + 7, y + 7, "warn", 3)
    f.line(x - 7, y + 7, x + 7, y - 7, "warn", 3)
    f.text(142, 118, "arrived:", "warn", 13, "end", bold=True)
    f.text(142, 136, "−1.35 + 1.60i", "warn", 13, "end", bold=True)
    f.line(146, 128, x - 11, y - 1, "warn", 1.1)
    ax.label(-2.02, 2.02, "−2.02 + 2.02i", "path", 12.5, "end", -4, -14)
    f.text(520, 300, "the sixteen", "path", 13, "start", bold=True)
    f.text(520, 318, "agreed numbers", "path", 13, "start", bold=True)
    return f


@figure("cpl-add")
def _():
    f = Fig(660, 330, "Two pictures of the numbers z = 3 minus i and w = 1 + 3i as arrows from zero. On the left, the arrow w is also drawn from the tip of z, and it ends at the sum 4 + 2i. The two arrows and their copies make a parallelogram. On the right, an arrow leads from the tip of z to the tip of w. It is w minus z, minus 2 + 4i.")
    for x0, title in ((44, "adding"), (374, "subtracting")):
        ax = _plane(f, (x0, 54, 230, 230), (-0.7, 4.9), (-1.8, 3.8), ticks=1)
        f.text(x0 + 130, 14, title, "ink", 14, bold=True)
        z, w = 3 - 1j, 1 + 3j
        if title == "adding":
            _go(ax, z, z + w, "done", 1.8, dash=True)
            _go(ax, w, z + w, "path", 1.8, dash=True)
            _go(ax, 0j, z + w, "warn", 2.8)
            ax.label(4, 2, "z + w = 4 + 2i", "warn", 13, "middle", 0, -32, bold=True)
        else:
            _go(ax, z, w, "warn", 2.8)
            ax.label(2, 1, "w − z = −2 + 4i", "warn", 13, "start", 10, -8, bold=True)
        _go(ax, 0j, z, "path", 2.4)
        _go(ax, 0j, w, "done", 2.4)
        ax.label(3, -1, "z = 3 − i", "path", 13, "middle", 4, 16, bold=True)
        ax.label(1, 3, "w = 1 + 3i", "done", 13, "middle", 14, -13, bold=True)
    return f


@figure("cpl-modulus")
def _():
    f = Fig(660, 330, "The number minus 5 + 12i as an arrow from zero. Its horizontal side has the length 5 and points to the left, its vertical side has the length 12 and points up. The arrow has the length 13.")
    ax = _plane(f, (200, 40, 240, 260), (-8, 4), (-0.5, 12.5), grid=2, ticks=2)
    ax.f.poly([(ax.X(-5), ax.Y(0)), (ax.X(0), ax.Y(0)), (ax.X(-5), ax.Y(12))], "compare", "compare", 0, closed=True)
    ax.seg(0, 0, -5, 0, "done", 3)
    ax.seg(-5, 0, -5, 12, "done", 3)
    _go(ax, 0j, -5 + 12j, "path", 3)
    ax.dot(-5, 12, "path")
    ax.label(-5, 12, "−5 + 12i", "path", 14, "end", -10, -4, bold=True)
    ax.label(-2.5, 0, "5", "done", 14, "middle", 0, -12, bold=True)
    ax.label(-5, 6, "12", "done", 14, "end", -9, 0, bold=True)
    ax.label(0, 6, "the modulus:", "path", 13.5, "start", 14, -10, bold=True)
    ax.label(0, 6, "√(25 + 144) = 13", "path", 13.5, "start", 14, 10, bold=True)
    return f


@figure("cpl-nearest")
def _():
    f = Fig(660, 350, "A part of the second quarter of the complex plane. Three agreed numbers are marked, minus 0.71 + 0.71i, minus 2.02 + 2.02i and minus 0.74 + 2.75i. From each of them an arrow leads to the number that arrived, minus 1.35 + 1.60i. The lengths of the arrows are 1.096, 0.791 and 1.302. The arrow from minus 2.02 + 2.02i is the shortest.")
    ax = _plane(f, (110, 44, 400, 270), (-3.4, 0.6), (0.4, 3.1), ticks=1)
    w = -1.35 + 1.6j
    for p, s, col, dx, dy, a, m, lx, ly, la in (
        (-0.71 + 0.71j, "−0.71 + 0.71i", "ink", 0, 17, "middle", "1.096", 12, 0, "start"),
        (-2.02 + 2.02j, "−2.02 + 2.02i", "done", -8, -12, "end", "0.791", -8, 14, "end"),
        (-0.74 + 2.75j, "−0.74 + 2.75i", "ink", 0, -14, "middle", "1.302", 12, 0, "start"),
    ):
        _go(ax, p, w, col, 3 if col == "done" else 1.8)
        ax.dot(p.real, p.imag, col)
        ax.label(p.real, p.imag, s, col, 13, a, dx, dy, bold=True)
        c = (p + w) / 2
        ax.label(c.real, c.imag, m, col, 13.5, la, lx, ly, bold=True)
    x, y = ax.X(w.real), ax.Y(w.imag)
    f.line(x - 7, y - 7, x + 7, y + 7, "warn", 3)
    f.line(x - 7, y + 7, x + 7, y - 7, "warn", 3)
    f.text(x - 12, y + 18, "arrived", "warn", 13, "end", bold=True)
    return f


@figure("cpl-argument")
def _():
    f = Fig(660, 340, "Four small planes, one for each quarter. In each one an arrow makes the same acute angle alpha with the real axis. In the first quarter the argument is alpha. In the second it is 180 degrees minus alpha. In the third it is minus the bracket 180 degrees minus alpha. In the fourth it is minus alpha.")
    al = 53.13
    for k, (x0, y0, deg, s, name) in enumerate(((345, 28, al, "arg z = α", "right and above"), (25, 28, 180 - al, "arg z = 180° − α", "left and above"), (25, 190, -(180 - al), "arg z = −(180° − α)", "left and below"), (345, 190, -al, "arg z = −α", "right and below"))):
        cx, cy = x0 + 84, y0 + 66
        f.line(cx - 78, cy, cx + 84, cy, "ink", 1.4, arrow=True)
        f.line(cx, cy + 66, cx, cy - 68, "ink", 1.4, arrow=True)
        lo, hi = (0, al) if k == 0 else (180 - al, 180) if k == 1 else (180, 180 + al) if k == 2 else (-al, 0)
        f.arc(cx, cy, 22, lo, hi, "compare", 1.4, fill="compare")
        f.arc(cx, cy, 36, 0, deg, "warn", 2.4)
        ex, ey = _at(cx, cy, 36, deg)
        px, py = _at(cx, cy, 36, deg - (9 if deg > 0 else -9))
        f.head(px, py, ex, ey, "warn", 8)
        f.line(cx, cy, *_at(cx, cy, 70, deg), "path", 2.8, arrow=True)
        f.text(x0 + 176, cy - 12, name, "ink", 13, "start")
        f.text(x0 + 176, cy + 10, s, "warn", 14, "start", bold=True)
    return f


@figure("cpl-mirror")
def _():
    f = Fig(660, 310, "The number z = 3 + 2i and three related numbers as arrows from zero. The conjugate 3 minus 2i is the mirror image below the real axis. Minus z, minus 3 minus 2i, is on the opposite side of zero. Minus the conjugate, minus 3 + 2i, is the mirror image to the left. The four tips are the corners of a rectangle.")
    ax = _plane(f, (110, 40, 420, 243), (-4.5, 4.5), (-2.6, 2.6), ticks=1)
    ax.f.poly([(ax.X(a), ax.Y(b)) for a, b in ((3, 2), (-3, 2), (-3, -2), (3, -2))], "muted", None, 1.4, closed=True, dash=True)
    for z, s, col, dx, dy, a in ((3 + 2j, "z = 3 + 2i", "path", 8, -10, "start"), (3 - 2j, "conjugate: 3 − 2i", "done", 8, 12, "start"), (-3 - 2j, "−z = −3 − 2i", "warn", -8, 12, "end"), (-3 + 2j, "−3 + 2i", "ink", -8, -10, "end")):
        _go(ax, 0j, z, col, 2.6)
        ax.label(z.real, z.imag, s, col, 13.5, a, dx, dy, bold=True)
    return f


@figure("cpl-triangle")
def _():
    f = Fig(660, 330, "An arrow z of length 5 along the real axis. At its tip starts an arrow w of length 3 in three different directions. Its tip lies on a circle of radius 3 around 5. When w points back towards zero, the sum ends at 2. When w points up and to the right, the sum ends at a distance of 7 from zero. When w points in the same direction as z, the sum ends at 8.")
    ax = _plane(f, (60, 40, 520, 260), (-0.8, 9.6), (-1.6, 3.6), grid=1, ticks=1)
    k = ax.X(1) - ax.X(0)
    f.arc(ax.X(5), ax.Y(0), 3 * k, -30, 210, "compare", 1.6)
    _go(ax, 0j, 5 + 0j, "path", 3.2)
    w = cmath.rect(3, math.radians(60))
    _go(ax, 5 + 0j, 5 + w, "done", 2.6)
    _go(ax, 0j, 5 + w, "warn", 2.6)
    _go(ax, 5 + 0j, 5 + cmath.rect(3, 0), "done", 2.6)
    ax.label(3.7, 0, "z, length 5", "path", 13.5, "middle", 0, 30, bold=True)
    ax.label(5.75, 1.3, "w, length 3", "done", 13.5, "start", 12, 0, bold=True)
    ax.label(3.0, 0.7, "z + w, length 7", "warn", 13.5, "start", 0, 0, bold=True)
    ax.dot(2, 0, "warn")
    ax.dot(8, 0, "warn")
    ax.label(2, 0, "smallest: 2", "warn", 13, "end", -8, 30, bold=True)
    ax.label(8, 0, "largest: 8", "warn", 13, "start", 8, -14, bold=True)
    return f


@figure("cpl-places")
def _():
    f = Fig(660, 520, "Four small planes. First, a circle of radius 2 around 1 + i. Second, a shaded disc of radius 2 around minus 1 + i, with a dashed edge. Third, the straight line of all points that are equally far from 4 and from minus 2i, with the two points and the midpoint. Fourth, a shaded sector between the directions 30 and 100 degrees, starting at zero.")
    boxes = ((50, 52), (380, 52), (50, 312), (380, 312))
    titles = ("the distance from 1 + i is 2", "nearer to −1 + i than 2", "equally far from 4 and −2i", "arg z between 30° and 100°")
    for k, ((x0, y0), t) in enumerate(zip(boxes, titles, strict=True)):
        xr, yr = ((-3, 3), (-1.6, 3.4)) if k != 2 else ((-1.4, 4.6), (-2.6, 2.4))
        k1 = 216 / 6
        if k == 1:
            f.circle(x0 + (-1 - xr[0]) * k1, y0 + (yr[1] - 1) * k1, 2 * k1, "compare", "compare", 0)
        if k == 3:
            cx, cy = x0 + 3 * k1, y0 + 3.4 * k1
            pts = [(cx, cy)] + [_at(cx, cy, 118, 30 + 70 * j / 24) for j in range(25)]
            f.poly(pts, "compare", "compare", 0, closed=True)
        ax = _plane(f, (x0, y0, 216, 180), xr, yr, ticks=1, labels=False)
        f.text(x0 + 108, y0 - 36, t, "ink", 13.5, bold=True)
        if k == 0:
            _disc(ax, 1 + 1j, 2, "path", width=2.6)
            ax.dot(1, 1, "ink")
            ax.seg(1, 1, 1 + 2 * math.cos(0.6), 1 + 2 * math.sin(0.6), "ink", 1.6)
            ax.label(1, 1, "1 + i", "ink", 12.5, "start", 5, 15, bold=True)
            ax.label(1.8, 1.6, "2", "ink", 13, "end", -4, -8, bold=True)
        elif k == 1:
            _disc(ax, -1 + 1j, 2, "path", width=2.2, dash=True)
            ax.dot(-1, 1, "ink")
            ax.label(-1, 1, "−1 + i", "ink", 12.5, "middle", -4, -14, bold=True)
        elif k == 2:
            ax.plot(lambda x: 3 - 2 * x, "path", 2.8)
            ax.seg(0, -2, 4, 0, "ink", 1.3, dash=True)
            ax.dot(4, 0, "ink")
            ax.dot(0, -2, "ink")
            ax.dot(2, -1, "path")
            ax.label(4, 0, "4", "ink", 13, "middle", 0, -13, bold=True)
            ax.label(0, -2, "−2i", "ink", 13, "end", -8, 2, bold=True)
            ax.label(2, -1, "2 − i", "path", 13, "start", 10, 6, bold=True)
        else:
            cx, cy = ax.X(0), ax.Y(0)
            f.line(cx, cy, *_at(cx, cy, 118, 30), "path", 2.4)
            f.line(cx, cy, *_at(cx, cy, 118, 100), "path", 2.4)
            f.hollow(cx, cy, "path")
            f.text(*_at(cx, cy, 104, 20), "30°", "path", 13, bold=True)
            f.text(*_at(cx, cy, 104, 111), "100°", "path", 13, bold=True)
    return f


@figure("cpl-antenna")
def _():
    f = Fig(660, 380, "The complex plane near zero with a shaded disc of radius 0.316. Antenna B at minus 0.18 + 0.22i lies inside the disc, close to its edge, with a small circle of radius 0.032 around it that touches the edge. Antenna A at 0.24 minus 0.31i lies outside.")
    x0, y0, k = 160, 44, 340 / 0.96
    f.circle(x0 + 0.48 * k, y0 + 0.42 * k, 0.31623 * k, "compare", "compare", 0)
    ax = _plane(f, (x0, y0, 340, 0.84 * k), (-0.48, 0.48), (-0.42, 0.42), grid=0.1, ticks=0.2)
    _disc(ax, 0j, 0.31623, "done", width=2.6)
    a, b = 0.24 - 0.31j, -0.18 + 0.22j
    _go(ax, 0j, a, "warn", 2.4)
    _go(ax, 0j, b, "path", 2.4)
    _disc(ax, b, 0.032, "path", width=1.6)
    ax.label(a.real, a.imag, "A: 15.4%", "warn", 13.5, "start", 10, 6, bold=True)
    ax.label(b.real, b.imag, "B: 8.1%", "path", 13.5, "end", -16, -12, bold=True)
    ax.label(0.31, 0.06, "limit 10%", "done", 13.5, "start", 12, -8, bold=True)
    return f


@figure("cpl-boats")
def _():
    f = Fig(660, 350, "A map of the lake. Station A is at zero, station B at 6 + 3i. A shaded disc has its centre at 8 + 4i and the radius 4.47. It contains station B and the swimmer at 10 + i. The straight line from A through B meets the circle at 4 + 2i and at 12 + 6i.")
    x0, y0, k = 70, 36, 520 / 16
    f.circle(x0 + 9.5 * k, y0 + 4.9 * k, math.sqrt(20) * k, "compare", "compare", 0)
    ax = _plane(f, (x0, y0, 520, 9.4 * k), (-1.5, 14.5), (-0.5, 8.9), ticks=2)
    _disc(ax, 8 + 4j, math.sqrt(20), "done", width=2.6)
    ax.seg(0, 0, 12, 6, "muted", 1.4, dash=True)
    ax.dot(4, 2, "done")
    ax.label(4, 2, "4 + 2i", "done", 12.5, "end", -8, -8)
    ax.dot(12, 6, "done")
    ax.label(12, 6, "12 + 6i", "done", 12.5, "start", 9, -6)
    ax.dot(0, 0, "ink")
    ax.label(0, 0, "A, 40 km/h", "ink", 13, "start", 8, -56, bold=True)
    ax.dot(6, 3, "path")
    ax.label(6, 3, "B, 20 km/h", "path", 13, "middle", -4, 18, bold=True)
    ax.dot(8, 4, "ink", hollow=True)
    ax.label(8, 4, "centre 8 + 4i", "ink", 12.5, "middle", 0, -15)
    ax.dot(10, 1, "warn")
    ax.label(10, 1, "swimmer", "warn", 13, "end", -9, -4, bold=True)
    return f


@figure("cpl-wrap")
def _():
    f = Fig(660, 340, "Two arrows of nearly the same length on the left side of the plane. The first points to minus 88 + 43i, with the argument 153.96 degrees. The second points to minus 71 minus 62i, with the argument minus 138.87 degrees. A curved arrow of 67.17 degrees leads from the first to the second across the negative real axis. At that axis the names jump from 180 to minus 180 degrees.")
    cx, cy, k = 400, 156, 2.3
    f.line(60, cy, 610, cy, "ink", 1.5, arrow=True)
    f.text(630, cy, "Re", "ink", 14)
    f.line(cx, 326, cx, 22, "ink", 1.5, arrow=True)
    f.text(cx, 12, "Im", "ink", 14)
    f.line(60, cy, cx, cy, "compare", 5)
    for z, s, t, col, dy in ((-88 + 43j, "before", "153.96°", "path", -10), (-71 - 62j, "after", "−138.87°", "warn", 12)):
        x, y = cx + z.real * k, cy - z.imag * k
        f.line(cx, cy, x, y, col, 3, arrow=True)
        f.text(x - 10, y + dy - 9, s, col, 14, "end", bold=True)
        f.text(x - 10, y + dy + 9, t, col, 14, "end", bold=True)
    f.arc(cx, cy, 120, 153.96, 219, "done", 2.6)
    f.head(*_at(cx, cy, 120, 214), *_at(cx, cy, 120, 221.13), "done", 9)
    f.text(cx - 134, cy + 24, "67.17°", "done", 14, "end", bold=True)
    f.text(62, cy - 13, "180° above this line", "ink", 12.5, "start")
    f.text(62, cy + 15, "−180° below it", "ink", 12.5, "start")
    return f


@figure("cpl-lift")
def _():
    f = Fig(660, 440, "The left half of the complex plane. The allowed place is shaded. It lies to the left of the vertical line at minus 2, between the two diagonals, and inside the circle of radius 6. Design 1 at minus 3 + 2i and design 5 at minus 4 minus 4i lie in it, design 5 on the edge. Design 2 at minus 1.5 + i lies right of the line, design 3 at minus 3 + 4i above the diagonal, design 4 at minus 5 + 4i outside the circle.")
    x0, y0, k = 120, 36, 40
    X = lambda v: x0 + (v + 8) * k
    Y = lambda v: y0 + (4.7 - v) * k
    pts = [(X(-2), Y(-2)), (X(-2), Y(2))] + [_at(X(0), Y(0), 6 * k, 135 + 90 * j / 40) for j in range(41)]
    f.poly(pts, "compare", "compare", 0, closed=True)
    ax = _plane(f, (x0, y0, 9.4 * k, 9.4 * k), (-8, 1.4), (-4.7, 4.7), ticks=2)
    ax.seg(-2, -4.7, -2, 4.7, "done", 2)
    ax.seg(0, 0, -4.7, 4.7, "done", 2)
    ax.seg(0, 0, -4.7, -4.7, "done", 2)
    f.arc(X(0), Y(0), 6 * k, 129, 231, "done", 2)
    for z, s, ok, dx, dy, a in ((-3 + 2j, "s₁", True, -25, 0, "end"), (-1.5 + 1j, "s₂", False, 0, 16, "middle"), (-3 + 4j, "s₃", False, 9, -9, "start"), (-5 + 4j, "s₄", False, -9, -10, "end"), (-4 - 4j, "s₅", True, 13, 12, "start")):
        ax.dot(z.real, z.imag, "path" if ok else "warn")
        ax.label(z.real, z.imag, s, "path" if ok else "warn", 15, a, dx, dy, bold=True)
    _disc(ax, -3 + 2j, 0.5, "path", width=1.6)
    f.text(516, 90, "allowed: s₁, s₅", "path", 13.5, "start", bold=True)
    f.text(516, 112, "refused: s₂, s₃, s₄", "warn", 13.5, "start", bold=True)
    return f


@figure("cpl-search")
def _():
    f = Fig(660, 400, "The lighthouse at zero and a shaded disc of radius 5 around 8 + 6i. A line from zero through the centre meets the circle at 4 + 3i and at 12 + 9i. Two rays from zero touch the circle, in the directions 6.87 and 66.87 degrees. At the upper touching point, the radius of length 5 makes a right angle with the ray.")
    x0, y0, k = 110, 36, 27
    f.circle(x0 + 9 * k, y0 + 6 * k, 5 * k, "compare", "compare", 0)
    ax = _plane(f, (x0, y0, 16 * k, 12.6 * k), (-1, 15), (-0.6, 12), grid=1, ticks=2)
    c = 8 + 6j
    _disc(ax, c, 5, "done", width=2.4)
    ax.seg(0, 0, 12, 9, "ink", 1.5, dash=True)
    for d in (6.87, 66.87):
        e = cmath.rect(12.5, math.radians(d))
        ax.seg(0, 0, e.real, e.imag, "path", 2.4)
    t = cmath.rect(math.sqrt(75), math.radians(66.87))
    ax.seg(t.real, t.imag, 8, 6, "warn", 2)
    ax.dot(t.real, t.imag, "path")
    ax.dot(8, 6, "ink")
    ax.dot(4, 3, "done")
    ax.dot(12, 9, "done")
    ax.label(8, 6, "8 + 6i", "ink", 13, "start", 8, 12, bold=True)
    ax.label(4, 3, "4 + 3i", "done", 13, "end", -13, -12, bold=True)
    ax.label(12, 9, "12 + 9i", "done", 13, "start", 10, -4, bold=True)
    ax.label((t.real + 8) / 2, (t.imag + 6) / 2, "5", "warn", 14, "middle", 5, -13, bold=True)
    ax.label(4.9, 11.5, "66.87°", "path", 13.5, "start", 10, 6, bold=True)
    ax.label(12.4, 1.5, "6.87°", "path", 13.5, "start", 8, 4, bold=True)
    u = cmath.rect(1, math.radians(66.87))
    v = (c - t) / 5
    q = [t - 0.6 * u, t - 0.6 * u + 0.6 * v, t + 0.6 * v]
    f.poly([(ax.X(p.real), ax.Y(p.imag)) for p in q], "warn", None, 1.4)
    return f


@figure("cpl-modrelu")
def _():
    f = Fig(660, 380, "The same eight numbers under two rules. Left, the rule for each part: numbers in the first quarter stay, numbers in the second quarter move onto the positive imaginary axis, those in the fourth onto the positive real axis, and those in the third move to zero. Right, the rule of the paper: every number moves one unit straight towards zero, and the one inside the dashed circle of radius 1 becomes zero.")
    zs = (3 + 2j, 1 + 3j, -1 + 3j, -3 + 1j, -2.4 - 1.6j, -0.6 - 2.8j, 2.6 - 1.8j, 0.5 - 0.6j)
    for x0, name in ((40, "each part on its own"), (370, "the rule of the paper, b = −1")):
        ax = _plane(f, (x0, 60, 240, 240), (-3.7, 3.7), (-3.7, 3.7), ticks=0, labels=False)
        f.text(x0 + 120, 16, name, "ink", 13.5, bold=True)
        if x0 > 200:
            _disc(ax, 0j, 1, "muted", width=1.6, dash=True)
        for z in zs:
            if x0 < 200:
                r = complex(max(z.real, 0), max(z.imag, 0))
            else:
                r = z * (abs(z) - 1) / abs(z) if abs(z) > 1 else 0j
            if abs(r - z) > 0.01:
                _go(ax, z, r, "path", 2)
                ax.dot(z.real, z.imag, "ink", hollow=True)
            ax.dot(r.real, r.imag, "warn")
    f.hollow(190, 348, "ink")
    f.text(204, 348, "before", "ink", 13, "start")
    f.dot(330, 348, "warn")
    f.text(344, 348, "after", "warn", 13, "start", bold=True)
    return f


# -- 7.4 multiplying is turning and stretching --------------------------------


def _photo(f, at, k, m=1 + 0j):
    """A small photo with a house and a sun. `at` maps a complex number to a pixel, m turns and stretches."""
    def path(pts, colour, fill=None, width=1.6):
        f.poly([at(m * p) for p in pts], colour, fill, width, closed=True)

    path((0j, 37 + 0j, 37 + 21j, 21j), "ink")
    path((17 + 2j, 30 + 2j, 30 + 9j, 17 + 9j), "path", "path")
    path((15 + 9j, 32 + 9j, 23.5 + 16j), "warn", "warn")
    x, y = at(m * (7 + 15j))
    f.circle(x, y, 3.6 * k * abs(m), "active", "active", 0)


@figure("mul-pinch")
def _():
    f = Fig(660, 380, "Two pictures of a phone screen. On the left a small photo with a house, with the thumb at its lower left and the index finger at its upper right. On the right the same photo, larger by 1.3 and turned by about 23 degrees counter-clockwise. The arrow from the thumb to the index finger has become longer and has turned in the same way.")
    k = 4.0
    m = 1.2 + 0.5j
    base = 17 + 26j  # the lower left corner of the photo before the gesture
    for x0, title, z1, z2, rule in ((40, "before", 20 + 30j, 50 + 40j, lambda z: z), (360, "after", 13 + 27j, 44 + 54j, lambda z: m * z + 4 - 19j)):
        def at(z, x0=x0):
            return x0 + z.real * k, 350 - z.imag * k

        f.rect(x0, 38, 66 * k, 78 * k, "muted", None, 1.6, r=14)
        f.text(x0 + 33 * k, 16, title, "ink", 14, bold=True)
        g = m if title == "after" else 1 + 0j
        _photo(f, lambda z, rule=rule, at=at, g=g: at(rule(base) + z), k, g)
        a, b = at(z1), at(z2)
        f.line(*a, *b, "done", 3, arrow=True)
        f.hollow(*a, "done", 9)
        f.hollow(*b, "done", 9)
        name = ("20 + 30i", "50 + 40i") if title == "before" else ("13 + 27i", "44 + 54i")
        f.text(a[0], a[1] + (31 if title == "before" else 38), name[0], "done", 12.5, bold=True)
        f.text(b[0], b[1] - (42 if title == "before" else 57), name[1], "done", 12.5, bold=True)
    return f


@figure("mul-quarter")
def _():
    f = Fig(660, 330, "Four arrows from zero of the same length: 3 + i, minus 1 + 3i, minus 3 minus i and 1 minus 3i. Curved arrows lead from each one to the next. Each step is a quarter turn counter-clockwise and is a multiplication by i.")
    ax = _plane(f, (175, 36, 310, 266), (-4.08, 4.08), (-3.5, 3.5))
    z = 3 + 1j
    names = ("3 + i", "−1 + 3i", "−3 − i", "1 − 3i")
    cols = ("path", "done", "warn", "ink")
    offs = ((12, -8, "start"), (-10, -8, "end"), (-12, 8, "end"), (10, 10, "start"))
    r = 58
    cx, cy = ax.X(0), ax.Y(0)
    for k in range(4):
        w = z * 1j**k
        _go(ax, 0j, w, cols[k], 2.8)
        dx, dy, a = offs[k]
        ax.label(w.real, w.imag, names[k], cols[k], 14, a, dx, dy, bold=True)
        d = _deg_of(w)
        f.arc(cx, cy, r, d + 6, d + 80, "muted", 1.8)
        f.head(*_at(cx, cy, r, d + 72), *_at(cx, cy, r, d + 83), "muted", 8)
        x, y = _at(cx, cy, r + 17, d + 45)
        f.text(x, y, "· i", "ink", 13.5, bold=True)
    return f


def _deg_of(z):
    """The argument of z in degrees."""
    return math.degrees(cmath.phase(z))


@figure("mul-triangle")
def _():
    f = Fig(660, 340, "Two triangles of the same shape. The left one starts at zero, goes 1.2 to the right and 0.5 up, and its long side is the number m with the length 1.3. The right one starts at zero, goes 1.2 times along the arrow z, turns left and goes 0.5 times the length of z. Its long side is m times z. Both triangles have the angle 22.62 degrees at zero.")
    m = 1.2 + 0.5j
    k = 150
    ox, oy = 40, 262
    pt = lambda w: (ox + w.real * k, oy - w.imag * k)
    f.line(ox - 14, oy, ox + 1.62 * k, oy, "ink", 1.3, arrow=True)
    f.text(ox + 1.62 * k + 14, oy, "Re", "ink", 13)
    f.poly([pt(0j), pt(1.2 + 0j), pt(m)], "compare", "compare", 0, closed=True)
    f.line(*pt(0j), *pt(1.2 + 0j), "path", 3)
    f.line(*pt(1.2 + 0j), *pt(m), "done", 3)
    f.line(*pt(0j), *pt(m), "warn", 3, arrow=True)
    f.text(ox + 0.6 * k, oy + 17, "1.2", "path", 14, bold=True)
    f.text(ox + 1.2 * k + 10, oy - 0.25 * k, "0.5", "done", 14, "start", bold=True)
    x, y = pt(m)
    f.text(x + 4, y - 14, "m = 1.2 + 0.5i", "warn", 14, bold=True)
    f.text(130, 30, "the number itself", "ink", 14, bold=True)
    # the same walk along z
    z = cmath.rect(1.25, math.radians(40))
    ox2, oy2 = 382, 292
    pq = lambda w: (ox2 + w.real * k, oy2 - w.imag * k)
    f.poly([pq(0j), pq(1.2 * z), pq(m * z)], "compare", "compare", 0, closed=True)
    f.line(ox2 - 14, oy2, 640, oy2, "ink", 1.3, arrow=True)
    f.line(*pq(0j), *pq(1.2 * z), "path", 3)
    f.line(*pq(1.2 * z), *pq(m * z), "done", 3)
    f.line(*pq(0j), *pq(m * z), "warn", 3, arrow=True)
    f.dot(*pq(z), "ink", 5)
    x, y = pq(z)
    f.text(x + 12, y + 8, "z", "ink", 15, "start", bold=True)
    x, y = pq(0.62 * z)
    f.text(x + 8, y + 16, "1.2 times z", "path", 14, "start", bold=True)
    x, y = pq(1.2 * z + 0.25j * z)
    f.text(x + 10, y - 8, "0.5 times iz", "done", 14, "start", bold=True)
    x, y = pq(m * z)
    f.text(x - 12, y + 2, "mz", "warn", 15, "end", bold=True)
    f.text(470, 30, "along the arrow z", "ink", 14, bold=True)
    for (cx, cy), start in ((pt(0j), 0), (pq(0j), 40)):
        f.arc(cx, cy, 62, start, start + 22.62, "ink", 1.8)
    return f


@figure("mul-product")
def _():
    f = Fig(660, 330, "Three arrows from zero. The first has the length 2 and the angle 40 degrees, the second the length 1.5 and the angle 25 degrees. Their product has the length 3 and the angle 65 degrees. Arcs mark the angles: 25 degrees, 40 degrees, and the two laid one after the other for the product.")
    cx, cy, k = 150, 296, 88
    f.line(cx - 40, cy, 600, cy, "ink", 1.4, arrow=True)
    f.text(618, cy, "Re", "ink", 14)
    f.line(cx, cy + 20, cx, 18, "ink", 1.4, arrow=True)
    f.text(cx - 18, 20, "Im", "ink", 14)
    for r, d, col, s, dx, dy in ((1.5, 25, "done", "w: length 1.5, angle 25°", 12, 0), (2, 40, "path", "z: length 2, angle 40°", 12, -4), (3, 65, "warn", "zw: length 2 · 1.5 = 3, angle 40° + 25° = 65°", 14, -2)):
        x, y = _at(cx, cy, r * k, d)
        f.line(cx, cy, x, y, col, 3.2, arrow=True)
        f.text(x + dx, y + dy, s, col, 13.5, "start", bold=True)
    f.arc(cx, cy, 44, 0, 25, "done", 3)
    f.arc(cx, cy, 58, 0, 40, "path", 3)
    f.arc(cx, cy, 74, 0, 40, "path", 3)
    f.arc(cx, cy, 74, 40, 65, "done", 3)
    return f


@figure("mul-quotient")
def _():
    f = Fig(660, 300, "An arrow z of length 2 at 20 degrees and an arrow w of length 3 at 75 degrees, both from zero. A curved arrow leads from z to w with the label: turn by 55 degrees, stretch by 1.5. Next to it stands the quotient w over z equals 1.5 at the angle 55 degrees.")
    cx, cy, k = 90, 266, 78
    f.line(cx - 30, cy, 330, cy, "ink", 1.4, arrow=True)
    f.text(348, cy, "Re", "ink", 14)
    f.line(cx, cy + 18, cx, 20, "ink", 1.4, arrow=True)
    f.text(cx - 18, 22, "Im", "ink", 14)
    x, y = _at(cx, cy, 2 * k, 20)
    f.line(cx, cy, x, y, "path", 3.2, arrow=True)
    f.text(x + 12, y, "z = 2 ∠ 20°", "path", 14, "start", bold=True)
    x, y = _at(cx, cy, 3 * k, 75)
    f.line(cx, cy, x, y, "warn", 3.2, arrow=True)
    f.text(x + 12, y + 2, "w = 3 ∠ 75°", "warn", 14, "start", bold=True)
    f.arc(cx, cy, 118, 23, 70, "done", 2.4)
    f.head(*_at(cx, cy, 118, 63), *_at(cx, cy, 118, 73), "done", 9)
    x, y = _at(cx, cy, 118, 47)
    f.text(x + 36, y - 18, "turn by 75° − 20° = 55°", "done", 14, "start", bold=True)
    f.text(x + 36, y + 2, "stretch by 3 : 2 = 1.5", "done", 14, "start", bold=True)
    f.text(490, 60, "w / z = 1.5 ∠ 55°", "ink", 16, bold=True)
    return f


@figure("mul-about")
def _():
    f = Fig(660, 330, "The point c = 3 + i and the arrow from c to z = 5 + 2i. Turned by a quarter turn the arrow leads from c to 2 + 3i. A faint arrow from zero to minus 2 + 5i shows where the point would go if it were multiplied by i directly.")
    ax = _plane(f, (150, 36, 380, 266), (-3, 7), (-0.8, 6.2))
    c, z = 3 + 1j, 5 + 2j
    w = c + 1j * (z - c)
    _go(ax, 0j, 1j * z, "muted", 1.8, dash=True)
    ax.dot(-2, 5, "muted")
    ax.label(-2, 5, "iz = −2 + 5i", "ink", 13, "end", -10, -4)
    ax.label(-2, 5, "turned around 0", "ink", 13, "end", -10, 13)
    _go(ax, c, z, "path", 3)
    _go(ax, c, w, "warn", 3)
    d0 = _deg_of(z - c)
    k = ax.X(1) - ax.X(0)
    f.arc(ax.X(3), ax.Y(1), 1.1 * k, d0 + 6, d0 + 80, "done", 2.2)
    f.head(*_at(ax.X(3), ax.Y(1), 1.1 * k, d0 + 68), *_at(ax.X(3), ax.Y(1), 1.1 * k, d0 + 84), "done", 8)
    ax.dot(3, 1, "ink")
    ax.label(3, 1, "c = 3 + i", "ink", 13.5, "middle", 0, 18, bold=True)
    ax.label(5, 2, "z = 5 + 2i", "path", 13.5, "start", 10, -4, bold=True)
    ax.label(2, 3, "w = 2 + 3i", "warn", 13.5, "middle", 4, -14, bold=True)
    ax.label(3.7, 2.1, "90°", "done", 13.5, "start", 4, -6, bold=True)
    return f


@figure("mul-drones")
def _():
    f = Fig(660, 400, "A map in metres. Drone 1 at 320 + 150i flies up and to the left, in the direction 126.87 degrees. Drone 2 at 300 + 100i flies up and to the right, in the direction 36.87 degrees. The car is at 276 + 167i. From drone 1 it is 40 metres ahead and 25 to the left. From drone 2 it is 21 metres ahead and 68 to the left.")
    x0, y0, k = 90, 356, 3.7
    X = lambda v: x0 + (v - 225) * k
    Y = lambda v: y0 - (v - 90) * k
    for v in range(240, 361, 20):
        f.line(X(v), Y(90), X(v), Y(180), "muted", 0.6)
        f.text(X(v), Y(90) + 15, v, "muted", 11)
    for v in range(100, 181, 20):
        f.line(X(225), Y(v), X(365), Y(v), "muted", 0.6)
        f.text(X(225) - 8, Y(v), v, "muted", 11, "end")
    f.text(X(365) - 2, Y(90) + 32, "metres east", "muted", 12, "end")
    f.text(X(225) - 8, Y(180) - 16, "metres north", "muted", 12, "start")
    car = 276 + 167j
    for p, u, col, name, dx, dy, ahead, left in ((320 + 150j, -0.6 + 0.8j, "path", "drone 1", 16, 8, 40, 25), (300 + 100j, 0.8 + 0.6j, "done", "drone 2", 6, 18, 21, 68)):
        q = p + u * ahead
        f.line(X(p.real), Y(p.imag), X(q.real), Y(q.imag), col, 3, arrow=True)
        f.line(X(q.real), Y(q.imag), X(car.real), Y(car.imag), col, 2, dash=True)
        f.dot(X(p.real), Y(p.imag), col, 7)
        f.text(X(p.real) + dx, Y(p.imag) + dy, name, col, 14, "start", bold=True)
        c = (p + q) / 2
        f.text(X(c.real) + 8, Y(c.imag) + (0 if ahead == 40 else 16), f"{ahead} ahead", col, 13, "start", bold=True)
        c = q + (car - q) * (0.5 if ahead == 40 else 0.42)
        f.text(X(c.real) + (-6 if ahead == 40 else -8), Y(c.imag) + (-10 if ahead == 40 else 10), f"{left} to the left", col, 13, "end", bold=True)
    f.dot(X(276), Y(167), "warn", 8)
    f.text(X(276) - 13, Y(167) - 6, "car, 276 + 167i", "warn", 14, "end", bold=True)
    return f


@figure("mul-well")
def _():
    f = Fig(660, 440, "A map with an oak at 8 + 3i and a birch at 20 + 9i. Two different wells are tried. For each one the walk to the oak, a right turn and the same distance lead to a first peg, and the walk to the birch, a left turn and the same distance lead to a second peg. The two pairs of pegs are different, but the point halfway between them is 11 + 12i in both cases.")
    k = 20
    X = lambda v: 170 + (v - 4) * k
    Y = lambda v: 400 - (v + 1.5) * k
    pt = lambda z: (X(z.real), Y(z.imag))
    a, b = 8 + 3j, 20 + 9j
    for w, col, name in ((15 - 0.5j, "path", "well?"), (12 + 6j, "done", "or here?")):
        p, q = a - 1j * (a - w), b + 1j * (b - w)
        f.line(*pt(w), *pt(a), col, 1.8, arrow=True)
        f.line(*pt(a), *pt(p), col, 1.8, arrow=True)
        f.line(*pt(w), *pt(b), col, 1.8, arrow=True)
        f.line(*pt(b), *pt(q), col, 1.8, arrow=True)
        f.line(*pt(p), *pt(q), col, 1.2, dash=True)
        f.hollow(*pt(w), col, 6)
        f.text(pt(w)[0] + 12, pt(w)[1] + 5, name, col, 13, "start", bold=True)
        for peg, s in ((p, "peg 1"), (q, "peg 2")):
            f.rect(pt(peg)[0] - 5, pt(peg)[1] - 5, 10, 10, col, None, 2.6)
            f.text(pt(peg)[0] - 11, pt(peg)[1], s, col, 12.5, "end")
    for z, s, dx, dy, an in ((a, "oak", -13, 12, "end"), (b, "birch", 14, 4, "start")):
        f.dot(*pt(z), "ink", 9)
        f.text(pt(z)[0] + dx, pt(z)[1] + dy, s, "ink", 14, an, bold=True)
    x, y = pt(11 + 12j)
    f.line(x - 8, y - 8, x + 8, y + 8, "warn", 3.4)
    f.line(x - 8, y + 8, x + 8, y - 8, "warn", 3.4)
    f.text(x - 14, y, "the stone, 11 + 12i", "warn", 14, "end", bold=True)
    return f


@figure("mul-wardrobe")
def _():
    f = Fig(660, 350, "The wardrobe from above in three positions. First it stands with its feet at 0 and 1.2. Then it is turned by 30 degrees around the left foot, so that the right foot is at 1.039 + 0.6i. Then it is turned back by 30 degrees around the right foot. It is parallel to the start again, 0.60 metres further into the room and 0.16 metres to the left.")
    k = 200
    ox, oy = 210, 262
    pt = lambda z: (ox + z.real * k, oy - z.imag * k)
    u = cmath.rect(1, math.radians(30))
    s = 1.2 * (u - 1)
    box = (0j, 1.2 + 0j, 1.2 - 0.32j, -0.32j)
    f.line(60, oy + 0.32 * k + 8, 600, oy + 0.32 * k + 8, "ink", 3)
    f.text(604, oy + 0.32 * k + 8, "wall", "ink", 13, "start", bold=True)
    f.poly([pt(z) for z in box], "ink", None, 2, closed=True)
    f.poly([pt(u * z) for z in box], "muted", None, 1.8, closed=True, dash=True)
    f.poly([pt(z + s) for z in box], "path", "path", 2, closed=True)
    f.text(*pt(0.6 - 0.24j), "start", "ink", 14, bold=True)
    f.text(*pt(0.6 + s - 0.12j), "end", "ink", 14, bold=True)
    f.dot(*pt(0j), "warn", 6)
    f.text(pt(0j)[0] - 12, pt(0j)[1] + 4, "1: turn left around this foot", "warn", 12.5, "end", bold=True)
    f.dot(*pt(1.2 * u), "warn", 6)
    f.text(pt(1.2 * u)[0] + 12, pt(1.2 * u)[1] - 4, "2: turn right around", "warn", 12.5, "start", bold=True)
    f.text(pt(1.2 * u)[0] + 12, pt(1.2 * u)[1] + 13, "this foot", "warn", 12.5, "start", bold=True)
    f.line(*pt(1.2 + 0j), *pt(1.2 + s), "done", 2.4, arrow=True)
    f.text(pt(1.2 + s / 2)[0] + 14, pt(1.2 + s / 2)[1] + 12, "−0.16 + 0.60i", "done", 13.5, "start", bold=True)
    return f


@figure("mul-shell")
def _():
    f = Fig(660, 380, "A spiral of 36 chambers around a centre. The walls between the chambers are arrows from the centre. Each arrow is turned by 20 degrees and is 7 per cent longer than the one before.")
    cx, cy, k = 210, 205, 14.2
    m = cmath.rect(1.07, math.radians(20))
    r0 = 1.05
    tips = [r0 * m**n for n in range(37)]
    pt = lambda z: (cx + z.real * k, cy - z.imag * k)
    fine = [r0 * cmath.rect(1.07 ** (t / 6), math.radians(20 * t / 6)) for t in range(36 * 6 + 1)]
    for n in range(18, 36):
        f.poly([pt(tips[n - 18]), pt(tips[n]), pt(tips[n + 1]), pt(tips[n - 17])], "path", "compare" if n % 2 else None, 0, closed=True)
    for n in range(36):
        f.line(*pt(tips[n - 18] if n >= 18 else 0j), *pt(tips[n]), "path", 1.3)
    f.poly([pt(z) for z in fine], "path", None, 2.6)
    f.line(*pt(0j), *pt(tips[34]), "done", 2.8, arrow=True)
    f.line(*pt(0j), *pt(tips[35]), "warn", 2.8, arrow=True)
    x, y = pt(tips[34])
    f.text(x + 10, y + 10, "one wall", "done", 14, "start", bold=True)
    x, y = pt(tips[35])
    f.text(x + 12, y - 2, "the next: 20° further", "warn", 13.5, "start", bold=True)
    f.text(x + 12, y + 16, "and 1.07 times as long", "warn", 13.5, "start", bold=True)
    f.dot(cx, cy, "ink", 3)
    return f


@figure("mul-aubel")
def _():
    f = Fig(660, 420, "A four-sided figure with the corners A at 0, B at 6, C at 7 + 4i and D at 2 + 5i, and a square on the outside of each side. The centres of the squares are P below, Q to the right, R above and S to the left. The lines PR and SQ cross at a right angle and have the same length.")
    k = 24
    pt = lambda z: (250 + z.real * k, 266 - z.imag * k)
    A, B, C, D = 0j, 6 + 0j, 7 + 4j, 2 + 5j
    cen = []
    for p, q in ((A, B), (B, C), (C, D), (D, A)):
        o = -1j * (q - p)
        f.poly([pt(p), pt(q), pt(q + o), pt(p + o)], "muted", None, 1.5, closed=True)
        cen.append((p + q) / 2 + o / 2)
    f.poly([pt(z) for z in (A, B, C, D)], "ink", "compare", 2.4, closed=True)
    P, Q, R, S = cen
    f.line(*pt(P), *pt(R), "path", 3)
    f.line(*pt(S), *pt(Q), "warn", 3)
    for z, s, dx, dy in ((P, "P", 0, 17), (Q, "Q", 15, 0), (R, "R", 0, -15), (S, "S", -15, 0)):
        f.dot(*pt(z), "path" if s in "PR" else "warn", 6)
        f.text(pt(z)[0] + dx, pt(z)[1] + dy, s, "path" if s in "PR" else "warn", 15, bold=True)
    for z, s, dx, dy in ((A, "A", -11, 12), (B, "B", 11, 13), (C, "C", 13, -6), (D, "D", -9, -11)):
        f.text(pt(z)[0] + dx, pt(z)[1] + dy, s, "ink", 14, bold=True)
    f.text(480, 330, "PR and SQ:", "ink", 13.5, "start", bold=True)
    f.text(480, 350, "both 10.198 long,", "ink", 13.5, "start")
    f.text(480, 370, "at a right angle", "ink", 13.5, "start")
    return f


@figure("mul-relations")
def _():
    f = Fig(660, 270, "Three circles with zero at the centre. In the first, two points on opposite sides are joined by half turns in both directions, labelled married to. In the second, a turn by 50 degrees counter-clockwise is labelled parent of, and the turn back is labelled child of. In the third, a turn by 60 degrees and a turn by 80 degrees follow each other, and one turn by 140 degrees leads from the first point to the last.")
    r = 66
    titles = ("symmetry", "inversion", "composition")
    for k, cx in enumerate((115, 330, 545)):
        cy = 138
        f.text(cx, 16, titles[k], "ink", 14, bold=True)
        f.circle(cx, cy, r, "muted", None, 1.2)
        f.dot(cx, cy, "ink", 3)

        def turn(rr, a0, a1, col, cx=cx, cy=cy):
            f.arc(cx, cy, rr, a0, a1, col, 2.6)
            s = 9 if a1 > a0 else -9
            f.head(*_at(cx, cy, rr, a1 - s), *_at(cx, cy, rr, a1), col, 9)

        pts = ((20, 200), (20, 70), (10, 70, 150))[k]
        for d in pts:
            f.line(cx, cy, *_at(cx, cy, r, d), "ink", 1.2)
            f.dot(*_at(cx, cy, r, d), "ink", 5)
        if k == 0:
            turn(r + 14, 28, 190, "path")
            turn(r + 14, 208, 370, "path")
            f.text(cx, 254, "r = −1, twice is 1", "path", 13.5, bold=True)
        elif k == 1:
            turn(r + 14, 22, 66, "path")
            turn(r - 16, 68, 24, "warn")
            f.text(cx, 232, "parent of: 50°", "path", 13.5, bold=True)
            f.text(cx, 254, "child of: −50°", "warn", 13.5, bold=True)
        else:
            turn(r + 14, 12, 66, "path")
            turn(r + 14, 72, 146, "done")
            turn(r - 22, 12, 147, "warn")
            f.text(cx, 232, "60° and then 80°", "path", 13.5, bold=True)
            f.text(cx, 254, "is one turn by 140°", "warn", 13.5, bold=True)
    return f



def _spot(cx, cy, k):
    """The place on the sheet of a complex number: origin at (cx, cy), k pixels to the unit."""
    return lambda z: (cx + z.real * k, cy - z.imag * k)


def _cross(f, pt, xr, yr):
    """The two axes of a small plane without numbers."""
    f.line(*pt(xr[0] + 0j), *pt(xr[1] + 0j), "muted", 1.1)
    f.line(*pt(1j * yr[0]), *pt(1j * yr[1]), "muted", 1.1)


@figure("eul-drone")
def _():
    f = Fig(660, 370, "A map with a water tower at the origin and a drone at 30 + 40i. The flight direction at the drone is at a right angle to the arrow from the tower. A circle of radius 50 metres passes through the drone, and a question mark stands on it further round.")
    pt = _spot(300, 190, 3.1)
    z = 30 + 40j
    f.circle(*pt(0j), 50 * 3.1, "muted", None, 1.4, True)
    f.line(120, 190, 480, 190, "muted", 1.1)
    f.line(300, 20, 300, 360, "muted", 1.1)
    f.text(486, 190, "east", "muted", 12.5, "start")
    f.text(292, 16, "north", "muted", 12.5, "end")
    f.line(*pt(0j), *pt(z), "path", 2.6, arrow=True)
    v = 0.5 * 1j * z
    f.line(*pt(z), *pt(z + v), "warn", 2.6, arrow=True)
    u = z / 50
    f.poly([pt(z - 4 * u), pt(z - 4 * u + 4j * u), pt(z + 4j * u)], "ink", None, 1.2)
    f.dot(*pt(z), "path", 6)
    f.text(pt(z)[0] + 12, pt(z)[1] - 6, "drone, z = 30 + 40i", "path", 14, "start", bold=True)
    f.text(pt(z * 0.5)[0] + 13, pt(z * 0.5)[1] + 10, "50 m", "path", 14, "start", bold=True)
    x, y = pt(z + v)
    f.text(x + 16, y - 8, "10 m/s in the direction i z", "warn", 14, "start", bold=True)
    f.rect(pt(0j)[0] - 7, pt(0j)[1] - 7, 14, 14, "ink", "ink", 1.6)
    f.text(pt(0j)[0] + 14, pt(0j)[1] + 18, "water tower", "ink", 13.5, "start", bold=True)
    q = cmath.rect(50, math.radians(205))
    f.text(pt(q)[0] - 16, pt(q)[1] + 4, "?", "warn", 24, bold=True)
    return f


@figure("eul-step")
def _():
    f = Fig(660, 210, "The arrow 1 along the real axis. At its tip stands a short vertical stroke of length 2 over n. The arrow from the origin to the end of the stroke is 1 + 2i over n. It is turned by a small angle and is very slightly longer than 1.")
    pt = _spot(90, 160, 400)
    e = 0.26
    f.line(*pt(0j), *pt(1.16 + 0j), "muted", 1.1)
    f.line(*pt(0j), *pt(1 + 0j), "path", 3, arrow=True)
    f.line(*pt(1 + 0j), *pt(1 + 1j * e), "warn", 3, arrow=True)
    f.line(*pt(0j), *pt(1 + 1j * e), "done", 3, arrow=True)
    f.arc(*pt(0j), 400, 0, 17, "muted", 1.2)
    f.arc(*pt(0j), 130, 0, math.degrees(math.atan(e)), "ink", 1.8)
    f.text(*pt(0.38 + 0.045j), "small angle", "ink", 13.5, "start")
    f.text(*pt(0.62 - 0.05j), "1", "path", 15, bold=True)
    f.text(pt(1 + 0j)[0] + 12, pt(0.12j)[1], "stroke of length 2/n", "warn", 14, "start", bold=True)
    f.text(*pt(0.52 + 0.2j), "1 + 2i/n", "done", 15, bold=True)
    return f


@figure("eul-steps")
def _():
    f = Fig(660, 390, "The unit circle with the arc of 2 radians drawn strongly. Three paths of straight strokes start at 1. With 2 steps the path ends at 2i, with 4 steps at minus 0.44 + 1.5i, with 10 steps at minus 0.48 + 1.12i. The goal on the circle is minus 0.42 + 0.91i.")
    pt = _spot(310, 335, 145)
    f.line(110, 335, 560, 335, "muted", 1.1)
    f.line(310, 20, 310, 380, "muted", 1.1)
    f.arc(*pt(0j), 145, 0, 180, "muted", 1.3)
    f.arc(*pt(0j), 145, 0, math.degrees(2), "ink", 4)
    f.text(pt(1 + 0j)[0] + 6, pt(0j)[1] + 18, "1", "ink", 14, bold=True)
    for n, col in ((2, "path"), (4, "warn"), (10, "done")):
        z = [(1 + 2j / n) ** j for j in range(n + 1)]
        for a, b in pairwise(z):
            f.line(*pt(a), *pt(b), col, 2.2)
            f.dot(*pt(b), col, 3.6)
    f.text(pt(2j)[0] + 12, pt(2j)[1] - 2, "2 steps", "path", 14, "start", bold=True)
    e = (1 + 0.5j) ** 4
    f.text(pt(e)[0] - 11, pt(e)[1] - 2, "4 steps", "warn", 14, "end", bold=True)
    e = (1 + 0.2j) ** 10
    f.text(pt(e)[0] - 11, pt(e)[1] - 3, "10 steps", "done", 14, "end", bold=True)
    g = cmath.exp(2j)
    f.line(*pt(0j), *pt(g), "ink", 1.3, dash=True)
    f.dot(*pt(g), "ink", 6)
    f.text(pt(g)[0] - 12, pt(g)[1] + 12, "goal: 2 radians on the circle", "ink", 13.5, "end", bold=True)
    f.arc(*pt(0j), 34, 0, math.degrees(2), "ink", 1.5)
    f.text(pt(0j)[0] + 44, pt(0j)[1] - 26, "2 rad", "ink", 13.5, "start")
    return f


@figure("eul-two-laws")
def _():
    f = Fig(660, 250, "Two panels. On the left an arrow with changes that point along it, so that it becomes longer and longer. On the right an arrow with changes at a right angle to it, so that its tip moves round a circle.")
    f.text(165, 16, "rate 0.2: along the arrow", "path", 14.5, bold=True)
    f.text(495, 16, "rate 0.2i: across the arrow", "warn", 14.5, bold=True)
    x0, y0 = 30, 205
    d = cmath.rect(1, math.radians(35))
    pt = _spot(x0, y0, 1)
    f.line(*pt(0j), *pt(120 * d), "ink", 3, arrow=True)
    r = 120.0
    for _k in range(3):
        f.line(*pt((r + 3) * d), *pt(r * 1.3 * d), "path", 3.4, arrow=True)
        f.dot(*pt(r * d), "ink", 3.5)
        r *= 1.3
    f.text(*pt(62 * d - 14j - 0j), "value", "ink", 13.5, "start")
    f.text(165, 238, "The value grows.", "path", 14, bold=True)
    pt = _spot(495, 130, 84)
    f.circle(*pt(0j), 84, "muted", None, 1.2, True)
    z = cmath.rect(1, math.radians(35))
    f.line(*pt(0j), *pt(z), "ink", 3, arrow=True)
    for a in (35, 107, 179, 251, 323):
        p = cmath.rect(1, math.radians(a))
        f.line(*pt(p), *pt(p + 0.55j * p), "warn", 3, arrow=True)
        f.dot(*pt(p), "ink", 3.5)
    f.text(pt(0.5 * z)[0] + 6, pt(0.5 * z)[1] + 16, "value", "ink", 13.5, "start")
    f.text(495, 238, "The value turns.", "warn", 14, bold=True)
    return f


@figure("eul-landmarks")
def _():
    f = Fig(660, 400, "The unit circle with eight marked points. Exponent zero gives 1, i pi over 6 gives the point at 30 degrees, i pi over 4 the point at 45 degrees, i pi over 3 the point at 60 degrees, i pi over 2 gives i, i pi gives minus 1, 3 i pi over 2 gives minus i, and minus i pi over 4 gives the point at minus 45 degrees.")
    pt = _spot(330, 200, 140)
    f.line(130, 200, 530, 200, "muted", 1.1)
    f.line(330, 22, 330, 384, "muted", 1.1)
    f.circle(330, 200, 140, "ink", None, 1.8)
    marks = (
        (0, "e^0 = 1", 12, 15, "start", "path"),
        (30, "e^(iπ/6)", 12, -4, "start", "done"),
        (45, "e^(iπ/4)", 12, -6, "start", "done"),
        (60, "e^(iπ/3)", 12, -9, "start", "done"),
        (90, "e^(iπ/2) = i", 12, -12, "start", "path"),
        (180, "e^(iπ) = −1", -12, 15, "end", "path"),
        (270, "e^(3iπ/2) = −i", 12, 14, "start", "path"),
        (-45, "e^(−iπ/4)", 12, 10, "start", "warn"),
    )
    for a, s, dx, dy, an, col in marks:
        p = cmath.rect(1, math.radians(a))
        f.line(330, 200, *pt(p), col, 1.3)
        f.dot(*pt(p), col, 5.5)
        f.text(pt(p)[0] + dx, pt(p)[1] + dy, s, col, 14, an, bold=True)
    return f


@figure("eul-rates")
def _():
    f = Fig(660, 410, "Four small planes. With the rate 0.2 the number moves outwards along the real axis. With the rate 2i it moves round the unit circle. With the rate minus 0.3 + 2i it runs inwards on a spiral, counter-clockwise. With the rate 0.1 minus 2i it runs outwards on a spiral, clockwise.")
    panels = (
        ("s = 0.2", "grows, no turn", 0.2 + 0j, 4.2, "path"),
        ("s = 2i", "turns, same size", 2j, 3.14, "done"),
        ("s = −0.3 + 2i", "turns, shrinks", -0.3 + 2j, 7, "warn"),
        ("s = 0.1 − 2i", "turns back, grows", 0.1 - 2j, 7, "path"),
    )
    for k, (name, word, s, end, col) in enumerate(panels):
        cx, cy = (170, 490)[k % 2], (106, 312)[k // 2]
        pt = _spot(cx, cy, 34)
        f.line(cx - 88, cy, cx + 92, cy, "muted", 1.1)
        f.line(cx, cy - 72, cx, cy + 74, "muted", 1.1)
        f.text(cx - 100, cy - 84, name, col, 14.5, "start", bold=True)
        f.text(cx + 100, cy - 84, word, "ink", 12.5, "end")
        z = [pt(cmath.exp(s * end * j / 240)) for j in range(241)]
        f.poly(z, col, None, 2.6)
        for j in ((120,) if k == 1 else (60, 130) if k > 1 else ()):
            f.head(*z[j - 5], *z[j], col, 10)
        f.head(*z[-6], *z[-1], col, 11)
        f.dot(*pt(1 + 0j), "ink", 4.5)
        f.text(pt(1 + 0j)[0] + 7, pt(0j)[1] + 14, "1", "ink", 13, bold=True)
    return f


@figure("eul-layers")
def _():
    f = Fig(660, 400, "Strokes laid end to end. The first goes from 0 to 1. Then 1 upwards, 0.5 to the left, 0.1667 downwards, 0.0417 to the right and so on. The walk ends on the unit circle at 0.5403 + 0.8415i, at the angle of 1 radian.")
    pt = _spot(120, 350, 285)
    f.line(90, 350, 600, 350, "muted", 1.1)
    f.line(120, 20, 120, 385, "muted", 1.1)
    f.arc(*pt(0j), 285, 0, 90, "ink", 1.6)
    terms = [1 + 0j, 1j, -0.5 + 0j, -1j / 6, 1 / 24 + 0j, 1j / 120]
    cols = ("path", "warn", "path", "warn", "path", "warn")
    p = 0j
    for t, c in zip(terms, cols):
        if abs(t) > 0.03:
            f.line(*pt(p), *pt(p + t), c, 3, arrow=abs(t) > 0.1)
        p += t
    e = cmath.exp(1j)
    f.line(*pt(0j), *pt(e), "done", 2.2, dash=True)
    f.dot(*pt(e), "done", 5.5)
    f.text(*pt(0.56 - 0.06j), "1", "path", 15, bold=True)
    f.text(pt(1 + 0j)[0] + 12, pt(0.5j)[1], "iθ", "warn", 15, "start", bold=True)
    f.text(pt(0.75 + 0j)[0], pt(1j)[1] - 14, "−θ²/2", "path", 15, bold=True)
    f.text(pt(0.475 + 0j)[0], pt(0.8j)[1], "−iθ³/6", "warn", 15, "end", bold=True)
    f.line(pt(0.525 + 0j)[0], pt(0.838j)[1] - 3, pt(0.6 + 0j)[0], pt(0.9j)[1], "muted", 1.1)
    f.text(pt(0.61 + 0j)[0], pt(0.91j)[1], "θ⁴/24", "path", 14, "start", bold=True)
    f.arc(*pt(0j), 60, 0, math.degrees(1), "done", 1.8)
    f.text(pt(0.23 + 0.1j)[0], pt(0.1j)[1], "1 radian", "done", 14, "start", bold=True)
    f.text(pt(0.2 + 0j)[0], pt(0.985j)[1] - 12, "unit circle", "ink", 13, "start")
    return f


@figure("eul-falcon")
def _():
    f = Fig(660, 350, "The path of the falcon as a spiral. It starts 1200 metres to the east of the pigeon, climbs away to the north on the map and comes round to the west side, closer and closer. At three points of the path a small arrow shows the flight direction, and the angle between it and the line to the pigeon is 40 degrees each time.")
    k = 0.4
    pt = _spot(130, 285, k)
    rate = complex(-1 / math.tan(math.radians(40)), 1)
    path = [1200 * cmath.exp(rate * 2.667 * j / 300) for j in range(301)]
    f.line(60, 285, 640, 285, "muted", 1.1)
    f.line(*pt(1200 + 0j), *pt(20 + 0j), "ink", 1.6, dash=True)
    f.poly([pt(z) for z in path], "path", None, 3)
    for phi, lab in ((0, True), (0.45, True), (1.05, False)):
        z = 1200 * cmath.exp(rate * phi)
        d = rate * z / abs(rate * z)
        n = 105 if phi < 1 else 70
        f.line(*pt(z), *pt(z + d * n / k), "warn", 2.6, arrow=True)
        if phi:
            f.line(*pt(z), *pt(0j), "ink", 1.1, dash=True)
        a0 = math.degrees(cmath.phase(d))
        a1 = a0 + 40
        f.arc(*pt(z), n * 0.55, a0, a1, "ink", 1.6)
        if lab:
            f.text(*_at(*pt(z), n * 0.55 + 17, (a0 + a1) / 2), "40°", "ink", 13, bold=True)
        f.dot(*pt(z), "path", 5)
    f.text(pt(1200 + 0j)[0] + 22, pt(0j)[1] + 20, "start, 1200 m", "path", 14, "end", bold=True)
    f.dot(*pt(0j), "done", 6)
    f.text(pt(0j)[0] + 4, pt(0j)[1] + 21, "pigeon", "done", 14, bold=True)
    f.text(400, 118, "the path, 31% longer", "path", 14, "start", bold=True)
    f.text(pt(560 + 0j)[0], pt(0j)[1] + 20, "the straight way", "ink", 13)
    return f


@figure("eul-scanner")
def _():
    f = Fig(660, 330, "The two readings of the scanner as arrows, A at 4 + 3i and B at minus 4.23 + 1.6i. One curved arrow leads from A to B forwards by 122.4 degrees. The other leads from A to B backwards by 237.6 degrees, the long way round.")
    pt = _spot(330, 170, 23)
    f.line(150, 170, 510, 170, "muted", 1.1)
    f.line(330, 20, 330, 316, "muted", 1.1)
    a, b = 4 + 3j, -4.23 + 1.6j
    f.line(*pt(0j), *pt(a), "ink", 3, arrow=True)
    f.line(*pt(0j), *pt(b), "ink", 3, arrow=True)
    f.text(pt(a)[0] + 8, pt(a)[1] - 8, "A = 4 + 3i", "ink", 14, "start", bold=True)
    f.text(pt(b)[0] - 8, pt(b)[1] - 8, "B = −4.23 + 1.60i", "ink", 14, "end", bold=True)
    da, db = math.degrees(cmath.phase(a)), math.degrees(cmath.phase(b))
    f.arc(330, 170, 62, da + 3, db - 3, "path", 2.8)
    f.head(*_at(330, 170, 62, db - 13), *_at(330, 170, 62, db - 3), "path", 10)
    f.text(338, 92, "+122.4°", "path", 14, "start", bold=True)
    f.arc(330, 170, 88, db - 360 + 3, da - 3, "warn", 2.8)
    f.head(*_at(330, 170, 88, db - 360 + 11), *_at(330, 170, 88, db - 360 + 3), "warn", 10)
    f.text(338, 275, "−237.6°", "warn", 14, "start", bold=True)
    f.text(430, 262, "fat: −220 turns per second", "warn", 13.5, "start")
    f.text(430, 96 - 60, "water, field too strong:", "path", 13.5, "start")
    f.text(430, 96 - 42, "113 turns per second", "path", 13.5, "start")
    return f


@figure("eul-middle")
def _():
    f = Fig(660, 300, "The arrow 1 along the real axis, an arrow of size 1 at the angle delta, and their sum. The four points form a rhombus, and the sum is its long diagonal at half the angle. The length of the sum is 2 times the cosine of delta over 2.")
    pt = _spot(170, 250, 185)
    de = math.radians(76)
    e = cmath.exp(1j * de)
    f.line(120, 250, 560, 250, "muted", 1.1)
    f.line(*pt(1 + 0j), *pt(1 + e), "ink", 1.3, dash=True)
    f.line(*pt(e), *pt(1 + e), "ink", 1.3, dash=True)
    f.line(*pt(0j), *pt(1 + 0j), "path", 3, arrow=True)
    f.line(*pt(0j), *pt(e), "path", 3, arrow=True)
    f.line(*pt(0j), *pt(1 + e), "warn", 3, arrow=True)
    f.arc(*pt(0j), 44, 0, 38, "ink", 1.6)
    f.arc(*pt(0j), 52, 38, 76, "ink", 1.6)
    f.text(*_at(*pt(0j), 62, 18), "δ/2", "ink", 13.5)
    f.text(*_at(*pt(0j), 72, 57), "δ/2", "ink", 13.5)
    f.text(pt(0.6 + 0j)[0], pt(0j)[1] + 18, "1", "path", 15, bold=True)
    f.text(pt(e)[0] - 10, pt(e)[1] - 8, "e^(iδ)", "path", 15, "end", bold=True)
    x, y = pt(1 + e)
    f.text(x + 12, y + 2, "the sum, length 2 cos(δ/2)", "warn", 14, "start", bold=True)
    return f


@figure("eul-boat")
def _():
    f = Fig(660, 370, "The boat starts at the origin and drives north. Its path is a circle to the left with the centre at minus 114.6 and the radius 114.6 metres. After 40 seconds it is at minus 134.5 + 112.9i. A harbour wall at 220 metres to the west cuts the circle, and the boat hits it after 62.8 seconds.")
    k = 1.25
    pt = _spot(440, 190, k)
    r = 5 / math.radians(2.5)
    f.line(110, 190, 560, 190, "muted", 1.1)
    f.line(*pt(0j - 140j), *pt(140j), "muted", 1.1)
    f.circle(*pt(-r + 0j), r * k, "muted", None, 1.3, True)
    hit = math.degrees(math.acos(1 - 220 / r))
    f.arc(*pt(-r + 0j), r * k, 0, hit, "path", 3.4)
    f.line(*pt(-220 - 140j), *pt(-220 + 140j), "ink", 5)
    f.text(pt(-220 + 0j)[0] - 12, 330, "harbour wall", "ink", 13.5, "end", bold=True)
    f.dot(*pt(-r + 0j), "ink", 4)
    f.text(pt(-r + 0j)[0], 210, "centre, −114.6", "ink", 13.5)
    f.dot(*pt(0j), "path", 6)
    f.text(pt(0j)[0] + 12, 206, "start", "path", 14, "start", bold=True)
    f.line(*pt(0j), *pt(48j), "warn", 2.8, arrow=True)
    f.text(pt(0j)[0] + 12, pt(34j)[1], "5 m/s", "warn", 14, "start", bold=True)
    z = r * (cmath.exp(1j * math.radians(100)) - 1)
    f.dot(*pt(z), "path", 6)
    f.text(pt(z)[0] + 6, pt(z)[1] - 16, "after 40 s", "path", 14, bold=True)
    h = r * (cmath.exp(1j * math.radians(hit)) - 1)
    x, y = pt(h)
    f.line(x - 8, y - 8, x + 8, y + 8, "warn", 3.4)
    f.line(x - 8, y + 8, x + 8, y - 8, "warn", 3.4)
    f.text(x - 14, y, "62.8 s", "warn", 14, "end", bold=True)
    return f


@figure("eul-storm")
def _():
    f = Fig(660, 370, "The path of a parcel of air as a spiral. It starts 200 kilometres to the east of the centre and runs counter-clockwise and inwards for 0.615 of a turn until it is 40 kilometres from the centre. At the start the angle between the path and the circle is 22.6 degrees.")
    k = 0.78
    pt = _spot(300, 185, k)
    t = math.tan(math.radians(22.6))
    f.circle(*pt(0j), 200 * k, "muted", None, 1.2, True)
    f.circle(*pt(0j), 40 * k, "muted", None, 1.2, True)
    end = math.log(5) / t
    z = [pt(200 * cmath.exp(complex(-t, 1) * end * j / 240)) for j in range(241)]
    f.poly(z, "path", None, 3)
    for j in (70, 150):
        f.head(*z[j - 5], *z[j], "path", 12)
    f.line(*pt(200 + 0j), *pt(200 + 105j), "ink", 1.6, dash=True)
    d = cmath.rect(1, math.radians(90 + 22.6))
    f.line(*pt(200 + 0j), *pt(200 + 105 * d), "warn", 2.6, arrow=True)
    f.arc(*pt(200 + 0j), 56, 90, 112.6, "ink", 1.6)
    f.text(pt(200 + 0j)[0] + 9, pt(88j)[1], "direction of the circle", "ink", 13, "start")
    f.text(pt(200 + 0j)[0] + 9, pt(54j)[1], "22.6°", "ink", 13.5, "start", bold=True)
    f.dot(*z[0], "path", 5.5)
    f.text(z[0][0] + 11, z[0][1] + 5, "start, 200 km", "path", 14, "start", bold=True)
    f.dot(*z[-1], "path", 5.5)
    f.text(z[-1][0] - 10, z[-1][1] + 12, "40 km", "path", 14, "end", bold=True)
    f.dot(300, 185, "ink", 4)
    return f


@figure("eul-fairstep")
def _():
    f = Fig(660, 260, "The arrows 1 + i epsilon over 2 and 1 minus i epsilon over 2 are mirror images in the real axis. They have the same length and opposite angles. Their quotient lies on the unit circle at twice the angle.")
    pt = _spot(120, 130, 250)
    e = 0.36
    f.line(90, 130, 560, 130, "muted", 1.1)
    f.line(*pt(1 + 1j * e), *pt(1 - 1j * e), "ink", 1.2, dash=True)
    f.line(*pt(0j), *pt(1 + 1j * e), "path", 3, arrow=True)
    f.line(*pt(0j), *pt(1 - 1j * e), "warn", 3, arrow=True)
    u = math.degrees(math.atan(e))
    f.arc(*pt(0j), 80, 0, u, "path", 1.8)
    f.arc(*pt(0j), 80, -u, 0, "warn", 1.8)
    f.text(pt(0j)[0] + 88, 119, "u", "path", 14, "start", bold=True)
    f.text(pt(0j)[0] + 88, 143, "−u", "warn", 14, "start", bold=True)
    x = pt(1 + 0j)[0] + 14
    f.text(x, pt(1j * e)[1] - 2, "1 + iε/2", "path", 15, "start", bold=True)
    f.text(x, pt(-1j * e)[1] + 4, "1 − iε/2", "warn", 15, "start", bold=True)
    f.text(x, 104, "same length, opposite angles:", "ink", 13.5, "start")
    f.text(x, 156, "the quotient has size 1 and angle 2u", "ink", 13.5, "start")
    return f


@figure("eul-wrap")
def _():
    f = Fig(660, 330, "On top a line with the values 1.0 and 1.5 marked. Below, two circles. With the rate 1 the two values are arrows at 57.3 and 85.9 degrees, close together. With the rate 5 they are arrows at 286.5 and 69.7 degrees, far apart.")
    x = lambda v: 130 + v * 200
    f.line(110, 34, 560, 34, "ink", 1.6)
    for v in (0, 1, 2):
        f.line(x(v), 28, x(v), 40, "ink", 1.4)
        f.text(x(v), 54, str(v), "muted", 12.5)
    f.dot(x(1.0), 34, "path", 6)
    f.text(x(1.0), 14, "x = 1.0", "path", 14, bold=True)
    f.dot(x(1.5), 34, "warn", 6)
    f.text(x(1.5), 14, "y = 1.5", "warn", 14, bold=True)
    for cx, w in ((180, 1), (480, 5)):
        cy, r = 196, 88
        f.circle(cx, cy, r, "ink", None, 1.5)
        f.line(cx - r - 16, cy, cx + r + 16, cy, "muted", 1)
        f.line(cx, cy - r - 14, cx, cy + r + 14, "muted", 1)
        for v, col, s in ((1.0, "path", "x"), (1.5, "warn", "y")):
            a = math.degrees(v * w)
            f.line(cx, cy, *_at(cx, cy, r, a), col, 2.8, arrow=True)
            f.text(*_at(cx, cy, r + 15, a), s, col, 15, bold=True)
        f.text(cx, 316, f"ω = {w}: {w * 0.5:g} radians apart", "ink", 14, bold=True)
    return f



def _logo(f, pt, m, colour, fill=None, width=2.0):
    """A small flag-like logo, multiplied by the complex number m."""
    shape = (0j, 1 + 0j, 1 + 0.42j, 0.55 + 0.42j, 0.55 + 0.2j, 0j)
    f.poly([pt(z * m) for z in shape], colour, fill, width, closed=True)


@figure("pow-logo")
def _():
    f = Fig(660, 330, "Two films side by side. Both start with the same small logo and end with the same large logo, which is eight times as large and turned by a quarter turn. On the left the steps in between turn by 30 degrees, so the logo swings to the left only a little. On the right they turn by 150 degrees, so the logo makes a full turn and a quarter on the way.")
    for cx, d, name, col in ((190, 30, "each step 30°", "path"), (490, 150, "each step 150°", "warn")):
        cy = 190
        pt = _spot(cx, cy, 20.5)
        z = cmath.rect(2, math.radians(d))
        f.line(cx - 130, cy, cx + 130, cy, "muted", 1)
        f.line(cx, 14, cx, 282, "muted", 1)
        for k in range(4):
            _logo(f, pt, z**k, "ink" if k in (0, 3) else col, None, 2.4)
        spiral = [pt(cmath.exp(cmath.log(2) * t / 40 + 1j * math.radians(d) * t / 40)) for t in range(121)]
        f.poly(spiral, col, None, 1.6, dash=True)
        for k in range(1, 4):
            f.head(*spiral[40 * k - 6], *spiral[40 * k], col, 9)
        f.text(cx + 42, cy - 8, "start", "ink", 13, "start", bold=True)
        f.text(cx + 12, 22, "end", "ink", 13, "start", bold=True)
        f.text(cx, 306, name, col, 14.5, bold=True)
    return f


@figure("pow-spiral")
def _():
    f = Fig(660, 350, "The powers of 1 + i from the power zero to the power seven as arrows: 1, 1 + i, 2i, minus 2 + 2i, minus 4, minus 4 minus 4i, minus 8i and 8 minus 8i. Each arrow is turned by 45 degrees and is 1.41 times as long as the one before.")
    pt = _spot(300, 112, 24)
    f.line(120, 112, 540, 112, "muted", 1.1)
    f.line(300, 20, 300, 335, "muted", 1.1)
    m = 1 + 1j
    f.poly([pt(cmath.exp(cmath.log(m) * t / 20)) for t in range(141)], "muted", None, 1.4, dash=True)
    names = ("1", "1 + i", "2i", "−2 + 2i", "−4", "−4 − 4i", "−8i", "8 − 8i")
    place = ((10, 14, "start"), (8, -8, "start"), (8, -9, "start"), (-8, -8, "end"), (-10, -10, "end"), (-10, 8, "end"), (-12, 6, "end"), (12, 6, "start"))
    for k, (s, (dx, dy, an)) in enumerate(zip(names, place)):
        col = "path" if k % 2 else "done"
        x, y = pt(m**k)
        f.line(*pt(0j), x, y, col, 2.4, arrow=True)
        f.text(x + dx, y + dy, s, col, 13.5, an, bold=True)
    return f


@figure("pow-three")
def _():
    f = Fig(660, 340, "The circle of radius 2 with the three cube roots of 8i: square root of 3 plus i at 30 degrees, minus square root of 3 plus i at 150 degrees, and minus 2i at 270 degrees. They are the corners of a triangle with equal sides.")
    pt = _spot(330, 160, 62)
    f.line(170, 160, 490, 160, "muted", 1.1)
    f.line(330, 14, 330, 326, "muted", 1.1)
    f.circle(*pt(0j), 124, "ink", None, 1.4)
    z = [cmath.rect(2, math.radians(30 + 120 * k)) for k in range(3)]
    f.poly([pt(v) for v in z], "muted", None, 1.4, closed=True, dash=True)
    for v, s, dx, dy, an in zip(z, ("z₀ = √3 + i", "z₁ = −√3 + i", "z₂ = −2i"), (13, -13, 13), (-4, -4, 14), ("start", "end", "start")):
        f.line(*pt(0j), *pt(v), "path", 2.8, arrow=True)
        f.dot(*pt(v), "path", 5)
        f.text(pt(v)[0] + dx, pt(v)[1] + dy, s, "path", 15, an, bold=True)
    f.arc(*pt(0j), 44, 30, 150, "warn", 2)
    f.arc(*pt(0j), 44, 150, 270, "warn", 2)
    f.arc(*pt(0j), 44, 270, 390, "warn", 2)
    f.text(338, 104, "120°", "warn", 13.5, "start", bold=True)
    f.text(284, 194, "120°", "warn", 13.5, "end", bold=True)
    f.text(376, 194, "120°", "warn", 13.5, "start", bold=True)
    return f


@figure("pow-ngon")
def _():
    f = Fig(660, 210, "Four unit circles. For n = 2 the roots of 1 are 1 and minus 1. For n = 3 they form a triangle, for n = 5 a pentagon and for n = 8 an octagon. One corner is at 1 every time, and the next one is called omega.")
    for cx, n in zip((86, 249, 412, 575), (2, 3, 5, 8)):
        pt = _spot(cx, 92, 58)
        f.line(cx - 72, 92, cx + 76, 92, "muted", 1)
        f.line(cx, 22, cx, 162, "muted", 1)
        f.circle(cx, 92, 58, "muted", None, 1.2)
        w = [cmath.rect(1, 2 * math.pi * k / n) for k in range(n)]
        if n > 2:
            f.poly([pt(v) for v in w], "path", None, 1.6, closed=True)
        for k, v in enumerate(w):
            f.dot(*pt(v), "warn" if k == 1 else "path", 4.8)
        f.text(pt(1 + 0j)[0] + 8, 107, "1", "path", 13.5, bold=True)
        a = 2 * math.pi / n
        f.text(cx + 75 * math.cos(a) - (4 if n == 2 else 0), 92 - 75 * math.sin(a) + (15 if n == 2 else 0), "ω", "warn", 15, bold=True)
        f.text(cx, 192, f"n = {n}", "ink", 14, bold=True)
    return f


@figure("pow-balance")
def _():
    f = Fig(660, 270, "On the left the five fifth roots of 1 as arrows from the centre. On the right the same five arrows laid end to end. They form a closed regular pentagon, so their sum is zero.")
    w = [cmath.rect(1, 2 * math.pi * k / 5) for k in range(5)]
    cols = ("path", "warn", "done", "path", "warn")
    pt = _spot(170, 132, 92)
    f.circle(170, 132, 92, "muted", None, 1.2)
    for k, (v, c) in enumerate(zip(w, cols)):
        f.line(*pt(0j), *pt(v), c, 2.8, arrow=True)
        f.text(170 + 111 * v.real, 132 - 111 * v.imag, ("1", "ω", "ω²", "ω³", "ω⁴")[k], c, 15, bold=True)
    pt = _spot(436, 212, 104)
    p = 0j
    c0 = sum(sum(w[:k]) for k in range(5)) / 5
    for k, (v, c) in enumerate(zip(w, cols)):
        f.line(*pt(p), *pt(p + v), c, 2.8, arrow=True)
        m = p + v / 2
        o = (m - c0) / abs(m - c0) * 0.17
        f.text(*pt(m + o), ("1", "ω", "ω²", "ω³", "ω⁴")[k], c, 15, bold=True)
        p += v
    f.dot(*pt(0j), "ink", 5)
    f.text(170, 258, "arrows from the centre", "ink", 13.5)
    f.text(488, 258, "laid end to end", "ink", 13.5)
    return f


@figure("pow-bandstand")
def _():
    f = Fig(660, 370, "The bandstand from above. The two stones are at 0 and 3. The other six posts are at 5.12 + 2.12i, 5.12 + 5.12i, 3 + 7.24i, 7.24i, minus 2.12 + 5.12i and minus 2.12 + 2.12i. The centre is at 1.5 + 3.62i, and the lines from it to the two stones form an angle of 45 degrees.")
    pt = _spot(280, 335, 40)
    w = cmath.rect(1, math.pi / 4)
    c = 3 / (1 - w)
    p = [c - c * w**k for k in range(8)]
    f.poly([pt(v) for v in p], "path", "compare", 2.4, closed=True)
    f.line(*pt(c), *pt(p[0]), "ink", 1.4, dash=True)
    f.line(*pt(c), *pt(p[1]), "ink", 1.4, dash=True)
    f.arc(*pt(c), 46, -112.5, -67.5, "warn", 2)
    f.text(pt(c)[0], pt(c)[1] + 62, "45°", "warn", 13.5, bold=True)
    f.dot(*pt(c), "ink", 4)
    f.text(pt(c)[0], pt(c)[1] - 14, "c = 1.50 + 3.62i", "ink", 14, bold=True)
    for k, v in enumerate(p):
        x, y = pt(v)
        if k < 2:
            f.rect(x - 7, y - 7, 14, 14, "warn", "warn", 2.4)
        else:
            f.dot(x, y, "path", 6)
    f.text(pt(0j)[0] - 14, pt(0j)[1] + 8, "stone, 0", "warn", 14, "end", bold=True)
    f.text(pt(3 + 0j)[0] + 14, pt(0j)[1] + 8, "stone, 3", "warn", 14, "start", bold=True)
    for v, s, dx, an in ((p[2], "5.12 + 2.12i", 12, "start"), (p[3], "5.12 + 5.12i", 12, "start"), (p[4], "3 + 7.24i", 12, "start"), (p[5], "7.24i", -12, "end"), (p[6], "−2.12 + 5.12i", -12, "end"), (p[7], "−2.12 + 2.12i", -12, "end")):
        f.text(pt(v)[0] + dx, pt(v)[1] + (-4 if v.imag > 7 else 4), s, "path", 13, an)
    return f


@figure("pow-box")
def _():
    f = Fig(660, 330, "The circle of radius 2 with the three cube roots at 20, 140 and 260 degrees and their mirror images. Each root and its mirror image add up to a number on the real axis: 3.759, minus 3.064 and minus 0.695.")
    pt = _spot(320, 150, 62)
    f.line(90, 150, 590, 150, "muted", 1.2)
    f.line(320, 14, 320, 290, "muted", 1.1)
    f.circle(320, 150, 124, "muted", None, 1.3)
    for a, c, y in ((20, "path", 3.7588), (140, "warn", -3.0642), (260, "done", -0.6946)):
        u = cmath.rect(2, math.radians(a))
        f.line(*pt(0j), *pt(u), c, 2.6, arrow=True)
        f.line(*pt(0j), *pt(u.conjugate()), c, 1.8, dash=True, arrow=True)
        f.line(*pt(u), *pt(2 * u.real + 0j), c, 1.2, dash=True)
        f.line(*pt(u.conjugate()), *pt(2 * u.real + 0j), c, 1.2, dash=True)
        f.dot(*pt(2 * u.real + 0j), c, 5.5)
        v = u * 1.13
        f.text(*pt(v), f"{a}°", c, 14, bold=True)
        lab = f"y = {y:.3f}".replace("-", "−")
        dx, dy, an = {20: (8, -14, "start"), 140: (-8, -14, "end"), 260: (-12, 21, "end")}[a]
        f.text(pt(2 * u.real + 0j)[0] + dx, 150 + dy, lab, c, 13.5, an, bold=True)
    f.text(320, 316, "solid: the root u, dashed: its mirror image v, on the axis: their sum y", "ink", 13.5)
    return f


@figure("pow-axis")
def _():
    f = Fig(660, 280, "Two unit circles. On the left the four scratches as arrows at 8, 171, 14 and 176 degrees. Two point to the right, two to the left, and their mean is very short. On the right the arrows at twice the angles, 16, 342, 28 and 352 degrees. All point to the right, and their mean is long.")
    a = (8, 171, 14, 176)
    for cx, k, title in ((170, 1, "the numbers as written down"), (490, 2, "their squares")):
        pt = _spot(cx, 130, 100)
        f.line(cx - 122, 130, cx + 122, 130, "muted", 1.1)
        f.line(cx, 16, cx, 244, "muted", 1.1)
        f.circle(cx, 130, 100, "muted", None, 1.2)
        z = [cmath.rect(1, math.radians(k * d)) for d in a]
        for v in z:
            f.line(*pt(0j), *pt(v), "path", 2.2, arrow=True)
        m = sum(z) / 4
        f.line(*pt(0j), *pt(m), "warn", 4, arrow=True)
        f.text(cx, 266, title, "ink", 14, bold=True)
        if k == 1:
            f.text(cx + 10, 84, "mean, size 0.15", "warn", 13.5, "start", bold=True)
        else:
            f.text(cx - 12, 116, "mean,", "warn", 13.5, "end", bold=True)
            f.text(cx - 12, 148, "size 0.95", "warn", 13.5, "end", bold=True)
    return f


@figure("pow-mower")
def _():
    f = Fig(660, 330, "The closed path of the mower after 36 drives of 1 metre with turns of 50 degrees. It is a star with 36 corners that lie on a circle with the diameter 2.37 metres. The start and the point after 18 drives, on the opposite side, are marked.")
    u = cmath.rect(1, math.radians(50))
    p = [(u**k - 1) / (u - 1) for k in range(37)]
    c = -1 / (u - 1)
    k0 = 112
    pt = lambda z: (300 + (z - c).real * k0, 165 - (z - c).imag * k0)
    f.circle(300, 165, abs(c) * k0, "muted", None, 1.2, True)
    f.poly([pt(z) for z in p], "path", None, 1.3)
    for a, b in pairwise(p[:4]):
        f.line(*pt(a), *pt(b), "warn", 3, arrow=True)
    f.dot(*pt(p[0]), "warn", 6)
    f.text(pt(p[0])[0] - 12, pt(p[0])[1] + 10, "start", "warn", 14, "end", bold=True)
    f.dot(*pt(p[18]), "done", 6)
    f.text(pt(p[18])[0] + 12, pt(p[18])[1] - 6, "after 18 drives, 2.37 m away", "done", 14, "start", bold=True)
    f.text(448, 196, "the first three drives", "warn", 13.5, "start", bold=True)
    return f


@figure("pow-centrifuge")
def _():
    f = Fig(660, 280, "Two centrifuges with twelve slots. On the left the slots 0, 4 and 8, joined to a triangle, and 1 and 7, joined by a line, are filled. On the right the other seven slots are filled: the triangle 2, 6, 10 and the pairs 3, 9 and 5, 11.")
    sets = (((0, 4, 8), (1, 7)), ((2, 6, 10), (3, 9), (5, 11)))
    for cx, parts, t in zip((170, 490), sets, ("five tubes", "seven tubes")):
        cy, r = 128, 88
        f.circle(cx, cy, r + 26, "ink", None, 1.8)
        for s, c in zip(parts, ("path", "warn", "done")):
            f.poly([_at(cx, cy, r, 30 * k) for k in s], c, None, 1.6, closed=True)
        for k in range(12):
            x, y = _at(cx, cy, r, 30 * k)
            c = next((c for s, c in zip(parts, ("path", "warn", "done")) if k in s), None)
            if c:
                f.dot(x, y, c, 10)
            else:
                f.circle(x, y, 10, "muted", None, 1.4)
            f.text(*_at(cx, cy, r - 21, 30 * k), str(k), "ink" if c else "muted", 12)
        f.text(cx, 268, t, "ink", 14, bold=True)
    return f


@figure("pow-butter")
def _():
    f = Fig(660, 280, "Two unit circles. On the left the six sixth roots of 1, on the right the four fourth roots of minus 1. The roots with a negative real part are marked as usable, the others are hollow.")
    for cx, ang, t in ((170, [60 * k for k in range(6)], "order 3: s⁶ = 1"), (490, [45, 135, 225, 315], "order 2: s⁴ = −1")):
        cy, r = 128, 88
        f.rect(cx - 124, cy - 114, 124, 228, "compare", "compare", 0)
        f.line(cx - 124, cy, cx + 124, cy, "muted", 1.1)
        f.line(cx, cy - 114, cx, cy + 114, "ink", 1.6)
        f.circle(cx, cy, r, "muted", None, 1.2)
        for a in ang:
            x, y = _at(cx, cy, r, a)
            if x < cx - 1:
                f.dot(x, y, "path", 7)
            else:
                f.hollow(x, y, "warn", 6)
        f.text(cx - 116, cy - 100, "dies out", "path", 13, "start", bold=True)
        f.text(cx + 116, cy - 100, "grows", "warn", 13, "end", bold=True)
        f.text(cx, 268, t, "ink", 14, bold=True)
    return f


@figure("pow-rail")
def _():
    f = Fig(660, 300, "The depth of the rail in millimetres against the distance from the wheel. It is 1 at the wheel, falls to zero at about 2.36 metres, rises very slightly above its place and then stays at zero. The second curve belongs to the wrong rate. It leaves the picture within the first two metres.")
    ax = Axes(f, (60, 24, 530, 236), (0, 6), (-1.6, 1.6), grid=1, ticks=1, xname="\u2003x in m", yname="")
    right = lambda x: -math.exp(-x) * (math.cos(x) + math.sin(x))
    wrong = lambda x: -math.exp(x) * math.cos(x)
    ax.plot(right, "path", 3, domain=(0, 6))
    ax.plot(wrong, "warn", 2.2, domain=(0, 1.62), dash=True)
    f.text(ax.X(1.95), ax.Y(-0.52), "the rail, rates −1 ± i", "path", 14, "start", bold=True)
    f.text(ax.X(1.75), ax.Y(-1.38), "with the rate 1 + i", "warn", 14, "start", bold=True)
    f.dot(ax.X(0), ax.Y(-1), "ink", 5)
    f.text(ax.X(0) + 10, ax.Y(1.25), "height of the rail in mm; the wheel is at x = 0", "ink", 13.5, "start")
    return f


@figure("pow-cross")
def _():
    f = Fig(660, 300, "On the left three crosses with arms at 12, 78 and minus 7 degrees around a fourth cross in the middle with an arm at minus 3 degrees. On the right the unit circle with the three fourth powers at 48, 312 and minus 28 degrees and their mean, which has the size 0.757 and the angle minus 11.9 degrees.")

    def cross(x, y, r, deg, col, width):
        for k in range(4):
            f.line(x, y, *_at(x, y, r, deg + 90 * k), col, width)
        f.line(x, y, *_at(x, y, r, deg), col, width + 1.6)

    for x, y, d, s in ((90, 80, 12, "12°"), (270, 80, 78, "78°"), (180, 232, -7, "−7°")):
        cross(x, y, 40, d, "path", 2.2)
        f.text(x + (54 if d != 78 else -52), y - 26, s, "path", 14, bold=True)
    cross(180, 136, 40, -3, "warn", 2.6)
    f.text(180 + 46, 136 + 20, "−3°", "warn", 14, "start", bold=True)
    cx, cy, r = 490, 140, 104
    f.line(cx - 122, cy, cx + 126, cy, "muted", 1.1)
    f.line(cx, 20, cx, 262, "muted", 1.1)
    f.circle(cx, cy, r, "muted", None, 1.2)
    for a, s in ((48, "4 · 12°"), (-48, "4 · 78°"), (-28, "4 · (−7°)")):
        x, y = _at(cx, cy, r, a)
        f.line(cx, cy, x, y, "path", 2.2, arrow=True)
        f.text(x + 9, y + (8 if a < 0 else -6), s, "path", 13.5, "start", bold=True)
    f.line(cx, cy, *_at(cx, cy, 0.757 * r, -11.93), "warn", 3.6, arrow=True)
    f.text(cx - 10, cy + 22, "mean", "warn", 14, "end", bold=True)
    f.text(180, 292, "crosses with four names each", "ink", 13.5)
    f.text(cx, 292, "their fourth powers", "ink", 13.5)
    return f


# -- 7.7 trigonometry from exponentials ---------------------------------------


@figure("tfe-amp")
def _():
    f = Fig(660, 270, "One turn and a half of a cosine wave between minus 1 and 1, dashed, and the output of the amplifier, solid. The output follows the wave near zero, but its tips are lower and flatter: they only reach 0.7.")
    ax = Axes(f, (56, 24, 560, 200), (0, 540), (-1.2, 1.2), grid=(90, 0.5), ticks=(90, 0.5), xname="", yname="")
    ax.plot(lambda d: math.cos(math.radians(d)), "muted", 2, dash=True)
    ax.plot(lambda d: math.cos(math.radians(d)) - 0.3 * math.cos(math.radians(d)) ** 3, "path", 3)
    f.text(336, 256, "θ in degrees", "ink", 13)
    ax.label(360, 1, "input", "ink", 13.5, "start", dx=34, dy=2)
    ax.label(180, -0.45, "output", "path", 14, "middle", dx=0, dy=0, bold=True)
    return f


@figure("tfe-pair")
def _():
    f = Fig(660, 300, "Two unit circles, each with an arrow at 50 degrees and its mirror image at minus 50 degrees. On the left the two arrows are added: the sum lies on the real axis and has the length 2 cosine of 50 degrees. On the right the second arrow is subtracted: the difference lies on the vertical axis and has the length 2 sine of 50 degrees.")
    r = 88
    for cx, minus in ((150, False), (480, True)):
        pt = _spot(cx, 150, r)
        f.line(cx - 112, 150, cx + (150 if not minus else 112), 150, "muted", 1.1)
        f.line(cx, 10, cx, 290, "muted", 1.1)
        f.circle(cx, 150, r, "muted", None, 1.2)
        a = cmath.rect(1, math.radians(50))
        b = a.conjugate()
        c = -b if minus else b
        s = a + c
        f.poly([pt(a), pt(s), pt(c)], "muted", None, 1.4, dash=True)
        f.line(cx, 150, *pt(a), "path", 2.6, arrow=True)
        f.line(cx, 150, *pt(b), "warn", 2.6, arrow=True)
        if minus:
            f.line(cx, 150, *pt(c), "warn", 1.8, dash=True, arrow=True)
        f.line(cx, 150, *pt(s), "done", 3.6, arrow=True)
        f.text(pt(a)[0] + 8, pt(a)[1] - 8, "eⁱᶿ", "path", 15, "start", bold=True)
        f.text(pt(b)[0] + 8, pt(b)[1] + 14, "e⁻ⁱᶿ", "warn", 14, "start", bold=True)
        if minus:
            f.text(pt(c)[0] - 8, pt(c)[1] - 8, "−e⁻ⁱᶿ", "warn", 13.5, "end", bold=True)
            f.text(cx + 10, 18, "2*i* sin θ", "done", 15, "start", bold=True)
        else:
            f.text(pt(s)[0] + 8, 140, "2 cos θ", "done", 15, "start", bold=True)
    return f


@figure("tfe-speeds")
def _():
    f = Fig(660, 230, "Three bar charts over the speeds from minus 3 to 3. For the cosine there are bars of one half at minus 1 and 1. For its square there are bars of one quarter at minus 2 and 2 and a bar of one half at 0. For its cube there are bars of one eighth at minus 3 and 3 and of three eighths at minus 1 and 1.")
    rows = (("cos θ", {1: (1, "½"), -1: (1, "½")}, 0.5), ("cos² θ", {2: (1, "¼"), 0: (2, "½"), -2: (1, "¼")}, 0.25), ("cos³ θ", {3: (1, "⅛"), 1: (3, "⅜"), -1: (3, "⅜"), -3: (1, "⅛")}, 0.125))
    for cx, (name, bars, unit) in zip((112, 330, 548), rows):
        f.line(cx - 98, 172, cx + 98, 172, "ink", 1.3)
        for k in range(-3, 4):
            x = cx + 27 * k
            f.line(x, 172, x, 176, "ink", 1)
            f.text(x, 189, f"{k}".replace("-", "−"), "ink", 12.5)
        for k, (m, s) in bars.items():
            x, h = cx + 27 * k, 232 * m * unit
            f.rect(x - 8, 172 - h, 16, h, "warn" if abs(k) == 3 else "path", "warn" if abs(k) == 3 else "path", 1)
            f.text(x, 172 - h - 12, s, "ink", 15, bold=True)
        f.text(cx, 20, name, "ink", 15.5, bold=True)
        f.text(cx, 213, "speed", "ink", 12.5)
    return f


@figure("tfe-parts")
def _():
    f = Fig(660, 270, "One turn and a half of three waves. The large pure wave has the height 0.775. The small pure wave has the height 0.075 and swings three times as fast. It is subtracted. The sum of the two is the flattened wave, which lies below the large wave at the tips and above it on the flanks.")
    ax = Axes(f, (56, 24, 560, 200), (0, 540), (-0.9, 0.9), grid=(90, 0.3), ticks=(90, 0.3), xname="", yname="")
    ax.plot(lambda d: 0.775 * math.cos(math.radians(d)), "done", 2, dash=True)
    ax.plot(lambda d: -0.075 * math.cos(math.radians(3 * d)), "warn", 2.4)
    ax.plot(lambda d: 0.775 * math.cos(math.radians(d)) - 0.075 * math.cos(math.radians(3 * d)), "path", 3)
    f.text(336, 256, "θ in degrees", "ink", 13)
    ax.label(360, 0.775, "0.775 cos θ", "done", 13.5, "start", dx=32, dy=-2, bold=True)
    ax.label(180, 0.075, "−0.075 cos 3θ", "warn", 13.5, "middle", dy=-13, bold=True)
    ax.label(180, -0.5, "the sum", "path", 14, "middle", bold=True)
    return f


@figure("tfe-chain")
def _():
    f = Fig(660, 330, "Eight arrows of length 1 laid end to end. The first points to the right and each of the others is turned by 25 degrees to the left. The chain bends like a part of a circle. One long arrow goes from its start to its end. It is 4.55 long and points almost straight up, at 87.5 degrees.")
    k = 62
    w = cmath.rect(1, math.radians(25))
    p = [0j]
    for j in range(8):
        p.append(p[-1] + w**j)
    x0, y0 = 270, 304
    q = [(x0 + k * z.real, y0 - k * z.imag) for z in p]
    for j, (u, v) in enumerate(pairwise(q)):
        f.line(*u, *v, "path" if j not in (0, 7) else "warn", 2.8, arrow=True)
        f.dot(*u, "ink", 3)
    f.line(*q[0], *q[-1], "done", 3.6, arrow=True)
    f.text(q[1][0] - 28, y0 + 14, "first: 0°", "warn", 13.5, "middle", bold=True)
    f.text((q[-1][0] + q[-2][0]) / 2 + 26, (q[-1][1] + q[-2][1]) / 2 - 14, "last: 175°", "warn", 13.5, "start", bold=True)
    mx, my = (q[0][0] + q[-1][0]) / 2, (q[0][1] + q[-1][1]) / 2
    f.text(mx - 14, my - 9, "sum: 4.55 long,", "done", 14.5, "end", bold=True)
    f.text(mx - 14, my + 10, "direction 87.5°", "done", 14.5, "end", bold=True)
    f.text(q[4][0] + 26, q[4][1] - 2, "each arrow turned", "ink", 13.5, "start")
    f.text(q[4][0] + 26, q[4][1] + 15, "by 25° more", "ink", 13.5, "start")
    return f


@figure("tfe-ghosts")
def _():
    f = Fig(660, 220, "Part of the radio band from 95.5 to 100 megahertz. Two tall bars stand at the stations 97.3 and 98.1. Two short bars, the ghosts, stand at 96.5 and 98.9. All neighbours are 0.8 megahertz apart.")
    X = lambda v: 40 + (v - 95.5) * 132
    f.line(30, 160, 640, 160, "ink", 1.4)
    for v in (96, 97, 98, 99, 100):
        f.line(X(v), 160, X(v), 165, "ink", 1.1)
        f.text(X(v), 180, f"{v}", "ink", 13)
    f.text(330, 206, "frequency in MHz", "ink", 13)
    for v, s, col in ((97.3, 0.955, "path"), (98.1, 0.955, "path"), (96.5, 0.15, "warn"), (98.9, 0.15, "warn")):
        h = 118 * s
        f.rect(X(v) - 7, 160 - h, 14, h, col, col, 1)
        f.text(X(v), 160 - h - 27, f"{v}", col, 14, bold=True)
        f.text(X(v), 160 - h - 11, "0.955" if col == "path" else "0.015", col, 13)
    f.text(X(96.5), 92, "2α − β", "warn", 14, bold=True)
    f.text(X(98.9), 92, "2β − α", "warn", 14, bold=True)
    return f


@figure("tfe-window")
def _():
    f = Fig(660, 290, "Two curves over the frequency from 0 to 80 turns a second. Both start at 1. The curve for 10 readings falls slowly, is 0.94 at 10, reaches zero at 50 and is 0.16 in size at 60. The curve for 25 readings falls fast, is 0.64 at 10 and reaches zero at 20, 40, 60 and 80.")
    ax = Axes(f, (62, 26, 560, 208), (0, 80), (0, 1), grid=(10, 0.25), ticks=(10, 0.25), xname="", yname="")

    def m(n):
        return lambda v: 1 if v < 1e-6 else abs(math.sin(n * math.pi * v / 500) / (n * math.sin(math.pi * v / 500)))

    ax.plot(m(25), "warn", 2.4, dash=True)
    ax.plot(m(10), "path", 3)
    f.text(342, 266, "turns a second", "ink", 13)
    f.text(76, 13, "share that is left", "ink", 13, "start")
    ax.dot(10, m(10)(10), "path", "0.94", dx=9, dy=-9)
    ax.dot(10, m(25)(10), "warn", "0.64", dx=-9, dy=9, anchor="end")
    ax.dot(60, m(10)(60), "path", "0.16", dx=0, dy=-14, anchor="middle")
    ax.dot(50, 0, "path")
    ax.dot(60, 0, "warn")
    ax.label(27, m(10)(27), "10 readings", "path", 14, "start", dx=12, dy=-6, bold=True)
    ax.label(31, m(25)(31), "25 readings", "warn", 14, "middle", dx=-14, dy=-18, bold=True)
    return f


@figure("tfe-buoy")
def _():
    f = Fig(660, 300, "Three curves over one wave, from 0 to 360 degrees. The force is a cosine. The speed is a cosine that comes 60 degrees later. The power swings twice as fast, between minus 2.4 and 7.2 kilowatts, around a dashed line at 2.4. It is below zero from 90 to 150 degrees and from 270 to 330 degrees.")
    ax = Axes(f, (56, 20, 560, 232), (0, 360), (-4, 8), grid=(30, 2), ticks=(60, 2), xname="", yname="")
    c = lambda d: math.cos(math.radians(d))
    for a, b in ((90, 150), (270, 330)):
        n = 24
        pts = [(a + (b - a) * j / n, 4.8 * c(2 * (a + (b - a) * j / n) - 60) + 2.4) for j in range(n + 1)]
        ax.area([(a, 0), *pts, (b, 0)], "warn")
    ax.plot(lambda d: 3 * c(d), "muted", 2)
    ax.plot(lambda d: 3 * c(d - 60), "done", 2, dash=True)
    ax.plot(lambda d: 4.8 * c(2 * d - 60) + 2.4, "path", 3)
    ax.seg(0, 2.4, 360, 2.4, "path", 1.6, dash=True)
    f.text(336, 286, "ω*t* in degrees", "ink", 13)
    ax.label(210, 7.2, "power in kW", "path", 14, "start", dx=26, dy=6, bold=True)
    ax.label(120, 2.4, "mean 2.4 kW", "path", 13.5, "middle", dx=8, dy=-11, bold=True)
    ax.label(180, -3, "force", "ink", 13.5, "end", dx=-14, dy=6, bold=True)
    ax.label(240, -3, "speed", "done", 13.5, "start", dx=14, dy=6, bold=True)
    return f


@figure("tfe-engine")
def _():
    f = Fig(660, 270, "Two circles for the crank angle 25 degrees. On the left are the four arrows of the first wave: two at 25 degrees and two at 205 degrees. They cancel. On the right are the four arrows of the second wave, with all angles doubled. All four point to 50 degrees and add up.")
    for cx, k, t1, t2 in ((165, 1, "first wave: angles as they are", "2 + 2 opposite: the sum is 0"), (495, 2, "second wave: all angles doubled", "4 in one direction: they add up")):
        f.circle(cx, 126, 84, "muted", None, 1.2)
        f.line(cx - 104, 126, cx + 104, 126, "muted", 1)
        f.line(cx, 28, cx, 222, "muted", 1)
        seen = {}
        for name, d in (("1", 25), ("2", 205), ("3", 205), ("4", 25)):
            seen.setdefault(k * d % 360, []).append(name)
        for a, who in seen.items():
            n = len(who)
            for j in range(n):
                off = (j - (n - 1) / 2) * 7
                ox, oy = -off * math.sin(math.radians(a)), -off * math.cos(math.radians(a))
                x, y = _at(cx, 126, 84, a)
                f.line(cx + ox, 126 + oy, x + ox, y + oy, "path" if a == 25 or k == 2 else "warn", 2.4, arrow=True)
            x, y = _at(cx, 126, 106, a)
            f.text(x + (14 if x > cx else -14), y, ", ".join(who), "path" if a == 25 or k == 2 else "warn", 14, bold=True)
        f.text(cx, 14, t1, "ink", 14, bold=True)
        f.text(cx, 250, t2, "ink", 13.5)
    return f


@figure("tfe-spike")
def _():
    f = Fig(660, 290, "The curve of D from minus 180 to 180 degrees for n equal to 10. At 0 it has a narrow spike of height 21. It reaches zero at 17.1 degrees on both sides. Outside it swings in small waves that become smaller.")
    ax = Axes(f, (56, 20, 560, 224), (-180, 180), (-6, 22), grid=(30, 7), ticks=(60, 21), xname="", yname="")

    def d(v):
        h = math.radians(v) / 2
        return 21 if abs(h) < 1e-9 else math.sin(21 * h) / math.sin(h)

    ax.plot(d, "path", 2.6, samples=900)
    ax.dot(0, 21, "warn", "21 arrows in one direction", dx=12, dy=4)
    w = 360 / 21
    ax.dot(w, 0, "warn")
    ax.dot(-w, 0, "warn")
    ax.label(w, 0, "zero at 17.1°", "warn", 13.5, "start", dx=16, dy=-44, bold=True)
    f.text(336, 278, "*x* in degrees", "ink", 13)
    return f


@figure("tfe-fm")
def _():
    f = Fig(660, 280, "Two bar charts for the two frequencies 100 and 100 and the index 4. On the left are the bars from minus 400 to 600: up or down according to their sign, with the values 0.281 at minus 300, minus 0.430 at minus 200, 0.364 at minus 100, minus 0.397 at 100, minus 0.066 at 200, 0.364 at 300, 0.430 at 400, 0.281 at 500 and 0.132 at 600. On the right are the sizes after folding: 0.76, 0.36, 0.08, 0.56, 0.23 and 0.15.")
    J = (-0.397, -0.066, 0.364, 0.430, 0.281, 0.132)
    raw = {100 * (1 + n): J[n] for n in range(6)} | {100 * (1 - n): (-1) ** n * J[n] for n in range(2, 6)}
    X = lambda v: 176 + v * 0.27
    f.line(26, 130, 352, 130, "ink", 1.3)
    f.line(X(0), 30, X(0), 236, "muted", 1.2)
    for v, s in raw.items():
        h = -150 * s
        col = "warn" if v < 0 else "path"
        f.rect(X(v) - 6, min(130, 130 + h), 12, abs(h), col, col, 1)
    for v in (-400, -200, 0, 200, 400, 600):
        f.text(X(v) + (0 if v else -9), 250, f"{v}".replace("-", "−"), "ink", 12.5)
    f.text(X(-230), 14, "negative: to be folded", "warn", 13, bold=True)
    f.text(X(330), 14, "the others", "path", 13, bold=True)
    out = [abs(raw[100 * k] - raw.get(-100 * k, 0)) for k in range(1, 5)] + [0.232, 0.147]
    Y = lambda k: 400 + 42 * (k - 1)
    f.line(376, 196, 640, 196, "ink", 1.3)
    for k, s in enumerate(out, 1):
        h = 190 * s
        f.rect(Y(k) - 8, 196 - h, 16, h, "done", "done", 1)
        f.text(Y(k), 196 - h - 12, f"{s:.2f}", "ink", 12.5, bold=True)
        f.text(Y(k), 214, f"{100 * k}", "ink", 12.5)
    f.text(508, 14, "after folding", "done", 13, bold=True)
    f.text(330, 272, "frequency in turns a second", "ink", 13)
    return f


# -- 7.8 hyperbolic functions -------------------------------------------------


def _hang(x, a):
    """The depth-free height of a hanging string above its lowest point."""
    return a * (math.cosh(x / a) - 1)


@figure("hyp-string")
def _():
    f = Fig(660, 300, "A street seen along its length. Two houses stand 20 metres apart, with hooks 6.5 metres above the street. A string of lights hangs between the hooks in a curve. Its lowest point is 3.71 metres above the street. A dashed corner shows the estimate, 3.3 metres above the street. A lorry 4 metres high stands below, and its roof is higher than the lowest lamp.")
    k = 24.5
    cx, gy = 330, 262
    X = lambda x: cx + k * x
    Y = lambda y: gy - k * y
    f.line(20, gy, 640, gy, "ink", 1.6)
    for s in (-1, 1):
        x0 = X(10 * s)
        f.rect(min(x0, x0 + 60 * s), Y(9.4), 60, 9.4 * k, "ink", "compare", 1.4)
        f.dot(x0, Y(6.5), "ink", 4)
    f.rect(X(-1.25), Y(4), 2.5 * k, 3.4 * k, "ink", "compare", 1.6)
    f.circle(X(-0.8), Y(0.36), 8.5, "ink", "ink", 1)
    f.circle(X(0.8), Y(0.36), 8.5, "ink", "ink", 1)
    f.poly([(X(-10), Y(6.5)), (X(0), Y(6.5 - 3.2016)), (X(10), Y(6.5))], "muted", None, 1.8, dash=True)
    a = 18.3928
    low = 6.5 - _hang(10, a)
    pts = [(X(x / 4), Y(low + _hang(x / 4, a))) for x in range(-40, 41)]
    f.poly(pts, "warn", None, 2.6)
    for j in range(-9, 10):
        f.dot(X(j), Y(low + _hang(j, a)) + 4, "warn", 3)
    f.line(X(-10), Y(8.2), X(10), Y(8.2), "ink", 1.3, arrow=True)
    f.line(X(10), Y(8.2), X(-10), Y(8.2), "ink", 1.3, arrow=True)
    f.text(cx, Y(8.2) - 12, "20 m", "ink", 14, bold=True)
    f.text(X(-10) + 10, Y(6.5) - 13, "hook, 6.5 m", "ink", 13, "start")
    f.text(X(1.25) + 12, Y(1.9), "4.0 m high", "ink", 13.5, "start")
    f.text(X(5.6), Y(3.2), "21 m of string", "warn", 14, "start", bold=True)
    return f


@figure("hyp-split")
def _():
    f = Fig(660, 330, "The graphs of cosh x, sinh x and half of e to the x, for x from minus 3 to 3. cosh x is a valley with the lowest point 1 at x equal to 0. sinh x rises from the lower left through zero to the upper right. Half of e to the x lies between them and comes close to both on the right.")
    ax = Axes(f, (150, 16, 360, 288), (-3, 3), (-5, 7), grid=(1, 1), ticks=(1, 2), xname="*x*", yname="")
    clip = lambda g, lo, hi: lambda x: g(x) if lo <= g(x) <= hi else None
    ax.plot(clip(lambda x: math.exp(x) / 2, -5, 7), "muted", 2, dash=True)
    ax.plot(clip(math.cosh, -5, 7), "path", 3)
    ax.plot(clip(math.sinh, -5, 7), "warn", 3)
    ax.dot(0, 1, "path")
    ax.label(-2, math.cosh(2), "cosh *x*", "path", 15, "end", dx=-12, dy=4, bold=True)
    ax.label(-1.5, math.sinh(-1.5), "sinh *x*", "warn", 15, "end", dx=-12, dy=-2, bold=True)
    ax.label(2.65, 6.8, "½ *e*ˣ", "ink", 14, "start", dx=12, dy=4)
    return f


@figure("hyp-circle")
def _():
    f = Fig(660, 310, "Left: the unit circle with a point at the angle 1. Its coordinates are cosine 0.54 and sine 0.84. Right: the right-hand branch of the hyperbola x squared minus y squared equals 1, with a point for t equal to 1. Its coordinates are cosh 1, which is 1.54, and sinh 1, which is 1.18. The branch comes close to the dashed diagonals.")
    k = 96
    cx, cy = 150, 156
    f.line(cx - 124, cy, cx + 124, cy, "muted", 1.2)
    f.line(cx, cy - 130, cx, cy + 130, "muted", 1.2)
    f.circle(cx, cy, k, "ink", None, 1.8)
    x, y = cx + k * math.cos(1), cy - k * math.sin(1)
    f.line(cx, cy, x, cy, "path", 3.6)
    f.line(x, cy, x, y, "warn", 3.6)
    f.line(cx, cy, x, y, "muted", 1.6)
    f.dot(x, y, "ink", 5)
    f.text((cx + x) / 2, cy + 16, "cos *t*", "path", 14.5, bold=True)
    f.text(x + 5, cy - 15, "sin *t*", "warn", 13.5, "start", bold=True)
    f.text(cx, 300, "*x*² + *y*² = 1", "ink", 14, bold=True)
    ox, k = 390, 84
    f.line(ox - 20, cy, ox + 240, cy, "muted", 1.2)
    f.line(ox, cy - 130, ox, cy + 130, "muted", 1.2)
    f.line(ox, cy, ox + 128, cy - 128, "muted", 1.2, dash=True)
    f.line(ox, cy, ox + 128, cy + 128, "muted", 1.2, dash=True)
    f.poly([(ox + k * math.cosh(t / 20), cy - k * math.sinh(t / 20)) for t in range(-24, 25)], "ink", None, 2.2)
    x, y = ox + k * math.cosh(1), cy - k * math.sinh(1)
    f.line(ox, cy, x, cy, "path", 3.6)
    f.line(x, cy, x, y, "warn", 3.6)
    f.dot(x, y, "ink", 5)
    f.text((ox + x) / 2 - 12, cy + 16, "cosh *t*", "path", 14.5, bold=True)
    f.text(x + 9, (cy + y) / 2, "sinh *t*", "warn", 14.5, "start", bold=True)
    f.text(ox + 110, 300, "*x*² − *y*² = 1", "ink", 14, bold=True)
    return f


@figure("hyp-tanh")
def _():
    f = Fig(660, 240, "The graph of tanh x for x from minus 4 to 4. It rises from close to minus 1 through zero to close to 1. Near zero it follows the dashed line y equals x. Two dashed lines mark the heights 1 and minus 1.")
    ax = Axes(f, (60, 18, 540, 200), (-4, 4), (-1.25, 1.25), grid=(1, 0.5), ticks=(1, 1), xname="*x*", yname="")
    ax.seg(-4, 1, 4, 1, "muted", 1.5, dash=True)
    ax.seg(-4, -1, 4, -1, "muted", 1.5, dash=True)
    ax.seg(-1.15, -1.15, 1.15, 1.15, "warn", 1.8, dash=True)
    ax.plot(math.tanh, "path", 3)
    ax.dot(1, math.tanh(1), "path", "0.76", dx=10, dy=12)
    ax.dot(2, math.tanh(2), "path", "0.96", dx=2, dy=16)
    ax.label(-2.2, -0.62, "tanh *x*", "path", 15, "middle", bold=True)
    ax.label(1.15, 1.15, "*y* = *x*", "warn", 13.5, "start", dx=8, dy=0, bold=True)
    return f


@figure("hyp-link")
def _():
    f = Fig(660, 270, "A piece of the curve y equals cosh x. At one place a small right triangle is drawn under the curve. Its lower side is h, its upright side is h sinh x, and its long side lies along the curve and is h cosh x.")
    ax = Axes(f, (40, 14, 250, 226), (-0.4, 2), (0, 3.6), grid=(1, 1), ticks=(1, 1), xname="*x*", yname="")
    ax.plot(math.cosh, "path", 3)
    x0, h = 1.1, 0.42
    a, b = (ax.X(x0), ax.Y(math.cosh(x0))), (ax.X(x0 + h), ax.Y(math.cosh(x0 + h)))
    f.poly([a, (b[0], a[1]), b], "warn", "warn", 1.6, closed=True)
    f.circle((a[0] + b[0]) / 2 + 2, (a[1] + b[1]) / 2 + 4, 36, "muted", None, 1.3, dash=True)
    f.line(ax.X(x0 + h) + 14, a[1] - 24, 372, 118, "muted", 1.3, dash=True)
    s = math.sinh(1.1)
    w = 128
    px, py = 402, 214
    p, q, r = (px, py), (px + w, py), (px + w, py - w * s)
    f.poly([p, q, r], "warn", "warn", 1.6, closed=True)
    f.line(*p, *r, "path", 3.6)
    f.text(px + w / 2, py + 18, "*h*", "ink", 16, bold=True)
    f.text(px + w + 12, py - w * s / 2, "*h* sinh *x*", "ink", 15.5, "start", bold=True)
    f.text(px + w / 2 - 14, py - w * s / 2 - 10, "*h* cosh *x*", "path", 15.5, "end", bold=True)
    return f


@figure("hyp-axis")
def _():
    f = Fig(660, 260, "Two graphs of the same function, the cosine. Left: along the real axis, from minus 6.3 to 6.3. It swings between minus 1 and 1. Right: along the imaginary axis, from minus 2.6 i to 2.6 i. It is a valley with the lowest value 1 and rises steeply on both sides.")
    left = Axes(f, (34, 24, 300, 190), (-6.3, 6.3), (-2, 6), grid=(1, 1), ticks=(2, 1), xname="", yname="")
    left.plot(math.cos, "path", 3)
    right = Axes(f, (386, 24, 240, 190), (-2.6, 2.6), (-2, 6), grid=(1, 1), ticks=(1, 1), xname="", yname="")
    right.plot(lambda t: math.cosh(t) if math.cosh(t) <= 6 else None, "warn", 3)
    f.text(184, 238, "*z* = *x*, along the real axis", "ink", 13.5)
    f.text(506, 238, "*z* = *iy*, along the imaginary axis", "ink", 13.5)
    f.text(212, 14, "cos *x*", "path", 15, "start", bold=True)
    f.text(524, 14, "cos(*iy*) = cosh *y*", "warn", 15, "start", bold=True)
    return f


@figure("hyp-handle")
def _():
    f = Fig(660, 290, "Temperature against the distance from the end of the handle, from 0 to 20 centimetres. At 20 centimetres, at the pan, both curves start at 180 degrees. The iron curve falls to 125 degrees in the middle and to 108 at the end. The steel curve falls to 78 degrees in the middle and to 55 at the end. Both are level at the end.")
    ax = Axes(f, (64, 26, 520, 210), (0, 20), (0, 200), grid=(5, 50), ticks=(5, 50), xname="", yname="")
    ax.plot(lambda x: 20 + 160 * math.cosh(0.06 * x) / math.cosh(1.2), "path", 3)
    ax.plot(lambda x: 20 + 160 * math.cosh(0.11 * x) / math.cosh(2.2), "done", 3, dash=True)
    ax.seg(0, 20, 20, 20, "muted", 1.5, dash=True)
    ax.dot(20, 180, "warn", "the pan, 180 °C", dx=-12, dy=-8, anchor="end")
    ax.dot(0, 20 + 160 / math.cosh(1.2), "path", "108 °C", dx=10, dy=-13)
    ax.dot(0, 20 + 160 / math.cosh(2.2), "done", "55 °C", dx=10, dy=-13)
    ax.label(9, 127, "iron", "path", 14.5, "middle", dy=-16, bold=True)
    ax.label(12, 90, "stainless steel", "done", 14.5, "start", dx=26, dy=12, bold=True)
    ax.label(3, 20, "the room, 20 °C", "ink", 13, "start", dy=13)
    f.text(64, 12, "°C", "ink", 13, "end")
    f.text(324, 278, "distance from the end, in cm", "ink", 13)
    return f


@figure("hyp-bridge")
def _():
    f = Fig(660, 250, "Left: a string of beads. The beads have equal distances along the string, so where the string is steep they are crowded together when seen from above. Right: a bridge. The ropes from the cable to the road have equal distances across, so every metre of road hangs in the same way.")
    a, half = 0.62, 1.0
    k, cx, top = 132, 166, 40
    y1 = _hang(half, a)
    P = lambda x: (cx + k * x, top + k * 1.05 * (y1 - _hang(x, a)))
    f.poly([P(x / 40) for x in range(-40, 41)], "path", None, 2.4)
    total = a * math.sinh(half / a)
    for j in range(-7, 8):
        s = j * total / 7
        x = a * math.asinh(s / a)
        f.dot(*P(x), "path", 5)
        f.line(P(x)[0], 184, P(x)[0], 196, "warn", 2.2)
    f.line(cx - k, 190, cx + k, 190, "muted", 1.2)
    f.text(cx, 216, "seen from above", "ink", 13)
    f.text(cx, 238, "equal steps along the string", "path", 14, bold=True)
    cx = 494
    Q = lambda x: (cx + k * x, top + k * 1.05 * y1 * (1 - x * x))
    f.poly([Q(x / 40) for x in range(-40, 41)], "done", None, 2.4)
    f.rect(cx - k, 184, 2 * k, 12, "ink", "compare", 1.4)
    for j in range(-6, 7):
        x = j / 6.5
        f.line(*Q(x), cx + k * x, 184, "warn", 1.8)
    for s in (-1, 1):
        f.line(cx + s * k, top - 8, cx + s * k, 206, "ink", 3)
    f.text(cx, 238, "equal steps along the road", "done", 14, bold=True)
    return f


@figure("hyp-soap")
def _():
    f = Fig(660, 280, "The curve cosh u divided by u for u from 0.3 to 3. It falls to its lowest point, 1.509 at u equal to 1.2, and then rises. A horizontal line at 2.5 meets it at u equal to 0.44 and at 2.53. A line at 1.509 touches it. A line at 1.2 does not meet it.")
    ax = Axes(f, (56, 16, 420, 226), (0, 3), (0, 3.5), grid=(0.5, 0.5), ticks=(0.5, 1), xname="*u*", yname="")
    g = lambda u: math.cosh(u) / u if u > 0.28 and math.cosh(u) / u <= 3.5 else None
    ax.plot(g, "path", 3)
    for y, col in ((2.5, "done"), (1.50888, "warn"), (1.15, "muted")):
        ax.seg(0, y, 3, y, col, 1.7, dash=True)
    for u in (0.4392, 2.5322):
        ax.dot(u, 2.5, "done")
    ax.dot(1.19968, 1.50888, "warn")
    x = ax.X(3) + 10
    f.text(x, ax.Y(2.5), "4 cm: two films", "done", 13.5, "start", bold=True)
    f.text(x, ax.Y(1.50888) - 6, "6.63 cm: one", "warn", 13.5, "start", bold=True)
    f.text(x, ax.Y(1.15) + 6, "8.7 cm: none", "ink", 13.5, "start", bold=True)
    ax.label(1.55, 2.9, "cosh *u* / *u*", "path", 15, "middle", bold=True)
    return f


@figure("hyp-disc")
def _():
    f = Fig(660, 360, "A disc with four rings inside. The rings for the true distances 1, 2, 3 and 4 from the centre are drawn at 0.46, 0.76, 0.91 and 0.96 of the radius, closer and closer together. A tree starts at the centre with three branches, and every branch splits into two at each fork. The branches look shorter and shorter towards the rim.")
    R, cx, cy = 164, 250, 180
    pt = lambda z: (cx + R * z.real, cy - R * z.imag)
    f.circle(cx, cy, R, "ink", None, 2.2)
    for d in (1, 2, 3, 4):
        f.circle(cx, cy, R * math.tanh(d / 2), "muted", None, 1.1, dash=True)

    def branch(z, w):
        """The points of a straight way of the true length 1.15 from z, in the direction w seen from z."""
        return [(w * math.tanh(1.15 * t / 16) + z) / (1 + z.conjugate() * w * math.tanh(1.15 * t / 16)) for t in range(9)]

    level = [(0j, None)]
    for depth in range(7):
        nxt = []
        for z, back in level:
            if back is None:
                dirs = [cmath.exp(1j * (math.pi / 2 + 2 * math.pi * k / 3)) for k in range(3)]
            else:
                dirs = [back * cmath.exp(1j * s * 2 * math.pi / 3) for s in (1, -1)]
            for w in dirs:
                way = branch(z, w)
                f.poly([pt(p) for p in way], "path", None, max(3 - 0.5 * depth, 1))
                c = way[-1]
                b = (z - c) / (1 - c.conjugate() * z)
                nxt.append((c, b / abs(b)))
        level = nxt
        for c, _b in level:
            f.dot(*pt(c), "path", max(4.5 - 0.7 * depth, 1))
    f.dot(cx, cy, "warn", 5.5)
    for d, yy in ((1, 100), (2, 66), (3, 34), (4, 10)):
        t = math.tanh(d / 2)
        a = math.radians({1: 38, 2: 44, 3: 50, 4: 56}[d])
        x, y = pt(t * cmath.exp(1j * a))
        f.line(x, y, 446, yy + 6, "muted", 1)
        f.text(452, yy + 6, f"true distance {d}", "ink", 13.5, "start")
    f.text(452, 300, "the rim is infinitely", "ink", 13.5, "start")
    f.text(452, 318, "far away", "ink", 13.5, "start")
    return f


# -- 7.9 rotating arrows ------------------------------------------------------


def _wheel(f, cx, cy, r, blades=5):
    """The fan seen along its axle: rim, hub, blades, and the painted mark at the angle 0."""
    f.circle(cx, cy, r, "ink", None, 2.2)
    for k in range(blades):
        d = 360 / blades * k
        f.poly([_at(cx, cy, 16, d - 20), _at(cx, cy, r - 6, d - 9), _at(cx, cy, r - 6, d + 9), _at(cx, cy, 16, d + 20)], "muted", "compare", 1.2, closed=True)
    f.circle(cx, cy, 14, "ink", "compare", 1.8)
    f.dot(cx + r, cy, "warn", 6)


def _polar(size, deg):
    """The complex number with this size and this angle in degrees."""
    return cmath.rect(size, math.radians(deg))


@figure("rot-fan")
def _():
    f = Fig(660, 330, "Left, a fan wheel with five blades. A mark is painted on the rim at the right, next to a sensor. The wheel turns counter-clockwise, and angles are counted from the mark in that direction. Right, two records over two turns. In the first run the swing has the height 6.00, and its top comes a little before the mark passes. In the second run the height is 8.99, and the top comes a little after.")
    cx, cy, r = 146, 172, 104
    _wheel(f, cx, cy, r)
    f.rect(cx + r + 14, cy - 13, 34, 26, "ink", "compare", 1.5, r=3)
    f.text(cx + r + 31, cy + 30, "sensor", "ink", 13)
    f.text(cx + r + 9, cy - 26, "mark", "warn", 14, "start", bold=True)
    f.arc(cx, cy, r + 20, 38, 82, "path", 2.2)
    f.head(*_at(cx, cy, r + 20, 76), *_at(cx, cy, r + 20, 83), "path", 9)
    f.text(cx + 104, cy - 112, "angles count", "path", 13, "start")
    f.text(cx + 104, cy - 96, "this way", "path", 13, "start")
    f.text(cx, cy + r + 34, "Where is it too heavy?", "ink", 14, bold=True)
    for top, size, ahead, name in ((36, 6.0, 16.26, "first run"), (190, 8.99, -4.59, "with 20 g at the mark")):
        ax = Axes(f, (376, top, 262, 100), (0, 2), (-10, 10), grid=(1, 10), ticks=(9, 10), xname="", yname="")
        for x in (1, 2):
            ax.seg(x, -10, x, 10, "warn", 1.4, dash=True)
        ax.plot(lambda x, s=size, p=ahead: s * math.cos(2 * math.pi * x + math.radians(p)), "path", 2.8)
        f.text(376 + 131, top - 16, name + f": {size:.2f} mm/s", "ink", 13.5, bold=True)
        ax.dot(1 - ahead / 360, size, "path")
    f.text(376 + 131, 314, "dashed: the mark passes the sensor", "warn", 13)
    return f


@figure("rot-shadow")
def _():
    f = Fig(660, 470, "At the top an arrow that turns counter-clockwise around a circle, drawn at its start with the angle 40 degrees. Nine points on the circle show its tip after equal times. Below, the horizontal position of the tip against the time, which runs downwards. The nine points lie straight below the points on the circle. On the circle they are equally far apart, but in the shadow they are close together near the turning points.")
    cx, cy, r = 250, 118, 92
    f.circle(cx, cy, r, "muted", None, 1.6)
    f.line(cx - r - 18, cy, cx + r + 22, cy, "muted", 1.2)
    f.line(cx, cy - r - 14, cx, cy + r + 10, "muted", 1.2)
    y0, dy = 236, 23
    turn = lambda k: 40 + 45 * k
    pts = [(cx + r * math.cos(math.radians(turn(j / 10))), y0 + dy * j / 10) for j in range(0, 93)]
    f.line(cx, y0 - 8, cx, y0 + 9.6 * dy, "muted", 1.2, arrow=True)
    f.line(cx - r, y0 - 8, cx - r, y0 + 9.2 * dy, "muted", 1, dash=True)
    f.line(cx + r, y0 - 8, cx + r, y0 + 9.2 * dy, "muted", 1, dash=True)
    f.poly(pts, "warn", None, 3)
    for k in range(9):
        x, y = _at(cx, cy, r, turn(k))
        if k < 8:
            f.dot(x, y, "path", 4.5)
        f.dot(x, y0 + dy * k, "warn", 4.5)
    x, y = _at(cx, cy, r, 40)
    f.line(x, y, x, y0, "warn", 1.3, dash=True)
    f.line(cx, cy, x, y, "path", 3, arrow=True)
    f.arc(cx, cy, 28, 0, 40, "ink", 1.5)
    f.text(cx + 41, cy - 13, "φ", "ink", 15)
    f.arc(cx, cy, r + 14, 58, 84, "path", 2)
    f.head(*_at(cx, cy, r + 14, 78), *_at(cx, cy, r + 14, 85), "path", 9)
    f.text(cx + r + 40, cy - 26, "The arrow: the same speed", "path", 14.5, "start", bold=True)
    f.text(cx + r + 40, cy - 7, "all the time", "path", 14.5, "start", bold=True)
    f.text(cx + r + 40, y0 + 4 * dy - 10, "Its shadow: quick in the middle,", "warn", 14.5, "start", bold=True)
    f.text(cx + r + 40, y0 + 4 * dy + 9, "slow at the turning points", "warn", 14.5, "start", bold=True)
    f.text(cx + 12, y0 + 9.6 * dy + 2, "time", "ink", 13, "start")
    return f


@figure("rot-triangle")
def _():
    f = Fig(660, 300, "Two drawings of the same triangle. Left, at time 0: an arrow of length 4 at 30 degrees, from its tip an arrow of length 3 at 120 degrees, and the sum of length 5 at 66.87 degrees. Right, a little later: all three arrows have turned by 80 degrees. The triangle has the same shape.")
    for ox, oy, turn, name in ((110, 236, 0, "at time 0"), (540, 236, 80, "a little later")):
        pt = _spot(ox, oy, 38)
        _cross(f, pt, (-1.2, 5) if turn == 0 else (-5, 1.6), (-0.6, 5.4))
        c, d = _polar(4, 30 + turn), _polar(3, 120 + turn)
        f.line(*pt(0j), *pt(c), "path", 3, arrow=True)
        f.line(*pt(c), *pt(c + d), "done", 3, arrow=True)
        f.line(*pt(0j), *pt(c + d), "warn", 3.4, arrow=True)
        side = _polar(0.42, 30 + turn - 90)
        x, y = pt(c / 2 + side)
        f.text(x, y, "4", "path", 15, bold=True)
        x, y = pt(c + d / 2 + _polar(0.42, 30 + turn))
        f.text(x, y, "3", "done", 15, bold=True)
        x, y = pt((c + d) / 2 + _polar(0.42, 66.87 + turn + 90))
        f.text(x, y, "5", "warn", 15, bold=True)
        f.text(*((ox + 70, 284) if turn == 0 else (ox - 70, 284)), name, "ink", 14.5, bold=True)
    f.arc(330, 200, 60, 50, 130, "ink", 1.8)
    f.head(*_at(330, 200, 60, 124), *_at(330, 200, 60, 131), "ink", 9)
    f.text(330, 122, "turns", "ink", 13.5)
    f.text(330, 188, "as one piece", "ink", 13.5)
    return f


@figure("rot-rate")
def _():
    f = Fig(660, 290, "Left, three arrows from zero. The position points at 30 degrees, the speed at 120 degrees, the acceleration at 210 degrees, so each is a quarter turn ahead of the one before. Right, the three swings over one turn. The speed has its top a quarter turn before the position, and the acceleration is the position upside down.")
    pt = _spot(150, 140, 100)
    _cross(f, pt, (-1.25, 1.25), (-1.2, 1.25))
    rows = ((1.0, 30, "path", "position"), (0.84, 120, "done", "speed"), (0.7, 210, "warn", "acceleration"))
    for size, deg, colour, _name in rows:
        f.line(*pt(0j), *pt(_polar(size, deg)), colour, 3.2, arrow=True)
    f.text(*pt(_polar(1.0, 30) + 0.05 + 0.13j), "position", "path", 14, bold=True)
    f.text(*pt(_polar(0.84, 120) - 0.02 + 0.14j), "speed", "done", 14, "end", bold=True)
    f.text(*pt(_polar(0.7, 210) - 0.12 - 0.14j), "acceleration", "warn", 14, bold=True)
    for a in (30, 120):
        f.poly([pt(_polar(0.15, a)), pt(_polar(0.15 * math.sqrt(2), a + 45)), pt(_polar(0.15, a + 90))], "ink", None, 1.3)
    ax = Axes(f, (350, 22, 286, 226), (0, 1), (-1.15, 1.15), grid=(0.25, 0.5), ticks=(0.25, 9), xname="", yname="", fmt=lambda v: {0: "0", 0.25: "¼", 0.5: "½", 0.75: "¾", 1: "1"}.get(round(v, 2), ""))
    for size, deg, colour, _name in rows:
        ax.plot(lambda x, s=size, d=deg: s * math.cos(2 * math.pi * x + math.radians(d)), colour, 2.8)
    f.text(493, 278, "turns", "ink", 13)
    return f


@figure("rot-balance")
def _():
    f = Fig(660, 370, "Left, the plane of the readings. The first reading is 5.76 + 1.68i, the second 8.96 minus 0.72i. The arrow from the first to the second is 3.2 minus 2.4i, the effect of the trial weight. Right, the plane of the weights on the rim. The heavy spot is 18 + 24i, 30 grams at 53.13 degrees. The trial weight is 20 on the real axis. The weight that is needed is minus 18 minus 24i, on the opposite side.")
    pt = _spot(44, 190, 26)
    _cross(f, pt, (-0.8, 10.2), (-4.5, 4.8))
    a, b = 5.76 + 1.68j, 8.96 - 0.72j
    f.line(*pt(0j), *pt(a), "path", 3, arrow=True)
    f.line(*pt(0j), *pt(b), "ink", 2.2, arrow=True)
    f.line(*pt(a), *pt(b), "done", 3, arrow=True)
    f.text(*pt(3.2 + 2.0j), "first run", "path", 14, bold=True)
    f.text(*pt(5.6 - 1.2j), "second run", "ink", 14, bold=True)
    f.text(*pt(7.7 + 1.35j), "what 20 g did", "done", 14, "start", bold=True)
    f.text(176, 24, "readings (mm/s)", "ink", 14.5, bold=True)
    ox, oy, k = 500, 190, 4.1
    qt = _spot(ox, oy, k)
    f.circle(ox, oy, 30 * k, "muted", None, 1.8)
    _cross(f, qt, (-34, 34), (-34, 34))
    u = 18 + 24j
    f.line(*qt(0j), *qt(u), "path", 3, arrow=True)
    f.line(*qt(0j), *qt(20 + 0j), "done", 3, arrow=True)
    f.line(*qt(0j), *qt(-u), "warn", 3, arrow=True)
    f.dot(*qt(30 + 0j), "ink", 5)
    f.text(ox + 30 * k + 8, oy + 15, "mark", "ink", 13, "middle")
    f.text(*qt(20 + 28j), "heavy spot, 30 g", "path", 14, "middle", bold=True)
    f.text(*qt(11 - 4j), "trial, 20 g", "done", 14, "middle", bold=True)
    f.text(*qt(-19 - 30j), "needed, 30 g", "warn", 14, "middle", bold=True)
    f.text(ox, 24, "weights on the rim (g)", "ink", 14.5, bold=True)
    return f


@figure("rot-power")
def _():
    f = Fig(660, 270, "Three panels with voltage, current and power over one turn. In step, the power runs between zero and its top and has a high mean. With the current an eighth of a turn late, the power is negative for a short time and the mean is lower. A quarter of a turn late, the power is as often negative as positive, and the mean is zero.")
    for k, (deg, name) in enumerate(((0, "in step"), (45, "an eighth late"), (90, "a quarter late"))):
        x0 = 22 + 216 * k
        ax = Axes(f, (x0, 40, 186, 176), (0, 1), (-1.1, 1.1), grid=(0.25, 0.55), ticks=(9, 9), xname="", yname="")
        v = lambda x: math.cos(2 * math.pi * x)
        i = lambda x, d=deg: 0.8 * math.cos(2 * math.pi * x - math.radians(d))
        ax.area([(0, 0)] + [(j / 80, v(j / 80) * i(j / 80)) for j in range(81)] + [(1, 0)], "warn")
        ax.plot(v, "path", 2.2)
        ax.plot(i, "done", 2.2)
        ax.plot(lambda x: v(x) * i(x), "warn", 3)
        mean = 0.4 * math.cos(math.radians(deg))
        ax.seg(0, mean, 1, mean, "ink", 1.8, dash=True)
        f.text(x0 + 93, 22, name, "ink", 14.5, bold=True)
    for x, s, colour in ((90, "voltage", "path"), (220, "current", "done"), (350, "power", "warn"), (500, "mean of the power", "ink")):
        f.line(x - 34, 246, x - 8, 246, colour, 3, dash=colour == "ink")
        f.text(x, 246, s, colour, 14, "start", bold=True)
    return f


@figure("rot-decay")
def _():
    f = Fig(660, 390, "Left, the plane with five places for s. A at minus 2 plus 4i, B at minus 0.5 plus 4i, C at 4i, D at 0.5 plus 4i, E at minus 2 on the real axis. Right, the motion of each. A runs past zero once and is at rest. B swings many times and gets smaller. C swings with the same strength. D swings and grows. E falls to zero without swinging.")
    ax = _plane(f, (30, 26, 250, 330), (-3, 2), (-1.4, 5.2))
    marks = (("A", -2 + 4j, "path"), ("B", -0.5 + 4j, "path"), ("C", 4j, "done"), ("D", 0.5 + 4j, "warn"), ("E", -2 + 0j, "path"))
    for name, s, colour in marks:
        ax.dot(s.real, s.imag, colour)
        ax.label(s.real, s.imag, name, colour, 16, "middle", *((12, 17) if name == "C" else (0, -17)), bold=True)
    for k, (name, s, colour) in enumerate(marks):
        y0 = 14 + 74 * k
        bx = Axes(f, (366, y0, 270, 60), (0, 6), (-1.15, 1.15), grid=(9, 9), ticks=(9, 9), xname="", yname="")
        top = math.exp(max(s.real, 0) * 6)
        bx.plot(lambda t, s=s, c=top: (cmath.exp(s * t)).real / c, colour, 2.4)
        f.text(346, y0 + 30, name, colour, 17, "end", bold=True)
    f.text(501, 384, "time", "ink", 13)
    return f


@figure("rot-road")
def _():
    f = Fig(660, 330, "Left, a wheel on a wavy road. A spring and a damper side by side carry the body of the car. Right, the strength of the body's swing, compared with the road, against the speed from 0 to 20 kilometres per hour, for a weak, a medium and a strong damper. All rise from 1, have a top near 4 to 5 kilometres per hour, go through 1 at 6.5, and fall. The weaker the damper, the higher the top. Above 6.5 the strong damper gives the roughest ride.")
    gx = lambda x: 292 - 7 * math.cos(2 * math.pi * (x - 130) / 96)
    f.poly([(x, gx(x)) for x in range(14, 250, 2)], "ink", None, 2.4)
    f.circle(130, 249, 35, "ink", None, 3)
    f.dot(130, 249, "ink", 4)
    f.line(92, 206, 168, 206, "ink", 2)
    f.line(130, 206, 130, 249, "ink", 2)
    ys = [206, 196] + [190 - 9 * j for j in range(8)] + [118, 108]
    xs = [104, 104] + [92 if j % 2 else 116 for j in range(8)] + [104, 104]
    f.poly(list(zip(xs, ys)), "path", None, 2.4)
    f.line(156, 206, 156, 170, "warn", 2.4)
    f.poly([(144, 176), (144, 140), (168, 140), (168, 176)], "warn", None, 2.4)
    f.line(147, 166, 165, 166, "warn", 2.8)
    f.line(156, 140, 156, 108, "warn", 2.4)
    f.rect(56, 58, 148, 50, "ink", "compare", 2)
    f.text(130, 83, "300 kg", "ink", 15, bold=True)
    f.text(80, 158, "spring", "path", 14, "end", bold=True)
    f.text(178, 158, "damper", "warn", 14, "start", bold=True)
    f.text(130, 318, "0.8 m from top to top", "ink", 13.5)
    f.line(82, 303, 178, 303, "ink", 1.2, arrow=True)
    f.line(178, 303, 82, 303, "ink", 1.2, arrow=True)
    ax = Axes(f, (316, 34, 322, 238), (0, 20), (0, 4.5), grid=(5, 1), ticks=(5, 1), xname="", yname="")

    def size(c):
        def g(v):
            w = v / 3.6 * 2 * math.pi / 0.8
            return abs((100 + 1j * c * w) / (100 - w * w + 1j * c * w))
        return g

    ax.seg(0, 1, 20, 1, "muted", 1.6, dash=True)
    ax.plot(size(2.5), "done", 2.6)
    ax.plot(size(5), "path", 3)
    ax.plot(size(12), "warn", 2.6)
    ax.dot(6.482, 1, "ink")
    ax.label(5.6, 3.75, "weak damper", "done", 14, "start", bold=True)
    ax.label(6.1, 2.2, "the car of the example", "path", 14, "start", bold=True)
    ax.label(9.5, 1.32, "strong damper", "warn", 14, "start", bold=True)
    f.text(477, 304, "speed in km/h", "ink", 13.5)
    f.text(477, 18, "swing of the body / swing of the road", "ink", 14, bold=True)
    return f


@figure("rot-ferry")
def _():
    f = Fig(660, 310, "Left, an arrow of length 4 along the real axis. From its tip an arrow of length 3 goes round on a circle. A dashed circle of radius 6 around zero is the limit. The right part of the small circle lies outside it. Right, the shaking over 5 seconds, a fast swing whose strength goes from 5 up and down between 7 and 1 and passes the limit of 6 twice.")
    k = 32
    pt = _spot(38, 152, k)
    _cross(f, pt, (-0.6, 8), (-4.2, 4.2))
    f.circle(*pt(4 + 0j), 3 * k, "done", None, 2)
    f.arc(*pt(0j), 6 * k, -42, 42, "warn", 2)
    f.line(*pt(0j), *pt(4 + 0j), "path", 3.2, arrow=True)
    f.line(*pt(4 + 0j), *pt(4 + 3j), "done", 3.2, arrow=True)
    f.line(*pt(0j), *pt(4 + 3j), "muted", 2, dash=True)
    z = 4 + _polar(3, 62.72)
    for w in (z, z.conjugate()):
        f.dot(*pt(w), "warn", 5)
    f.text(*pt(2 - 0.45j), "left, 4", "path", 14, bold=True)
    f.text(*pt(4.2 + 1.3j), "right, 3", "done", 14, "start", bold=True)
    f.text(*pt(5.0 - 4.3j), "limit, 6", "warn", 14, "start", bold=True)
    f.arc(*pt(4 + 0j), 3 * k + 12, 98, 128, "done", 2)
    f.head(*_at(*pt(4 + 0j), 3 * k + 12, 122), *_at(*pt(4 + 0j), 3 * k + 12, 130), "done", 9)
    ax = Axes(f, (350, 26, 288, 236), (0, 5), (-8, 8), grid=(1, 2), ticks=(1, 2), xname="", yname="")
    env = lambda t: abs(4 + 3j * cmath.exp(0.8j * math.pi * t))
    ax.plot(lambda t: (4 * cmath.exp(20j * math.pi * t) + 3j * cmath.exp(20.8j * math.pi * t)).real, "muted", 1.1, samples=2400)
    ax.plot(env, "path", 3)
    for y in (6, -6):
        ax.seg(0, y, 5, y, "warn", 1.8, dash=True)
    ax.plot(lambda t: -env(t), "path", 3)
    f.text(494, 296, "seconds", "ink", 13.5)
    return f


@figure("rot-blades")
def _():
    f = Fig(560, 330, "The fan wheel with blades at 0, 72, 144, 216 and 288 degrees. An arrow at 233.13 degrees is the weight that is needed, 30 grams. It is the diagonal of a slanted four-sided figure with one side of 25.8 along the blade at 216 degrees and one side of 9.3 along the blade at 288 degrees.")
    cx, cy, r = 280, 164, 132
    _wheel(f, cx, cy, r)
    k = 4.0
    pt = _spot(cx, cy, k)
    p, q = _polar(25.798, 216), _polar(9.291, 288)
    f.line(*pt(p), *pt(p + q), "muted", 1.8, dash=True)
    f.line(*pt(q), *pt(p + q), "muted", 1.8, dash=True)
    f.line(*pt(0j), *pt(p), "path", 3.2, arrow=True)
    f.line(*pt(0j), *pt(q), "done", 3.2, arrow=True)
    f.line(*pt(0j), *pt(p + q), "warn", 3.4, arrow=True)
    for d in (72, 144, 216, 288):
        x, y = _at(cx, cy, r + 20, d)
        f.text(x, y, f"{d}°", "ink", 13.5)
    f.text(cx + r + 12, cy, "0°, the mark", "warn", 13.5, "start", bold=True)
    f.text(cx - r - 26, cy + 52, "25.8 g", "path", 15, "end", bold=True)
    f.text(cx + 66, cy + 62, "9.3 g", "done", 15, "start", bold=True)
    f.text(cx - 104, cy + 134, "30 g", "warn", 15, "end", bold=True)
    f.line(cx - 100, cy + 130, *pt(p + q), "muted", 1)
    f.line(cx - r - 22, cy + 52, *pt(p * 0.98), "muted", 1)
    f.line(cx + 62, cy + 58, *pt(q), "muted", 1)
    return f


@figure("rot-memory")
def _():
    f = Fig(660, 310, "Left, a spiral of 101 points in the plane. It starts at 1 and winds counter-clockwise inwards, a little more than one turn. The point number 39 lies on the negative real axis at minus 0.56. Right, three curves for k from 0 to 100. The first arrow fades from 0.05. The real part of the second goes down to minus 0.028 at 39 and up again. Their sum starts at 0.1, touches zero at 39 and has a second hump near 74.")
    pt = _spot(152, 150, 118)
    f.circle(152, 150, 118, "muted", None, 1.4, dash=True)
    _cross(f, pt, (-1.12, 1.16), (-1.12, 1.12))
    lam = cmath.exp(-0.015 + 0.08j)
    for k in range(101):
        f.dot(*pt(lam**k), "done", 2.7)
    for k in (0, 39, 74):
        f.dot(*pt(lam**k), "warn", 5.5)
    f.text(*pt(1.06 + 0.12j), "k = 0", "warn", 13.5, "start", bold=True)
    f.text(*pt(lam**39 - 0.03 - 0.14j), "39", "warn", 13.5, "end", bold=True)
    f.text(*pt(lam**74 - 0.06 + 0.02j), "74", "warn", 13.5, "end", bold=True)
    ax = Axes(f, (352, 22, 286, 236), (0, 100), (-0.04, 0.1), grid=(20, 0.02), ticks=(20, 0.02), xname="", yname="")
    one = lambda k: 0.05 * math.exp(-0.015 * k)
    two = lambda k: one(k) * math.cos(0.08 * k)
    ax.plot(one, "path", 2.2, dash=True)
    ax.plot(two, "done", 2.2)
    ax.plot(lambda k: one(k) + two(k), "warn", 3.2)
    ax.label(20, 0.062, "the sum", "warn", 14.5, "start", bold=True)
    ax.label(50, 0.041, "first arrow", "path", 14, "start", bold=True)
    ax.label(52, -0.026, "second, real part", "done", 14, "start", bold=True)
    f.text(495, 296, "k, steps into the past", "ink", 13.5)
    return f


# -- 7.10 the fundamental theorem of algebra ----------------------------------


def _poly_at(coefs, z):
    """The polynomial with these coefficients, highest power first, at z."""
    total = 0
    for a in coefs:
        total = total * z + a
    return total


def _zero(f, x, y, colour="warn", k=6, width=2.6):
    """A cross that marks a zero."""
    f.line(x - k, y - k, x + k, y + k, colour, width)
    f.line(x - k, y + k, x + k, y - k, colour, width)


def _curve(ax, points, colour, width=2.6, dash=False):
    """A curve through complex numbers, drawn in the plane of these axes."""
    ax.f.poly([(ax.X(z.real), ax.Y(z.imag)) for z in points], colour, None, width, dash=dash)


@figure("fta-drone")
def _():
    f = Fig(660, 300, "Left, the graph of the polynomial for real s from minus 7 to 2. It comes down from the upper left, crosses the axis at minus 6, runs below it, and crosses it again at minus 1. After that it stays above the axis. Right, the tilt of the drone against the time in seconds. It swings to and fro about once in two seconds, and each swing goes further than the one before. After four seconds it is more than 20 degrees.")
    ax = Axes(f, (56, 40, 250, 216), (-7, 2), (-300, 300), grid=(1, 100), ticks=(2, 100), xname="s", yname="")
    ax.plot(lambda s: (s + 1) * (s + 6) * (s * s - 2 * s + 10), "path", 2.8)
    for s in (-6, -1):
        ax.dot(s, 0, "done", "−6" if s == -6 else "−1", 8 if s == -6 else -8, -12, "start" if s == -6 else "end", 14)
    f.text(181, 24, "P(s) on the real axis", "ink", 14, bold=True)
    bx = Axes(f, (388, 40, 250, 216), (0, 4), (-30, 30), grid=(1, 10), ticks=(1, 10), xname="", yname="")
    bx.plot(lambda t: 0.5 * math.exp(t) * math.cos(3 * t), "warn", 2.8)
    f.text(513, 24, "tilt of the drone, in degrees", "ink", 14, bold=True)
    f.text(513, 290, "seconds after the gust", "ink", 13)
    return f


@figure("fta-valley")
def _():
    f = Fig(660, 280, "Two graphs of the height of the landscape. Left, along the real axis: a curve with its lowest point at 0, where the height is 1. Right, along the imaginary axis: the height is 1 at 0 and goes down on both sides to the height 0 at 1 and at minus 1. Beyond these places it rises again.")
    for left, g, name, colour, xname in ((50, lambda x: x * x + 1, "along the real axis", "path", "x"), (374, lambda y: abs(1 - y * y), "along the imaginary axis", "done", "y")):
        ax = Axes(f, (left, 38, 252, 200), (-1.7, 1.7), (0, 4), grid=(0.5, 1), ticks=(1, 1), xname=xname, yname="")
        ax.plot(g, colour, 3)
        ax.dot(0, 1, "warn")
        f.text(left + 126, 22, name, "ink", 14, bold=True)
        if xname == "y":
            for y in (-1, 1):
                _zero(f, ax.X(y), ax.Y(0))
            ax.label(0, 1, "top of a pass", "warn", 13.5, "start", 10, -16)
        else:
            ax.label(0, 1, "looks like the bottom", "warn", 13.5, "start", 6, 22)
    return f


@figure("fta-loops")
def _():
    f = Fig(660, 440, "Three columns. The upper row shows the walk of z on a circle of radius 0.5, 1.7 and 2.5, with the three zeros minus 2, 1 plus i and 1 minus i marked by crosses. The first circle contains none of them, the second contains two, the third all three. The lower row shows the loop of P of z. The first loop is a small ring to the right of zero. The second goes round zero twice. The third goes round zero three times.")
    c = (1, 0, -2, 4)
    f.text(14, 98, "z", "path", 17, bold=True)
    f.text(16, 318, "P(z)", "done", 15, "middle", bold=True)
    for k, (r, lim, mid, rounds) in enumerate(((0.5, 3.4, 2.4, "0 rounds"), (1.7, 9.4, 3.2, "2 rounds"), (2.5, 21.5, 3.5, "3 rounds"))):
        cx = 136 + 206 * k
        pt = _spot(cx, 98, 27)
        _cross(f, pt, (-3, 3), (-2.8, 2.8))
        f.circle(cx, 98, 27 * r, "path", None, 2.6)
        a, b = pt(cmath.rect(r, 0.75)), pt(cmath.rect(r, 1.05))
        f.head(*a, *b, "path", 10)
        for z in (-2, 1 + 1j, 1 - 1j):
            _zero(f, *pt(complex(z)), "warn", 5, 2.4)
        f.text(cx, 194, f"radius {r}", "ink", 14, bold=True)
        q = _spot(cx - mid * 94 / lim, 312, 94 / lim)
        f.line(cx - 96, 312, cx + 96, 312, "muted", 1.1)
        x0 = q(0j)[0]
        f.line(x0, 312 - 96, x0, 312 + 96, "muted", 1.1)
        loop = [q(_poly_at(c, cmath.rect(r, 2 * math.pi * j / 240))) for j in range(241)]
        f.poly(loop, "done", None, 2.4)
        f.head(*loop[14], *loop[18], "done", 10)
        _zero(f, *q(0j), "warn", 6, 2.8)
        f.text(cx, 430, rounds, "ink", 14, bold=True)
    return f


@figure("fta-factor")
def _():
    f = Fig(660, 310, "Two circles, each with a walking point z in several places and arrows from a zero to these places. Left, the zero lies inside the circle, and the arrows point in all directions. Right, the zero lies outside to the left of the circle, and all arrows point roughly to the right, between a highest and a lowest direction.")
    for cx, zero, title, note in ((166, 0.35 - 0.3j, "zero inside", "one full turn"), (510, -1.75 + 0j, "zero outside", "only to and fro")):
        pt = _spot(cx, 158, 98)
        f.circle(cx, 158, 98, "path", None, 2.4)
        n = 10 if cx == 166 else 6
        for k in range(n):
            z = cmath.rect(1, 2 * math.pi * k / n + 0.2)
            f.line(*pt(zero), *pt(z), "muted", 1.5, arrow=True)
        tips = (cmath.rect(1, 0.9),) if cx == 166 else (cmath.rect(1, math.acos(-1 / 1.75)), cmath.rect(1, -math.acos(-1 / 1.75)))
        for z in tips:
            f.line(*pt(zero), *pt(z), "done", 3, arrow=True)
        _zero(f, *pt(zero), "warn", 7, 3)
        a, b = _at(cx, 158, 98, 20), _at(cx, 158, 98, 28)
        f.head(*a, *b, "path", 11)
        f.text(cx, 24, title, "ink", 14.5, bold=True)
        f.text(cx, 298, note, "done", 14.5, bold=True)
        if cx == 166:
            f.text(*pt(cmath.rect(1.14, 0.9)), "z", "path", 16, bold=True)
    f.text(510 + 98 * 1.16, 122, "z", "path", 16, bold=True)
    return f


@figure("fta-pairs")
def _():
    f = Fig(660, 330, "The complex plane with four crosses. Two lie on the real axis at minus 6 and minus 1. The other two lie at 1 plus 3i and 1 minus 3i, straight above each other, the same distance from the real axis. The half to the right of the imaginary axis is shaded and marked: grows. The left half is marked: dies out.")
    pt = _spot(420, 165, 40)
    f.rect(420, 12, 200, 306, "warn", "warn", 0)
    f.line(120, 165, 632, 165, "ink", 1.6)
    f.line(420, 12, 420, 318, "ink", 1.6)
    f.line(*pt(1 + 3j), *pt(1 - 3j), "muted", 1.6, dash=True)
    for z, name, dx, dy, anchor in ((-6 + 0j, "−6", 0, -16, "middle"), (-1 + 0j, "−1", 0, -16, "middle"), (1 + 3j, "1 + 3i", 16, 0, "start"), (1 - 3j, "1 − 3i", 16, 0, "start")):
        x, y = pt(z)
        _zero(f, x, y, "warn", 7, 3)
        f.text(x + dx, y + dy, name, "ink", 15, anchor, bold=True)
    f.text(270, 40, "real part below 0: dies out", "done", 14.5, bold=True)
    f.text(540, 226, "real part above 0:", "ink", 14.5, bold=True)
    f.text(540, 245, "grows", "ink", 14.5, bold=True)
    f.text(228, 188, "the graph shows only this line", "muted", 13.5)
    return f


@figure("fta-mics")
def _():
    f = Fig(660, 320, "Left, the unit circle with three points. The front is at 1. The fan is at i, and the projector at the angle minus 120 degrees. The last two are marked by crosses. Right, the loudness against the direction from minus 90 to 90 degrees. It is 1 at 0 degrees and touches 0 at minus 41.8 degrees and at 30 degrees. Its largest value, a little above 1, lies a few degrees to the left of the front.")
    pt = _spot(140, 158, 92)
    _cross(f, pt, (-1.3, 1.3), (-1.3, 1.3))
    f.circle(140, 158, 92, "path", None, 2.2)
    z1, z2 = 1j, cmath.rect(1, math.radians(-120))
    f.dot(*pt(1 + 0j), "done", 6)
    for z in (z1, z2):
        _zero(f, *pt(z), "warn", 7, 3)
    f.text(140 + 98, 142, "front", "done", 14, "start", bold=True)
    f.text(152, 46, "fan, 30°", "warn", 14, "start", bold=True)
    f.text(94, 262, "projector, −41.8°", "warn", 14, "middle", bold=True)
    ax = Axes(f, (352, 44, 288, 216), (-90, 90), (0, 1.25), grid=(30, 0.25), ticks=(30, 0.5), xname="", yname="")
    ax.plot(lambda t: abs(_poly_at((1, -(z1 + z2), z1 * z2), cmath.exp(1j * math.pi * math.sin(math.radians(t))))) / abs((1 - z1) * (1 - z2)), "path", 2.8)
    ax.dot(0, 1, "done")
    for t in (30, math.degrees(math.asin(-2 / 3))):
        _zero(f, ax.X(t), ax.Y(0), "warn", 6, 2.8)
    f.text(496, 18, "loudness, front = 1", "ink", 14, bold=True)
    f.text(496, 298, "direction θ in degrees", "ink", 13)
    return f


@figure("fta-pit")
def _():
    f = Fig(660, 300, "The value of the gravel pit in thousands of euros against the interest rate from 0 to 60 percent. At 0 percent it is minus 7. It rises, crosses zero at 10 percent, reaches about 3.2 at 26 percent, falls, and crosses zero again at 50 percent. At 5 percent, the rate that the bank asks, the value is minus 2.82.")
    ax = Axes(f, (70, 24, 560, 222), (0, 60), (-8, 4), grid=(5, 1), ticks=(10, 2), xname="", yname="")

    def worth(p):
        q = 1 + p / 100
        return -100 + 220 / q - 61 / q**2 - 66 / q**3

    ax.area([(10 + k / 2, worth(10 + k / 2)) for k in range(81)], "done")
    ax.plot(worth, "path", 3)
    for p, name, dx, anchor in ((10, "10%", -9, "end"), (50, "50%", 9, "start")):
        ax.dot(p, 0, "done", name, dx, -14, anchor, 15)
    ax.seg(5, -8, 5, worth(5), "warn", 1.6, dash=True)
    ax.dot(5, worth(5), "warn", "at 5%: a loss of 2.82", 12, 8, "start", 14.5)
    ax.label(30, 1.5, "gain", "ink", 15, bold=True)
    f.text(350, 286, "interest rate in percent; the value is in thousands of euros", "ink", 13)
    return f


@figure("fta-ring")
def _():
    f = Fig(660, 320, "A ring seen from above, drawn as the area between two circles with the same centre. The outer circle has the radius 2.5, the hole has the radius 1.5. Three horizontal rays run from left to right at the heights 1, 2 and 3 above the centre line.")
    pt = _spot(300, 178, 50)
    outer, hole = ([_at(300, 178, r, 3 * k) for k in range(121)] for r in (125, 75))
    f.poly(outer + hole[::-1], "compare", "compare", 0, closed=True)
    f.circle(300, 178, 125, "ink", None, 2.4)
    f.circle(300, 178, 75, "ink", None, 2.4)
    f.line(110, 178, 500, 178, "muted", 1.2, arrow=True)
    f.text(512, 178, "x", "muted", 15)
    f.line(300, 178, *pt(cmath.rect(2.5, math.radians(-50))), "muted", 1.4, arrow=True)
    f.text(*pt(cmath.rect(2.0, math.radians(-40)) + 0.04), "2.5", "ink", 14, bold=True)
    f.line(300, 178, *pt(cmath.rect(1.5, math.radians(-130))), "muted", 1.4, arrow=True)
    f.text(*pt(cmath.rect(0.95, math.radians(-150))), "1.5", "ink", 14, bold=True)
    for y in (1, 2, 3):
        f.line(110, 178 - 50 * y, 500, 178 - 50 * y, "path", 2.4, arrow=True)
        f.text(512, 178 - 50 * y, f"y = {y}", "path", 14.5, "start", bold=True)
    return f


@figure("fta-filter")
def _():
    f = Fig(660, 330, "The path of D for the second filter in the complex plane, from 0 degrees on the right to 180 degrees far on the left. It starts at 0.8, runs up and back over the vertical axis, comes down very close to zero on its left side at 70 degrees, passes below zero, swings up again and ends at minus 3.6. A small second picture shows the surroundings of zero enlarged: the path passes to the left of zero and below it.")
    c = (1, -1, 1.2, -0.4)
    ax = _plane(f, (40, 40, 360, 270), (-4, 1.2), (-1.2, 2.7), 1, 1)
    path = [_poly_at(c, cmath.rect(1, math.radians(d / 2))) for d in range(361)]
    _curve(ax, path, "path", 2.8)
    for d in range(0, 181, 30):
        z = _poly_at(c, cmath.rect(1, math.radians(d)))
        ax.dot(z.real, z.imag, "done")
    for d, dx, dy, anchor in ((0, 4, 18, "middle"), (30, 9, -8, "start"), (60, -10, -6, "end"), (90, -9, -3, "end"), (120, 10, -6, "start"), (150, 0, -14, "middle"), (180, 12, -12, "start")):
        z = _poly_at(c, cmath.rect(1, math.radians(d)))
        ax.label(z.real, z.imag, f"{d}°", "ink", 13, anchor, dx, dy)
    _zero(f, ax.X(0), ax.Y(0), "warn", 6, 2.8)
    bx = Axes(f, (452, 62, 188, 188), (-0.2, 0.2), (-0.2, 0.2), grid=0.1, ticks=0.1, xname="", yname="", tick_labels=False)
    near = [z for z in (_poly_at(c, cmath.rect(1, math.radians(d / 10))) for d in range(580, 860)) if abs(z.real) <= 0.2 and abs(z.imag) <= 0.2]
    _curve(bx, near, "path", 3)
    for d in (65, 70, 75, 80):
        z = _poly_at(c, cmath.rect(1, math.radians(d)))
        if abs(z.real) <= 0.2 and abs(z.imag) <= 0.2:
            bx.dot(z.real, z.imag, "done")
            bx.label(z.real, z.imag, f"{d}°", "ink", 13, "end" if d < 72 else "start", -2 if d < 72 else 9, 17 if d < 72 else 14)
    _zero(f, bx.X(0), bx.Y(0), "warn", 7, 3)
    f.text(546, 44, "close to zero, enlarged", "ink", 14, bold=True)
    return f


@figure("fta-axis")
def _():
    f = Fig(660, 330, "Two paths of P of i omega with omega growing from 0. Left, the first drone. The path starts on the positive real axis, rises, turns back over the axis into the lower right quarter, and runs off to the right. It never crosses the vertical axis. Right, the repaired drone. The path starts on the positive real axis and goes once round zero, through the top, the left side and the bottom, and then runs off to the right.")
    for cx, middle, title, turn in ((150, 2, "first drone", "turns by 0° in all"), (486, 22, "repaired drone", "turns by 360° in all")):
        q = _spot(cx, 172, 1)
        f.line(cx - 130, 172, cx + 160, 172, "muted", 1.1)
        f.line(cx, 46, cx, 290, "muted", 1.1)
        path = []
        for k in range(0, 1400):
            w = k / 100
            z = _poly_at((1, 5, middle, 58, 60), 1j * w)
            path.append(cmath.rect(18.5 * math.log(1 + abs(z) / 5), cmath.phase(z)))
        path = [z for z in path if z.real < 156]
        pts = [q(z) for z in path]
        f.poly(pts, "path" if middle == 2 else "done", None, 2.8)
        f.head(*pts[-6], *pts[-1], "path" if middle == 2 else "done", 11)
        f.head(*pts[70], *pts[74], "path" if middle == 2 else "done", 11)
        f.dot(*pts[0], "ink", 5)
        f.text(pts[0][0] + 2, pts[0][1] + 18, "ω = 0", "ink", 13, "end")
        _zero(f, cx, 172, "warn", 7, 3)
        f.text(cx + 10, 24, title, "ink", 14.5, bold=True)
        f.text(cx + 10, 316, turn, "ink", 14.5, bold=True)
    return f


@figure("fta-array")
def _():
    f = Fig(660, 330, "Left, the unit circle with its lower half drawn thick. Four places are marked: at plus 120 degrees in the upper half, wasted, at minus 90 degrees, at minus 120 degrees and at 180 degrees. Straight ahead is the point 1. Right, the field against the direction from 0 to 180 degrees for the arrays A, B and C. All start at 1. A and B touch zero at 109.5 degrees, and after that A rises to one third while B stays below 0.08. C touches zero already at 90 degrees and then has a hump of 0.21.")
    pt = _spot(142, 164, 88)
    _cross(f, pt, (-1.3, 1.3), (-1.3, 1.3))
    f.circle(142, 164, 88, "muted", None, 1.4)
    f.arc(142, 164, 88, 180, 360, "path", 5)
    f.dot(*pt(1 + 0j), "done", 6)
    f.text(142 + 96, 150, "ahead", "done", 13.5, "start", bold=True)
    for deg, name, dx, dy, anchor in ((120, "A, wasted", 0, -16, "middle"), (-120, "A and B", -6, 22, "middle"), (180, "B and C", -4, -18, "middle"), (-90, "C", 12, 20, "start")):
        x, y = pt(cmath.rect(1, math.radians(deg)))
        _zero(f, x, y, "warn", 6.5, 3)
        f.text(x + dx, y + dy, name, "ink", 13.5, anchor, bold=True)
    ax = Axes(f, (358, 40, 282, 226), (0, 180), (0, 1), grid=(30, 0.1), ticks=(30, 0.2), xname="", yname="")
    p = cmath.rect(1, math.radians(-120))
    for zs, colour, dash in (((p, p.conjugate()), "warn", False), ((p, -1 + 0j), "done", False), ((-1j, -1 + 0j), "path", True)):
        front = abs((1 - zs[0]) * (1 - zs[1]))
        ax.plot(lambda t, zs=zs, front=front: abs(math.prod((cmath.exp(1j * math.pi / 2 * (math.cos(math.radians(t)) - 1)) - z for z in zs), start=1)) / front, colour, 2.7, dash=dash)
    ax.label(172, 0.335, "A", "warn", 15, dy=-13, bold=True)
    ax.label(122, 0.207, "C", "path", 15, dy=-13, bold=True)
    ax.label(152, 0.075, "B", "done", 15, dy=-11, bold=True)
    f.text(499, 24, "field, straight ahead = 1", "ink", 14, bold=True)
    f.text(499, 304, "direction θ in degrees", "ink", 13)
    return f


# -- 7.11 functions of a complex number ---------------------------------------


def _trace(f, pt, points, colour, width=1.6, fill=None, closed=False, dash=False):
    """A curve or an area through complex numbers, put on the sheet by pt."""
    f.poly([pt(z) for z in points], colour, fill, width, closed=closed, dash=dash)


def _walk(corners, parts=12):
    """Many points along the straight pieces between these corners."""
    return [a + (b - a) * k / parts for a, b in pairwise(corners) for k in range(parts)] + [corners[-1]]


CLOCK = ([cmath.rect(1, 2 * math.pi * k / 48) for k in range(49)], [0j, 0.75j], [0j, 0.5 + 0j])
LETTER_F = _walk([0, 1j, 0.62 + 1j, 0.62 + 0.8j, 0.22 + 0.8j, 0.22 + 0.58j, 0.52 + 0.58j, 0.52 + 0.38j, 0.22 + 0.38j, 0.22, 0], 5)
HALL = ((68, 1.05), (92, 3.0), (121, 4.9))
RING_IN, RING_OUT = 50, 136


def _hall_strip(f, x0, y0, s, up):
    """The robot's ring unrolled: s pixels for one radian, up(r) pixels for the distance r."""
    width, height = 2 * math.pi * s, up(RING_OUT)
    f.rect(x0, y0 - height, width, height, "muted", "compare", 1.2)
    place = lambda w: (x0 + s * w.imag, y0 - up(math.exp(w.real)))
    for (r, turn), name in zip(HALL, "ABC"):
        for part in CLOCK:
            pts = [math.log(r) + 13 / r * z.imag + 1j * (turn + 13 / r * z.real) for z in part]
            _trace(f, place, pts, "path", 2.2)
        x, y = place(math.log(r) + 1j * turn)
        f.text(x + 13 / r * s + 12, y, name, "ink", 14, "start", bold=True)
    for side in (0, 1):
        turn = 2 * math.pi * side
        sign = 1 if side == 0 else -1
        body = [math.log(72) + 1j * turn] + [math.log(72 + 34 * k / 6) + 1j * (turn + sign * 0.13 * math.cos(k / 6 * 1.2)) for k in range(7)] + [math.log(106) + 1j * turn]
        head = [math.log(114) + 0.09 * math.sin(k * math.pi / 10 - math.pi / 2) + 1j * (turn + sign * 0.09 * math.cos(k * math.pi / 10 - math.pi / 2)) for k in range(11)]
        _trace(f, place, body, "warn", 1.6, "warn", closed=True)
        _trace(f, place, head, "warn", 1.6, "warn", closed=True)
    return width, height


@figure("fcn-ring")
def _():
    f = Fig(660, 420, "Above, a ring around a small robot. In the ring hang three round clocks, A near the inner edge, B in the middle and C near the outer edge, and a person stands at the right, where a dashed line marks the cut. Below, the strip with the angle across and the distance up. Clock A is wider than high, clock B is nearly round, and clock C is higher than wide. One half of the person is at the left end of the strip and the other half at the right end.")
    cx, cy = 330, 146
    f.circle(cx, cy, RING_OUT, "muted", "compare", 1.4)
    f.circle(cx, cy, RING_IN, "muted", "ink", 1.4)
    f.text(cx, cy, "robot", "ink", 14, bold=True)
    pt = _spot(cx, cy, 1)
    ring = lambda w: pt(cmath.exp(w))
    for (r, turn), name in zip(HALL, "ABC"):
        for part in CLOCK:
            _trace(f, ring, [math.log(r) + 13 / r * z.imag + 1j * (turn + 13 / r * z.real) for z in part], "path", 2.2)
        x, y = ring(math.log(r) + 1j * (turn + 24 / r))
        f.text(x, y, name, "ink", 14, bold=True)
    f.line(cx + RING_IN, cy, cx + RING_OUT + 34, cy, "warn", 2, dash=True)
    f.text(cx + RING_OUT + 40, cy, "cut here", "warn", 14, "start", bold=True)
    body = [math.log(72 + 34 * k / 6) + 0.13j * math.cos(k / 6 * 1.2) for k in range(7)]
    _trace(f, ring, body + [w.conjugate() for w in body[::-1]], "warn", 1.6, "warn", closed=True)
    _trace(f, ring, [math.log(114) + 0.09 * cmath.exp(2j * math.pi * k / 20) for k in range(21)], "warn", 1.6, "warn", closed=True)
    s = 92
    width, height = _hall_strip(f, 41, 402, s, lambda r: r - RING_IN)
    f.text(41, 402 - height - 14, "the strip: angle across, distance up", "ink", 14, "start", bold=True)
    return f


@figure("fcn-strip")
def _():
    f = Fig(660, 140, "The strip made with the logarithm of the distance. The clocks A, B and C are all round. A is the largest and C the smallest. The person is still cut into two halves, one at each end.")
    _hall_strip(f, 41, 120, 92, lambda r: 92 * math.log(r / RING_IN))
    return f


@figure("fcn-square")
def _():
    f = Fig(660, 330, "Left, a grid of small squares to the right of the imaginary axis, from 0 to 1.5 across and from minus 1.5 to 1.5 up. One small square is shaded. Right, the image under the square. The upright lines have become parabolas open to the left, the level lines parabolas open to the right. They cross at right angles. The shaded square is now larger and turned, but still almost a square.")
    left, right = _spot(110, 165, 88), _spot(450, 165, 33)
    _cross(f, left, (-0.3, 1.9), (-1.8, 1.8))
    _cross(f, right, (-3.2, 3.2), (-4.7, 4.7))
    cell = _walk([1 + 0.5j, 1.25 + 0.5j, 1.25 + 0.75j, 1 + 0.75j, 1 + 0.5j], 8)
    _trace(f, left, cell, "warn", 2, "warn", closed=True)
    _trace(f, right, [z * z for z in cell], "warn", 2, "warn", closed=True)
    for k in range(7):
        line = _walk([k / 4 - 1.5j, k / 4 + 1.5j], 60)
        _trace(f, left, line, "path", 1.7)
        _trace(f, right, [z * z for z in line], "path", 1.7)
    for k in range(-6, 7):
        line = _walk([k / 4 * 1j, 1.5 + k / 4 * 1j], 40)
        _trace(f, left, line, "done", 1.7)
        _trace(f, right, [z * z for z in line], "done", 1.7)
    f.text(176, 318, "z", "ink", 16, bold=True)
    f.text(545, 304, "z²", "ink", 16, bold=True)
    f.line(286, 165, 330, 165, "ink", 2, arrow=True)
    return f


@figure("fcn-inverse")
def _():
    f = Fig(660, 320, "Left, three upright lines through one half, 1 and 2, and a dashed circle with the radius 1 around 0. Right, three circles that all touch each other at 0. The line through one half has become the largest circle, from 0 to 2. The line through 1 has become the circle from 0 to 1, and the line through 2 the circle from 0 to one half. The dashed circle has stayed the same.")
    left, right = _spot(110, 160, 62), _spot(420, 160, 100)
    _cross(f, left, (-1.4, 2.7), (-2.3, 2.3))
    _cross(f, right, (-1.15, 2.2), (-1.4, 1.4))
    f.circle(*left(0j), 62, "muted", None, 1.8, dash=True)
    f.circle(*right(0j), 100, "muted", None, 1.8, dash=True)
    for a, name, colour in ((0.5, "½", "path"), (1, "1", "done"), (2, "2", "warn")):
        f.line(*left(a - 2.2j), *left(a + 2.2j), colour, 2.6, arrow=True)
        f.text(*left(a + 0.15 - 0.17j), name, colour, 15, bold=True)
        f.circle(*right(0.5 / a + 0j), 50 / a, colour, None, 2.6)
        x, y = right(1 / a + 0j)
        f.head(x, y - 8, x, y + 5, colour, 11)
        f.text(x + 12, y - 15, {0.5: "2", 1: "1", 2: "½"}[a], colour, 15, "middle", bold=True)
    f.dot(*right(0j), "ink", 5)
    f.text(*right(-0.12 + 0.12j), "0", "ink", 15)
    f.text(210, 308, "z", "ink", 16, bold=True)
    f.text(590, 300, "1/z", "ink", 16, bold=True)
    return f


@figure("fcn-exp")
def _():
    f = Fig(660, 330, "Left, a tall narrow rectangle in the plane, 1.6 wide and 2 pi high, divided into small squares. One of them is shaded. Right, a ring around 0. The upright lines of the rectangle have become circles, the level lines have become rays. The shaded square is still almost a square. The lower edge and the upper edge of the rectangle lie on the same ray.")
    left, right = _spot(140, 294, 41), _spot(470, 165, 54)
    _cross(f, left, (-1.6, 1.8), (-0.4, 6.8))
    _cross(f, right, (-2.95, 2.95), (-2.95, 2.95))
    lo, step = -math.pi / 12 * 2, math.pi / 12
    cols, rows = 6, 24
    cell = _walk([complex(lo + a * step, b * step) for a, b in ((3, 4), (4, 4), (4, 5), (3, 5), (3, 4))], 6)
    _trace(f, left, cell, "warn", 2, "warn", closed=True)
    _trace(f, right, [cmath.exp(w) for w in cell], "warn", 2, "warn", closed=True)
    for a in range(cols + 1):
        line = _walk([complex(lo + a * step, 0), complex(lo + a * step, 2 * math.pi)], 96)
        _trace(f, left, line, "path", 1.6)
        _trace(f, right, [cmath.exp(w) for w in line], "path", 1.6)
    for b in range(rows + 1):
        ends = [complex(lo, b * step), complex(lo + cols * step, b * step)]
        edge = b in (0, rows)
        _trace(f, left, ends, "warn" if edge else "done", 3.2 if edge else 1.4)
        _trace(f, right, [cmath.exp(w) for w in ends], "warn" if edge else "done", 3.2 if edge else 1.4)
    f.text(left(0j)[0] - 40, left(2j * math.pi)[1], "2π", "warn", 15, "end", bold=True)
    f.text(left(0j)[0] - 40, left(0j)[1] - 8, "0", "warn", 15, "end", bold=True)
    f.text(232, 316, "z", "ink", 16, bold=True)
    f.text(618, 300, "eᶻ", "ink", 17, bold=True)
    f.line(238, 165, 290, 165, "ink", 2, arrow=True)
    return f


@figure("fcn-small")
def _():
    f = Fig(660, 300, "Left, the plane with three small letters F at different places, all upright and of the same size. Right, what the square makes of them. Each has moved, and each is turned and enlarged by a different amount, but all three can still be read as an F.")
    left, right = _spot(50, 258, 118), _spot(388, 268, 78)
    _cross(f, left, (-0.2, 2.0), (-0.2, 2.0))
    _cross(f, right, (-0.9, 3.3), (-0.2, 3.2))
    for at, colour, name in ((0.45 + 0.75j, "path", "A"), (1.05 + 0.95j, "done", "B"), (1.5 + 0.2j, "warn", "C")):
        shape = [at + 0.3 * z for z in LETTER_F]
        _trace(f, left, shape, colour, 1.8, colour, closed=True)
        _trace(f, right, [z * z for z in shape], colour, 1.8, colour, closed=True)
        for z in (at, at * at):
            pt = left if z == at else right
            f.dot(*pt(z), colour, 4)
        f.text(*left(at + 0.12 - 0.09j), name, colour, 14, bold=True)
        x, y = right(at * at)
        f.text(x + (12 if name == "A" else 16), y + 14, name, colour, 14, bold=True)
    f.text(160, 288, "z", "ink", 16, bold=True)
    f.text(560, 290, "z²", "ink", 16, bold=True)
    return f


@figure("fcn-stairs")
def _():
    f = Fig(660, 400, "A spiral ramp around an upright axis, seen from the front and a little from above. It makes a little more than two rounds. A path on the ramp begins at the front right and climbs once round the axis. It ends straight above its beginning, one floor higher. An arrow between the two points is labelled 2 pi.")
    cx, base, k, rise = 300, 330, 150, 20.5
    spot = lambda r, t: (cx + k * r * math.cos(t), base - 0.36 * k * r * math.sin(t) - rise * t)
    start, stop, steps = -0.3 * math.pi, 4.35 * math.pi, 144
    dt = (stop - start) / steps
    pieces = []
    for j in range(steps):
        t = start + j * dt
        mid = t + dt / 2
        far = math.sin(mid) - 0.22 * mid
        pieces.append((far, "ramp", t))
        if 0 <= t < 2 * math.pi - dt / 2:
            pieces.append((far - 1e-6, "path", t))
    f.line(cx, base + 34, cx, 16, "muted", 1.6)
    for _far, kind, t in sorted(pieces, key=lambda p: -p[0]):
        if kind == "ramp":
            f.poly([spot(0.12, t), spot(1, t), spot(1, t + dt), spot(0.12, t + dt)], "path", "path", 0.9, closed=True)
        else:
            f.poly([spot(0.68, t), spot(0.68, min(t + dt, 2 * math.pi))], "warn", None, 4)
    a, b = spot(0.68, 0), spot(0.68, 2 * math.pi)
    f.dot(*a, "warn", 6)
    f.dot(*b, "warn", 6)
    x = cx + k * 1.12
    f.line(a[0], a[1], x + 26, a[1], "ink", 1.2, dash=True)
    f.line(b[0], b[1], x + 26, b[1], "ink", 1.2, dash=True)
    f.line(x + 18, a[1], x + 18, b[1] + 2, "ink", 2, arrow=True)
    f.text(x + 34, (a[1] + b[1]) / 2, "2π", "ink", 17, "start", bold=True)
    f.text(x + 34, a[1], "z = 1, ln z = 0", "warn", 14.5, "start", bold=True)
    f.text(x + 34, b[1], "z = 1, ln z = 2πi", "warn", 14.5, "start", bold=True)
    f.text(36, 60, "height:", "ink", 14, "start")
    f.text(36, 79, "the angle of z", "ink", 14, "start")
    return f


@figure("fcn-match")
def _():
    f = Fig(660, 330, "Left, the sheet of the ohms. The antenna stands at 20 minus 10i. The coil moves it straight up to 20 plus 24.5i. The goal is at 50. Right, the sheet of the reciprocals in thousandths. The antenna stands at 40 plus 20i. The coil moves it clockwise along a circle through 0 and 50, down to 20 minus 24.5i. From there the capacitor moves it straight up to the goal at 20.")
    ax = _plane(f, (44, 40, 250, 240), (0, 60), (-22, 35.6), 10, 20)
    ax.seg(20, -22, 20, 35.6, "muted", 1.6, dash=True)
    ax.seg(20, -10, 20, 24.5, "path", 3.4, arrow=True)
    ax.dot(20, -10, "ink", "antenna", 9, 6)
    ax.label(20, 9, "coil", "path", 14.5, "start", 9, 0, bold=True)
    ax.dot(50, 0, "done", "goal: 50", 0, -14, "middle", 14)
    f.text(170, 312, "z, in ohms", "ink", 14, bold=True)
    bx = _plane(f, (372, 40, 250, 240), (0, 60), (-30, 27.6), 10, 20)
    f.circle(bx.X(25), bx.Y(0), bx.X(25) - bx.X(0), "muted", None, 1.6, dash=True)
    arc = [1000 / (20 + 1j * (-10 + 34.495 * j / 60)) for j in range(61)]
    _curve(bx, arc, "path", 3.4)
    p, q = arc[-4], arc[-1]
    f.head(bx.X(p.real), bx.Y(p.imag), bx.X(q.real), bx.Y(q.imag), "path", 10)
    bx.dot(40, 20, "ink", "antenna", 8, -8)
    bx.label(47, -14, "coil", "path", 14.5, "start", 6, 4, bold=True)
    bx.seg(20, -24.5, 20, -1.2, "warn", 3.4, arrow=True)
    bx.label(20, -11, "capacitor", "warn", 14, "end", -7, 0, bold=True)
    bx.dot(20, 0, "done", "goal: 20", 0, -14, "middle", 14)
    f.text(497, 312, "1/z, in thousandths", "ink", 14, bold=True)
    return f


@figure("fcn-cable")
def _():
    f = Fig(660, 320, "Left, a map with the chimney at 0 and eight numbered places joined by straight pieces. The way goes once round the chimney counter-clockwise and a third of a round further. Right, the angle after each step in degrees. The followed angle rises steadily to 487 at place 8. The principal values, drawn as open points, fall back below 0 at place 4 and end at 127.")
    pts = [6, 2 + 5j, -4 + 4j, -5 - 2j, 1 - 5j, 5 - 1j, 3 + 5j, -3 + 4j]
    pt = _spot(158, 160, 21)
    f.circle(158, 160, 22, "ink", "compare", 2)
    f.text(158, 160, "0", "ink", 14, bold=True)
    for a, b in pairwise(pts):
        f.line(*pt(a), *pt(b), "path", 2.4, arrow=True)
    for k, z in enumerate(pts):
        x, y = pt(z)
        f.dot(x, y, "warn" if k in (0, 7) else "path", 5)
        d = z / abs(z)
        f.text(x + 16 * d.real, y - 16 * d.imag, str(k + 1), "warn" if k in (0, 7) else "ink", 15, bold=True)
    ax = Axes(f, (394, 34, 236, 236), (1, 8), (-180, 540), grid=(1, 90), ticks=(1, 180), xname="", yname="")
    total, chain = 0.0, [(1, 0.0)]
    for k, (a, b) in enumerate(pairwise(pts)):
        total += math.degrees(cmath.phase(b / a))
        chain.append((k + 2, total))
    f.poly([(ax.X(x), ax.Y(y)) for x, y in chain], "path", None, 2.6)
    for (x, y), z in zip(chain, pts):
        ax.dot(x, math.degrees(cmath.phase(z)), "warn", hollow=True)
        ax.dot(x, y, "path")
    ax.label(5.2, 430, "followed", "path", 14, bold=True)
    ax.label(6.6, -130, "principal values", "warn", 14, bold=True)
    f.text(512, 306, "place; angle in degrees", "ink", 13)
    return f


@figure("fcn-slice")
def _():
    f = Fig(660, 300, "Four shapes in the same scale. The slice reaches from the distance 1 to 2 and from 0 to 60 degrees. The logarithm makes a small upright rectangle of it. The reciprocal makes a small slice below the axis, from one half to 1. The square makes a large slice from 1 to 4 and from 0 to 120 degrees.")
    k = 47

    def patch(pt, g, colour, name, at):
        ends = [(1, 0), (2, 0), (2, math.pi / 3), (1, math.pi / 3), (1, 0)]
        rim = [(a[0] + (b[0] - a[0]) * j / 30, a[1] + (b[1] - a[1]) * j / 30) for a, b in pairwise(ends) for j in range(30)]
        _trace(f, pt, [g(cmath.rect(r, t)) for r, t in rim], colour, 2.4, colour, closed=True)
        f.text(*at, name, "ink", 15, bold=True)

    for x, lo, hi, down, up in ((30, -0.3, 2.4, -0.3, 2.2), (190, -0.3, 1.3, -0.3, 1.6), (300, -0.3, 1.3, -1.1, 0.4), (456, -2.2, 4.3, -0.3, 4.2)):
        _cross(f, _spot(x, 232, k), (lo, hi), (down, up))
    patch(_spot(30, 232, k), lambda z: z, "path", "z", (90, 100))
    patch(_spot(190, 232, k), cmath.log, "done", "ln z", (208, 150))
    patch(_spot(300, 232, k), lambda z: 1 / z, "warn", "1/z", (334, 200))
    patch(_spot(456, 232, k), lambda z: z * z, "path", "z²", (600, 70))
    return f


@figure("fcn-linkage")
def _():
    f = Fig(660, 330, "The rods. From the fixed point O two long rods lead to A above and B below. Between A and B hangs a diamond of four short rods with the corners A, P, B and Q. O, P, the middle M and Q lie on one line that rises to the right. P lies on a circle that passes through O. Q lies on an upright dashed line.")
    pt = _spot(150, 222, 4.9)
    p = _polar(32 * math.cos(math.radians(20)), 20)
    q = 1600 / p.conjugate()
    mid = (p + q) / 2
    half = math.sqrt(900 - (abs(q - p) / 2) ** 2) * 1j * p / abs(p)
    a, b = mid + half, mid - half
    f.circle(*pt(16 + 0j), 16 * 4.9, "done", None, 1.8, dash=True)
    f.line(*pt(50 - 20j), *pt(50 + 42j), "warn", 2.4, dash=True)
    f.line(*pt(0j), *pt(q), "muted", 1.4)
    f.line(*pt(a), *pt(b), "muted", 1.4)
    for u, v in ((0j, a), (0j, b)):
        f.line(*pt(u), *pt(v), "ink", 4)
    for u, v in ((a, p), (p, b), (b, q), (q, a)):
        f.line(*pt(u), *pt(v), "path", 4)
    for z, name, dx, dy, colour in ((0j, "O", -16, 4, "ink"), (a, "A", -4, -18, "ink"), (b, "B", -12, 16, "ink"), (p, "P", -14, -12, "done"), (q, "Q", 18, -4, "warn"), (mid, "M", 8, 18, "muted")):
        f.dot(*pt(z), colour, 6)
        x, y = pt(z)
        f.text(x + dx, y + dy, name, colour, 16, bold=True)
    x, y = pt(a / 2)
    f.text(x - 14, y - 12, "50", "ink", 15, bold=True)
    x, y = pt((a + q) / 2)
    f.text(x + 14, y - 8, "30", "path", 15, bold=True)
    f.text(*pt(52 - 16j), "the way of Q", "warn", 14.5, "start", bold=True)
    f.text(*pt(2 - 19j), "the way of P", "done", 14.5, "start", bold=True)
    return f


@figure("fcn-rhumb")
def _():
    f = Fig(660, 330, "Left, a round map with the pole in the middle, circles of latitude for 0, 30 and 60 degrees north, and rays as meridians. The path of the ship starts at the right on the equator and winds inwards on a spiral. Right, the unrolled map. The meridians are parallel upright lines, the circles of latitude are level lines at growing distances, and the path of the ship is a straight line that rises at 45 degrees.")
    pt = _spot(160, 160, 134)
    for lat in (0, 30, 60):
        f.circle(160, 160, 134 * math.tan(math.radians(45 - lat / 2)), "muted", None, 1.4)
    for k in range(12):
        f.line(160, 160, *pt(_polar(1, 30 * k)), "muted", 1)
    path = [cmath.exp((1j - 1) * t / 40) for t in range(0, 260)]
    _trace(f, pt, path, "warn", 3)
    f.dot(*pt(1 + 0j), "warn", 5)
    f.text(160, 312, "seen from above the pole", "ink", 14, bold=True)
    k = 42
    x0, y0 = 366, 276
    for j in range(13):
        f.line(x0 + k * math.pi / 6 * j, y0, x0 + k * math.pi / 6 * j, y0 - 5.6 * k, "muted", 1)
    for lat in (0, 30, 60, 80, 89):
        h = -math.log(math.tan(math.radians(45 - lat / 2)))
        f.line(x0, y0 - k * h, x0 + 2 * math.pi * k, y0 - k * h, "muted", 1.4)
        f.text(x0 - 8, y0 - k * h, f"{lat}°", "ink", 13, "end")
    f.line(x0, y0, x0 + 5.5 * k, y0 - 5.5 * k, "warn", 3, arrow=True)
    f.dot(x0, y0, "warn", 5)
    for j, name in ((0, "0°"), (3, "90° E"), (6, "180°"), (9, "90° W"), (12, "0°")):
        f.text(x0 + k * math.pi / 6 * j, y0 + 14, name, "ink", 12)
    f.text(x0 + math.pi * k, 312, "unrolled", "ink", 14, bold=True)
    return f


@figure("fcn-wing")
def _():
    f = Fig(660, 390, "Left, three circles: one with the radius 1 around 0, one with the radius 1.25 around 0, and one that passes through 1 and has its centre a little to the left and above 0. Right, their images: a flat line from minus 2 to 2, an ellipse, and the outline of a wing with a round nose at the left and a sharp tail at the right end.")
    g = lambda z: z + 1 / z
    c = -0.1 + 0.1j
    for y, centre, r, colour, name in ((64, 0j, 1, "path", "(a)"), (194, 0j, 1.25, "done", "(b)"), (324, c, abs(1 - c), "warn", "(d)")):
        left, right = _spot(150, y, 44), _spot(470, y, 74)
        _cross(f, left, (-1.6, 1.6), (-1.35, 1.35))
        _cross(f, right, (-2.35, 2.35), (-0.7, 0.7))
        ring = [centre + cmath.rect(r, 2 * math.pi * k / 160) for k in range(161)]
        _trace(f, left, ring, colour, 2.6)
        _trace(f, right, [g(z) for z in ring], colour, 2.8)
        for z in (1, -1):
            f.dot(*left(complex(z)), "ink", 3)
        for z in (2, -2):
            f.dot(*right(complex(z)), "ink", 3)
        f.text(36, y, name, "ink", 15, bold=True)
        f.line(240, y - 40, 274, y - 40, "ink", 1.8, arrow=True)
    f.text(470 + 148 + 6, 324 + 16, "2", "ink", 14)
    f.text(470 - 148 - 6, 324 + 16, "−2", "ink", 14)
    f.text(150 + 44 + 10, 324 + 14, "1", "ink", 14)
    return f


@figure("fcn-escher")
def _():
    f = Fig(660, 330, "Left, square frames inside each other, each half as large as the one around it, with eight straight lines to the middle. Every fourth frame is drawn thick. Right, the twisted picture. The thick frames have become one single thick line that winds inwards, and the straight lines have become spirals. The small patches between the lines have kept their shape.")
    size = math.log(16)
    alpha = 2j * math.pi / (size + 2j * math.pi)
    left, right = _spot(164, 165, 148), _spot(494, 165, 148)
    around = [2 * math.pi * k / 240 for k in range(241)]
    edge = lambda t: 1 / max(abs(math.cos(t)), abs(math.sin(t)))
    inside = lambda z: max(abs(z.real), abs(z.imag)) <= 1

    def clipped(points, colour, width):
        piece = []
        for z in [*points, None]:
            if z is not None and inside(z):
                piece.append(z)
            elif len(piece) > 1:
                _trace(f, right, piece, colour, width)
                piece = []
            else:
                piece = []

    for k in range(9):
        thick = k % 4 == 0
        _trace(f, left, [cmath.rect(0.5**k * edge(t), t) for t in around], "path" if thick else "done", 3.2 if thick and k < 8 else 1.3)
    for j in range(8):
        f.line(*left(_polar(edge(math.radians(45 * j)), 45 * j)), *left(0j), "muted", 1.3)
        clipped([1.15 * cmath.exp(alpha * complex(r / 20, math.radians(45 * j))) for r in range(-130, 200)], "muted", 1.3)
    for q in range(4):
        line = [1.15 * cmath.exp(alpha * complex(math.log(edge(t)) - q * math.log(2) - k * size, t)) for k in range(-5, 7) for t in around[:-1]]
        clipped(line, "path" if q == 0 else "done", 3.2 if q == 0 else 1.3)
    f.rect(494 - 148, 165 - 148, 296, 296, "muted", None, 1.4)
    f.line(318, 165, 340, 165, "ink", 2, arrow=True)
    return f


@figure("fcn-paper")
def _():
    f = Fig(660, 300, "Left, a small flag to the right of 0, and the same flag turned by 90 degrees and enlarged 2.4 times, above 0. Right, the sheet of the logarithm. Both flags have exactly the same shape and size there. The second is shifted by 0.88 to the right and by 1.57 upwards.")
    left, right = _spot(170, 258, 72), _spot(400, 258, 82)
    _cross(f, left, (-2.1, 1.9), (-0.2, 3.3))
    _cross(f, right, (-0.4, 2.7), (-0.2, 3.0))
    flag = _walk([1 + 0.15j, 1 + 0.75j, 1.32 + 0.62j, 1 + 0.45j], 10)
    m = 2.4j
    for turn, colour in ((1, "path"), (m, "warn")):
        shape = [turn * z for z in flag]
        _trace(f, left, shape, colour, 2.6)
        _trace(f, right, [cmath.log(z) for z in shape], colour, 2.6)
    a = cmath.log(1 + 0.15j)
    b = cmath.log(m * (1 + 0.15j))
    f.line(*right(a), *right(complex(b.real, a.imag)), "ink", 1.6, dash=True, arrow=True)
    f.line(*right(complex(b.real, a.imag)), *right(b), "ink", 1.6, dash=True, arrow=True)
    x, y = right(complex((a.real + b.real) / 2, a.imag))
    f.text(x, y - 1 + 28, "ln 2.4", "ink", 14)
    x, y = right(complex(b.real, (a.imag + b.imag) / 2))
    f.text(x + 10, y, "90°, or 1.57", "ink", 14, "start")
    f.text(280, 282, "z", "ink", 16, bold=True)
    f.text(600, 282, "ln z", "ink", 16, bold=True)
    return f


@figure("mix7-pegs")
def _():
    f = Fig(440, 300, "A plan with metres to the east and to the north. One peg stands at 2 + i, the other at 8 + 5i. A dashed line joins them.")
    ax = Axes(f, (44, 44, 330, 220), (0, 9.9), (0, 6.6), grid=1, ticks=2, xname="", yname="north")
    f.text(392, 264, "east", "ink", 14, "start")
    ax.seg(2, 1, 8, 5, "muted", 1.6, dash=True)
    ax.dot(2, 1, "path", "2 + i", 10, 12, "start", 15)
    ax.dot(8, 5, "path", "8 + 5i", 10, -10, "start", 15)
    return f


@figure("mix7-squares")
def _():
    f = Fig(500, 460, "The same two pegs with three squares. The first has the line between the pegs as its diagonal and its other corners at 3 + 6i and 7. The other two have this line as a side, one to the upper left of it and one to the lower right.")
    ax = Axes(f, (20, 20, 450, 425), (-3.2, 14.8), (-5.5, 11.5), grid=0, ticks=0, xname="", yname="")
    a, b = 2 + 1j, 8 + 5j
    for turn, colour in ((1j, "done"), (-1j, "warn")):
        ax.f.poly([(ax.X(z.real), ax.Y(z.imag)) for z in (a, b, b + turn * (b - a), a + turn * (b - a))], colour, None, 2.2, closed=True, dash=turn == -1j)
    ax.f.poly([(ax.X(z.real), ax.Y(z.imag)) for z in (a, 7 + 0j, b, 3 + 6j)], "path", "path", 2.4, closed=True)
    for z, name, dx, dy, anchor in ((3 + 6j, "3 + 6i", 8, -14, "start"), (7 + 0j, "7", 12, 14, "start"), (5 + 3j, "5 + 3i", 10, 12, "start")):
        ax.dot(z.real, z.imag, "path", name, dx, dy, anchor, 14)
    ax.dot(2, 1, "ink", "2 + i", -10, 12, "end", 14)
    ax.dot(8, 5, "ink", "8 + 5i", 12, -6, "start", 14)
    return f


@figure("mix7-masts")
def _():
    f = Fig(460, 420, "Two masts, at 0 and at 6 + 8i. A dashed straight line crosses the middle between them at a right angle. It meets the axis at 8.33. A circle around the point with the coordinates minus 2 and minus 2.67, with the radius 6.67, surrounds the mast at 0.")
    ax = _plane(f, (40, 34, 361, 361), (-9.5, 9.5), (-9.8, 9.2), 3, 3)
    centre = complex(-2, -8 / 3)
    _disc(ax, centre, 20 / 3, "path", True)
    _disc(ax, centre, 20 / 3, "path", False, 2.6)
    ax.seg((50 - 8 * 9.2) / 6, 9.2, 9.5, (50 - 6 * 9.5) / 8, "warn", 2.2, dash=True)
    ax.dot(0, 0, "ink", "mast", -8, -12, "end", 14)
    ax.dot(6, 8, "ink", "6 + 8i", -10, -6, "end", 14)
    ax.dot(centre.real, centre.imag, "path", "centre", -8, 12, "end", 13)
    ax.dot(25 / 3, 0, "warn", "8.33", 6, -14, "start", 14)
    return f


@figure("mix7-radio")
def _():
    f = Fig(600, 290, "The current against the frequency, from 970 to 1030 thousand swings a second. With 10 ohms there is a wide hill with its top at 1000. At 1009 it still has a height of 0.66. With 2 ohms the hill is narrow, and at 1009 it has a height of 0.175.")
    ax = Axes(f, (60, 34, 460, 200), (970, 1030), (0, 1.05), grid=(10, 0.25), ticks=(10, 0.5), xname="", yname="")
    f.text(290, 274, "frequency, in thousands per second", "muted", 13)
    f.text(60, 14, "current, compared with the top", "muted", 13, "start")
    share = lambda r: lambda x: r / math.hypot(r, 2 * math.pi * 100 * (x / 1000 - 1000 / x))
    ax.plot(share(10), "path", 2.8)
    ax.plot(share(2), "done", 2.2, dash=True)
    ax.seg(1009, 0, 1009, 1.05, "warn", 1.6, dash=True)
    ax.dot(1009, share(10)(1009), "path", "0.66", 9, -8, "start", 14)
    ax.dot(1009, share(2)(1009), "done", "0.175", 9, -10, "start", 14)
    f.text(ax.X(985.5), ax.Y(0.52), "10 ohms", "path", 14, "end", bold=True)
    f.text(ax.X(1001.6), ax.Y(0.28), "2", "done", 14, "start", bold=True)
    f.text(ax.X(1009) + 6, 40, "neighbour", "warn", 13, "start")
    return f


@figure("mix7-plot")
def _():
    f = Fig(480, 420, "The plot with the corners A at 10 + 5i, B at 60 + 15i, C at 50 + 55i and D at 5 + 40i. Dashed lines join 0 to the four corners. The narrow triangles from 0 to the side A B and from 0 to the side D A lie outside the plot.")
    ax = _plane(f, (40, 40, 384, 348), (0, 64), (0, 58), 10, 10)
    a, b, c, d = 10 + 5j, 60 + 15j, 50 + 55j, 5 + 40j
    dots = lambda zs: [(ax.X(z.real), ax.Y(z.imag)) for z in zs]
    f.poly(dots((0j, a, b)), "warn", "warn", 0.5, closed=True)
    f.poly(dots((0j, a, d)), "warn", "warn", 0.5, closed=True)
    for z in (a, b, c, d):
        ax.seg(0, 0, z.real, z.imag, "muted", 1.4, dash=True)
    f.poly(dots((a, b, c, d)), "path", None, 2.8, closed=True)
    for z, name, dx, dy, anchor in ((a, "A", 8, -12, "start"), (b, "B", 12, 4, "start"), (c, "C", 10, -8, "start"), (d, "D", -4, -14, "middle")):
        ax.dot(z.real, z.imag, "path", name, dx, dy, anchor, 15)
    f.text(ax.X(33), ax.Y(30), "1875 m²", "path", 15, bold=True)
    return f


@figure("mix7-needle")
def _():
    f = Fig(620, 270, "Two circles. Left, the crank just before the half turn, at 170 degrees, and just after it, at 190 degrees. Right, the needle. At 170 degrees of the crank it points almost straight up, at 85 degrees. At 190 degrees it should be at 95 degrees, just beyond the top. The program draws it at minus 85 degrees, almost straight down.")
    for x, title in ((150, "crank z"), (450, "needle")):
        f.circle(x, 145, 95, "muted", None, 1.4)
        f.line(x - 108, 145, x + 108, 145, "muted", 1)
        f.text(x, 20, title, "ink", 15, bold=True)
    for x, angle, colour, dash in ((150, 170, "path", False), (150, 190, "done", False), (450, 85, "path", False), (450, 95, "done", False), (450, -85, "warn", True)):
        f.line(x, 145, *_at(x, 145, 95, angle), colour, 2.6, dash=dash, arrow=True)
    f.text(50, 116, "170°", "path", 14, "end", bold=True)
    f.text(50, 174, "190°", "done", 14, "end", bold=True)
    f.text(464, 40, "85°", "path", 14, "start", bold=True)
    f.text(436, 40, "95°, right", "done", 14, "end", bold=True)
    f.text(470, 252, "−85°, drawn", "warn", 14, "start", bold=True)
    return f


@figure("mix7-mars")
def _():
    f = Fig(520, 400, "The Earth stands in the middle. The path of Mars around it is drawn for two years. It is a wide curve with one small loop on the right. The point nearest to the Earth lies on the inner side of this loop. Arrows show that Mars goes round counter-clockwise on the wide curve and moves downwards at the nearest point.")
    ax = Axes(f, (30, 20, 440, 360), (-2.95, 2.55), (-2.25, 2.25), grid=0, ticks=0, xname="", yname="")
    seen = lambda t: 1.524 * cmath.exp(2j * math.pi * t / 1.881) - cmath.exp(2j * math.pi * t)
    points = [seen(0.97 * (k / 300 - 1)) for k in range(601)]
    _curve(ax, points, "path", 2.4)
    for t in (-0.72, -0.3, 0.3, 0.72):
        p, q = seen(t), seen(t + 0.01)
        f.head(ax.X(p.real), ax.Y(p.imag), ax.X(q.real), ax.Y(q.imag), "path", 11)
    f.line(ax.X(0.524), ax.Y(0), ax.X(0.524), ax.Y(-0.42), "warn", 2.6, arrow=True)
    ax.dot(0.524, 0, "warn", "nearest", -2, 50, "middle", 14)
    ax.dot(0, 0, "done", "Earth", -10, 14, "end", 14)
    return f


@figure("lab7-circle")
def _():
    f = Fig(560, 400, "A circle that passes through the point O. Its diameter from O ends at C, at an angle of 50 degrees, and has the length 10. A ray at 20 degrees cuts the circle at the distance 8.66 from O. A second ray at 170 degrees points up to the left. Its extension backwards meets the circle at the distance 5 from O.")
    O, k = (170, 300), 27
    at = lambda r, d: (O[0] + k * r * math.cos(math.radians(d)), O[1] - k * r * math.sin(math.radians(d)))
    f.line(40, O[1], 490, O[1], "muted", 1.3, arrow=True)
    f.line(O[0], 385, O[0], 24, "muted", 1.3, arrow=True)
    f.circle(*at(5, 50), 5 * k, "path", None, 2.6)
    f.line(*O, *at(10, 50), "path", 2.6, arrow=True)
    f.line(*O, *at(11.4, 20), "muted", 1.4)
    f.line(*O, *at(8.66, 20), "done", 2.8)
    f.dot(*at(8.66, 20), "done", 5)
    f.line(*O, *at(5, 170), "muted", 1.4)
    f.line(*O, *at(5, -10), "warn", 2.8)
    f.dot(*at(5, -10), "warn", 5)
    f.arc(*O, 46, 0, 50, "path", 1.5)
    x, y = at(10, 50)
    f.text(x + 12, y - 8, "C", "path", 16, "start", bold=True)
    x, y = at(6.2, 57)
    f.text(x, y, "10", "path", 15)
    x, y = at(8.66, 20)
    f.text(x + 12, y + 14, "8.66 at 20°", "done", 14, "start")
    x, y = at(5, -10)
    f.text(x + 10, y + 12, "5 backwards: −5", "warn", 14, "start")
    x, y = at(5, 170)
    f.text(x - 4, y - 14, "ray at 170°", "muted", 13)
    x, y = at(2.3, 33)
    f.text(x + 2, y - 2, "50°", "path", 13)
    f.text(O[0] - 12, O[1] + 16, "O", "ink", 15, bold=True)
    return f


@figure("lab7-circuit")
def _():
    f = Fig(620, 250, "A circuit. On the left a generator with 100 volts. The upper wire leads through a box called leads, 1 minus 10 i ohms, to a branching point. From there one way goes down through a box called consumer, 2 minus 10 i ohms, and another way goes down through a condenser with i k ohms. Both end on the lower wire, which leads back to the generator. Arrows mark the current C zero in the leads, C in the consumer and C one in the condenser.")
    top, low = 60, 215
    f.poly([(70, 116), (70, top), (150, top)], "ink", None, 2)
    f.rect(150, top - 20, 150, 40, "path", "path", 2, r=4)
    f.text(225, top, "1 − 10i", "ink", 16)
    f.text(225, top - 34, "leads", "path", 14, bold=True)
    f.poly([(300, top), (540, top), (540, 126)], "ink", None, 2)
    f.poly([(540, 138), (540, low), (70, low), (70, 160)], "ink", None, 2)
    f.circle(70, 138, 22, "ink", None, 2)
    f.text(70, 138, "~", "ink", 24)
    f.text(24, 138, "100 V", "ink", 14)
    f.line(400, top, 400, 90, "ink", 2)
    f.rect(378, 90, 44, 86, "done", "done", 2, r=4)
    f.line(400, 176, 400, low, "ink", 2)
    f.text(368, 122, "consumer", "done", 14, "end", bold=True)
    f.text(368, 144, "2 − 10i", "ink", 16, "end")
    f.line(518, 126, 562, 126, "warn", 3)
    f.line(518, 138, 562, 138, "warn", 3)
    f.text(572, 122, "i k", "ink", 16, "start")
    f.text(540, 164 + 66, "condenser", "warn", 14, bold=True)
    for x1, y1, x2, y2, name, tx, ty in ((322, top, 352, top, "C₀", 337, top - 16), (400, 184, 400, 206, "C", 416, 194), (540, 156, 540, 186, "C₁", 560, 172)):
        f.line(x1, y1, x2, y2, "ink", 2.4, arrow=True)
        f.text(tx, ty, name, "ink", 15, bold=True)
    f.dot(400, top, "ink", 4)
    f.dot(400, low, "ink", 4)
    return f


@figure("lab7-currents")
def _():
    f = Fig(420, 340, "Three arrows from 0. The current C of the consumer points straight up and is 9.8 long. The current C one of the condenser points down and a little to the right, 10 long. The current C zero of the leads is short, 1.96, and points to the right.")
    ax = _plane(f, (60, 30, 280, 280), (-10.5, 10.5), (-10.5, 10.5), 5, 5)
    _go(ax, 0j, 9.804j, "done", 3)
    _go(ax, 0j, 1.961 - 9.804j, "warn", 3)
    _go(ax, 1.961 - 9.804j, 1.961 + 0j, "done", 1.6, True)
    _go(ax, 0j, 1.961 + 0j, "path", 4)
    ax.label(-0.5, 7.6, "C = 9.80 i", "done", 14, "end", bold=True)
    ax.label(3, -7.6, "C₁ = 1.96 − 9.80 i", "warn", 14, "start", bold=True)
    ax.label(2.4, 1.6, "C₀ = 1.96", "path", 14, "start", bold=True)
    return f


@figure("lab7-peak")
def _():
    f = Fig(600, 310, "The voltage at the consumer against k from 0 to 25. It rises steeply from 0, has a sharp peak of 342 volts near k equal to 5.1, and falls to 100 volts at k equal to 10 and 67 volts at k equal to 20. A dashed line marks the 100 volts of the generator.")
    ax = Axes(f, (64, 34, 470, 220), (0, 25), (0, 360), grid=(5, 100), ticks=(5, 100), xname="k", yname="")
    f.text(64, 14, "volts at the consumer", "muted", 13, "start")
    ax.plot(lambda k: 100 * math.hypot(2, 10) * k / math.hypot(20 * k - 98, 3 * k - 30), "path", 2.8, domain=(0, 25), samples=900)
    ax.seg(0, 100, 25, 100, "muted", 1.6, dash=True)
    for k, name, dx, dy in ((20, "67", 0, 20), (10, "100", 14, -14), (5, "337", -14, 0)):
        ax.dot(k, 100 * math.hypot(2, 10) * k / math.hypot(20 * k - 98, 3 * k - 30), "warn", name, dx, dy, "middle" if k == 20 else "start" if k == 10 else "end", 15)
    f.text(300, 296, "k, the ohms of the condenser", "muted", 13)
    f.text(ax.X(24.8), ax.Y(100) - 12, "generator", "muted", 13, "end")
    return f


@figure("lab7-three")
def _():
    f = Fig(520, 445, "Three thin arrows from 0 of the same length 100, at the angles 0, 120 and 240 degrees. Three thick arrows after the load. The first is a little shorter, 94, and turned up. At the tip of the second and of the third the same small arrow is added, which points down and to the right. The second is 86 long and the third 110.")
    ax = _plane(f, (40, 30, 420, 396), (-80, 130), (-106, 92), 0, 0)
    third = cmath.exp(2j * math.pi / 3)
    w = (0.01 - 0.15j) / (1.02 - 0.3j)
    for before, after, colour, name, dx, dy, anchor in ((1, 1 - 2 * w, "path", "V₁: 94", 6, -14, "middle"), (third, third + w, "done", "V₂: 86", -14, 4, "end"), (third**2, third**2 + w, "warn", "V₃: 110", 14, 6, "start")):
        _go(ax, 0j, 100 * before, "muted", 1.4)
        _go(ax, 0j, 100 * after, colour, 3)
        ax.label((100 * after).real, (100 * after).imag, name, colour, 15, anchor, dx, dy, bold=True)
        if before != 1:
            _go(ax, 100 * before, 100 * after, "ink", 1.8)
    return f


@figure("lab7-spiral")
def _():
    f = Fig(440, 400, "A spiral around 0. It starts at 1 on the right, runs counter-clockwise and comes closer to 0. After half a turn it is at minus 0.58, after a full turn at 0.34 and after one and a half turns at minus 0.19.")
    ax = _plane(f, (40, 40, 330, 330), (-1.1, 1.1), (-1.1, 1.1), 0.5, 0.5)
    v = complex(-0.0049363, 0.0283614)
    long = 2 * math.pi / v.imag
    _curve(ax, [cmath.exp(v * long * k / 200) for k in range(501)], "path", 2.6)
    p = cmath.exp(v * long * 0.18)
    _go(ax, 0j, p, "done", 2)
    for k, name, dx, dy, anchor in ((0, "1", 8, -14, "start"), (1, "−0.58", -8, -12, "end"), (2, "0.34", 6, -14, "start")):
        z = cmath.exp(v * long * k / 2)
        ax.dot(z.real, z.imag, "warn", name, dx, dy, anchor, 14)
    ax.dot(cmath.exp(v * long * 1.5).real, 0, "warn")
    return f


@figure("lab7-pair")
def _():
    f = Fig(640, 320, "Two pictures. Left, the positions 3 and 1. The query has turned to 104 degrees and the key to 92 degrees. Right, the positions 10 and 8. The query is at 305 degrees and the key at 293 degrees. In both pictures the arrows have the same lengths, 3.16 and 2.24, and the same angle of 12.3 degrees between them.")
    q, k = 3 + 1j, 1 + 2j
    for x, (m, n) in ((30, (3, 1)), (345, (10, 8))):
        ax = _plane(f, (x, 40, 240, 240), (-3.6, 3.6), (-3.6, 3.6), 1, 0)
        f.text(x + 120, 302, f"m = {m}, n = {n}", "ink", 15, bold=True)
        a, b = q * cmath.exp(0.5j * m), k * cmath.exp(0.5j * n)
        _go(ax, 0j, q, "muted", 1.4)
        _go(ax, 0j, k, "muted", 1.4, True)
        _go(ax, 0j, a, "path", 3)
        _go(ax, 0j, b, "warn", 3)
        side = -1 if a.real < 0 else 1
        ax.label(a.real, a.imag, "query", "path", 14, "end" if side < 0 else "start", 8 * side, 0, bold=True)
        ax.label(b.real, b.imag, "key", "warn", 14, "start" if side < 0 else "end", -10 * side, 4 if side < 0 else 14, bold=True)
    return f


@figure("lab7-decay")
def _():
    f = Fig(620, 520, "Top, a curve against the distance from 8 to 256. It starts at 19.8, falls to about 13, and then goes down with many humps to about 6.5. Two dots mark 13.2 at the distance 51 and 10.7 at the distance 183. Bottom, two curves of shares. The solid one starts at 1, falls quickly to 0.7 and then slowly to 0.3. The dashed one starts at 0.5, rises to 1 at the distance 100 and falls again.")

    def turns(k):
        return [cmath.exp(1j * k * 10000 ** (-2 * p / 128)) for p in range(64)]

    def height(k):
        total, sizes = 0, 0
        for t in turns(k):
            total += t
            sizes += abs(total)
        return sizes / 64

    ax = Axes(f, (60, 30, 490, 190), (0, 260), (0, 22), grid=(50, 5), ticks=(50, 5), xname="", yname="")
    ax.plot(height, "path", 2.2, domain=(8, 256), samples=700)
    for k, name in ((51, "13.2"), (183, "10.7")):
        ax.dot(k, height(k), "warn", name, 0, -16, "middle", 14)
    f.text(60, 12, "average size of the partial sums, d = 128", "muted", 13, "start")
    low = Axes(f, (60, 290, 490, 180), (0, 260), (0, 1.1), grid=(50, 0.25), ticks=(50, 0.5), xname="", yname="")
    low.plot(lambda k: sum(turns(k)).real / 64, "done", 2.4, samples=700)
    low.plot(lambda k: sum(turns(k - 100)).real / 64, "warn", 2.2, samples=700, dash=True)
    f.text(60, 272, "dot product, as a share of the largest possible", "muted", 13, "start")
    f.text(305, 506, "distance m − n", "muted", 13)
    return f
