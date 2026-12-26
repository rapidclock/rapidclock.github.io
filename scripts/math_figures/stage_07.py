"""Figures of Stage 7, Complex numbers."""

from __future__ import annotations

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
