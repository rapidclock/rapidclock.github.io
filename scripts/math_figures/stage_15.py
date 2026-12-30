"""Figures of Stage 15, Differential equations."""

from __future__ import annotations

import math

from . import Fig, figure
from .stage_12 import _Open
from .stage_13 import _curve, _under


# -- 15.1 what a differential equation says ---------------------------------


def _run(rule, t, y, end, n=600):
    """Points (t, y) of the path of y' = rule(t, y) from (t, y) to the time `end`, by the Runge-Kutta rule."""
    h, out = (end - t) / n, [(t, y)]
    for _ in range(n):
        a = rule(t, y)
        b = rule(t + h / 2, y + h / 2 * a)
        c = rule(t + h / 2, y + h / 2 * b)
        d = rule(t + h, y + h * c)
        y += h / 6 * (a + 2 * b + 2 * c + d)
        t += h
        out.append((t, y))
    return out


def _lines(f, ax, rule, ts, ys, size=9, colour="muted"):
    """Short lines of a slope field, all of the same length on the paper."""
    kx, ky = ax.X(1) - ax.X(0), ax.Y(1) - ax.Y(0)
    for t in ts:
        for y in ys:
            dx, dy = kx, ky * rule(t, y)
            s = size / math.hypot(dx, dy)
            x, z = ax.X(t), ax.Y(y)
            f.line(x - s * dx, z - s * dy, x + s * dx, z + s * dy, colour, 1.5)


def _path(f, ax, points, colour, width=3, dash=False, box=None):
    """Draw the part of a path that lies inside the box (y0, y1)."""
    keep = [(ax.X(t), ax.Y(y)) for t, y in points if box is None or box[0] <= y <= box[1]]
    if dash:
        for i in range(0, len(keep) - 8, 16):
            f.line(*keep[i], *keep[i + 8], colour, width)
    else:
        f.poly(keep, colour, None, width)


def _tide(t, x):
    """Speed of the water, x km from the closed end, t hours after high water."""
    return x * (math.pi / 3) * math.sin(math.pi * t / 6) / (8 + 2 * math.cos(math.pi * t / 6))


@figure("de-tide")
def _():
    f = Fig(560, 372, "A map with the hours from 0 to 12 to the right and the distance from the closed end, 0 to 12 km, upwards, filled with short lines. They are flat at 0, 6 and 12 hours, rise in the first half and fall in the second. Three paths follow them. From 4 km up to 6.7 and back to 4, from 6 up to 10 and back to 6, and from 9 up to 12, where the path leaves the map after three and a half hours.")
    ax = _Open(f, (50, 18, 480, 300), (0, 12), (0, 12))
    _lines(f, ax, _tide, [0.5 * k for k in range(1, 24, 2)], [0.6 + 1.2 * k for k in range(10)])
    for start, colour in ((4, "path"), (6, "active"), (9, "compare")):
        way = _run(_tide, 0, start, 12)
        gone = next((k for k, (_, x) in enumerate(way) if x > 12), len(way))
        _path(f, ax, way[:gone], colour, 3.2)
        f.dot(ax.X(0), ax.Y(start), colour, 5.5)
    f.dot(ax.X(6), ax.Y(10), "active", 5.5)
    f.text(ax.X(6), ax.Y(10) - 11, "10 km at 18:00", "active", 14.5, bold=True)
    f.text(ax.X(3.75), ax.Y(11.35), "out at sea", "compare", 14, "start", bold=True)
    f.line(ax.X(0), ax.Y(0), ax.X(12), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(12), "ink", 1.6)
    for k in range(0, 13, 3):
        f.text(ax.X(k), ax.Y(0) + 19, str(12 + k) + ":00", "ink", 13)
        f.text(ax.X(0) - 10, ax.Y(k) + 5, str(k), "ink", 13, "end")
    f.text(290, 362, "time of day", "ink", 13.5)
    f.text(ax.X(0) + 6, 13, "km from the closed end", "ink", 13, "start")
    return f


@figure("de-neighbours")
def _():
    f = Fig(560, 300, "Two slope fields, each with one straight path. Left, for the rule y' = t - y, the straight path is y = t - 1, and four paths with other starts run into it. Right, for the rule y' = y - t, the straight path is y = t + 1, and paths that start just above and just below it leave it, some shooting up and some diving down.")
    for left, rule, line, starts, name in ((36, lambda t, y: t - y, -1, (4, 2, 0.5, -2.5), "y\u2032 = t \u2212 y"), (314, lambda t, y: y - t, 1, (1.5, 1.05, 0.95, 0.5), "y\u2032 = y \u2212 t")):
        ax = _Open(f, (left, 34, 226, 218), (0, 5), (-3, 7))
        _lines(f, ax, rule, [0.25 + 0.5 * k for k in range(10)], [-2.5 + k for k in range(10)], 7)
        f.line(ax.X(0), ax.Y(line), ax.X(5), ax.Y(5 + line), "active", 3)
        for y in starts:
            _path(f, ax, _run(rule, 0, y, 5), "path", 2.6, box=(-3, 7))
            f.dot(ax.X(0), ax.Y(y), "path", 4)
        f.dot(ax.X(0), ax.Y(line), "active", 4.5)
        f.line(ax.X(0), ax.Y(-3), ax.X(0), ax.Y(7), "ink", 1.5)
        f.line(ax.X(0), ax.Y(-3), ax.X(5), ax.Y(-3), "ink", 1.5)
        for k in range(0, 6):
            f.text(ax.X(k), ax.Y(-3) + 18, str(k), "ink", 12.5)
        for k in (-2, 0, 2, 4, 6):
            f.text(ax.X(0) - 8, ax.Y(k) + 4, str(k).replace("-", "\u2212"), "ink", 12.5, "end")
        f.text(left + 113, 22, name, "ink", 15.5, bold=True)
    f.text(149, 292, "the start is forgotten", "path", 14, bold=True)
    f.text(427, 292, "the start decides", "path", 14, bold=True)
    return f


@figure("de-lift")
def _():
    f = Fig(560, 300, "The distance of a chair from its place under the rope against the time. After a hard stop it swings to 1.38 m, back through 0 at 1.74 s and to -1.38 m. After a stop in two halves it goes only to 0.69 m, is back at 0 at 1.74 s and then stays there.")
    ax = _Open(f, (56, 20, 478, 226), (0, 5), (-1.6, 1.6))
    w = math.sqrt(9.81 / 3)
    half = math.pi / w
    f.line(ax.X(0), ax.Y(0), ax.X(5), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(-1.6), ax.X(0), ax.Y(1.6), "ink", 1.5)
    f.line(ax.X(half), ax.Y(-1.5), ax.X(half), ax.Y(1.5), "muted", 1.5, dash=True)
    _curve(ax, lambda t: 2.5 / w * math.sin(w * t), 0, 5, "warn", 3.2, 240)
    _curve(ax, lambda t: 1.25 / w * math.sin(w * t), 0, half, "done", 3.2, 120)
    f.line(ax.X(half), ax.Y(0), ax.X(5), ax.Y(0), "done", 5)
    f.dot(ax.X(half), ax.Y(0), "done", 5.5)
    f.text(ax.X(half / 2), ax.Y(1.38) - 10, "hard stop, 1.38 m", "warn", 14.5, bold=True)
    f.text(ax.X(half / 2), ax.Y(0.69) + 21, "0.69 m", "done", 14, bold=True)
    f.text(ax.X(3.45), ax.Y(0) - 11, "in two halves: at rest", "done", 14.5, bold=True)
    f.text(ax.X(half) + 7, ax.Y(-1.5) + 2, "second half of the braking", "muted", 13, "start")
    for k in range(6):
        f.text(ax.X(k), ax.Y(-1.6) + 18, str(k), "ink", 13)
    for v in (-1, 1):
        f.text(ax.X(0) - 9, ax.Y(v) + 5, str(v).replace("-", "\u2212"), "ink", 13, "end")
    f.text(ax.X(0) - 9, ax.Y(0) + 5, "0", "ink", 13, "end")
    f.text(295, 291, "seconds after the brake is pulled", "ink", 13.5)
    f.text(ax.X(0) + 6, 15, "m", "ink", 13, "start")
    return f


@figure("de-words")
def _():
    f = Fig(292, 262, "Words known against weeks. The path from 0 rises to 427 after 26 weeks. The path from 500 falls to 320 at week 11 and rises to 464. Both run towards the straight line 20t - 100.")
    ax = _Open(f, (40, 14, 240, 202), (0, 26), (-60, 540))
    f.line(ax.X(5), ax.Y(0), ax.X(26), ax.Y(420), "muted", 2, dash=True)
    f.line(ax.X(0), ax.Y(0), ax.X(26), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(-60), ax.X(0), ax.Y(540), "ink", 1.5)
    _curve(ax, lambda t: 20 * t - 100 + 100 * math.exp(-t / 10), 0, 26, "path", 3, 160)
    _curve(ax, lambda t: 20 * t - 100 + 600 * math.exp(-t / 10), 0, 26, "active", 3, 160)
    f.dot(ax.X(10 * math.log(3)), ax.Y(319.7), "active", 5)
    for v in (0, 200, 400):
        f.text(ax.X(0) - 7, ax.Y(v) + 4, str(v), "ink", 12, "end")
    for v in (0, 10, 20):
        f.text(ax.X(v), ax.Y(-60) + 15, str(v), "ink", 12)
    f.text(ax.X(11), ax.Y(320) - 13, "320", "active", 13.5, bold=True)
    f.text(ax.X(8.2), ax.Y(105) - 20, "Robin", "path", 13.5, "end", bold=True)
    f.text(ax.X(3.2), ax.Y(500) + 4, "Kim", "active", 13.5, "start", bold=True)
    f.text(160, 252, "weeks", "ink", 13)
    return f


@figure("de-photos")
def _():
    f = Fig(560, 270, "Four swings of the same period drawn over four seconds, with different heights. All pass through 0.8 at time 0 and through -0.8 at 2 seconds. At one second they are at 1.5, 0.5, -0.5 and -1.5.")
    ax = _Open(f, (50, 22, 484, 196), (0, 4), (-1.9, 1.9))
    f.line(ax.X(0), ax.Y(0), ax.X(4), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(-1.9), ax.X(0), ax.Y(1.9), "ink", 1.5)
    for t, name, anchor in ((0, "picture 1", "start"), (2, "picture 2", "middle"), (4, "picture 3", "end")):
        f.line(ax.X(t), ax.Y(-1.9), ax.X(t), ax.Y(1.9), "muted", 1.3, dash=True)
        f.text(ax.X(t) + (5 if t == 0 else 0), 13, name, "ink", 14, anchor, bold=True)
    for b, colour in ((1.5, "path"), (0.5, "active"), (-0.5, "compare"), (-1.5, "done")):
        _curve(ax, lambda t, b=b: 0.8 * math.cos(math.pi * t / 2) + b * math.sin(math.pi * t / 2), 0, 4, colour, 2.8, 200)
        f.dot(ax.X(1), ax.Y(b), colour, 5)
    for t, v in ((0, 0.8), (2, -0.8), (4, 0.8)):
        f.dot(ax.X(t), ax.Y(v), "ink", 6.5)
    for k in range(5):
        f.text(ax.X(k), ax.Y(-1.9) + 18, str(k), "ink", 13)
    for v in (-1, 0, 1):
        f.text(ax.X(0) - 9, ax.Y(v) + 5, str(v).replace("-", "\u2212"), "ink", 13, "end")
    f.text(292, 261, "seconds", "ink", 13.5)
    return f


@figure("de-bench")
def _():
    f = Fig(292, 214, "Three boards under the same load. The first rests freely on two blocks and sags in an even bow. The second is held between two walls, leaves them level and sags a fifth as much. The third is held by one wall and hangs down at its free end, almost ten times as far as the first.")
    def board(y, shape, colour, name):
        pts = [(46 + 200 * k / 60, y + shape(k / 60)) for k in range(61)]
        f.line(46, y, 246, y, "muted", 1.2, dash=True)
        f.poly(pts, colour, None, 4)
        f.text(146, y - 11, name, colour, 13.5, bold=True)
    board(34, lambda s: 16 * 3.2 * (s**4 - 2 * s**3 + s), "path", "lying on two blocks")
    f.rect(38, 37, 16, 16, "ink", "ink", 1)
    f.rect(238, 37, 16, 16, "ink", "ink", 1)
    board(96, lambda s: 3.2 * 16 * s * s * (1 - s) ** 2, "active", "held between walls")
    f.rect(30, 80, 16, 32, "ink", "ink", 1)
    f.rect(246, 80, 16, 32, "ink", "ink", 1)
    board(152, lambda s: 16 * s * s * (6 - 4 * s + s * s), "compare", "held by one wall")
    f.rect(30, 136, 16, 32, "ink", "ink", 1)
    return f


@figure("de-band")
def _():
    f = Fig(292, 236, "Three paths over the time from 0 to 20, from 0.4, 1 and 3. All enter the band between 1.7 and 2.3 and stay in it, moving up and down together.")
    ax = _Open(f, (36, 12, 246, 186), (0, 20), (0, 3.2))
    f.rect(ax.X(0), ax.Y(2.3), 246, ax.Y(1.7) - ax.Y(2.3), "done", "done", 1)
    rule = lambda t, y: y * (2 - y) + 0.5 * math.sin(t)  # noqa: E731
    for start, colour in ((0.4, "path"), (1, "active"), (3, "compare")):
        _path(f, ax, _run(rule, 0, start, 20, 900), colour, 2.6)
        f.dot(ax.X(0), ax.Y(start), colour, 4.5)
    f.line(ax.X(0), ax.Y(0), ax.X(20), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(3.2), "ink", 1.5)
    for v in (1, 2, 3):
        f.text(ax.X(0) - 7, ax.Y(v) + 4, str(v), "ink", 12, "end")
    for v in (0, 10, 20):
        f.text(ax.X(v), ax.Y(0) + 15, str(v), "ink", 12)
    f.text(159, 230, "time", "ink", 13)
    return f


@figure("de-rewire")
def _():
    f = Fig(560, 316, "Left: straight lines from many starting points to the two targets 2 and -2. They cross each other everywhere. Right: the paths of the flow. Those that start above 0 end at 2, those that start below end at -2, and no two of them cross.")
    starts = [-1.9, -1.4, -0.95, -0.6, -0.3, -0.08, 0.08, 0.3, 0.6, 0.95, 1.4, 1.9]

    def flow(t, x):
        return (2 * math.tanh(min(40, max(-40, 2 * t * x / (1 - t) ** 2))) - x) / (1 - t)

    for left, name in ((34, "straight lines"), (312, "the flow")):
        ax = _Open(f, (left, 34, 226, 226), (0, 1), (-2.4, 2.4))
        for x in starts:
            for goal in (2, -2):
                if name == "straight lines":
                    f.line(ax.X(0), ax.Y(x), ax.X(1), ax.Y(goal), "path" if goal > 0 else "compare", 1.6)
            if name == "the flow":
                pts = _run(flow, 0, x, 0.985, 900) + [(1, 2 if x > 0 else -2)]
                _path(f, ax, pts, "path" if x > 0 else "compare", 2.2)
            f.dot(ax.X(0), ax.Y(x), "ink", 3.4)
        for goal, colour in ((2, "path"), (-2, "compare")):
            f.dot(ax.X(1), ax.Y(goal), colour, 7)
        if name == "the flow":
            f.line(ax.X(0), ax.Y(0), ax.X(1), ax.Y(0), "warn", 2, dash=True)
        f.line(ax.X(0), ax.Y(-2.4), ax.X(1), ax.Y(-2.4), "ink", 1.5)
        for v, s in ((0, "0"), (0.5, "0.5"), (1, "1")):
            f.text(ax.X(v), ax.Y(-2.4) + 18, s, "ink", 12.5)
        for v in (-2, 0, 2):
            f.text(ax.X(0) - 9, ax.Y(v) + 4, str(v).replace("-", "\u2212"), "ink", 12.5, "end")
        f.text(left + 113, 22, name, "ink", 15, bold=True)
    f.text(280, 306, "time t, from noise to picture", "ink", 13.5)
    return f


# -- 15.2 first-order linear equations --------------------------------------

WEATHER = ((0, 5, 6), (5, 15, 16), (15, 23, 7), (23, 33, 18), (33, 40, 11))


def _church(days=WEATHER, start=6.0, tau=10.0, parts=40):
    """Points of T' = (A - T)/tau for outside temperatures A that stay the same in each block (from, to, A)."""
    out, temp = [(days[0][0], start)], start
    for a, b, air in days:
        for k in range(1, parts + 1):
            t = a + (b - a) * k / parts
            out.append((t, air + (temp - air) * math.exp(-(t - a) / tau)))
        temp = out[-1][1]
    return out


@figure("fl-church")
def _():
    f = Fig(560, 316, "Outside temperature as a staircase over forty days, with the values 6, 16, 7, 18 and 11 degrees. The temperature inside the church runs after it on a smooth curve. It rises while the outside is warmer and falls while the outside is colder, with its corners exactly at the steps.")
    ax = _Open(f, (46, 18, 494, 246), (0, 40), (4, 20))
    for a, b, air in WEATHER:
        f.line(ax.X(a), ax.Y(air), ax.X(b), ax.Y(air), "compare", 2.6)
    for (_, b, low), (_, _, high) in zip(WEATHER, WEATHER[1:]):
        f.line(ax.X(b), ax.Y(low), ax.X(b), ax.Y(high), "compare", 1.4, dash=True)
    pts = _church()
    f.poly([(ax.X(t), ax.Y(y)) for t, y in pts], "path", None, 3.4)
    for (_, b, _), k in zip(WEATHER[:-1], range(1, 9)):
        y = pts[40 * k][1]
        f.dot(ax.X(b), ax.Y(y), "path", 5)
    f.line(ax.X(0), ax.Y(4), ax.X(40), ax.Y(4), "ink", 1.6)
    f.line(ax.X(0), ax.Y(4), ax.X(0), ax.Y(20), "ink", 1.6)
    for k in range(0, 41, 10):
        f.text(ax.X(k), ax.Y(4) + 19, str(k), "ink", 13)
    for v in (5, 10, 15, 20):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v), "ink", 13, "end")
    f.text(ax.X(28), ax.Y(18) - 9, "outside", "compare", 14.5, bold=True)
    f.text(ax.X(9.9), ax.Y(8.3), "inside", "path", 14.5, "start", bold=True)
    f.text(293, 307, "days", "ink", 13.5)
    f.text(ax.X(0) + 7, 16, "°C", "ink", 13, "start")
    return f


@figure("fl-memory")
def _():
    f = Fig(560, 262, "The weight of a past day against how long ago it was, a curve that falls from the right to the left like e to the minus s over 10. Three areas under it. The last five days have 39 per cent, the five days before them 24 per cent, and everything earlier 37 per cent.")
    ax = _Open(f, (24, 20, 512, 186), (-40, 0), (0, 0.105))
    w = lambda s: math.exp(s / 10) / 10  # noqa: E731
    for a, b, colour, name, up in ((-40, -10, "compare", "37 %", 0.006), (-10, -5, "active", "24 %", 0.022), (-5, 0, "path", "39 %", 0.03)):
        f.poly([(ax.X(s), ax.Y(v)) for s, v in _under(ax, w, a, b, 60)], colour, colour, 1, closed=True)
        f.text(ax.X((a + b) / 2) + (134 if a == -40 else 0), ax.Y(up), name, colour, 15, bold=True)
    _curve(ax, w, -40, 0, "ink", 2.4, 160)
    f.line(ax.X(-40), ax.Y(0), ax.X(0), ax.Y(0), "ink", 1.6)
    for k, name in ((-40, "40"), (-30, "30"), (-20, "20"), (-10, "10"), (-5, "5"), (0, "today")):
        f.text(ax.X(k) + (-8 if k == 0 else 0), ax.Y(0) + 19, name, "ink", 13)
    f.text(280, 252, "how many days ago", "ink", 13.5)
    f.text(ax.X(-40), 34, "weight of that day", "ink", 13.5, "start")
    return f


@figure("fl-wave")
def _():
    f = Fig(560, 270, "Left, a right-angled triangle with the sides 1 and 1.05, the longest side 1.45 and the angle 46 degrees. Right, a wave with the height 1 and a second one with the height 0.69 that comes an eighth of a period later.")
    x = 2 * math.pi / 6
    s = 92
    f.poly([(28, 178), (28 + s, 178), (28 + s, 178 - s * x)], "ink", None, 2.4, closed=True)
    f.line(28, 178, 28 + s, 178 - s * x, "path", 3.4)
    f.arc(28, 178, 30, 0, math.degrees(math.atan(x)), "active", 2.4)
    f.text(28 + s / 2, 197, "1", "ink", 14.5, bold=True)
    f.text(28 + s + 8, 178 - s * x / 2 + 5, "ωτ", "ink", 14.5, "start", bold=True)
    f.text(12, 68, "√(1 + ω²τ²)", "path", 14, "start", bold=True)
    f.text(64, 169, "late", "active", 13, "start", bold=True)
    ax = _Open(f, (192, 24, 356, 186), (0, 2), (-1.12, 1.12))
    f.line(ax.X(0), ax.Y(0), ax.X(2), ax.Y(0), "ink", 1.4)
    late = math.atan(x) / (2 * math.pi)
    high = 1 / math.hypot(1, x)
    _curve(ax, lambda t: math.cos(2 * math.pi * t), 0, 2, "compare", 2.6, 220)
    _curve(ax, lambda t: high * math.cos(2 * math.pi * (t - late)), 0, 2, "path", 3.4, 220)
    f.line(ax.X(1), ax.Y(1), ax.X(1), ax.Y(-1), "compare", 1.4, dash=True)
    f.line(ax.X(1 + late), ax.Y(high), ax.X(1 + late), ax.Y(-1), "path", 1.4, dash=True)
    f.line(ax.X(1), ax.Y(-0.94), ax.X(1 + late), ax.Y(-0.94), "active", 4)
    f.text(ax.X(1 + late) + 6, ax.Y(-0.94) + 5, "late", "active", 13.5, "start", bold=True)
    f.text(ax.X(0.2), ax.Y(1) + 4, "outside", "compare", 14, "start", bold=True)
    f.text(ax.X(1.3), ax.Y(high) - 2, "inside", "path", 14, "start", bold=True)
    for k in (0, 1, 2):
        f.text(ax.X(k), ax.Y(-1.12) + 20, str(k), "ink", 13)
    f.text(370, 258, "periods", "ink", 13.5)
    return f


@figure("fl-rent")
def _():
    f = Fig(560, 300, "Money against years for the starts 540, 500, 480, 400 and 300. The start 500 grows evenly along a gentle curve. The one above shoots away upwards. The ones below bend down and reach 0, 300 after 46 years and 400 after 80 years.")
    ax = _Open(f, (56, 18, 484, 230), (0, 100), (0, 2400))
    fence = lambda t: 500 * math.exp(0.02 * t)  # noqa: E731
    for w, colour in ((540, "done"), (500, "active"), (480, "path"), (400, "path"), (300, "path")):
        pts = [(t / 2, fence(t / 2) + (w - 500) * math.exp(0.04 * t / 2)) for t in range(201)]
        pts = [(t, v) for t, v in pts if 0 <= v <= 2400]
        f.poly([(ax.X(t), ax.Y(v)) for t, v in pts], colour, None, 3.6 if w == 500 else 2.8)
        f.dot(ax.X(0), ax.Y(w), colour, 4.5)
    f.line(ax.X(0), ax.Y(0), ax.X(100), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(2400), "ink", 1.6)
    for k in range(0, 101, 20):
        f.text(ax.X(k), ax.Y(0) + 19, str(k), "ink", 13)
    for v in (0, 500, 1000, 1500, 2000):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, f"{v:,}", "ink", 13, "end")
    f.text(ax.X(48), ax.Y(1750), "540", "done", 14, "end", bold=True)
    f.text(ax.X(77), ax.Y(2180), "500", "active", 14, "start", bold=True)
    f.text(ax.X(88), ax.Y(1950), "480", "path", 14, "start", bold=True)
    f.text(ax.X(66), ax.Y(640), "400", "path", 14, "start", bold=True)
    f.text(ax.X(35), ax.Y(310), "300", "path", 14, "start", bold=True)
    f.text(300, 291, "years", "ink", 13.5)
    return f


@figure("fl-pond")
def _():
    f = Fig(560, 280, "Nitrogen in the pond against days, for three ponds. Each curve rises from 0 to a top and falls. The slower the pond is flushed, the higher and later is the top. The curve for equal rates lies between the other two and looks no different.")
    ax = _Open(f, (46, 16, 494, 212), (0, 100), (0, 24))
    f.line(ax.X(0), ax.Y(0), ax.X(100), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(24), "ink", 1.6)
    for k, colour, x, y in ((0.02, "compare", 44, 22.2), (0.05, "active", 31, 14.6), (0.12, "path", 12, 6.2)):
        if k == 0.05:
            _curve(ax, lambda t: 2 * t * math.exp(-0.05 * t), 0, 100, colour, 3.6, 200)
        else:
            _curve(ax, lambda t, k=k: 2 * (math.exp(-0.05 * t) - math.exp(-k * t)) / (k - 0.05), 0, 100, colour, 2.8, 200)
        f.text(ax.X(x), ax.Y(y), f"k = {k}", colour, 14.5, "start", bold=True)
    f.dot(ax.X(20), ax.Y(40 / math.e), "active", 5.5)
    for t in range(0, 101, 20):
        f.text(ax.X(t), ax.Y(0) + 19, str(t), "ink", 13)
    for v in (0, 10, 20):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v), "ink", 13, "end")
    f.text(293, 271, "days", "ink", 13.5)
    f.text(ax.X(0) + 7, 15, "kg", "ink", 13, "start")
    return f


@figure("fl-cottage")
def _():
    f = Fig(292, 226, "Temperature over three days. In each day it rises for eight hours from 16.2 to 24.1 and falls for sixteen hours back to 16.2. A line marks the mean, 20.")
    ax = _Open(f, (36, 14, 246, 166), (0, 72), (14, 26))
    low, high = 60 * (math.exp(-0.4) - math.exp(-0.6)) / (1 - math.exp(-0.6)), 60 * (1 - math.exp(-0.2)) / (1 - math.exp(-0.6))
    pts = []
    for d in range(3):
        for k in range(17):
            pts.append((24 * d + k / 2, 60 - (60 - low) * math.exp(-k / 2 / 40)))
        for k in range(33):
            pts.append((24 * d + 8 + k / 2, high * math.exp(-k / 2 / 40)))
        f.rect(ax.X(24 * d), ax.Y(14) - 7, ax.X(8) - ax.X(0), 7, "warn", "warn", 1)
    f.line(ax.X(0), ax.Y(20), ax.X(72), ax.Y(20), "muted", 1.8, dash=True)
    f.poly([(ax.X(t), ax.Y(v)) for t, v in pts], "path", None, 3)
    f.line(ax.X(0), ax.Y(14), ax.X(72), ax.Y(14), "ink", 1.5)
    f.line(ax.X(0), ax.Y(14), ax.X(0), ax.Y(26), "ink", 1.5)
    for t in (0, 24, 48, 72):
        f.text(ax.X(t), ax.Y(14) + 16, str(t), "ink", 12)
    for v in (16, 20, 24):
        f.text(ax.X(0) - 7, ax.Y(v) + 4, str(v), "ink", 12, "end")
    f.text(159, 217, "hours", "ink", 13)
    return f


@figure("fl-sprint")
def _():
    f = Fig(560, 280, "The temperature of a chip above its surroundings, in kelvin, against seconds. A sprint of 4.6 seconds takes it from 0 to 45. Then it falls, first fast and then slowly, to 16.6 after 72 seconds and to 2.2 after 215 seconds. A line at 45 marks the limit.")
    ax = _Open(f, (46, 18, 494, 210), (0, 240), (0, 50))
    f.line(ax.X(0), ax.Y(45), ax.X(240), ax.Y(45), "warn", 2, dash=True)
    f.poly([(ax.X(0), ax.Y(0))] + [(ax.X(t), ax.Y(720 * (1 - math.exp(-t / 71.5)))) for t in (1, 2, 3, 4, 4.617)], "active", None, 3.6)
    _curve(ax, lambda t: 45 * math.exp(-(t - 4.617) / 71.5), 4.617, 240, "path", 3.2, 160)
    f.dot(ax.X(4.617), ax.Y(45), "active", 5.5)
    f.line(ax.X(0), ax.Y(0), ax.X(240), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(50), "ink", 1.6)
    for t, v in ((76.1, 45 / math.e), (219.1, 45 / math.e**3)):
        f.dot(ax.X(t), ax.Y(v), "path", 5)
        f.text(ax.X(t) + 4, ax.Y(v) - 11, f"{v:.1f}", "path", 14, "start", bold=True)
    for t in range(0, 241, 60):
        f.text(ax.X(t), ax.Y(0) + 19, str(t), "ink", 13)
    for v in (0, 15, 30, 45):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v), "ink", 13, "end")
    f.text(ax.X(17), ax.Y(39.3), "sprint, 4.6 s", "active", 14.5, "start", bold=True)
    f.text(ax.X(150), ax.Y(45) - 8, "limit", "warn", 14, bold=True)
    f.text(293, 270, "seconds", "ink", 13.5)
    return f


# -- 15.3 second-order linear equations -------------------------------------


def _free(c, k, y, v):
    """The motion y(t) of y'' + c y' + k y = 0 that starts at y with the speed v."""
    inside = c * c / 4 - k
    if abs(inside) < 1e-12:
        r = -c / 2
        return lambda t: (y + (v - r * y) * t) * math.exp(r * t)
    if inside > 0:
        r, s = -c / 2 + math.sqrt(inside), -c / 2 - math.sqrt(inside)
        p = (v - s * y) / (r - s)
        return lambda t: p * math.exp(r * t) + (y - p) * math.exp(s * t)
    a, b = -c / 2, math.sqrt(-inside)
    return lambda t: math.exp(a * t) * (y * math.cos(b * t) + (v - a * y) / b * math.sin(b * t))


def _until(fn, end, level=0.0, n=4000):
    """The first time at which fn falls to the level, or `end`."""
    return next((end * k / n for k in range(1, n + 1) if fn(end * k / n) <= level), end)


@figure("sl-door")
def _():
    f = Fig(560, 322, "The angle of a door against time, from 90 degrees. With the friction 0.4 it reaches the frame after 1.8 seconds on a steep line. With 1.2 it arrives after 2.8 seconds, less steep. With 2 it comes down to 1 degree after 6.5 seconds. With 3.3 it still stands open by 7 degrees after 8 seconds.")
    ax = _Open(f, (50, 20, 490, 250), (0, 8), (0, 90))
    for c, colour in ((0.4, "compare"), (1.2, "active"), (2.0, "path"), (10 / 3, "done")):
        fn = _free(c, 1, 90, 0)
        end = _until(fn, 8)
        _curve(ax, fn, 0, end, colour, 3.2, 160)
        if end < 8:
            f.dot(ax.X(end), ax.Y(0), colour, 6)
    f.line(ax.X(0), ax.Y(0), ax.X(8), ax.Y(0), "ink", 2.4)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(90), "ink", 1.6)
    for k in range(0, 9, 2):
        f.text(ax.X(k), ax.Y(0) + 20, str(k), "ink", 13)
    for v in (0, 30, 60, 90):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v) + "°", "ink", 13, "end")
    f.text(ax.X(1.12), ax.Y(22), "0.4", "compare", 14.5, "end", bold=True)
    f.text(ax.X(2.32), ax.Y(18), "1.2", "active", 14.5, "start", bold=True)
    f.text(ax.X(3.35), ax.Y(17), "2", "path", 14.5, "start", bold=True)
    f.text(ax.X(3.35), ax.Y(37), "3.3", "done", 14.5, "start", bold=True)
    f.text(295, 313, "seconds", "ink", 13.5)
    f.text(ax.X(3.35), ax.Y(76), "the numbers are the friction c", "ink", 13.5, "start")
    return f


@figure("sl-two")
def _():
    f = Fig(560, 286, "Three curves from 0 to 6 seconds. A slow one that starts at 120 and fades like e to the minus 0.5 t. A quick one that starts at minus 30 and fades like e to the minus 2 t. Their sum starts at 90 with a level tangent and soon runs together with the slow one.")
    ax = _Open(f, (50, 18, 490, 220), (0, 6), (-34, 124))
    f.line(ax.X(0), ax.Y(0), ax.X(6), ax.Y(0), "ink", 1.5)
    _curve(ax, lambda t: 120 * math.exp(-t / 2), 0, 6, "compare", 2.4, 120)
    _curve(ax, lambda t: -30 * math.exp(-2 * t), 0, 6, "active", 2.4, 120)
    _curve(ax, lambda t: 120 * math.exp(-t / 2) - 30 * math.exp(-2 * t), 0, 6, "path", 3.6, 160)
    f.line(ax.X(0), ax.Y(-34), ax.X(0), ax.Y(124), "ink", 1.6)
    for v, name in ((-30, "−30"), (0, "0"), (90, "90"), (120, "120")):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, name, "ink", 13, "end")
    for k in range(1, 7):
        f.text(ax.X(k), ax.Y(-34) + 16, str(k), "ink", 13)
    f.text(ax.X(0.42), ax.Y(110), "slow part", "compare", 14, "start", bold=True)
    f.text(ax.X(0.55), ax.Y(-22), "quick part", "active", 14, "start", bold=True)
    f.text(ax.X(1.75), ax.Y(60), "the door", "path", 14, "start", bold=True)
    f.text(295, 277, "seconds", "ink", 13.5)
    return f


@figure("sl-roots")
def _():
    f = Fig(560, 330, "The complex plane. For c = 0 the two roots stand at i and minus i. With growing c they wander on a circle of radius 1 to the left, at c = 1.2 they are at minus 0.6 plus and minus 0.8 i, and at c = 2 they meet at minus 1. From there one goes to the left and the other one towards 0. At c = 2.5 they stand at minus 2 and minus 0.5.")
    ax = _Open(f, (24, 12, 512, 306), (-2.75, 0.75), (-1.2, 1.2))
    unit = ax.X(1) - ax.X(0)
    f.line(ax.X(-2.75), ax.Y(0), ax.X(0.75), ax.Y(0), "ink", 1.4)
    f.line(ax.X(0), ax.Y(-1.2), ax.X(0), ax.Y(1.2), "ink", 1.4)
    k = unit / (ax.Y(0) - ax.Y(1))
    for sign in (1, -1):
        f.poly([(ax.X(-math.sin(0.01 * j)), ax.Y(sign * k * math.cos(0.01 * j))) for j in range(158)], "path", None, 3)
    f.line(ax.X(-1), ax.Y(0), ax.X(-2.7), ax.Y(0), "path", 3.2)
    f.line(ax.X(-1), ax.Y(0), ax.X(-0.12), ax.Y(0), "path", 3.2)
    for x, y, colour in ((0, 1, "compare"), (0, -1, "compare"), (-0.6, 0.8, "active"), (-0.6, -0.8, "active"), (-1, 0, "path"), (-2, 0, "done"), (-0.5, 0, "done")):
        f.dot(ax.X(x), ax.Y(k * y), colour, 6.5)
    f.text(ax.X(0) + 12, ax.Y(k) + 5, "c = 0", "compare", 14.5, "start", bold=True)
    f.text(ax.X(-0.6) - 12, ax.Y(0.8 * k) - 6, "c = 1.2", "active", 14.5, "end", bold=True)
    f.text(ax.X(-1) - 6, ax.Y(0) - 14, "c = 2", "path", 14.5, "end", bold=True)
    f.text(ax.X(-2), ax.Y(0) - 14, "c = 2.5", "done", 14.5, bold=True)
    f.text(ax.X(-0.5), ax.Y(0) - 14, "c = 2.5", "done", 14.5, bold=True)
    for v, name in ((-2, "−2"), (-1, "−1")):
        f.text(ax.X(v) - (14 if v == -1 else 0), ax.Y(0) + 22, name, "ink", 13)
    f.text(ax.X(0) + 8, ax.Y(-k) + 5, "−i", "ink", 13, "start")
    f.text(ax.X(0) - 8, ax.Y(k) + 24, "i", "ink", 13, "end")
    return f


@figure("sl-map")
def _():
    f = Fig(560, 372, "A map with the friction c to the right and the pull k upwards. Above the parabola k = c squared over 4 there is swinging, fading on the right and growing on the left. Below the parabola and above 0 it creeps back on the right and runs away on the left. Below 0 it runs away for every c.")
    ax = _Open(f, (24, 14, 512, 330), (-4, 4), (-1.6, 4))
    f.poly([(ax.X(-4), ax.Y(4)), (ax.X(4), ax.Y(4)), *[(ax.X(4 - 0.1 * j), ax.Y((4 - 0.1 * j) ** 2 / 4)) for j in range(81)]], "path", "path", 1, closed=True)
    f.poly([(ax.X(0.1 * j), ax.Y((0.1 * j) ** 2 / 4)) for j in range(41)] + [(ax.X(4), ax.Y(0))], "done", "done", 1, closed=True)
    f.rect(ax.X(-4), ax.Y(0), ax.X(4) - ax.X(-4), ax.Y(-1.6) - ax.Y(0), "compare", "compare", 1)
    f.poly([(ax.X(-0.1 * j), ax.Y((0.1 * j) ** 2 / 4)) for j in range(41)] + [(ax.X(-4), ax.Y(0))], "compare", "compare", 1, closed=True)
    f.poly([(ax.X(-4 + 0.1 * j), ax.Y((-4 + 0.1 * j) ** 2 / 4)) for j in range(81)], "ink", None, 2.6)
    f.line(ax.X(-4), ax.Y(0), ax.X(4), ax.Y(0), "ink", 1.8)
    f.line(ax.X(0), ax.Y(-1.6), ax.X(0), ax.Y(4), "ink", 1.8)
    f.text(ax.X(1.3), ax.Y(2.7), "swings,", "path", 14.5, bold=True)
    f.text(ax.X(1.3), ax.Y(2.7) + 18, "fades", "path", 14.5, bold=True)
    f.text(ax.X(-1.3), ax.Y(2.7), "swings,", "path", 14.5, bold=True)
    f.text(ax.X(-1.3), ax.Y(2.7) + 18, "grows", "path", 14.5, bold=True)
    f.text(ax.X(3.05), ax.Y(0.75), "creeps back", "done", 14.5, bold=True)
    f.text(ax.X(-3.05), ax.Y(0.75), "runs away", "compare", 14.5, bold=True)
    f.text(ax.X(-2), ax.Y(-0.9), "runs away", "compare", 14.5, bold=True)
    f.text(ax.X(2), ax.Y(-0.9), "runs away", "compare", 14.5, bold=True)
    f.text(ax.X(4) - 8, ax.Y(0) + 18, "c", "ink", 14.5, "end", bold=True)
    f.text(ax.X(0) + 8, ax.Y(4) + 14, "k", "ink", 14.5, "start", bold=True)
    f.text(280, 364, "friction c to the right, pull k upwards", "ink", 13)
    return f


@figure("sl-ladder")
def _():
    f = Fig(560, 300, "A swing of 60 centimetres that takes 2.5 seconds and gets smaller by a fifth each time, between two curves that fade together. After 11 swings, at 28 seconds, it stays within 5 centimetres.")
    ax = _Open(f, (50, 16, 490, 226), (0, 32), (-64, 64))
    a, b = math.log(0.8) / 2.5, 2 * math.pi / 2.5
    f.line(ax.X(0), ax.Y(0), ax.X(32), ax.Y(0), "ink", 1.2)
    for sign in (1, -1):
        _curve(ax, lambda t, s=sign: s * 60 * math.exp(a * t), 0, 32, "compare", 2, 120)
    _curve(ax, lambda t: 60 * math.exp(a * t) * math.cos(b * t), 0, 32, "path", 2.6, 900)
    end = math.log(12) / -a
    f.line(ax.X(end), ax.Y(-40), ax.X(end), ax.Y(26), "active", 2.2, dash=True)
    f.text(ax.X(end), ax.Y(32), "5 cm", "active", 14.5, bold=True)
    f.line(ax.X(0), ax.Y(-64), ax.X(0), ax.Y(64), "ink", 1.6)
    for v, name in ((-60, "−60"), (0, "0"), (60, "60")):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, name, "ink", 13, "end")
    for k in range(0, 31, 5):
        f.text(ax.X(k), ax.Y(-64) + 20, str(k), "ink", 13)
    f.text(295, 291, "seconds", "ink", 13.5)
    f.text(ax.X(0) + 9, 15, "cm", "ink", 13, "start")
    return f


@figure("sl-buffer")
def _():
    f = Fig(560, 292, "How far a buffer is pressed in, in centimetres, over 3 seconds. Without friction it goes to 75 and comes back at 1.6 seconds with full speed. With friction 1.6 it goes to 45 and comes back slower. With friction 4 it goes to 28 and creeps back.")
    ax = _Open(f, (50, 18, 490, 222), (0, 3), (0, 80))
    for c, colour in ((0, "compare"), (1.6, "active"), (4, "path")):
        fn = _free(c, 4, 0, 150)
        end = _until(fn, 3)
        _curve(ax, fn, 0, end, colour, 3.2, 160)
        if end < 3:
            f.dot(ax.X(end), ax.Y(0), colour, 6)
    f.line(ax.X(0), ax.Y(0), ax.X(3), ax.Y(0), "ink", 1.8)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(80), "ink", 1.6)
    for v in (0, 25, 50, 75):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v), "ink", 13, "end")
    for k in range(0, 4):
        f.text(ax.X(k), ax.Y(0) + 20, str(k), "ink", 13)
    f.text(ax.X(1.13), ax.Y(66), "c = 0", "compare", 14.5, "start", bold=True)
    f.text(ax.X(0.52), ax.Y(37), "c = 1.6", "active", 14.5, "start", bold=True)
    f.text(ax.X(1.72), ax.Y(12), "c = 4", "path", 14.5, "start", bold=True)
    f.text(295, 283, "seconds", "ink", 13.5)
    f.text(ax.X(0) + 7, 17, "cm", "ink", 13, "start")
    return f


@figure("sl-push")
def _():
    f = Fig(560, 316, "The same door with the friction 2 and three starts at 90 degrees. Let go, it needs over 6 seconds and never passes 0. Pushed with 90 degrees per second it falls like a pure exponential. Pushed with 200 degrees per second it reaches 0 after 0.8 seconds on a steep line.")
    ax = _Open(f, (50, 18, 490, 220), (0, 5), (-20, 92))
    for v, colour in ((0, "path"), (-90, "done"), (-200, "compare")):
        fn = _free(2, 1, 90, v)
        end = _until(fn, 5)
        _curve(ax, fn, 0, end, colour, 3.2, 160)
        if end < 5:
            _curve(ax, fn, end, 5, "muted", 1.8, 100)
            f.dot(ax.X(end), ax.Y(0), colour, 6.5)
    f.line(ax.X(0), ax.Y(0), ax.X(5), ax.Y(0), "ink", 2.4)
    f.line(ax.X(0), ax.Y(-20), ax.X(0), ax.Y(92), "ink", 1.6)
    for v in (0, 30, 60, 90):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v) + "°", "ink", 13, "end")
    for k in range(1, 6):
        f.text(ax.X(k), ax.Y(-20) + 18, str(k), "ink", 13)
    f.text(ax.X(1.3), ax.Y(62), "0", "path", 14.5, "start", bold=True)
    f.text(ax.X(1.3), ax.Y(30), "90", "done", 14.5, "start", bold=True)
    f.text(ax.X(0.3), ax.Y(21), "200", "compare", 14.5, "middle", bold=True)
    f.text(ax.X(1.9), ax.Y(76), "the numbers are the push, in degrees a second", "ink", 13.5, "start")
    f.text(295, 290, "seconds", "ink", 13.5)
    return f


@figure("sl-four")
def _():
    f = Fig(560, 330, "Four curves. A starts at 1, dips to about 0.4 and then rises for ever. B swings, and each swing is smaller. C falls without swinging and creeps to 0. D swings, and each swing is larger.")
    plans = (("A", _free(0, -1, 1, -0.9), 3.6, 30, 12), ("B", _free(0.4, 4, 1, 0), 9, 292, 12), ("C", _free(5, 4, 1, 0), 6, 30, 172), ("D", _free(-0.3, 4, 0.3, 0), 9, 292, 172))
    for name, fn, end, x, y in plans:
        ax = _Open(f, (x + 14, y + 8, 226, 130), (0, end), (-1.15, 1.15))
        f.line(ax.X(0), ax.Y(0), ax.X(end), ax.Y(0), "ink", 1.3)
        f.line(ax.X(0), ax.Y(-1.15), ax.X(0), ax.Y(1.15), "ink", 1.3)
        out = next((end * j / 400 for j in range(1, 401) if abs(fn(end * j / 400)) > 1.14), end)
        _curve(ax, fn, 0, out, "path", 3, 260)
        f.text(x + 4, y + 26, name, "active", 18, bold=True)
    return f


@figure("sl-weave")
def _():
    f = Fig(292, 214, "The distance from the middle of the lane over 40 seconds, twice from 0.5 metres. The rested driver swings once or twice and is back in the middle. The tired driver swings further out each time, up to more than 2 metres.")
    ax = _Open(f, (34, 12, 246, 160), (0, 40), (-3, 3))
    f.line(ax.X(0), ax.Y(0), ax.X(40), ax.Y(0), "ink", 1.2)
    tired = _free(-0.125, 0.25, 0.5, 0)
    end = next(0.01 * k for k in range(1, 4001) if abs(tired(0.01 * k)) > 2.9 or k == 4000)
    _curve(ax, tired, 0, end, "compare", 2.6, 300)
    _curve(ax, _free(0.375, 0.25, 0.5, 0), 0, 40, "path", 3, 300)
    f.line(ax.X(0), ax.Y(-3), ax.X(0), ax.Y(3), "ink", 1.4)
    for v, name in ((-2, "−2"), (0, "0"), (2, "2")):
        f.text(ax.X(0) - 6, ax.Y(v) + 4, name, "ink", 12, "end")
    for k in (0, 10, 20, 30, 40):
        f.text(ax.X(k), ax.Y(-3) + 17, str(k), "ink", 12)
    f.text(ax.X(1.5), ax.Y(2.3), "tired", "compare", 13, "start", bold=True)
    f.text(ax.X(1.5), ax.Y(1.3), "rested", "path", 13, "start", bold=True)
    f.text(160, 208, "seconds", "ink", 12.5)
    return f


def _first_bessel(u, n=400):
    """J1(u) as the mean of cos(s - u sin s) for s from 0 to pi."""
    return sum(math.cos(s - u * math.sin(s)) for s in (math.pi * (k + 0.5) / n for k in range(n))) / n


@figure("sl-nesterov")
def _():
    f = Fig(560, 300, "Two motions with the friction 3 over t, from 1 at rest. In the steep valley the way crosses 0 at t = 19 and then swings with shrinking size. In the flat valley it takes twice as long for everything and crosses 0 at t = 38. A dot marks where the friction falls below the critical value, at 7.5 and at 15.")
    ax = _Open(f, (50, 16, 490, 226), (0, 80), (-0.2, 1.04))
    f.line(ax.X(0), ax.Y(0), ax.X(80), ax.Y(0), "ink", 1.4)
    for root, colour in ((0.2, "path"), (0.1, "active")):
        way = lambda t, r=root: 2 * _first_bessel(r * t) / (r * t) if t > 1e-9 else 1.0  # noqa: E731
        _curve(ax, way, 0, 80, colour, 3.2, 200)
        f.dot(ax.X(1.5 / root), ax.Y(way(1.5 / root)), colour, 6.5)
    f.line(ax.X(0), ax.Y(-0.2), ax.X(0), ax.Y(1.04), "ink", 1.6)
    for v, name in ((0, "0"), (0.5, "0.5"), (1, "1")):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, name, "ink", 13, "end")
    for k in range(0, 81, 20):
        f.text(ax.X(k), ax.Y(-0.2) + 19, str(k), "ink", 13)
    f.text(ax.X(1.2), ax.Y(0.12), "steep valley", "path", 14.5, "start", bold=True)
    f.text(ax.X(22), ax.Y(0.55), "flat valley", "active", 14.5, "start", bold=True)
    f.text(295, 291, "t", "ink", 13.5)
    return f


# -- 15.4 forced and damped oscillators -------------------------------------


def _forced(r, quality):
    """The motion from rest of y'' + y'/Q + y = cos(r t): the steady part and the fading own motion."""
    late = math.atan2(r / quality, 1 - r * r)
    size = 1 / math.hypot(1 - r * r, r / quality)
    own = _free(1 / quality, 1, -size * math.cos(late), -size * r * math.sin(late))
    return lambda t: size * math.cos(r * t - late) + own(t)


def _gain(r, quality):
    """How many times the slow height a push on the thing itself brings."""
    return 1 / math.hypot(1 - r * r, r / quality)


def _tip(f, x0, y0, x1, y1, colour, width=3.0, head=9):
    """A line with an arrow head at its end."""
    f.line(x0, y0, x1, y1, colour, width)
    a = math.atan2(y1 - y0, x1 - x0)
    wings = [(x1 - head * math.cos(a + s * 0.42), y1 - head * math.sin(a + s * 0.42)) for s in (-1, 1)]
    f.poly([wings[0], (x1, y1), wings[1]], colour, None, width, closed=False)


@figure("fo-bucket")
def _():
    f = Fig(560, 338, "Two curves of the height of the water during 25 steps, each with a dashed line for the rim at 4 centimetres. Above, at 1.8 steps a second, the swing grows from nothing and passes the rim after ten steps. Below, at 1.5 steps a second, it stays small, with slow swells at the beginning.")
    for (y, pace, name, colour) in ((16, 1.8, "1.8 steps a second", "compare"), (170, 1.5, "1.5 steps a second", "path")):
        ax = _Open(f, (50, y, 490, 124), (0, 25), (-6.2, 6.2))
        fn = _forced(pace / 1.8, 29.8)
        f.line(ax.X(0), ax.Y(0), ax.X(25), ax.Y(0), "muted", 1.4)
        f.line(ax.X(0), ax.Y(4), ax.X(25), ax.Y(4), "ink", 1.8, dash=True)
        _curve(ax, lambda n: 0.2 * fn(2 * math.pi * 1.8 * n / pace), 0, 25, colour, 2.6, 900)
        f.line(ax.X(0), ax.Y(-6.2), ax.X(0), ax.Y(6.2), "ink", 1.6)
        for v in (-4, 0, 4):
            f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v).replace("-", "−"), "ink", 13, "end")
        f.text(ax.X(0.4), ax.Y(5.0), name, colour, 14, "start", bold=True)
        f.text(ax.X(0) - 36, ax.Y(6.2) + 5, "cm", "ink", 13)
    for k in range(0, 26, 5):
        f.text(50 + 490 * k / 25, 310, str(k), "ink", 13)
    f.text(480, 326, "steps", "ink", 13.5)
    return f


@figure("fo-three")
def _():
    f = Fig(560, 236, "Three small pictures of a thin push curve and a thick motion curve. Slow push: both rise and fall together, about equally high. Own pace: the motion is a quarter turn late and three times as high. Quick push: the motion is small and goes down when the push goes up.")
    for x, r, name in ((14, 0.25, "slow"), (200, 1.0, "its own pace"), (386, 2.0, "quick")):
        ax = _Open(f, (x, 34, 160, 170), (0, 4 * math.pi), (-3.1, 3.1))
        late = math.atan2(r / 3, 1 - r * r)
        f.line(ax.X(0), ax.Y(0), ax.X(4 * math.pi), ax.Y(0), "muted", 1.3)
        _curve(ax, math.cos, 0, 4 * math.pi, "compare", 1.8, 160)
        _curve(ax, lambda a: _gain(r, 3) * math.cos(a - late), 0, 4 * math.pi, "path", 3.4, 160)
        f.text(x + 80, 20, name, "ink", 14.5, bold=True)
    f.text(176, 226, "thin: the push", "compare", 13.5)
    f.text(376, 226, "thick: the motion", "path", 13.5)
    return f


@figure("fo-arrows")
def _():
    f = Fig(560, 268, "A right triangle of arrows. Along the bottom a long arrow for the spring to the right, k times A, and above its end a shorter arrow back to the left for the mass, omega squared times A. From where that one ends the friction, c omega A, goes straight up. The push F runs from the start to its tip. The angle at the start is the delay.")
    x0, y0, spring, mass, rub = 70, 212, 400, 150, 150
    _tip(f, x0, y0, x0 + spring, y0, "path", 3.4)
    _tip(f, x0 + spring, y0 - 12, x0 + spring - mass, y0 - 12, "compare", 3.4)
    _tip(f, x0 + spring - mass, y0 - 12, x0 + spring - mass, y0 - 12 - rub, "active", 3.4)
    _tip(f, x0, y0, x0 + spring - mass - 3, y0 - 12 - rub + 3, "ink", 3.4)
    f.text(x0 + 150, y0 + 22, "spring: kA", "path", 15, bold=True)
    f.text(x0 + spring - mass / 2 + 14, y0 - 24, "mass: ω²A", "compare", 15, bold=True)
    f.text(x0 + spring - mass + 12, y0 - 100, "friction: cωA", "active", 15, "start", bold=True)
    f.text(x0 + 104, y0 - 96, "push: F", "ink", 15, "end", bold=True)
    f.arc(x0, y0, 56, 0, math.degrees(math.atan2(rub + 12, spring - mass)), "ink", 1.8)
    f.text(x0 + 70, y0 - 16, "φ", "ink", 16, "start")
    f.line(x0, y0 + 34, x0, y0 + 46, "ink", 1.4)
    f.line(x0, y0 + 40, x0 + spring - mass, y0 + 40, "ink", 1.4)
    f.line(x0 + spring - mass, y0 + 34, x0 + spring - mass, y0 + 46, "ink", 1.4)
    f.text(x0 + spring - mass + 12, y0 + 45, "left over: (k − ω²)A", "ink", 14, "start")
    return f


@figure("fo-gain")
def _():
    f = Fig(560, 312, "The gain against the ratio of the paces from 0 to 2.5, for four qualities. All start at 1. For Q = 1 there is a low hump of 1.15, for Q = 2 one of 2, for Q = 5 a peak of 5, and for Q = 30 the curve leaves the picture at the top. Beyond 1.6 the four run close together towards 0.")
    ax = _Open(f, (46, 18, 496, 246), (0, 2.5), (0, 6))
    f.line(ax.X(0), ax.Y(1), ax.X(2.5), ax.Y(1), "muted", 1.3, dash=True)
    for quality, colour in ((1, "done"), (2, "path"), (5, "active")):
        _curve(ax, lambda r: _gain(r, quality), 0, 2.5, colour, 3, 260)
    edge = next(r / 1000 for r in range(500, 1000) if _gain(r / 1000, 30) >= 6)
    back = next(r / 1000 for r in range(1000, 2000) if _gain(r / 1000, 30) <= 6)
    _curve(ax, lambda r: _gain(r, 30), 0, edge, "compare", 2.6, 200)
    _curve(ax, lambda r: _gain(r, 30), back, 2.5, "compare", 2.6, 200)
    f.line(ax.X(0), ax.Y(0), ax.X(2.5), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(6), "ink", 1.6)
    for v in range(0, 7):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v), "ink", 13, "end")
    for v, name in ((0.5, "0.5"), (1, "1"), (1.5, "1.5"), (2, "2"), (2.5, "2.5")):
        f.text(ax.X(v), ax.Y(0) + 19, name, "ink", 13)
    f.text(294, 306, "pace of the push / own pace", "ink", 13.5)
    f.text(ax.X(1.13), ax.Y(5.5), "Q = 30", "compare", 14, "start", bold=True)
    f.text(ax.X(1.17), ax.Y(3.9), "Q = 5", "active", 14, "start", bold=True)
    f.text(ax.X(0.52), ax.Y(2.1), "Q = 2", "path", 14, "end", bold=True)
    f.text(ax.X(0.68), ax.Y(0.55), "Q = 1", "done", 14, "end", bold=True)
    f.text(56, 32, "gain", "ink", 13.5, "start")
    return f


@figure("fo-grow")
def _():
    f = Fig(560, 286, "Twenty swings from rest. A thin curve grows between two straight lines without end. A thick one follows it for about four swings, then grows more slowly and levels off between two horizontal dashed lines at 10.")
    ax = _Open(f, (46, 14, 494, 222), (0, 20), (-31, 31))
    turn = 2 * math.pi
    for s in (-1, 1):
        f.line(ax.X(0), ax.Y(0), ax.X(9.8), ax.Y(s * math.pi * 9.8), "compare", 1.4, dash=True)
        f.line(ax.X(0), ax.Y(10 * s), ax.X(20), ax.Y(10 * s), "ink", 1.4, dash=True)
    _curve(ax, lambda n: turn * n / 2 * math.sin(turn * n), 0, 9.75, "compare", 1.6, 500)
    _curve(ax, lambda n: _forced(1, 10)(turn * n), 0, 20, "path", 2.8, 900)
    f.line(ax.X(0), ax.Y(-31), ax.X(0), ax.Y(31), "ink", 1.6)
    for v in (-10, 0, 10):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v).replace("-", "−"), "ink", 13, "end")
    for k in range(0, 21, 5):
        f.text(ax.X(k), 254, str(k), "ink", 13)
    f.text(420, 274, "swings", "ink", 13.5)
    f.text(ax.X(10.2), ax.Y(24), "no friction", "compare", 14.5, "start", bold=True)
    f.text(ax.X(13), ax.Y(14), "Q = 10", "path", 14.5, "start", bold=True)
    return f


@figure("fo-beats")
def _():
    f = Fig(560, 266, "A thin curve that grows steadily, and a thick one that grows with it for about five swings, is largest after ten swings, falls back to nothing after twenty and grows again.")
    ax = _Open(f, (46, 14, 494, 202), (0, 40), (-23, 23))
    turn = 2 * math.pi
    r = 0.95
    size = 1 / (1 - r * r)
    _curve(ax, lambda n: turn * n / 2 * math.sin(turn * n), 0, 7.2, "compare", 1.6, 300)
    _curve(ax, lambda n: size * (math.cos(r * turn * n) - math.cos(turn * n)), 0, 40, "path", 2.6, 1200)
    for s in (-1, 1):
        _curve(ax, lambda n: s * 2 * size * abs(math.sin((1 - r) * math.pi * n)), 0, 40, "muted", 1.5, 300)
    f.line(ax.X(0), ax.Y(-23), ax.X(0), ax.Y(23), "ink", 1.6)
    f.text(ax.X(0) - 8, ax.Y(0) + 5, "0", "ink", 13, "end")
    for k in range(0, 41, 10):
        f.text(ax.X(k), 234, str(k), "ink", 13)
    f.text(ax.X(35), 254, "swings", "ink", 13.5)
    return f


@figure("fo-base")
def _():
    f = Fig(560, 310, "The gain for shaking ground against the ratio of the paces, for Q = 1, 3 and 10. All start at 1, rise to different heights near 1, and cross in one point at the square root of 2, at the height 1. Beyond it the order is reversed: the curve for Q = 10 is lowest.")
    ax = _Open(f, (46, 18, 496, 238), (0, 4), (0, 4))

    def base(r, quality):
        return math.hypot(1, r / quality) * _gain(r, quality)

    f.line(ax.X(0), ax.Y(1), ax.X(4), ax.Y(1), "muted", 1.3, dash=True)
    f.line(ax.X(math.sqrt(2)), ax.Y(0), ax.X(math.sqrt(2)), ax.Y(3.4), "muted", 1.3, dash=True)
    _curve(ax, lambda r: base(r, 1), 0, 4, "done", 3, 260)
    _curve(ax, lambda r: base(r, 3), 0, 4, "path", 3, 260)
    edge = next(r / 1000 for r in range(500, 1000) if base(r / 1000, 10) >= 4)
    back = next(r / 1000 for r in range(1000, 2000) if base(r / 1000, 10) <= 4)
    _curve(ax, lambda r: base(r, 10), 0, edge, "active", 3, 160)
    _curve(ax, lambda r: base(r, 10), back, 4, "active", 3, 200)
    f.dot(ax.X(math.sqrt(2)), ax.Y(1), "ink", 6)
    f.line(ax.X(0), ax.Y(0), ax.X(4), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(4), "ink", 1.6)
    for v in range(0, 5):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v), "ink", 13, "end")
    for v in (1, 2, 3, 4):
        f.text(ax.X(v), ax.Y(0) + 19, str(v), "ink", 13)
    f.text(ax.X(math.sqrt(2)), ax.Y(3.52), "√2", "ink", 14)
    f.text(ax.X(1.5), ax.Y(3.0), "Q = 10", "active", 14, "start", bold=True)
    f.text(ax.X(0.62), ax.Y(2.4), "3", "path", 14.5, "end", bold=True)
    f.text(ax.X(0.42), ax.Y(1.42), "1", "done", 14.5, "end", bold=True)
    f.text(ax.X(3), ax.Y(1.35), "the ground shakes the thing less", "ink", 13.5)
    f.text(294, 298, "pace of the ground / own pace", "ink", 13.5)
    return f


@figure("fo-plane")
def _():
    f = Fig(560, 330, "The complex plane. Two roots a little to the left of the vertical axis, at 11.2 i and minus 11.2 i. Three points on the axis at 6 i, 11.3 i and 16 i, each joined to the upper root. The middle way is by far the shortest.")
    ax = _Open(f, (150, 12, 260, 306), (-9, 8), (-13.5, 18))
    f.line(ax.X(-9), ax.Y(0), ax.X(8), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(-13.5), ax.X(0), ax.Y(18), "ink", 1.5)
    top = (-1.25, 11.24)
    for w, colour in ((6, "done"), (11.3, "compare"), (16, "active")):
        f.line(ax.X(0), ax.Y(w), ax.X(top[0]), ax.Y(top[1]), colour, 3)
        f.dot(ax.X(0), ax.Y(w), colour, 6)
        f.text(ax.X(0) + 14, ax.Y(w) + 5, {6: "slow push, 6i", 11.3: "in step, 11.3i", 16: "quick push, 16i"}[w], colour, 14, "start", bold=True)
    for s in (1, -1):
        f.dot(ax.X(top[0]), ax.Y(s * top[1]), "path", 7)
    f.text(ax.X(top[0]) - 14, ax.Y(top[1]) + 5, "root −1.25 + 11.2i", "path", 14, "end", bold=True)
    f.text(ax.X(top[0]) - 14, ax.Y(-top[1]) + 5, "root −1.25 − 11.2i", "path", 14, "end", bold=True)
    f.text(ax.X(0) - 8, ax.Y(0) + 18, "0", "ink", 13, "end")
    return f


@figure("fo-glass")
def _():
    f = Fig(560, 268, "The swing of the rim in millimetres against the tone from 655 to 665 vibrations a second. A needle of 1.5 millimetres at 660. A dashed line at 1 millimetre is passed only between 659.75 and 660.25.")
    ax = _Open(f, (50, 16, 490, 206), (655, 665), (0, 1.6))
    f.line(ax.X(655), ax.Y(1), ax.X(665), ax.Y(1), "compare", 1.8, dash=True)
    _curve(ax, lambda v: _gain(v / 660, 1496) / 1000, 655, 665, "path", 3, 800)
    f.line(ax.X(655), ax.Y(0), ax.X(665), ax.Y(0), "ink", 1.6)
    f.line(ax.X(655), ax.Y(0), ax.X(655), ax.Y(1.6), "ink", 1.6)
    for v in (0, 0.5, 1, 1.5):
        f.text(ax.X(655) - 8, ax.Y(v) + 5, f"{v:g}", "ink", 13, "end")
    for v in range(655, 666):
        f.text(ax.X(v), ax.Y(0) + 19, str(v), "ink", 12.5)
    f.text(295, 262, "vibrations a second", "ink", 13.5)
    f.text(ax.X(655.3), ax.Y(1.07), "here the glass breaks", "compare", 14, "start", bold=True)
    f.text(ax.X(655) + 10, ax.Y(1.5), "millimetres", "ink", 13, "start")
    return f


@figure("fo-feet")
def _():
    f = Fig(560, 292, "Above, six footprints from left to right, by turns on the left and on the right side of a line. Below, the push downwards, which has six humps, one for each step. Below that, the push sideways, which goes to the left with the first foot and to the right with the next, so that it has three full turns.")
    x0, step = 96, 74
    f.line(x0 - 20, 48, x0 + 6 * step, 48, "muted", 1.3, dash=True)
    for k in range(6):
        x, up = x0 + (k + 0.5) * step, k % 2 == 0
        y = 32 if up else 64
        colour = "path" if up else "active"
        f.poly([(x + 17 * math.cos(a), y + 7 * math.sin(a)) for a in (j * math.pi / 12 for j in range(24))], colour, colour, 2, closed=True)
    f.text(14, 37, "left", "path", 14, "start", bold=True)
    f.text(14, 69, "right", "active", 14, "start", bold=True)
    for y, name in ((150, "down"), (230, "sideways")):
        f.line(x0, y, x0 + 6 * step, y, "muted", 1.4)
        f.text(14, y + 5, name, "ink", 14, "start", bold=True)
    f.poly([(x0 + 6 * step * j / 300, 150 - 36 * abs(math.sin(math.pi * 6 * j / 300))) for j in range(301)], "compare", None, 3, closed=False)
    f.poly([(x0 + 6 * step * j / 300, 230 - 30 * math.sin(math.pi * 6 * j / 300)) for j in range(301)], "done", None, 3, closed=False)
    f.line(x0, 162, x0, 178, "ink", 1.4)
    f.line(x0, 170, x0 + step, 170, "ink", 1.4)
    f.line(x0 + step, 162, x0 + step, 178, "ink", 1.4)
    f.text(x0 + step + 10, 175, "repeats after 1 step", "ink", 13.5, "start")
    f.line(x0, 268, x0, 284, "ink", 1.4)
    f.line(x0, 276, x0 + 2 * step, 276, "ink", 1.4)
    f.line(x0 + 2 * step, 268, x0 + 2 * step, 284, "ink", 1.4)
    f.text(x0 + 2 * step + 10, 281, "repeats after 2 steps", "ink", 13.5, "start")
    return f


@figure("fo-read")
def _():
    f = Fig(560, 290, "A gain curve on a grid. It starts at 1, has a peak of 8 at 4 a second and falls to about a third at 8 a second.")
    ax = _Open(f, (46, 16, 496, 226), (0, 9), (0, 9))
    for v in range(0, 10):
        f.line(ax.X(v), ax.Y(0), ax.X(v), ax.Y(9), "muted", 0.7)
        f.line(ax.X(0), ax.Y(v), ax.X(9), ax.Y(v), "muted", 0.7)
    _curve(ax, lambda v: _gain(v / 4, 8), 0, 9, "path", 3.2, 500)
    f.line(ax.X(0), ax.Y(0), ax.X(9), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(9), "ink", 1.6)
    for v in range(0, 9):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v), "ink", 13, "end")
        f.text(ax.X(v), ax.Y(0) + 19, str(v), "ink", 13)
    f.text(ax.X(5), ax.Y(8.2), "gain", "ink", 13.5, "start")
    f.text(294, 284, "pushes a second", "ink", 13.5)
    return f


@figure("fo-city")
def _():
    f = Fig(292, 236, "The gain against the number of storeys from 0 to 40, with a sharp peak of 10 at 20 storeys. An arrow leads from a house of 14 storeys up to nearly the top of the peak. Another leads from a house of 20 storeys at the top down to the gain 1.")
    ax = _Open(f, (30, 14, 254, 172), (0, 40), (0, 11))

    def base(n):
        return math.hypot(1, n / 200) * _gain(n / 20, 10)

    _curve(ax, base, 0, 40, "path", 3, 600)
    f.line(ax.X(0), ax.Y(0), ax.X(40), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(11), "ink", 1.6)
    for v in (0, 2, 4, 6, 8, 10):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v), "ink", 13, "end")
    for v in (0, 10, 20, 30, 40):
        f.text(ax.X(v), ax.Y(0) + 19, str(v), "ink", 13)
    low, high = 14, 14 * math.sqrt(2)
    _tip(f, ax.X(low), ax.Y(base(low)) - 6, ax.X(high) - 7, ax.Y(base(high)) + 4, "compare", 2.8)
    f.dot(ax.X(low), ax.Y(base(low)), "compare", 6)
    _tip(f, ax.X(20) + 7, ax.Y(base(20)) + 3, ax.X(20 * math.sqrt(2)), ax.Y(1) - 9, "done", 2.8)
    f.dot(ax.X(20), ax.Y(base(20)), "done", 6)
    f.text(ax.X(13.6), ax.Y(5.4), "14 storeys", "compare", 13.5, "end", bold=True)
    f.text(ax.X(26), ax.Y(6.4), "20 storeys", "done", 13.5, "start", bold=True)
    f.text(38, 26, "gain", "ink", 13.5, "start")
    f.text(157, 226, "storeys", "ink", 13.5)
    return f


@figure("fo-tacoma")
def _():
    f = Fig(560, 300, "The damping ratio that is left against the wind in miles an hour. Five measured points on a falling, nearly straight line, from 0.002 at 17 to minus 0.015 at 30.6. It crosses zero at 18.6. A mark at 10 says that the whirls would be in step there. A mark at 42, far to the right of the points, is the wind on the day.")
    ax = _Open(f, (62, 18, 480, 226), (0, 45), (-0.0165, 0.0075))
    points = [(17.0, 0.003), (18.6, 0.005), (22.9, 0.010), (27.4, 0.015), (30.6, 0.020)]
    f.line(ax.X(0), ax.Y(0), ax.X(45), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(-0.0165), ax.X(0), ax.Y(0.0075), "ink", 1.6)
    f.poly([(ax.X(u), ax.Y(0.005 - z)) for u, z in points], "path", None, 3, closed=False)
    for u, z in points:
        f.dot(ax.X(u), ax.Y(0.005 - z), "path", 5.5)
    for v, name in ((0.005, "0.005"), (0, "0"), (-0.005, "−0.005"), (-0.01, "−0.010"), (-0.015, "−0.015")):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, name, "ink", 12.5, "end")
    for v in (10, 20, 30, 40):
        f.line(ax.X(v), ax.Y(-0.0165) + 2, ax.X(v), ax.Y(-0.0165) - 4, "ink", 1.4)
        f.text(ax.X(v), ax.Y(-0.0165) + 19, str(v), "ink", 13)
    f.line(ax.X(9.9), ax.Y(0) - 26, ax.X(9.9), ax.Y(0) + 26, "done", 3)
    f.text(ax.X(9.9), ax.Y(0) - 34, "whirls in step", "done", 13.5, bold=True)
    f.line(ax.X(42), ax.Y(0) - 26, ax.X(42), ax.Y(0) + 26, "compare", 3)
    f.text(ax.X(44.6), ax.Y(0) - 34, "7 November", "compare", 13.5, "end", bold=True)
    f.text(ax.X(1), ax.Y(-0.011), "below 0: every twist grows", "ink", 13.5, "start")
    f.text(302, 294, "wind, miles an hour", "ink", 13.5)
    return f
