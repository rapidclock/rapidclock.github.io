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


# -- 15.5 the laplace transform ----------------------------------------------


def _brook(t):
    """The brook in rain of strength 1 that begins at 0 and never ends."""
    return 1 - (1 + t) * math.exp(-t) if t > 0 else 0.0


def _kick(t):
    """The answer of the brook to one cloudburst."""
    return t * math.exp(-t) if t > 0 else 0.0


def _frame(f, ax, right, top, ticks, levels, size=13):
    """Axes from (0, 0) with numbers below and at the left."""
    f.line(ax.X(0), ax.Y(0), ax.X(right), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(top), "ink", 1.6)
    for v in ticks:
        f.text(ax.X(v), ax.Y(0) + 18, str(v), "ink", size)
    for v in levels:
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v), "ink", size, "end")


@figure("lt-copies")
def _():
    f = Fig(560, 360, "Two charts over eight days. Above, three thin bars at half a day, one and a half and two and a half days, and three equal humps, each beginning at its bar and highest one day later. Below, the sum of the three, a hill with its top just under 2 at about day 3, and close to it a dashed hill, a little lower.")
    ax = _Open(f, (46, 14, 494, 132), (0, 8), (0, 1.25))
    for k, colour in ((0.5, "path"), (1.5, "active"), (2.5, "compare")):
        f.rect(ax.X(k) - 3, ax.Y(1.18), 6, ax.Y(0) - ax.Y(1.18), colour, colour, 1)
        _curve(ax, lambda t: 2.3148 * _kick(t - k), k, 8, colour, 3, 160)
    _frame(f, ax, 8, 1.25, range(0, 9), (0, 0.5, 1))
    f.text(ax.X(3.4), ax.Y(1.02), "three cloudbursts, and the answer to each", "ink", 14, "start", bold=True)
    bx = _Open(f, (46, 186, 494, 132), (0, 8), (0, 2.25))
    f.line(bx.X(0), bx.Y(2), bx.X(8), bx.Y(2), "warn", 2, dash=True)
    _curve(bx, lambda t: 2.3148 * sum(_kick(t - k) for k in (0.5, 1.5, 2.5)), 0, 8, "path", 3.2, 260)
    pts = [(bx.X(8 * i / 320), bx.Y(2.3148 * (_brook(8 * i / 320) - _brook(8 * i / 320 - 3)))) for i in range(321)]
    for i in range(0, 312, 14):
        f.poly(pts[i:i + 9], "ink", None, 2.2, closed=False)
    _frame(f, bx, 8, 2.25, range(0, 9), (0, 1, 2))
    f.text(bx.X(4.5), bx.Y(1.42), "their sum", "path", 14.5, "start", bold=True)
    f.text(bx.X(0.14), bx.Y(1.3), "steady rain", "ink", 14, "start")
    f.text(bx.X(8), bx.Y(2) + 18, "the bed is full", "warn", 14, "end", bold=True)
    f.text(293, 351, "days", "ink", 13.5)
    f.text(6, ax.Y(1.25) + 4, "m³/s", "ink", 12.5, "start")
    f.text(6, bx.Y(2.25) + 2, "m³/s", "ink", 12.5, "start")
    return f


@figure("lt-weigh")
def _():
    f = Fig(560, 214, "Three small charts over eight days, with a times sign and an equals sign between them. The answer of the brook, a hump up to 0.37. The weight, falling from 1 towards 0. Their product, a lower hump that is over sooner, with the area below it shaded and marked 0.44.")
    for x, fn, top, colour, name in ((34, _kick, 0.42, "path", "the answer"), (222, lambda t: math.exp(-t / 2), 1.12, "active", "the weight"), (410, lambda t: _kick(t) * math.exp(-t / 2), 0.42, "done", "weighted")):
        ax = _Open(f, (x, 36, 140, 132), (0, 8), (0, top))
        if name == "weighted":
            f.poly([(ax.X(p), ax.Y(q)) for p, q in _under(ax, fn, 0, 8, 120)], None, "done", 0)
        _curve(ax, fn, 0, 8, colour, 3.2, 160)
        _frame(f, ax, 8, top, (0, 2, 4, 6, 8), ())
        f.text(x + 70, 22, name, colour, 15, bold=True)
        level = 1 if name == "the weight" else 0.3
        f.line(ax.X(0) - 5, ax.Y(level), ax.X(0), ax.Y(level), "ink", 1.6)
        f.text(ax.X(0) - 8, ax.Y(level) + 5, str(level), "ink", 12.5, "end")
    f.text(188, 108, "×", "ink", 22, bold=True)
    f.text(376, 108, "=", "ink", 22, bold=True)
    f.text(ax.X(4.6), ax.Y(0.2), "area 0.44", "done", 15, "start", bold=True)
    f.text(280, 208, "days", "ink", 13.5)
    return f


@figure("lt-pairs")
def _():
    f = Fig(560, 300, "Left, three streams against the time: the constant 1, a fading one that starts at 1, and the hump t e to the minus t. Right, what they are worth against the interest rate s from 0 to 4. The constant gives the highest curve, without limit at 0. The fading one starts at 1 and falls. The hump also starts at 1 and falls quickest.")
    ax = _Open(f, (34, 34, 236, 214), (0, 8), (0, 1.25))
    bx = _Open(f, (314, 34, 232, 214), (0, 4), (0, 1.6))
    streams = ((lambda t: 1, lambda s: 1 / s, "compare"), (lambda t: math.exp(-t), lambda s: 1 / (s + 1), "path"), (_kick, lambda s: 1 / (s + 1) ** 2, "done"))
    for fn, value, colour in streams:
        _curve(ax, fn, 0, 8, colour, 3, 240)
        _curve(bx, value, 0.63 if colour == "compare" else 0, 4, colour, 3, 200)
    _frame(f, bx, 4, 1.6, range(0, 5), (0, 0.5, 1, 1.5))
    _frame(f, ax, 8, 1.25, range(0, 9, 2), (0, 0.5, 1))
    f.text(152, 20, "the stream f(t)", "ink", 15, bold=True)
    f.text(430, 20, "its worth F(s)", "ink", 15, bold=True)
    f.text(152, 292, "time t", "ink", 13.5)
    f.text(430, 292, "interest rate s", "ink", 13.5)
    f.text(ax.X(4.6), ax.Y(1) - 9, "1", "compare", 15, bold=True)
    f.text(ax.X(2.2), ax.Y(0.3), "t e⁻ᵗ", "done", 15, "start", bold=True)
    f.text(ax.X(0.5), ax.Y(0.72), "e⁻ᵗ", "path", 15, "start", bold=True)
    f.text(bx.X(0.95), bx.Y(1.2), "1", "compare", 15, "start", bold=True)
    f.text(bx.X(0.2), bx.Y(0.92), "e⁻ᵗ", "path", 15, "start", bold=True)
    f.text(bx.X(2.3), bx.Y(0.14), "t e⁻ᵗ", "done", 15, "start", bold=True)
    return f


@figure("lt-detour")
def _():
    f = Fig(560, 236, "Four boxes in a square. Top left the equation with its start, top right the fraction Y(s). An arrow to the right between them says transform. Below the fraction its parts, with an arrow down that says take apart. From there an arrow to the left, look back, to the solution y(t), bottom left. A dashed arrow goes straight down from the equation to the solution and is marked with the word hard.")
    boxes = ((16, 18, "equation", "with its start", "path"), (356, 18, "Y(s)", "one fraction", "active"), (356, 152, "simple parts", "partial fractions", "active"), (16, 152, "solution", "y(t)", "done"))
    for x, y, one, two, colour in boxes:
        f.rect(x, y, 188, 66, colour, colour, 2.4)
        f.text(x + 94, y + 29, one, "ink", 16, bold=True)
        f.text(x + 94, y + 51, two, "ink", 14)
    _tip(f, 214, 51, 346, 51, "ink", 3.2)
    _tip(f, 450, 92, 450, 144, "ink", 3.2)
    _tip(f, 346, 185, 214, 185, "ink", 3.2)
    for k in range(3):
        f.line(110, 92 + 17 * k, 110, 101 + 17 * k, "warn", 3)
    f.poly([(103, 136), (110, 145), (117, 136)], "warn", None, 3, closed=False)
    f.text(280, 40, "table", "ink", 14.5)
    f.text(280, 174, "table, backwards", "ink", 14.5)
    f.text(440, 123, "algebra", "ink", 14.5, "end")
    f.text(124, 123, "the hard way", "warn", 14.5, "start", bold=True)
    return f


@figure("lt-map")
def _():
    f = Fig(560, 372, "The plane of complex numbers with a vertical middle line and a horizontal axis. Seven crosses, each with a small picture of its motion. On the horizontal axis: far left a quick fading, near the middle a slow fading, on the middle line a constant, to the right a growing curve. Above: at the left a swing that fades, on the middle line a swing that stays, at the right a swing that grows.")
    f.rect(280, 12, 268, 330, None, "warn", 0)
    f.line(12, 256, 548, 256, "ink", 1.6)
    f.line(280, 12, 280, 342, "ink", 2)
    f.text(544, 276, "real part", "ink", 13, "end")
    f.text(272, 26, "pace of the swing", "ink", 13, "end")
    f.text(146, 362, "fades", "done", 15.5, bold=True)
    f.text(414, 362, "grows", "warn", 15.5, bold=True)
    places = ((60, 256, -1.6, 0, "done"), (190, 256, -0.42, 0, "done"), (280, 256, 0, 0, "ink"), (440, 256, 0.24, 0, "warn"), (150, 120, -0.34, 3.4, "done"), (280, 120, 0, 3.4, "ink"), (456, 120, 0.2, 3.4, "warn"))
    for x, y, a, w, colour in places:
        for s in (-1, 1):
            f.line(x - 6, y - 6 * s, x + 6, y + 6 * s, colour, 3.2)
        size = math.exp(-max(a, 0) * 7)
        ax = _Open(f, (x - 42 + (52 if x == 280 else 0), y - 76, 84, 58), (0, 7), (-1.05, 1.05) if w else (0, 1.05))
        f.line(ax.X(0), ax.Y(0), ax.X(7), ax.Y(0), "muted", 1.3)
        _curve(ax, lambda t: size * math.exp(a * t) * math.cos(w * t), 0, 7, colour, 2.6, 160)
    return f


@figure("lt-storm")
def _():
    f = Fig(560, 300, "Three curves over nine days. The first climbs from 0 towards 2.3. The second is the same curve, three days later. The third follows the first for three days, reaches 1.88 just after day 3 and then falls. It is the distance between the other two. A dashed line lies at 2.")
    ax = _Open(f, (46, 16, 494, 236), (0, 9), (0, 2.5))
    f.line(ax.X(0), ax.Y(2), ax.X(9), ax.Y(2), "warn", 2, dash=True)
    _curve(ax, lambda t: 2.3148 * _brook(t), 0, 9, "compare", 2.6, 200)
    _curve(ax, lambda t: 2.3148 * _brook(t - 3), 3, 9, "active", 2.6, 200)
    _curve(ax, lambda t: 2.3148 * (_brook(t) - _brook(t - 3)), 0, 9, "path", 3.4, 300)
    f.line(ax.X(5), ax.Y(2.3148 * _brook(5)), ax.X(5), ax.Y(2.3148 * _brook(2)), "ink", 2)
    f.line(ax.X(5), ax.Y(0), ax.X(5), ax.Y(2.3148 * (_brook(5) - _brook(2))), "ink", 2)
    f.dot(ax.X(3.157), ax.Y(1.88), "path", 5.5)
    _frame(f, ax, 9, 2.5, range(0, 10), (0, 1, 2))
    f.text(ax.X(3.0), ax.Y(1.88) - 34, "rain for ever", "compare", 14.5, "end", bold=True)
    f.text(ax.X(7.3), ax.Y(1.72), "the same, 3 days later", "active", 14.5, bold=True)
    f.text(ax.X(5.75), ax.Y(0.66), "the storm", "path", 15, "start", bold=True)
    f.text(ax.X(4.05), ax.Y(1.62), "1.88", "path", 14.5, "start", bold=True)
    f.text(293, 292, "days", "ink", 13.5)
    f.text(56, 28, "m³/s", "ink", 13, "start")
    return f


def _greenhouse(gain, end=16.0, n=1600):
    """Air temperature in parts of the wish: a valve that adds up the error, a pipe and the air in a row."""
    h, state, out = end / n, [0.0, 0.0, 0.0], [(0.0, 0.0)]

    def law(v):
        return [gain * (1 - v[2]), v[0] - v[1], v[1] - v[2]]

    for i in range(n):
        a = law(state)
        b = law([p + h / 2 * q for p, q in zip(state, a)])
        c = law([p + h / 2 * q for p, q in zip(state, b)])
        d = law([p + h * q for p, q in zip(state, c)])
        state = [p + h / 6 * (q + 2 * r + 2 * s + u) for p, q, r, s, u in zip(state, a, b, c, d)]
        out.append(((i + 1) * h, state[2]))
    return out


@figure("lt-control")
def _():
    f = Fig(560, 318, "Three curves over 16 hours, and a line at 1. For K = 0.15 the curve climbs slowly to 1 without passing it. For K = 0.5 it passes 1, reaches 1.25 after 7 hours and comes back. For K = 3 it is at 1 after less than two hours, shoots to 2.1, falls to minus 0.4, climbs to 2.8, and each swing is larger than the last.")
    ax = _Open(f, (46, 14, 494, 254), (0, 16), (-2.7, 4))
    f.line(ax.X(0), ax.Y(1), ax.X(16), ax.Y(1), "ink", 1.6, dash=True)
    f.line(ax.X(0), ax.Y(0), ax.X(16), ax.Y(0), "muted", 1.3)
    for gain, colour, width in ((3, "warn", 2.8), (0.5, "active", 3), (4 / 27, "done", 3.2)):
        _path(f, ax, _greenhouse(gain), colour, width, box=(-2.7, 4))
    f.line(ax.X(0), ax.Y(-2.7), ax.X(16), ax.Y(-2.7), "ink", 1.6)
    f.line(ax.X(0), ax.Y(-2.7), ax.X(0), ax.Y(4), "ink", 1.6)
    for v in range(0, 17, 2):
        f.text(ax.X(v), ax.Y(-2.7) + 18, str(v), "ink", 13)
    for v in range(-2, 5):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v).replace("-", "−"), "ink", 13, "end")
    f.text(ax.X(3.2), ax.Y(2.3), "K = 3", "warn", 15, bold=True)
    f.text(ax.X(10.0), ax.Y(1.24), "K = 0.5", "active", 14.5, "start", bold=True)
    f.text(ax.X(7.2), ax.Y(0.28), "K = 0.15", "done", 14.5, "start", bold=True)
    f.text(293, 310, "hours", "ink", 13.5)
    return f


@figure("lt-match")
def _():
    f = Fig(560, 356, "Upper row, four maps of poles. Map 1 has two crosses high above and below the axis, close to the middle line at the left. Map 2 has two crosses at minus 1, one up and one down. Map 3 has two crosses on the axis, at minus 0.4 and minus 3. Map 4 has one cross at 0 and one at minus 1. Lower row, four curves. A rises to one arch and is then nearly flat at 0. B rises and stays at its level. C swings quickly and fades slowly. D rises quickly and comes down slowly without swinging.")
    maps = (((-0.3, 3), (-0.3, -3)), ((-1, 1), (-1, -1)), ((-0.4, 0), (-3, 0)), ((0, 0), (-1, 0)))
    for i, poles in enumerate(maps):
        x = 12 + 138 * i
        ax = _Open(f, (x, 30, 122, 130), (-3.6, 1.2), (-3.6, 3.6))
        f.rect(x, 30, 122, 130, "muted", None, 1.3)
        f.line(ax.X(-3.6), ax.Y(0), ax.X(1.2), ax.Y(0), "ink", 1.4)
        f.line(ax.X(0), ax.Y(-3.6), ax.X(0), ax.Y(3.6), "ink", 1.4)
        for v in (-3, -2, -1, 1):
            f.line(ax.X(v), ax.Y(0) - 3, ax.X(v), ax.Y(0) + 3, "ink", 1.4)
        for v in (-3, -2, -1, 1, 2, 3):
            f.line(ax.X(0) - 3, ax.Y(v), ax.X(0) + 3, ax.Y(v), "ink", 1.4)
        for a, b in poles:
            for s in (-1, 1):
                f.line(ax.X(a) - 5.5, ax.Y(b) - 5.5 * s, ax.X(a) + 5.5, ax.Y(b) + 5.5 * s, "active", 3.3)
        f.text(x + 61, 20, str(i + 1), "ink", 16, bold=True)
    slow = -0.4, -3
    curves = ((lambda t: 3.0 * math.exp(-t) * math.sin(t), "A"), (lambda t: 0.8 * (1 - math.exp(-t)), "B"), (lambda t: math.exp(-0.3 * t) * math.sin(3 * t), "C"), (lambda t: 1.4 * (math.exp(slow[0] * t) - math.exp(slow[1] * t)), "D"))
    for i, (fn, name) in enumerate(curves):
        x = 12 + 138 * i
        ax = _Open(f, (x, 206, 122, 116), (0, 8), (-1.05, 1.15))
        f.rect(x, 206, 122, 116, "muted", None, 1.3)
        f.line(ax.X(0), ax.Y(0), ax.X(8), ax.Y(0), "ink", 1.4)
        _curve(ax, fn, 0, 8, "path", 3, 240)
        f.text(x + 61, 196, name, "ink", 16, bold=True)
    f.text(280, 346, "8 seconds in each of the lower pictures", "ink", 13.5)
    return f


@figure("lt-boiler")
def _():
    f = Fig(292, 226, "The level over 30 minutes. It starts at 0, sinks to minus 1.04 at 2.75 minutes, passes 0 again at 9 minutes and climbs towards 2.")
    ax = _Open(f, (34, 14, 246, 164), (0, 30), (-1.4, 2.2))
    f.line(ax.X(0), ax.Y(0), ax.X(30), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(2), ax.X(30), ax.Y(2), "muted", 1.6, dash=True)

    def level(t):
        return 5 * (1 - math.exp(-t / 10)) - 3 * (1 - math.exp(-t / 2))

    _curve(ax, level, 0, 30, "path", 3.2, 220)
    for t, colour in ((2.747, "warn"), (9, "active")):
        f.dot(ax.X(t), ax.Y(level(t)), colour, 5)
    f.line(ax.X(0), ax.Y(-1.4), ax.X(0), ax.Y(2.2), "ink", 1.5)
    for v in (-1, 0, 1, 2):
        f.text(ax.X(0) - 7, ax.Y(v) + 5, str(v).replace("-", "−"), "ink", 12.5, "end")
    for v in (0, 10, 20, 30):
        f.text(ax.X(v), ax.Y(-1.4) + 17, str(v), "ink", 12.5, "end" if v == 30 else "middle")
    f.text(ax.X(4.4), ax.Y(-1.1) + 5, "2.75 min, −1.04 cm", "warn", 13, "start", bold=True)
    f.text(ax.X(10), ax.Y(0) + 17, "9 min", "active", 13, "start", bold=True)
    f.text(157, 218, "minutes", "ink", 13)
    f.text(ax.X(0) + 6, 13, "cm", "ink", 12.5, "start")
    return f


@figure("lt-ramp")
def _():
    f = Fig(292, 214, "Three copies of the ramp, one beside the other, flat at the bottom and steeper the higher they get. On the first a ball starts at 1.6 metres, on the second at 1 metre, on the third at 0.4 metres. Five dots on each show the ball every quarter of a second. All three reach the bottom with the fifth dot.")
    radius, scale = 9.81 / math.pi ** 2, 82

    def place(length, off):
        """Point at this distance from the bottom along the ramp, moved inwards by some pixels."""
        a = 2 * math.asin(length / (4 * radius))
        x, y = radius * (a + math.sin(a)), radius * (1 - math.cos(a))
        return 20 + scale * x - off * math.sin(a / 2), 186 - scale * y - off * math.cos(a / 2)

    for k, (height, colour) in enumerate(((1.6, "path"), (1.0, "active"), (0.4, "done"))):
        full = math.sqrt(8 * radius * height)
        f.poly([place(full * i / 80, 15 * k) for i in range(81)], "muted", None, 2, closed=False)
        for j in range(5):
            f.dot(*place(full * math.cos(math.pi / 8 * j), 15 * k), colour, 4.8)
        x, y = place(full, 15 * k)
        f.text(x - 12, y - 6 if k else y + 2, f"{height:g} m", colour, 13.5, "end", bold=True)
    f.text(14, 206, "bottom", "ink", 13, "start")
    return f


@figure("lt-chain")
def _():
    f = Fig(292, 230, "Four curves that climb from 0 to 1 over the time from 0 to 2.5. With 1 station the climb begins at once and is slow. With 4, 20 and 100 stations it begins later and gets steeper, close to the time 1.")
    ax = _Open(f, (34, 14, 248, 168), (0, 2.5), (0, 1.08))
    f.line(ax.X(0), ax.Y(1), ax.X(2.5), ax.Y(1), "muted", 1.4, dash=True)

    def climbed(n, t):
        """Share of the signal that has arrived at the end of n stations at the time t."""
        term, total = math.exp(-n * t), 0.0
        for k in range(n):
            total += term
            term *= n * t / (k + 1)
        return 1 - total

    for n, colour in ((1, "compare"), (4, "active"), (20, "done"), (100, "path")):
        _curve(ax, lambda t: climbed(n, t), 0, 2.5, colour, 3, 220)
    _frame(f, ax, 2.5, 1.08, (0, 1, 2), (0, 0.5, 1), 12.5)
    for k, (name, colour) in enumerate((("1 station", "compare"), ("4 stations", "active"), ("20 stations", "done"), ("100 stations", "path"))):
        f.text(ax.X(1.34), ax.Y(0.52 - 0.13 * k), name, colour, 13.5, "start", bold=True)
    f.text(158, 222, "time", "ink", 13)
    return f


@figure("lt-elmore")
def _():
    f = Fig(560, 358, "Two charts over seven units of time. Above, a curve that climbs from 0 to 1. Its half height is reached at 1.68. Below, its slope, a hump with a long tail to the right. A line at 2 marks the mean, and a bar of the length 3.54 around it the rise time.")
    ax = _Open(f, (46, 14, 494, 130), (0, 7), (0, 1.12))
    f.line(ax.X(0), ax.Y(1), ax.X(7), ax.Y(1), "muted", 1.4, dash=True)
    _curve(ax, _brook, 0, 7, "path", 3.2, 220)
    f.line(ax.X(0), ax.Y(0.5), ax.X(1.678), ax.Y(0.5), "compare", 1.8, dash=True)
    f.line(ax.X(1.678), ax.Y(0.5), ax.X(1.678), ax.Y(0), "compare", 1.8, dash=True)
    f.dot(ax.X(1.678), ax.Y(0.5), "compare", 5)
    f.text(ax.X(1.8), ax.Y(0.16), "half height at 1.68", "compare", 14.5, "start", bold=True)
    _frame(f, ax, 7, 1.12, range(0, 8), (0, 0.5, 1))
    bx = _Open(f, (46, 190, 494, 122), (0, 7), (0, 0.44))
    f.poly([(bx.X(p), bx.Y(q)) for p, q in _under(bx, _kick, 0, 7, 200)], None, "path", 0)
    _curve(bx, _kick, 0, 7, "path", 3.2, 220)
    f.line(bx.X(2), bx.Y(0), bx.X(2), bx.Y(0.42), "active", 2.6)
    half = math.sqrt(4 * math.pi) / 2
    f.line(bx.X(2 - half), bx.Y(0.1), bx.X(2 + half), bx.Y(0.1), "done", 3)
    for v in (2 - half, 2 + half):
        f.line(bx.X(v), bx.Y(0.1) - 7, bx.X(v), bx.Y(0.1) + 7, "done", 3)
    f.text(bx.X(2.1), bx.Y(0.38), "delay: the mean, 2", "active", 14.5, "start", bold=True)
    f.text(bx.X(3.9), bx.Y(0.1) - 10, "rise time: 3.54", "done", 14.5, "start", bold=True)
    _frame(f, bx, 7, 0.44, range(0, 8), (0, 0.2, 0.4))
    f.text(293, 349, "time, in clocks of one stage", "ink", 13.5)
    return f


# -- 15.6 systems of linear differential equations ---------------------------


def _walk(rows, start, end, n=400):
    """The path of x' = A x from a start, by small Runge-Kutta steps."""
    (a, b), (c, d) = rows
    x, y = start
    h = end / n
    out = [(x, y)]
    for _ in range(n):
        def rate(p, q):
            return a * p + b * q, c * p + d * q
        k1 = rate(x, y)
        k2 = rate(x + h * k1[0] / 2, y + h * k1[1] / 2)
        k3 = rate(x + h * k2[0] / 2, y + h * k2[1] / 2)
        k4 = rate(x + h * k3[0], y + h * k3[1])
        x += h * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6
        y += h * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6
        out.append((x, y))
    return out


def _inside(ax, points, reach):
    """The pieces of a path that lie inside the square map."""
    pieces, piece = [], []
    for p, q in points:
        if abs(p) <= reach and abs(q) <= reach:
            piece.append((ax.X(p), ax.Y(q)))
        elif piece:
            pieces.append(piece)
            piece = []
    return [k for k in [*pieces, piece] if len(k) > 1]


def _map(f, box, rows, starts, lines=(), end=6.0, reach=1.0, colour="path", heads=True):
    """A phase portrait: cross of axes, straight lines, paths with arrow heads."""
    ax = _Open(f, box, (-reach, reach), (-reach, reach))
    f.rect(*box, "muted", None, 1.2)
    f.line(ax.X(-reach), ax.Y(0), ax.X(reach), ax.Y(0), "muted", 1.2)
    f.line(ax.X(0), ax.Y(-reach), ax.X(0), ax.Y(reach), "muted", 1.2)
    for p, q, way in lines:
        k = reach / max(abs(p), abs(q))
        f.line(ax.X(-k * p), ax.Y(-k * q), ax.X(k * p), ax.Y(k * q), "active", 2.6)
        for s in (-k, k):
            a, b = (0.72, 0.62) if way < 0 else (0.62, 0.72)
            _tip(f, ax.X(a * s * p), ax.Y(a * s * q), ax.X(b * s * p), ax.Y(b * s * q), "active", 2.6, 10)
    for s in starts:
        for piece in _inside(ax, _walk(rows, s, end), reach):
            f.poly(piece, colour, None, 2.2, closed=False)
            if not heads:
                continue
            total = sum(math.dist(piece[i], piece[i + 1]) for i in range(len(piece) - 1))
            if total < 26:
                continue
            gone, i = 0.0, 0
            while gone < min(0.42 * total, 46) and i < len(piece) - 2:
                gone += math.dist(piece[i], piece[i + 1])
                i += 1
            x0, y0 = piece[max(0, i - 3)]
            x1, y1 = piece[i]
            _tip(f, x0, y0, x1, y1, colour, 2.4, 8)
    return ax


BODY = ((-0.21, 0.05), (0.16, -0.05))


def _doses(times, level=30.0):
    """Doses of 100, each on waking: list of (start, end, points)."""
    x, y, t, out = 0.0, 0.0, 0.0, []
    for _ in range(times):
        x += 100
        points = _walk(BODY, (x, y), 60, 3000)
        k = next(i for i, p in enumerate(points) if p[0] <= level)
        out.append((t, t + k * 0.02, points[:k + 1]))
        t += k * 0.02
        x, y = points[k]
    return out


@figure("sy-doses")
def _():
    f = Fig(560, 300, "The drug in the blood over 62 minutes. Three times it jumps up by 100 and falls to the dashed line at 30: after 7 minutes, after 15 more and after 39 more. Each fall begins steeply, and each time the later part is flatter. A lighter curve shows the muscles, which stand at 51, 109 and 120 when the patient wakes, and rise to about 160 in between.")
    ax = _Open(f, (46, 14, 500, 236), (0, 62), (0, 170))
    f.rect(ax.X(0), ax.Y(30), ax.X(62) - ax.X(0), ax.Y(0) - ax.Y(30), "muted", "muted", 0)
    runs = _doses(3)
    muscles = [(ax.X(a + i * 0.02), ax.Y(p[1])) for a, _, pts in runs for i, p in enumerate(pts)]
    f.poly(muscles[::10], "compare", None, 2.4, closed=False)
    for k, (a, b, pts) in enumerate(runs):
        f.poly([(ax.X(a + i * 0.02), ax.Y(p[0])) for i, p in enumerate(pts)][::5], "path", None, 3.4, closed=False)
        f.line(ax.X(a), ax.Y(pts[0][0] - 100), ax.X(a), ax.Y(pts[0][0]), "path", 1.6, dash=True)
        f.text(ax.X((a + b) / 2) + (6 if k == 0 else 0), ax.Y(12), f"{b - a:.0f} min", "ink", 14, bold=True)
    f.line(ax.X(0), ax.Y(30), ax.X(62), ax.Y(30), "warn", 2, dash=True)
    _frame(f, ax, 62, 170, range(0, 61, 10), (0, 30, 100, 150))
    f.text(ax.X(36), ax.Y(56), "blood and brain", "path", 14.5, "start", bold=True)
    f.text(ax.X(41), ax.Y(152), "muscles", "compare", 14.5, "start", bold=True)
    f.text(296, 288, "minutes", "ink", 13.5)
    return f


@figure("sy-map")
def _():
    f = Fig(560, 408, "A map with the blood to the right from 0 to 140 and the muscles upwards from 0 to 130. A steep straight line, one to four, is the slow mixture. A falling straight direction, five to minus four, is the quick one. Five paths run parallel to the falling direction first and then bend into the steep line. The thick one starts at 100 on the axis, with dots one minute apart that lie far from each other at first and close together later.")
    ax = _Open(f, (50, 30, 490, 330), (0, 140), (0, 130))
    for s in ((60, 0), (140, 30), (140, 60), (4, 130), (18, 130)):
        pts = [(ax.X(p), ax.Y(q)) for p, q in _walk(BODY, s, 160, 1600)]
        pts = [k for k in pts if k[1] >= ax.Y(130)]
        f.poly(pts, "muted", None, 1.8, closed=False)
        i = 12 if s[0] > 20 else 24
        _tip(f, *pts[i - 2], *pts[i], "muted", 1.8, 8)
    f.line(ax.X(0), ax.Y(0), ax.X(32.5), ax.Y(130), "active", 2.8)
    f.line(ax.X(100), ax.Y(0), ax.X(16.7), ax.Y(66.7), "done", 2.2, dash=True)
    way = _walk(BODY, (100, 0), 90, 1800)
    f.poly([(ax.X(p), ax.Y(q)) for p, q in way], "path", None, 3.4, closed=False)
    for m in range(0, 21):
        f.dot(ax.X(way[20 * m][0]), ax.Y(way[20 * m][1]), "path", 4.2)
    f.line(ax.X(30), ax.Y(0), ax.X(30), ax.Y(130), "warn", 1.8, dash=True)
    _frame(f, ax, 140, 130, (0, 30, 60, 100, 140), (50, 100))
    f.text(ax.X(62), ax.Y(123), "the slow mixture, 1 to 4", "active", 14, "start", bold=True)
    f.text(ax.X(66), ax.Y(37), "the quick direction, 5 to −4", "done", 14, "start", bold=True)
    f.text(ax.X(100), ax.Y(0) - 10, "one dose", "path", 14, "start", bold=True)
    f.text(ax.X(28), ax.Y(5), "awake", "warn", 13, "end")
    f.text(295, 400, "in blood and brain", "ink", 13.5)
    f.text(10, 18, "in the muscles", "ink", 13.5, "start")
    return f


@figure("sy-four")
def _():
    f = Fig(560, 566, "Four maps. First, two straight lines and paths that bend into the slow one, all running in: minus one and minus three. Second, one line in and one line out, and paths like hyperbolas: plus one and minus one. Third, spirals running in: minus a third plus or minus i. Fourth, closed ellipses around the centre: plus or minus i.")
    f.text(134, 20, "−1 and −3", "ink", 15, bold=True)
    _map(f, (14, 30, 240, 240), ((-1.5, -0.5), (-1.5, -2.5)), [(1, -0.2), (1, 0.4), (0.5, 1), (0, 1), (-0.45, 1), (-1, 0.2), (-1, -0.4), (-0.5, -1), (0, -1), (0.45, -1)], ((1, -1, -1), (1, 3, -1)), 7)
    f.text(420, 20, "+1 and −1", "ink", 15, bold=True)
    _map(f, (300, 30, 240, 240), ((0.6, 0.8), (0.8, -0.6)), [(s * p, s * q) for s in (1, -1) for p, q in ((-0.2, 1), (-0.36, 1), (-0.7, 1), (-0.88, 1))], ((2, 1, 1), (-1, 2, -1)), 6)
    f.text(134, 304, "−0.3 ± i", "ink", 15, bold=True)
    _map(f, (14, 314, 240, 240), ((-0.3, -1), (1, -0.3)), [(0.98, 0), (-0.98, 0)], (), 16)
    f.text(420, 304, "± i", "ink", 15, bold=True)
    _map(f, (300, 314, 240, 240), ((0.5, -1.25), (1, -0.5)), [(0.22, 0), (0.42, 0), (0.62, 0), (0.82, 0)], (), 6.284)
    return f


@figure("sy-lorry")
def _():
    f = Fig(560, 250, "The gap to the lorry over 30 seconds. It starts at 40 metres, falls to 27.5 at 4 seconds, rises to 44.4 at 15 seconds and comes to rest at 40. A dashed curve, for a driver who looks only at the gap, swings between 21 and 59 metres without end.")
    ax = _Open(f, (46, 18, 500, 186), (0, 30), (15, 65))
    f.line(ax.X(0), ax.Y(40), ax.X(30), ax.Y(40), "muted", 1.6, dash=True)
    w = math.sqrt(0.1)
    pts = [(ax.X(t / 10), ax.Y(40 - 6 / w * math.sin(w * t / 10))) for t in range(301)]
    for i in range(0, 296, 12):
        f.poly(pts[i:i + 8], "warn", None, 2.4, closed=False)
    _curve(ax, lambda t: 40 - 20 * math.exp(-0.1 * t) * math.sin(0.3 * t), 0, 30, "path", 3.4, 240)
    f.dot(ax.X(4.163), ax.Y(27.49), "path", 5)
    f.line(ax.X(0), ax.Y(15), ax.X(30), ax.Y(15), "ink", 1.6)
    f.line(ax.X(0), ax.Y(15), ax.X(0), ax.Y(65), "ink", 1.6)
    for t in range(0, 31, 5):
        f.text(ax.X(t), ax.Y(15) + 18, str(t), "ink", 13)
    for v in (20, 40, 60):
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v), "ink", 13, "end")
    f.text(ax.X(4.4), ax.Y(31), "27.5 m", "path", 14, bold=True)
    f.text(ax.X(17.4), ax.Y(59), "looks only at the gap", "warn", 14, "start", bold=True)
    f.text(296, 243, "seconds", "ink", 13.5)
    f.text(52, 16, "metres behind the lorry", "ink", 13.5, "start")
    return f


@figure("sy-cow")
def _():
    f = Fig(560, 270, "The activity of the cow over five days. The molybdenum falls smoothly from 100 to about 28. The technetium starts at 0 each morning, climbs to about 79, 61, 48, 37 and 29 per cent within a day, and is taken away. At the end of each day its curve just meets the curve of the molybdenum.")
    ax = _Open(f, (46, 18, 500, 206), (0, 120), (0, 105))
    a, b = math.log(2) / 66, math.log(2) / 6
    _curve(ax, lambda t: 100 * math.exp(-a * t), 0, 120, "active", 3, 200)
    for day in range(5):
        m = 110 * math.exp(-a * 24 * day)
        _curve(ax, lambda t: m * (math.exp(-a * (t - 24 * day)) - math.exp(-b * (t - 24 * day))), 24 * day, 24 * day + 24, "path", 3.4, 80)
        end = m * (math.exp(-a * 24) - math.exp(-b * 24))
        f.line(ax.X(24 * day + 24), ax.Y(end), ax.X(24 * day + 24), ax.Y(0), "path", 1.8, dash=True)
    _frame(f, ax, 120, 105, (), (0, 50, 100))
    for day in range(6):
        f.text(ax.X(24 * day), ax.Y(0) + 18, str(day), "ink", 13)
    f.text(ax.X(36), ax.Y(78), "molybdenum", "active", 14.5, "start", bold=True)
    f.text(ax.X(4), ax.Y(8), "technetium", "path", 13, "start", bold=True)
    f.text(296, 263, "days", "ink", 13.5)
    return f


@figure("sy-whip")
def _():
    f = Fig(560, 280, "Extra orders over ten weeks. The shop starts at 100 and falls. The wholesaler peaks at 74 in week 1, the central store at 108 in week 2, the factory at 179 in week 3 and the supplier at 313 in week 4.")
    ax = _Open(f, (46, 18, 500, 216), (0, 10), (0, 330))
    for k, colour in enumerate(("ink", "done", "compare", "active", "path")):
        _curve(ax, lambda t: 100 * (2 * t) ** k / math.factorial(k) * math.exp(-t), 0, 10, colour, 3.4 if k == 4 else 2.6, 240)
    _frame(f, ax, 10, 330, range(0, 11, 2), (0, 100, 200, 300))
    f.text(ax.X(5.1), ax.Y(286), "supplier, 313", "path", 14.5, "start", bold=True)
    f.text(ax.X(3.3), ax.Y(198), "factory", "active", 14, "start", bold=True)
    f.text(ax.X(2.6), ax.Y(118), "store", "compare", 14, "start", bold=True)
    f.text(ax.X(0.22), ax.Y(98), "shop", "ink", 14, "start", bold=True)
    f.text(ax.X(0.1), ax.Y(140), "wholesaler", "done", 14, "start", bold=True)
    f.line(ax.X(0.95), ax.Y(134), ax.X(1), ax.Y(79), "done", 1.6)
    f.text(296, 273, "weeks", "ink", 13.5)
    return f


@figure("sy-match")
def _():
    f = Fig(560, 566, "Four maps with the letters P, Q, R and S. P: a spiral running inwards with the clock. Q: hyperbolas, in along the falling diagonal and out along the rising one. R: paths that come in and touch the horizontal axis. S: circles against the clock.")
    f.text(134, 20, "P", "ink", 17, bold=True)
    _map(f, (14, 30, 240, 240), ((-1, 2), (-2, -1)), [(0.98, 0.3), (-0.98, -0.3), (0.1, 0.98), (-0.1, -0.98)], (), 6)
    f.text(420, 20, "Q", "ink", 17, bold=True)
    _map(f, (300, 30, 240, 240), ((0, 1), (1, 0)), [(s * p, s * q) for s in (1, -1) for p, q in ((-0.92, 1), (-0.55, 1), (-1, 0.92), (-1, 0.55))], (), 6)
    f.text(134, 304, "R", "ink", 17, bold=True)
    _map(f, (14, 314, 240, 240), ((-1, 0), (0, -3)), [(s * p, u) for s in (1, -1) for u in (1, -1) for p in (0.25, 0.6, 0.95)] + [(1, 0), (-1, 0)], (), 6)
    f.text(420, 304, "S", "ink", 17, bold=True)
    _map(f, (300, 314, 240, 240), ((0, -2), (2, 0)), [(0.3, 0), (0.55, 0), (0.8, 0)], (), 3.1416)
    return f


@figure("sy-terms")
def _():
    f = Fig(560, 236, "Bars for the terms of the series for e to the minus 5. They stand up and hang down in turn, grow to 26 and shrink again. Beside them, at the right, the sum: a line too thin to see any height, 0.007.")
    ax = _Open(f, (40, 14, 420, 208), (-0.6, 18), (-29, 29))
    f.line(ax.X(-0.6), ax.Y(0), 546, ax.Y(0), "ink", 1.6)
    for k in range(18):
        v = (-5) ** k / math.factorial(k)
        colour = "path" if v > 0 else "compare"
        f.rect(ax.X(k) - 8, ax.Y(max(v, 0)), 16, max(1.0, abs(ax.Y(v) - ax.Y(0))), colour, colour, 1)
    f.text(ax.X(3.4), ax.Y(22), "26.04", "path", 14, "end", bold=True)
    f.text(ax.X(4.4), ax.Y(-27), "−26.04", "compare", 14, "end", bold=True)
    f.line(494, ax.Y(0), 530, ax.Y(0), "warn", 3.4)
    f.text(512, ax.Y(0) - 26, "the sum", "warn", 14, bold=True)
    f.text(512, ax.Y(0) - 9, "0.007", "warn", 14, bold=True)
    return f


# -- 15.7 the phase plane and stability -------------------------------------


def _drift(rule, start, end, n=600, far=60):
    """The path of (x, y)' = rule(x, y); a negative end runs backwards in time."""
    x, y = start
    h = end / n
    out = [(x, y)]
    for _ in range(n):
        k1 = rule(x, y)
        k2 = rule(x + h * k1[0] / 2, y + h * k1[1] / 2)
        k3 = rule(x + h * k2[0] / 2, y + h * k2[1] / 2)
        k4 = rule(x + h * k3[0], y + h * k3[1])
        x += h * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6
        y += h * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6
        if abs(x) + abs(y) > far:
            break
        out.append((x, y))
    return out


def _plane(f, box, across, up, rule, starts, end=8.0, colour="path", width=2.2, heads=True, frame=True, n=900, far=60):
    """The map of a law: paths from the starts, clipped to the box, each with an arrow head."""
    ax = _Open(f, box, across, up)
    if frame:
        f.rect(*box, "muted", None, 1.2)
    for s in starts:
        pieces, piece = [], []
        for p, q in _drift(rule, s, end, n, far):
            if across[0] <= p <= across[1] and up[0] <= q <= up[1]:
                piece.append((ax.X(p), ax.Y(q)))
            elif piece:
                pieces.append(piece)
                piece = []
        for part in [*pieces, piece]:
            if len(part) < 4:
                continue
            f.poly(part[:: 2] + [part[-1]], colour, None, width, closed=False)
            total = sum(math.dist(part[i], part[i + 1]) for i in range(len(part) - 1))
            if not heads or total < 30:
                continue
            gone, i = 0.0, 0
            while gone < min(0.42 * total, 48) and i < len(part) - 2:
                gone += math.dist(part[i], part[i + 1])
                i += 1
            k = i - 1
            while k > 0 and math.dist(part[k], part[i]) < 3:
                k -= 1
            _tip(f, *part[k], *part[i], colour, width + 0.2, 8)
    return ax


def _swinging(angle, v):
    return v, -math.sin(angle) - 0.3 * v


def _two_apps(x, y):
    return x * (1 - x - 2 * y), y * (1 - y - 2 * x)


@figure("ph-book")
def _():
    f = Fig(560, 236, "Three drawings of the same book with the axis it spins about. First, seen from above, the axis goes through the middle of the cover, like a frisbee. Second, the axis runs along the long side. Third, the axis runs along the short side. The third has a warning mark.")
    f.text(92, 22, "like a frisbee", "done", 15, bold=True)
    f.poly([(28, 150), (112, 172), (160, 118), (76, 96)], "ink", "muted", 2)
    f.poly([(28, 150), (112, 172), (112, 184), (28, 162)], "ink", None, 2)
    f.poly([(112, 172), (160, 118), (160, 130), (112, 184)], "ink", None, 2)
    f.line(94, 40, 94, 134, "done", 3)
    f.line(94, 182, 94, 218, "done", 3)
    f.dot(94, 134, "done", 4)
    f.arc(94, 58, 17, 200, 500, "done", 2.4)
    f.text(282, 22, "like a rolling pin", "done", 15, bold=True)
    f.rect(236, 62, 92, 134, "ink", "muted", 2)
    f.line(248, 62, 248, 196, "ink", 1.4)
    f.line(282, 36, 282, 222, "done", 3, dash=True)
    f.arc(282, 48, 15, 200, 500, "done", 2.4)
    f.text(470, 22, "end over end", "warn", 15, bold=True)
    f.rect(424, 62, 92, 134, "ink", "muted", 2)
    f.line(436, 62, 436, 196, "ink", 1.4)
    f.line(390, 129, 550, 129, "warn", 3, dash=True)
    f.arc(402, 129, 15, 290, 590, "warn", 2.4)
    return f


@figure("ph-three")
def _():
    f = Fig(560, 236, "Three small square maps. About the long side: ellipses around the middle. About the short side: paths that come in along one line and leave along the other, a saddle. About the axis through the cover: circles.")
    f.text(94, 18, "about the long side", "ink", 14, bold=True)
    _plane(f, (14, 28, 160, 160), (-1, 1), (-1, 1), lambda q, r: (r, -0.36 * q), [(0.35, 0), (0.62, 0), (0.92, 0)], 10.472)
    f.text(280, 18, "about the short side", "ink", 14, bold=True)
    box = (200, 28, 160, 160)
    rule = lambda p, r: (-r, -0.36 * p)  # noqa: E731
    _plane(f, box, (-1, 1), (-1, 1), rule, [(s * p, s * r) for s in (1, -1) for p, r in ((1, 0.3), (1, 0.48), (1, 0.75), (0.75, 1))], 9)
    ax = _Open(f, box, (-1, 1), (-1, 1))
    for s in (1, -1):
        _tip(f, ax.X(0), ax.Y(0), ax.X(s), ax.Y(-0.6 * s), "warn", 2.8, 10)
        f.line(ax.X(s), ax.Y(0.6 * s), ax.X(0), ax.Y(0), "done", 2.4)
    f.text(466, 18, "about the cover axis", "ink", 14, bold=True)
    _plane(f, (386, 28, 160, 160), (-1, 1), (-1, 1), lambda p, q: (-q, p), [(0.35, 0), (0.62, 0), (0.92, 0)], 6.2832)
    f.text(94, 210, "λ = ±0.6 Ω i", "done", 14.5, bold=True)
    f.text(280, 210, "λ = ±0.6 Ω", "warn", 14.5, bold=True)
    f.text(466, 210, "λ = ±Ω i", "done", 14.5, bold=True)
    f.text(280, 229, "the two small spins, one across, one upwards", "muted", 13)
    return f


@figure("ph-chart")
def _():
    f = Fig(560, 330, "A chart with the trace across and the determinant upwards. Below the horizontal axis: saddle. Above it, left of the vertical axis, stable: nodes below the parabola and spirals above it. On the right, unstable: nodes and spirals. On the vertical axis itself: centre.")
    ax = _Open(f, (20, 24, 520, 280), (-4, 4), (-1.6, 4.2))
    f.poly([(ax.X(-4), ax.Y(0)), (ax.X(4), ax.Y(0)), (ax.X(4), ax.Y(-1.6)), (ax.X(-4), ax.Y(-1.6))], None, "muted", 0)
    f.poly([(ax.X(-4), ax.Y(0)), (ax.X(0), ax.Y(0)), (ax.X(0), ax.Y(4.2)), (ax.X(-4), ax.Y(4.2))], None, "done", 0)
    f.line(ax.X(-4), ax.Y(0), ax.X(4), ax.Y(0), "ink", 1.8)
    f.line(ax.X(0), ax.Y(-1.6), ax.X(0), ax.Y(4.2), "ink", 1.8)
    _curve(ax, lambda t: t * t / 4, -4, 4, "path", 2.8, 160)
    f.text(ax.X(-1.35), ax.Y(2.6), "stable spiral", "ink", 15, bold=True)
    f.text(ax.X(1.45), ax.Y(2.6), "unstable spiral", "ink", 15, bold=True)
    f.text(ax.X(-2.9), ax.Y(0.55), "stable node", "ink", 15, bold=True)
    f.text(ax.X(2.95), ax.Y(0.55), "unstable node", "ink", 15, bold=True)
    f.text(ax.X(-1.6), ax.Y(-0.95), "saddle", "ink", 15, bold=True)
    f.text(ax.X(0) + 7, ax.Y(3.85), "centre", "ink", 15, "start", bold=True)
    f.text(ax.X(3.95), ax.Y(0) + 17, "trace T", "ink", 13.5, "end")
    f.text(ax.X(0) + 7, ax.Y(-1.42), "determinant D upwards", "ink", 13.5, "start")
    f.text(ax.X(-3.05), ax.Y(3.05), "T² = 4D", "path", 14, "start", bold=True)
    return f


@figure("ph-swing")
def _():
    f = Fig(560, 330, "The map of the swing with friction for angles from minus a half turn to one and a half turns. Spirals close in on the angles 0 and one full turn. Saddles stand at minus a half, a half and one and a half turns. Two thick curves run into the saddle at a half turn, one from above on the left, one from below on the right.")
    pi = math.pi
    box, across, up = (34, 14, 512, 262), (-pi, 3 * pi), (-3.4, 3.4)
    starts = [(-pi, 1.2), (-pi, 2.2), (-pi, 3.0), (-1.2, 3.4), (0.6, 3.4), (3 * pi, -1.2), (3 * pi, -2.2), (3 * pi, -3.0), (7.5, -3.4), (5.7, -3.4), (2.8, 0), (3.5, 0)]
    ax = _plane(f, box, across, up, _swinging, starts, 26, "path", 1.8)
    f.line(ax.X(-pi), ax.Y(0), ax.X(3 * pi), ax.Y(0), "muted", 1.2)
    root = (-0.3 - math.sqrt(0.09 + 4)) / 2
    for s in (1, -1):
        way = [(ax.X(p), ax.Y(q)) for p, q in _drift(_swinging, (pi - s * 0.01, -s * 0.01 * root), -9, 1500) if across[0] <= p <= across[1] and abs(q) <= up[1]]
        f.poly(way, "warn", None, 3.4, closed=False)
    for k in range(-1, 4):
        f.dot(ax.X(k * pi), ax.Y(0), "warn" if k % 2 else "done", 5.5)
        f.text(min(max(ax.X(k * pi), 42), 536), 296, ("−π", "0", "π", "2π", "3π")[k + 1], "ink", 14)
    f.text(290, 320, "angle (0 hangs down, π stands on its head)", "ink", 13.5)
    f.text(28, ax.Y(0) + 5, "0", "ink", 13.5, "end")
    f.text(28, ax.Y(2.63) + 5, "2.6", "ink", 13.5, "end")
    f.line(ax.X(-pi) - 4, ax.Y(2.63), ax.X(-pi), ax.Y(2.63), "ink", 1.6)
    f.dot(ax.X(0), ax.Y(2.633), "ink", 4)
    return f


@figure("ph-cycle")
def _():
    f = Fig(560, 316, "A map with the place across and the speed upwards. A closed loop, nearly a circle with radius 2. One path starts near the middle and winds outwards to the loop. Another starts far outside and winds inwards to it.")
    rule = lambda x, v: (v, 0.2 * (1 - x * x) * v - x)  # noqa: E731
    box, across, up = (130, 10, 300, 290), (-3.6, 3.6), (-3.5, 3.5)
    ax = _plane(f, box, across, up, rule, [(0.15, 0)], 30, "path", 1.8, n=2400)
    _plane(f, box, across, up, rule, [(-3.5, 1.4)], 24, "compare", 1.8, frame=False, n=2000)
    loop = _drift(rule, (2.0004, 0), 6.2990, 400)
    f.poly([(ax.X(p), ax.Y(q)) for p, q in loop], "active", None, 4.4)
    f.line(ax.X(-3.6), ax.Y(0), ax.X(3.6), ax.Y(0), "muted", 1.2)
    f.dot(ax.X(0), ax.Y(0), "warn", 4.5)
    f.text(442, 60, "from outside", "compare", 14.5, "start", bold=True)
    f.text(442, 158, "the loop", "active", 14.5, "start", bold=True)
    f.text(118, 158, "from inside", "path", 14.5, "end", bold=True)
    f.text(ax.X(3.5), ax.Y(0) + 16, "place", "ink", 13, "end")
    f.text(ax.X(0) + 5, 24, "speed", "ink", 13, "start")
    return f


@figure("ph-apps")
def _():
    f = Fig(560, 372, "A square map with the share of the first app across and of the second upwards, both from 0 to 1.2. Paths leave the corner at 0 and bend either to the point 1 on the horizontal axis or to the point 1 on the vertical axis. The diagonal separates them. On it, at one third, is a saddle.")
    box, across, up = (110, 12, 330, 320), (0, 1.2), (0, 1.2)
    starts = [(0.03, 0.02), (0.03, 0.012), (0.03, 0.004), (1.2, 1.05), (1.2, 0.75), (1.2, 0.4), (0.75, 0.72)]
    starts += [(q, p) for p, q in starts]
    ax = _plane(f, box, across, up, _two_apps, starts, 26, "path", 2)
    f.line(ax.X(0), ax.Y(0), ax.X(1.2), ax.Y(1.2), "warn", 3.2)
    for p, q, c in ((0, 0, "warn"), (1, 0, "done"), (0, 1, "done"), (1 / 3, 1 / 3, "warn")):
        f.dot(ax.X(p), ax.Y(q), c, 6)
    f.text(ax.X(1), ax.Y(0) + 20, "1", "ink", 14)
    f.text(ax.X(0), ax.Y(0) + 20, "0", "ink", 14)
    f.text(ax.X(0) - 12, ax.Y(1) + 5, "1", "ink", 14, "end")
    f.text(275, 366, "share of the first app", "ink", 13.5)
    f.text(98, 150, "second", "ink", 13.5, "end")
    f.text(98, 167, "app", "ink", 13.5, "end")
    f.text(ax.X(1.2) + 8, 40, "watershed", "warn", 14, "start", bold=True)
    f.text(ax.X(1.2) + 8, ax.Y(0.02), "first alone", "done", 14, "start", bold=True)
    return f


@figure("ph-grid")
def _():
    f = Fig(560, 282, "The curve sin of the angle from 0 to 180 degrees and a level line at one half. They cross at 30 and at 150 degrees. From 30 to 79.6 degrees the area under the level line is filled. From 79.6 to 150 degrees the area between the curve and the level line is filled. The two areas are equal.")
    ax = _Open(f, (46, 18, 500, 216), (0, 180), (0, 1.12))
    mark = 79.56
    f.poly([(ax.X(30), ax.Y(0.5)), (ax.X(mark), ax.Y(0.5)), (ax.X(mark), ax.Y(0)), (ax.X(30), ax.Y(0))], None, "warn", 0)
    s = lambda d: math.sin(math.radians(d))  # noqa: E731
    top = [(ax.X(mark + (150 - mark) * i / 80), ax.Y(s(mark + (150 - mark) * i / 80))) for i in range(81)]
    f.poly([(ax.X(mark), ax.Y(0.5)), *top], None, "done", 0)
    _curve(ax, s, 0, 180, "path", 3.4, 160)
    f.line(ax.X(0), ax.Y(0.5), ax.X(180), ax.Y(0.5), "active", 2.8)
    f.line(ax.X(mark), ax.Y(0), ax.X(mark), ax.Y(s(mark)), "ink", 2, dash=True)
    f.line(ax.X(0), ax.Y(0), ax.X(180), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(1.12), "ink", 1.6)
    for d in (0, 30, 80, 150, 180):
        f.text(ax.X(mark if d == 80 else d), ax.Y(0) + 18, str(d) if d != 80 else "79.6", "ink", 13.5)
    f.text(ax.X(0) - 8, ax.Y(0.5) + 5, "½", "ink", 14, "end")
    f.text(ax.X(0) - 8, ax.Y(1) + 5, "1", "ink", 14, "end")
    f.dot(ax.X(30), ax.Y(0.5), "done", 6)
    f.dot(ax.X(150), ax.Y(0.5), "warn", 6)
    f.text(ax.X(55), ax.Y(0.22), "gained", "warn", 15, bold=True)
    f.text(ax.X(108), ax.Y(0.68), "taken away", "done", 15, bold=True)
    f.text(ax.X(3), ax.Y(0.56), "turbine", "active", 14, "start", bold=True)
    f.text(ax.X(124), ax.Y(0.98), "power through the line", "path", 14, "start", bold=True)
    f.text(296, 274, "angle in degrees", "ink", 13.5)
    return f


@figure("ph-match")
def _():
    f = Fig(560, 480, "Four maps with the letters P, Q, R and S. P: two points on the horizontal axis that attract without turning, a saddle between them. Q: the same places, but the paths spiral in. R: the same places, with closed paths around the outer two. S: two points one above the other, closed paths around the upper one, a saddle below.")
    wide, high = (-1.8, 1.8), (-1.45, 1.45)
    boxes = {"P": (14, 28, 252, 196), "Q": (294, 28, 252, 196), "R": (14, 270, 252, 196), "S": (294, 270, 252, 196)}
    for name, box in boxes.items():
        f.text(box[0] + 126, box[1] - 9, name, "ink", 17, bold=True)
    both = lambda pts: [(s * p, s * q) for s in (1, -1) for p, q in pts]  # noqa: E731
    P = _plane(f, boxes["P"], wide, high, lambda x, y: (x - x**3, -y), both([(0.05, 1.45), (0.3, 1.45), (1.0, 1.45), (1.8, 1.45), (0.05, -1.45), (0.3, -1.45), (1.0, -1.45), (1.8, -1.45), (1.8, 0), (0.06, 0)]), 8)
    Q = _plane(f, boxes["Q"], wide, high, lambda x, y: (y, x - x**3 - 0.5 * y), both([(1.8, 0.2), (0.02, 0.012), (-1.8, 1.2), (0.3, 1.45)]), 16, n=1400)
    R = _plane(f, boxes["R"], wide, high, lambda x, y: (y, x - x**3), both([(1.18, 0), (1.34, 0)]) + [(1.62, 0)], 9.0, n=1200)
    for x in (1, -1):
        half = [(R.X(x * p / 100), R.Y(math.sqrt(max(0.0, (p / 100) ** 2 - (p / 100) ** 4 / 2)))) for p in [*range(0, 141), 141.4213562]]
        f.poly(half, "active", None, 2.4, closed=False)
        f.poly([(a, 2 * R.Y(0) - b) for a, b in half], "active", None, 2.4, closed=False)
    S = _plane(f, boxes["S"], wide, (-1.75, 2.35), lambda x, y: (1 - y * y, x), [(0, 1.35), (0, 1.7), (1.368, -1.75), (0.75, -1.75), (1.8, -1.45), (-1.8, -0.55)], 8.5, n=1600)
    ways = [-1.75 + 3.75 * i / 200 for i in range(201)]
    side = [(math.sqrt(max(0.0, 2 * y - 2 * y**3 / 3 + 4 / 3)), y) for y in ways]
    side = [(x, y) for x, y in side if y < -1] + [(0.0, -1.0)] + [(x, y) for x, y in side if y > -1]
    for s in (1, -1):
        f.poly([(S.X(s * x), S.Y(y)) for x, y in side], "active", None, 2.4, closed=False)
    for ax, pts in ((P, ((-1, 0), (0, 0), (1, 0))), (Q, ((-1, 0), (0, 0), (1, 0))), (R, ((-1, 0), (0, 0), (1, 0))), (S, ((0, 1), (0, -1)))):
        for p, q in pts:
            f.dot(ax.X(p), ax.Y(q), "ink", 4.5)
    return f


@figure("ph-gan")
def _():
    f = Fig(560, 268, "Two maps with the generator across and the discriminator upwards. Left: steps from the point (1, 0) that wind outwards. Right: with a penalty the steps wind into the middle.")
    pull = lambda t: 1 / (1 + math.exp(t))  # noqa: E731
    for x0, penalty, colour, name in ((14, 0.0, "warn", "in steps"), (300, 0.3, "done", "with a penalty")):
        ax = _Open(f, (x0, 28, 246, 226), (-2.3, 2.3), (-2.113, 2.113))
        f.rect(x0, 28, 246, 226, "muted", None, 1.2)
        f.line(ax.X(-2.3), ax.Y(0), ax.X(2.3), ax.Y(0), "muted", 1.2)
        f.line(ax.X(0), ax.Y(-2.113), ax.X(0), ax.Y(2.113), "muted", 1.2)
        x, y, way = 1.0, 0.0, [(1.0, 0.0)]
        for _ in range(62):
            g = pull(x * y)
            x, y = x - 0.4 * y * g, y + 0.4 * (x * g - penalty * y)
            way.append((x, y))
        way = [(ax.X(p), ax.Y(q)) for p, q in way ]
        f.poly(way, colour, None, 1.6, closed=False)
        for p, q in way:
            f.dot(p, q, colour, 2.4)
        f.dot(ax.X(1), ax.Y(0), "ink", 5)
        f.text(x0 + 123, 19, name, colour, 15, bold=True)
        f.text(ax.X(2.24), ax.Y(0) + 15, "θ", "ink", 14, "end")
        f.text(ax.X(0) + 6, 43, "ψ", "ink", 14, "start")
    return f


# -- 15.8 nonlinear models ---------------------------------------------------


def _fish(hold):
    """Food fish and sharks when the nets take the share hold per year of both."""
    return lambda x, y: (x * (1 - hold - 0.12 * y), y * (0.02 * x - 0.3 - hold))


def _wave(ratio, days=10.0, start=1e-4, end=240, step=0.1, contacts=None):
    """An epidemic: (day, share that can still catch it, share ill) with R0 = ratio."""
    s, i, out = 1 - start, start, [(0.0, 1 - start, start)]
    for n in range(int(end / step)):
        b = (contacts(n * step, i) if contacts else ratio) / days
        rule = lambda u, v, b=b: (-b * u * v, b * u * v - v / days)  # noqa: E731
        p = rule(s, i)
        q = rule(s + step * p[0] / 2, i + step * p[1] / 2)
        s, i = s + step * q[0], i + step * q[1]
        out.append(((n + 1) * step, s, i))
    return out


@figure("nl-market")
def _():
    f = Fig(560, 268, "Ten bars, one for each year. 1914: 12, 1915: 21, 1916: 22, 1917: 21, 1918: 36, 1919: 27, 1920: 16, 1921: 16, 1922: 15, 1923: 11 per cent. The five years from 1915 to 1919 are marked.")
    ax = _Open(f, (44, 20, 506, 204), (1913.4, 1923.6), (0, 40))
    f.rect(ax.X(1914.5), 20, ax.X(1919.5) - ax.X(1914.5), 204, "muted", "muted", 0)
    f.text(ax.X(1915.9), 40, "little fishing", "ink", 14, bold=True)
    for v in (0, 10, 20, 30, 40):
        f.line(ax.X(1913.4), ax.Y(v), ax.X(1923.6), ax.Y(v), "muted", 1)
        f.text(38, ax.Y(v) + 5, str(v), "ink", 13, "end")
    for year, v in zip(range(1914, 1924), (11.9, 21.4, 22.1, 21.2, 36.4, 27.3, 16.0, 15.9, 14.8, 10.7)):
        war = 1915 <= year <= 1919
        f.rect(ax.X(year) - 17, ax.Y(v), 34, ax.Y(0) - ax.Y(v), "warn" if war else "path", "solid-warn" if war else "solid-path", 1)
        f.text(ax.X(year), ax.Y(v) - 6, str(round(v)), "ink", 13.5, bold=True)
        f.text(ax.X(year), 242, str(year), "ink", 12.5)
    f.text(298, 262, "sharks and rays, per cent of the catch", "ink", 13)
    return f


@figure("nl-loops")
def _():
    f = Fig(560, 348, "The map with the food fish across from 0 to 110 and the sharks upwards from 0 to 17. Three closed loops around the point 35 and 5, small, middle and large. They are round when small and egg-shaped when large. Arrows run against the clock.")
    box, across, up = (56, 14, 490, 286), (0, 110), (0, 17)
    ax = _Open(f, box, across, up)
    f.line(ax.X(35), 14, ax.X(35), 300, "muted", 1.6, dash=True)
    f.line(56, ax.Y(5), 546, ax.Y(5), "muted", 1.6, dash=True)
    for top, end, colour in ((6.2, 9.75, "path"), (9, 10.05, "active"), (15, 11.09, "compare")):
        _plane(f, box, across, up, _fish(0.4), [(35, top)], end, colour, 2.6, frame=False, n=1200, far=999)
    f.line(56, 300, 546, 300, "ink", 1.6)
    f.line(56, 14, 56, 300, "ink", 1.6)
    f.dot(ax.X(35), ax.Y(5), "ink", 5)
    for v in (0, 35, 100):
        f.text(ax.X(v), 318, str(v), "ink", 13.5)
    for v in (0, 5, 10, 15):
        f.text(50, ax.Y(v) + 5, str(v), "ink", 13.5, "end")
    f.text(300, 340, "food fish", "ink", 14)
    f.text(64, 28, "sharks", "ink", 14, "start")
    f.text(ax.X(72), ax.Y(14.2), "fish fall, sharks grow", "ink", 13.5, "start")
    f.text(ax.X(78), ax.Y(1.0), "both grow", "ink", 13.5, "start")
    return f


@figure("nl-time")
def _():
    f = Fig(560, 270, "Two curves over 25 years. The food fish swing between about 12 and 60, the sharks, drawn five times as high, between about 9 and 45. The peak of the sharks comes about two years after that of the fish.")
    ax = _Open(f, (44, 16, 506, 206), (0, 25), (0, 68))
    f.line(ax.X(0), ax.Y(0), ax.X(25), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(68), "ink", 1.6)
    way = _drift(_fish(0.4), (35, 9), 25, 2000, 999)[::5]
    f.poly([(ax.X(25 * k / 400), ax.Y(x)) for k, (x, _) in enumerate(way)], "path", None, 3, closed=False)
    f.poly([(ax.X(25 * k / 400), ax.Y(5 * y)) for k, (_, y) in enumerate(way)], "warn", None, 3, closed=False)
    f.line(ax.X(0), ax.Y(35), ax.X(25), ax.Y(35), "path", 1.6, dash=True)
    f.line(ax.X(0), ax.Y(25), ax.X(25), ax.Y(25), "warn", 1.6, dash=True)
    for v in (0, 5, 10, 15, 20, 25):
        f.text(min(ax.X(v), 540), 240, str(v), "ink", 13.5)
    f.text(38, ax.Y(35) + 5, "35", "path", 13.5, "end", bold=True)
    f.text(38, ax.Y(25) + 5, "5", "warn", 13.5, "end", bold=True)
    f.text(297, 262, "years", "ink", 13.5)
    f.text(ax.X(8.0) - 34, ax.Y(62), "food fish", "path", 14.5, "end", bold=True)
    f.text(ax.X(12.2), ax.Y(46), "sharks", "warn", 14.5, "start", bold=True)
    return f


@figure("nl-shift")
def _():
    f = Fig(560, 292, "The map with food fish across and sharks upwards. The point of rest before the war is at 35 and 5, that in the war at 20 and 7.5. An arrow goes from the first to the second. Around each is one small loop.")
    box, across, up = (56, 14, 490, 232), (0, 60), (0, 11)
    ax = _Open(f, box, across, up)
    _plane(f, box, across, up, _fish(0.4), [(35, 6)], 9.73, "path", 2, heads=False, frame=False, n=900)
    _plane(f, box, across, up, _fish(0.1), [(20, 8.6)], 10.5, "warn", 2, heads=False, frame=False, n=900)
    f.line(56, 246, 546, 246, "ink", 1.6)
    f.line(56, 14, 56, 246, "ink", 1.6)
    f.line(ax.X(35), ax.Y(5), ax.X(35), 246, "path", 1.6, dash=True)
    f.line(ax.X(35), ax.Y(5), 56, ax.Y(5), "path", 1.6, dash=True)
    f.line(ax.X(20), ax.Y(7.5), ax.X(20), 246, "warn", 1.6, dash=True)
    f.line(ax.X(20), ax.Y(7.5), 56, ax.Y(7.5), "warn", 1.6, dash=True)
    _tip(f, ax.X(34), ax.Y(5.17), ax.X(21), ax.Y(7.33), "ink", 2.6, 11)
    f.dot(ax.X(35), ax.Y(5), "path", 6)
    f.dot(ax.X(20), ax.Y(7.5), "warn", 6)
    f.text(ax.X(43), ax.Y(5.6), "before the war", "path", 14.5, "start", bold=True)
    f.text(ax.X(43), ax.Y(5.6) + 18, "12.5 % sharks", "path", 14, "start")
    f.text(ax.X(27), ax.Y(8.6), "in the war", "warn", 14.5, "start", bold=True)
    f.text(ax.X(27), ax.Y(8.6) + 18, "27 % sharks", "warn", 14, "start")
    for v, c in ((20, "warn"), (35, "path")):
        f.text(ax.X(v), 264, str(v), c, 14, bold=True)
    for v, s, c in ((7.5, "7.5", "warn"), (5, "5", "path")):
        f.text(50, ax.Y(v) + 5, s, c, 14, "end", bold=True)
    f.text(300, 285, "food fish", "ink", 14)
    f.text(64, 28, "sharks", "ink", 14, "start")
    return f


@figure("nl-wave")
def _():
    f = Fig(560, 292, "Three curves over 150 days. The share that can still catch it falls from 1 to 0.11. The share of the ill rises to 0.23 at day 64 and falls again. The share of those who are safe rises to 0.89. A dashed line shows that the first curve passes 0.4 on the day of the peak.")
    ax = _Open(f, (44, 14, 506, 226), (0, 150), (0, 1.04))
    way = _wave(2.5, end=150)[::10]
    top = max(way, key=lambda p: p[2])
    f.line(ax.X(top[0]), ax.Y(0), ax.X(top[0]), ax.Y(0.4), "ink", 1.8, dash=True)
    f.line(ax.X(0), ax.Y(0.4), ax.X(top[0]), ax.Y(0.4), "ink", 1.8, dash=True)
    f.poly([(ax.X(t), ax.Y(s)) for t, s, _ in way], "path", None, 3.2, closed=False)
    f.poly([(ax.X(t), ax.Y(1 - s - i)) for t, s, i in way], "done", None, 2.6, closed=False)
    f.poly([(ax.X(t), ax.Y(i)) for t, _, i in way], "warn", None, 3.4, closed=False)
    f.line(ax.X(0), ax.Y(0), ax.X(150), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(1.04), "ink", 1.6)
    f.dot(ax.X(top[0]), ax.Y(0.4), "path", 5)
    f.dot(ax.X(top[0]), ax.Y(top[2]), "warn", 5)
    for v in (0, 50, 100, 150):
        f.text(min(ax.X(v), 538), 258, str(v), "ink", 13.5)
    for v, s in ((0, "0"), (0.4, "0.4"), (1, "1")):
        f.text(38, ax.Y(v) + 5, s, "ink", 13.5, "end")
    f.text(297, 283, "days", "ink", 13.5)
    f.text(ax.X(4), ax.Y(0.9), "can still catch it", "path", 14.5, "start", bold=True)
    f.text(ax.X(100), ax.Y(0.95), "over it and safe", "done", 14.5, "start", bold=True)
    f.text(ax.X(78), ax.Y(0.25), "ill", "warn", 14.5, "start", bold=True)
    return f


@figure("nl-last")
def _():
    f = Fig(560, 280, "R0 across from 0 to 4, the share infected in the end upwards. The curve is 0 up to R0 = 1, then rises steeply: 58 per cent at 1.5, 80 per cent at 2, 94 per cent at 3. A second, lower curve is the share that would have been enough.")
    ax = _Open(f, (48, 14, 500, 216), (0, 4), (0, 1.03))

    def share(r):
        z = 1.0
        for _ in range(400):
            z = 1 - math.exp(-r * z)
        return z

    high = [(ax.X(1 + 3 * (k / 90) ** 1.6), ax.Y(share(1 + 3 * (k / 90) ** 1.6) if k else 0)) for k in range(91)]
    low = [(ax.X(1 + k / 30), ax.Y(1 - 1 / (1 + k / 30))) for k in range(91)]
    f.poly(high + low[::-1], None, "warn", 0)
    f.poly([(ax.X(0), ax.Y(0)), *high], "warn", None, 3.4, closed=False)
    f.poly(low, "done", None, 2.8, closed=False)
    f.line(ax.X(0), ax.Y(0), ax.X(4), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(1.03), "ink", 1.6)
    for v in range(5):
        f.text(min(ax.X(v), 540), 248, str(v), "ink", 13.5)
    for v in (0, 50, 100):
        f.text(42, ax.Y(v / 100) + 5, str(v), "ink", 13.5, "end")
    f.text(298, 271, "R₀", "ink", 14)
    f.text(ax.X(1.24), ax.Y(0.80), "infected at last, %", "warn", 14.5, "end", bold=True)
    f.text(ax.X(2.1), ax.Y(0.36), "enough to stop it, %", "done", 14.5, "start", bold=True)
    return f


@figure("nl-school")
def _():
    f = Fig(560, 287, "Dots for 14 days: 3, 8, 26, 76, 225, 298, 258, 233, 189, 128, 68, 29, 14 and 4 boys in bed. A smooth curve rises to 288 on day 6 and falls more slowly than the dots at the end.")
    ax = _Open(f, (50, 14, 498, 222), (0, 13.4), (0, 320))
    s, i, way, h = 760.0, 3.0, [(0.0, 3.0)], 0.01
    for n in range(1300):
        p = 1.48 * s * i / 763
        sm, im = s - h * p / 2, i + h * (p - 0.4 * i) / 2
        p = 1.48 * sm * im / 763
        s, i = s - h * p, i + h * (p - 0.4 * im)
        way.append(((n + 1) * h, i))
    f.poly([(ax.X(t), ax.Y(v)) for t, v in way[::10]], "path", None, 3.2, closed=False)
    for day, v in enumerate((3, 8, 26, 76, 225, 298, 258, 233, 189, 128, 68, 29, 14, 4)):
        f.dot(ax.X(day), ax.Y(v), "warn", 5.5)
    f.line(ax.X(0), ax.Y(0), ax.X(13.4), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(320), "ink", 1.6)
    for v in range(0, 14, 2):
        f.text(ax.X(v), 254, str(v), "ink", 13.5)
    for v in (0, 100, 200, 300):
        f.text(44, ax.Y(v) + 5, str(v), "ink", 13.5, "end")
    f.text(298, 276, "day", "ink", 13.5)
    f.text(ax.X(0.3), ax.Y(285), "boys in bed", "warn", 14.5, "start", bold=True)
    f.text(ax.X(9.4), ax.Y(180), "the law", "path", 14.5, "start", bold=True)
    return f


@figure("nl-three")
def _():
    f = Fig(560, 280, "Three curves of the share of ill people over 300 days. Without any measure: a high peak of 23 per cent at day 64. Closed for eight weeks from day 31: almost nothing until day 90, then a peak of 22 per cent at day 141. With 39 per cent fewer contacts: a low flat hill of 7 per cent around day 154.")
    ax = _Open(f, (48, 14, 500, 216), (0, 300), (0, 0.25))
    begun = []

    def council(day, ill):
        if ill >= 0.01 and not begun:
            begun.append(day)
        return 0.5 if begun and day < begun[0] + 56 else 2.5

    f.rect(ax.X(30.9), 14, ax.X(86.9) - ax.X(30.9), 216, "muted", "muted", 0)
    for way, colour, width in ((_wave(2.5, end=300), "warn", 2.8), (_wave(2.5, end=300, contacts=council), "path", 2.8), (_wave(1.527, end=300), "done", 3.2)):
        f.poly([(ax.X(t), ax.Y(i)) for t, _, i in way[::15]], colour, None, width, closed=False)
    f.line(ax.X(0), ax.Y(0), ax.X(300), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(0.25), "ink", 1.6)
    for v in (0, 100, 200, 300):
        f.text(min(ax.X(v), 536), 248, str(v), "ink", 13.5)
    for v in (0, 10, 20):
        f.text(42, ax.Y(v / 100) + 5, str(v), "ink", 13.5, "end")
    f.text(298, 271, "days", "ink", 13.5)
    f.text(56, 28, "% ill", "ink", 13.5, "start")
    f.text(ax.X(77), ax.Y(0.205), "nothing done", "warn", 14, "start", bold=True)
    f.text(ax.X(157), ax.Y(0.185), "closed, then opened", "path", 14, "start", bold=True)
    f.text(ax.X(190), ax.Y(0.075), "39 % fewer contacts", "done", 14, "start", bold=True)
    f.text(ax.X(32.5), ax.Y(0.235), "closed", "ink", 13, "start")
    return f


@figure("nl-gossip")
def _():
    f = Fig(560, 300, "Calls per computer across from 0 to 7, the share left out upwards on a logarithmic scale from 0.001 to 1. Ten dots lie on or very near a straight falling line.")
    ax = _Open(f, (62, 14, 486, 236), (-0.25, 7), (-3, 0.05))
    for v in range(-3, 1):
        f.line(62, ax.Y(v), ax.X(7), ax.Y(v), "muted", 1)
        f.text(56, ax.Y(v) + 5, ("0.001", "0.01", "0.1", "1")[v + 3], "ink", 13.5, "end")
    f.line(ax.X(0), ax.Y(0), ax.X(6.9), ax.Y(-6.9 / math.log(10)), "path", 2.8)
    for s, m in ((0.18, 1.7), (0.037, 3.3), (0.011, 4.5), (0.0036, 5.6), (0.0012, 6.7)):
        f.dot(ax.X(m), ax.Y(math.log10(s)), "active", 6)
    for s, m in ((0.96, 0.04), (0.20, 1.6), (0.060, 2.8), (0.021, 3.9), (0.008, 4.9)):
        f.hollow(ax.X(m), ax.Y(math.log10(s)), "warn", 8)
    f.line(62, ax.Y(-3), ax.X(7), ax.Y(-3), "ink", 1.6)
    for v in range(8):
        f.text(min(ax.X(v), 542), 268, str(v), "ink", 13.5)
    f.text(305, 291, "calls per computer", "ink", 13.5)
    f.text(ax.X(3.2), ax.Y(-0.35), "share left out", "ink", 13.5, "start")
    f.dot(ax.X(4.4), ax.Y(-0.75), "active", 6)
    f.text(ax.X(4.4) + 14, ax.Y(-0.75) + 5, "counter", "active", 14, "start", bold=True)
    f.hollow(ax.X(4.4), ax.Y(-1.05), "warn", 8)
    f.text(ax.X(4.4) + 14, ax.Y(-1.05) + 5, "coin", "warn", 14, "start", bold=True)
    return f


# -- 15.9 solving by steps ---------------------------------------------------


def _steps(rule, t, y, h, n, how="euler"):
    """n steps of a walk for y' = rule(t, y): a list of (t, y)."""
    out = [(t, y)]
    for _ in range(n):
        if how == "euler":
            y += h * rule(t, y)
        elif how == "midpoint":
            y += h * rule(t + h / 2, y + h / 2 * rule(t, y))
        else:
            a = rule(t, y)
            b = rule(t + h / 2, y + h / 2 * a)
            c = rule(t + h / 2, y + h / 2 * b)
            y += h / 6 * (a + 2 * b + 2 * c + rule(t + h, y + h * c))
        t += h
        out.append((t, y))
    return out


def _square(f, x, y, colour, r=5):
    f.rect(x - r, y - r, 2 * r, 2 * r, colour, "solid-" + colour, 1)


def _falling(t, r):
    return -8.9 / math.sqrt(max(r, 1e-9))


@figure("ss-comet")
def _():
    f = Fig(560, 210, "A very long and narrow ellipse. The Sun sits close to its left end, inside four circles, which are cut off at the edges. About thirty dots lie on the ellipse, close together near the Sun and far apart at the other end.")
    scale, sx, sy = 13.4, 62, 112
    a, e = 17.83, 0.967
    b = a * math.sqrt(1 - e * e)
    for r, name in ((1, ""), (5.2, "Jupiter"), (9.55, "Saturn"), (19.2, "Uranus")):
        full = []
        for k in range(361):
            x, y = sx + scale * r * math.cos(math.radians(k)), sy + scale * r * math.sin(math.radians(k))
            full.append((x, y) if 4 < x < 556 and 8 < y < 206 else None)
        piece = []
        for q in full + [None]:
            if q is None:
                if len(piece) > 1:
                    f.poly(piece, "muted", None, 1.6)
                piece = []
            else:
                piece.append(q)
        if name:
            f.text(*{"Jupiter": (70, 34), "Saturn": (146, 20), "Uranus": (308, 22)}[name], name, "ink", 12.5, "start")
    f.poly([(sx + scale * (a * e - a * math.cos(u)), sy - scale * b * math.sin(u)) for u in [math.pi * k / 120 for k in range(241)]], "path", None, 2.6)

    def kepler(m):
        u = m if m < 2.9 else math.pi
        for _ in range(60):
            u -= (u - e * math.sin(u) - m) / (1 - e * math.cos(u))
        return u

    period = a**1.5
    for way in (1, -1):
        m = 0.0
        for _ in range(60):
            u = kepler(m)
            f.dot(sx + scale * (a * e - a * math.cos(u)), sy - way * scale * b * math.sin(u), "compare", 3.6)
            r = a * (1 - e * math.cos(u))
            m += 0.33 * r**1.5 / (2 * math.pi) / period * 2 * math.pi
            if m > math.pi:
                break
    f.dot(sx, sy, "active", 7)
    f.text(sx - 14, sy + 5, "Sun", "ink", 13, "end")
    return f


@figure("ss-first")
def _():
    f = Fig(560, 306, "Time from 0 to 3 years across, distance from the Sun from minus 4 to 9 upwards. A curve starts at 9, bends down more and more steeply and reaches 0 at 2.02. A chain of three straight pieces starts at 9 as well, lies above the curve at 6.03 and 2.41 and ends at minus 3.3.")
    ax = _Open(f, (52, 16, 488, 278), (0, 3.15), (-4.2, 9.6))
    f.line(52, ax.Y(0), 540, ax.Y(0), "ink", 1.6)
    f.line(52, 16, 52, 294, "ink", 1.6)
    for v in (0, 3, 6, 9):
        f.text(46, ax.Y(v) + 5, str(v), "ink", 13.5, "end")
    for v in (1, 2, 3):
        f.line(ax.X(v), ax.Y(0) - 4, ax.X(v), ax.Y(0) + 4, "ink", 1.6)
        f.text(ax.X(v) - (14 if v == 2 else 0), ax.Y(0) + 21, str(v), "ink", 13.5)
    f.poly([(ax.X(t), ax.Y(max(27 - 13.35 * t, 0) ** (2 / 3))) for t in [2.02247 * k / 300 for k in range(301)]], "path", None, 3.2)
    walk = [(0, 9), (1, 6.0333), (2, 2.41), (3, -3.323)]
    f.poly([(ax.X(t), ax.Y(y)) for t, y in walk], "compare", None, 2.4)
    for t, y in walk:
        _square(f, ax.X(t), ax.Y(y), "compare")
    f.text(ax.X(1) + 12, ax.Y(6.03) - 6, "6.03", "ink", 14, "start")
    f.text(ax.X(2) + 12, ax.Y(2.41) - 4, "2.41", "ink", 14, "start")
    f.text(ax.X(3) - 12, ax.Y(-3.32) + 8, "behind the Sun", "ink", 14, "end")
    f.text(ax.X(0.62), ax.Y(5.2), "the truth", "ink", 14, "end")
    f.text(536, ax.Y(0) - 10, "years", "ink", 14, "end")
    f.text(180, 32, "distance from the Sun", "ink", 14, "start")
    return f


@figure("ss-middle")
def _():
    f = Fig(560, 330, "One year, from the distance 6.03. The true curve bends down to 1.29. A dashed line with the first rate leads to the middle at 4.22 and on to 2.41. A short piece in the middle is steeper. A straight line from the start, parallel to it, ends at 1.70, much closer to the curve.")
    ax = _Open(f, (56, 18, 440, 270), (0, 1), (0.8, 6.4))
    f.line(56, 288, 520, 288, "ink", 1.6)
    f.line(56, 18, 56, 288, "ink", 1.6)
    for v in (2, 4, 6):
        f.text(50, ax.Y(v) + 5, str(v), "ink", 13.5, "end")
    for v, s in ((0.5, "half a year"), (1, "a year")):
        f.line(ax.X(v), 284, ax.X(v), 292, "ink", 1.6)
        f.text(ax.X(v), 310, s, "ink", 13.5)
    f.poly([(ax.X(t), ax.Y((14.819 - 13.35 * t) ** (2 / 3))) for t in [k / 100 for k in range(101)]], "path", None, 3.4)
    f.line(ax.X(0), ax.Y(6.033), ax.X(1), ax.Y(2.41), "compare", 2, dash=True)
    f.line(ax.X(0), ax.Y(6.033), ax.X(1), ax.Y(1.702), "done", 2.8)
    f.line(ax.X(0.38), ax.Y(4.222 + 0.12 * 4.332), ax.X(0.62), ax.Y(4.222 - 0.12 * 4.332), "active", 4)
    f.dot(ax.X(0.5), ax.Y(4.222), "active", 6)
    f.dot(ax.X(0), ax.Y(6.033), "ink", 5)
    f.dot(ax.X(1), ax.Y(1.702), "done", 6)
    f.dot(ax.X(1), ax.Y(1.29), "path", 5)
    _square(f, ax.X(1), ax.Y(2.41), "compare")
    f.text(ax.X(0.52), ax.Y(4.4), "ask here", "ink", 14.5, "start", bold=True)
    f.text(ax.X(1) + 11, ax.Y(2.41) + 5, "2.41", "ink", 14, "start")
    f.text(ax.X(1) + 11, ax.Y(1.702) + 2, "1.70", "ink", 14, "start")
    f.text(ax.X(1) + 11, ax.Y(1.29) + 9, "1.29", "ink", 14, "start")
    f.text(ax.X(0.66), ax.Y(2.7), "the truth", "ink", 14, "end")
    return f


@figure("ss-order")
def _():
    f = Fig(560, 340, "Two logarithmic scales. Across: number of questions from 1 to 100. Upwards: the miss from a hundred millionth to 1. Three nearly straight chains of points: Euler falls slowly, the midpoint method twice as steeply, Runge-Kutta four times as steeply. All start at the upper left.")
    ax = _Open(f, (62, 16, 420, 272), (0, 2.1), (-8, 0))
    for k in range(-8, 1, 2):
        f.line(62, ax.Y(k), 482, ax.Y(k), "muted", 1)
        f.text(56, ax.Y(k) + 5, {0: "1", -2: "0.01", -4: "10⁻⁴", -6: "10⁻⁶", -8: "10⁻⁸"}[k], "ink", 13, "end")
    for v in (1, 10, 100):
        f.line(ax.X(math.log10(v)), 16, ax.X(math.log10(v)), 288, "muted", 1)
        f.text(ax.X(math.log10(v)), 306, str(v), "ink", 13)
    f.text(272, 330, "questions", "ink", 14)
    f.text(74, 278, "miss", "ink", 14, "start")
    truth = 13.65 ** (2 / 3)
    for how, asks, colour, name, dy in (("euler", 1, "compare", "Euler", 0), ("midpoint", 2, "path", "midpoint", 0), ("rk", 4, "done", "Runge-Kutta", 0)):
        pts = []
        for n in (1, 2, 4, 8, 16, 32, 64):
            if n * asks > 126 or (how == "rk" and n > 16):
                continue
            miss = abs(_steps(_falling, 0, 9, 1 / n, n, how)[-1][1] - truth)
            pts.append((ax.X(math.log10(n * asks)), ax.Y(math.log10(miss))))
        f.poly(pts, colour, None, 2.6)
        for x, y in pts:
            f.dot(x, y, colour, 4.6)
        f.text(pts[-1][0] + 10, pts[-1][1] + 1 + dy, name, "ink", 14, "start", bold=True)
    return f


@figure("ss-growth")
def _():
    f = Fig(560, 338, "Across: step times rate from minus 4 to 1. Upwards: the factor from minus 2.5 to 3. A grey band between minus 1 and 1. The straight line of Euler leaves the band downwards at minus 2. The parabola of the midpoint method leaves it upwards at minus 2, the curve of Runge-Kutta at minus 2.79. The true curve stays in the band and comes close to 0. The curve of backward Euler also stays in it.")
    ax = _Open(f, (44, 14, 500, 284), (-4, 1), (-2.4, 3))
    f.rect(44, ax.Y(1), 500, ax.Y(-1) - ax.Y(1), "muted", "muted", 0)
    f.line(44, ax.Y(0), 544, ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), 14, ax.X(0), 298, "ink", 1.6)
    for v in (-2, -1, 1, 2, 3):
        f.text(ax.X(0) + 8, ax.Y(v) + 5, str(v).replace("-", "−"), "ink", 13, "start")
    for v in (-4, -3, -2, -1):
        f.line(ax.X(v), ax.Y(0) - 4, ax.X(v), ax.Y(0) + 4, "ink", 1.6)
        f.text(ax.X(v), ax.Y(0) + 19, str(v).replace("-", "−"), "ink", 13)
    _curve(ax, lambda z: 1 + z, -3.38, 0.98, "compare", 2.8, 60)
    _curve(ax, lambda z: 1 + z + z * z / 2, -3.02, 0.98, "active", 2.8, 120)
    _curve(ax, lambda z: 1 + z + z * z / 2 + z**3 / 6 + z**4 / 24, -3.4, 0.98, "done", 2.8, 120)
    _curve(ax, lambda z: 1 / (1 - z), -4, 0.62, "new", 2.8, 120)
    _curve(ax, math.exp, -4, 0.98, "path", 3.4, 120)
    f.text(ax.X(-2.55), ax.Y(-2.0), "Euler", "ink", 14, "start", bold=True)
    f.text(ax.X(-2.84), ax.Y(2.3), "midpoint", "ink", 14, "start", bold=True)
    f.text(50, ax.Y(2.58), "Runge-Kutta", "ink", 14, "start", bold=True)
    f.text(ax.X(-3.95), ax.Y(0.34), "at the end", "ink", 14, "start", bold=True)
    f.text(ax.X(-1.36), ax.Y(-0.72), "the truth", "ink", 14, "start", bold=True)
    f.line(ax.X(-1.1), ax.Y(-0.46), ax.X(-1.5), ax.Y(0.2), "ink", 1.2)
    f.text(294, 328, "step times rate", "ink", 14)
    return f


@figure("ss-round")
def _():
    f = Fig(560, 246, "The Sun and a thin circle around it. One chain of dots starts at the right on the circle, goes round against the clock and stays near the circle, a little squeezed. The other chain leads outwards in a wide spiral and ends far away at the left.")
    scale, cx, cy = 62, 350, 148
    f.poly([(cx + scale * math.cos(math.radians(k)), cy - scale * math.sin(math.radians(k))) for k in range(0, 361, 4)], "muted", None, 1.6)
    for first, colour in ((False, "compare"), (True, "done")):
        x, y, u, v = 1.0, 0.0, 0.0, 1.0
        pts = [(cx + scale * x, cy - scale * y)]
        for _ in range(13):
            pull = math.hypot(x, y) ** 3
            a, b = -x / pull, -y / pull
            if first:
                u, v = u + a / 2, v + b / 2
                x, y = x + u / 2, y + v / 2
            else:
                x, y = x + u / 2, y + v / 2
                u, v = u + a / 2, v + b / 2
            pts.append((cx + scale * x, cy - scale * y))
        f.poly(pts, colour, None, 2.2)
        for p in pts:
            if first:
                f.dot(*p, colour, 4.6)
            else:
                _square(f, *p, colour, 4.4)
    f.dot(cx, cy, "active", 8)
    f.text(200, 60, "Euler", "ink", 14.5, "middle", bold=True)
    f.text(cx + 74, cy + 66, "new speed first", "ink", 14.5, "start", bold=True)
    return f


@figure("ss-ice")
def _():
    f = Fig(560, 318, "Days from 0 to 3 across, thickness of the ice from 0 to 12 centimetres upwards. A dashed line at 10. The true curve starts at 4 and flattens at 9. Squares joined by straight pieces go through 7.8 and 9.8 to 10.8, above the dashed line. Two dots of the midpoint method at 7.6 and 8.8 lie close to the curve.")
    ax = _Open(f, (52, 16, 470, 256), (0, 3.2), (0, 12))
    _frame(f, ax, 3.2, 12, (0, 1, 2, 3), (0, 4, 8, 12))
    f.line(52, ax.Y(10), 522, ax.Y(10), "warn", 2, dash=True)
    f.text(64, ax.Y(10) - 8, "10 cm: safe", "ink", 14, "start", bold=True)
    ice = lambda t, x: 6 * (10 - 3 * t) / (x + 11) - 0.2  # noqa: E731
    f.poly([(ax.X(t), ax.Y(x)) for t, x in _steps(ice, 0, 4, 0.02, 150, "rk")], "path", None, 3.4)
    day = _steps(ice, 0, 4, 1, 3)
    f.poly([(ax.X(t), ax.Y(x)) for t, x in day], "compare", None, 2)
    for t, x in day[1:]:
        _square(f, ax.X(t), ax.Y(x), "compare")
    for t, x in _steps(ice, 0, 4, 1.5, 2, "midpoint")[1:]:
        f.dot(ax.X(t), ax.Y(x), "done", 6)
    f.dot(ax.X(0), ax.Y(4), "ink", 5)
    f.text(ax.X(1.9), ax.Y(10.7), "Euler", "ink", 14, "end")
    f.text(ax.X(1.62), ax.Y(6.5), "midpoint", "ink", 14, "start")
    f.text(300, 308, "days", "ink", 14)
    return f


@figure("ss-bulb")
def _():
    f = Fig(560, 318, "Time from 0 to 0.1 seconds across, temperature from 0 to 1.2 upwards. The true curve starts at 0.1, rises steeply at first and flattens towards 1. Squares jump to 1.1 at once and then sink to 1. Dots lie on the true curve or just above it.")
    ax = _Open(f, (52, 16, 480, 256), (0, 0.105), (0, 1.2))
    _frame(f, ax, 0.105, 1.2, (0, 0.05, 0.1), (0, 0.5, 1))
    f.line(52, ax.Y(1), 532, ax.Y(1), "muted", 1.6, dash=True)
    true = _steps(lambda t, w: 20 * (1 - w**2.5), 0, 0.01, 0.0005, 200, "rk")
    f.poly([(ax.X(t), ax.Y(math.sqrt(w))) for t, w in true], "path", None, 3.4)
    wild = _steps(lambda t, u: 10 * (1 / u - u**4), 0, 0.1, 0.01, 10)
    f.poly([(ax.X(t), ax.Y(u)) for t, u in wild], "compare", None, 2)
    for t, u in wild[1:]:
        _square(f, ax.X(t), ax.Y(u), "compare")
    for t, w in _steps(lambda t, w: 20 * (1 - w**2.5), 0, 0.01, 0.01, 5)[1:]:
        f.dot(ax.X(t), ax.Y(math.sqrt(w)), "done", 5.5)
    f.text(ax.X(0.015), ax.Y(1.12), "steps in u", "ink", 14, "start")
    f.text(ax.X(0.033), ax.Y(0.66), "steps in w = u²", "ink", 14, "start")
    f.text(300, 308, "seconds", "ink", 14)
    return f


@figure("ss-pane")
def _():
    f = Fig(560, 300, "Time from 0 to 48 minutes across, temperature from minus 120 to 160 upwards. One chain of squares swings from side to side of 20 degrees, farther each time, up to 148. The other chain stays at 20.")
    ax = _Open(f, (56, 16, 480, 238), (0, 50), (-130, 165))
    for v in (-100, 0, 100):
        f.line(56, ax.Y(v), 536, ax.Y(v), "muted", 1)
        f.text(50, ax.Y(v) + 5, str(v).replace("-", "−"), "ink", 13, "end")
    f.line(56, 16, 56, 254, "ink", 1.6)
    for v in (0, 12, 24, 36, 48):
        f.text(ax.X(v), 274, str(v), "ink", 13)
    calm = [(6 * k, 20 + 0.5 * 0.25**k) for k in range(9)]
    wild = [(6 * k, 20 + 0.5 * (-2.0) ** k) for k in range(9)]
    f.poly([(ax.X(t), ax.Y(y)) for t, y in wild], "compare", None, 2.2)
    for t, y in wild:
        _square(f, ax.X(t), ax.Y(y), "compare")
    f.poly([(ax.X(t), ax.Y(y)) for t, y in calm], "done", None, 2.6)
    for t, y in calm:
        f.dot(ax.X(t), ax.Y(y), "done", 4.6)
    f.text(ax.X(2), ax.Y(20) + 24, "rate at the end: calm", "ink", 14, "start")
    f.text(ax.X(45), ax.Y(140), "Euler", "ink", 14, "end")
    f.text(62, 30, "°C", "ink", 14, "start")
    f.text(296, 294, "minutes", "ink", 14)
    return f


def _picture(q, y):
    """dy/dq for pictures that are exactly 1 or -1: the noise that is guessed."""
    return (y - math.tanh(y / (q * q))) / q


@figure("ss-clock")
def _():
    f = Fig(560, 300, "Two drawings with six paths each that end at 1 or at minus 1. Left, with the time across from 1 to 0, the paths bend, most of all near the end. Right, with the noise per picture across from 3 to 0, the paths are nearly straight and fan in towards 1 and minus 1.")
    left = _Open(f, (40, 18, 226, 226), (1, 0), (-2.4, 2.4))
    right = _Open(f, (322, 18, 226, 226), (3, 0), (-6.4, 6.4))
    for ax, x, name in ((left, 40, "time"), (right, 322, "noise per picture, q")):
        f.line(x, ax.Y(0), x + 226, ax.Y(0), "muted", 1.4)
        f.line(x, 18, x, 244, "ink", 1.6)
        f.line(x, 244, x + 226, 244, "ink", 1.6)
        f.text(x + 113, 288, name, "ink", 14)
    for v in (1, 0.5, 0):
        f.text(left.X(v), 263, str(v), "ink", 13)
    for v in (3, 2, 1, 0):
        f.text(right.X(v), 263, str(v), "ink", 13)
    for v in (-2, 0, 2):
        f.text(34, left.Y(v) + 5, str(v).replace("-", "−"), "ink", 13, "end")
    for v in (-5, 0, 5):
        f.text(316, right.Y(v) + 5, str(v).replace("-", "−"), "ink", 13, "end")
    share = lambda t: math.exp(-4.975 * t * t - 0.05 * t)  # noqa: E731
    noise = lambda t: math.sqrt(1 - share(t) ** 2)  # noqa: E731
    for y0, colour in ((5.6, "path"), (3.2, "path"), (0.9, "path"), (-0.5, "compare"), (-2.6, "compare"), (-4.9, "compare")):
        down = [(3.0, y0)]
        q, y = 3.0, y0
        for _ in range(1500):
            y -= 0.002 * _picture(q - 0.001, y - 0.001 * _picture(q, y))
            q -= 0.002
            if q < 0.004:
                break
            down.append((q, y))
        up = [(3.0, y0)]
        q, y = 3.0, y0
        for _ in range(4000):
            h = 0.002 * q
            y += h * _picture(q + h / 2, y + h / 2 * _picture(q, y))
            q += h
            if q > 150:
                break
            up.append((q, y))
        f.poly([(right.X(a), right.Y(b)) for a, b in down[::6] + [(0, 1 if y0 > 0 else -1)]], colour, None, 2.4)
        pts = []
        for a, b in list(reversed(up[::8])) + down[::6]:
            s = 1 / math.sqrt(1 + a * a)
            t = (-0.05 + math.sqrt(0.0025 - 4 * 4.975 * math.log(s))) / (2 * 4.975)
            pts.append((left.X(min(t, 1)), left.Y(s * b)))
        pts.append((left.X(0), left.Y(1 if y0 > 0 else -1)))
        f.poly(pts, colour, None, 2.4)
    return f


# -- 15.10 partial differential equations --------------------------------------


def _missing(x, clocks, terms=80):
    """Share still missing at the place x (0 to 1) after so many clocks of the slowest shape, if 1 was missing everywhere."""
    if clocks <= 0 and terms > 40:
        return 1.0 if 0 < x < 1 else 0.0
    return sum(4 / (math.pi * n) * math.sin(n * math.pi * x) * math.exp(-n * n * clocks) for n in range(1, 2 * terms, 2))


def _along(fn, a=0.0, b=1.0, n=120):
    return [(a + (b - a) * k / n, fn(a + (b - a) * k / n)) for k in range(n + 1)]


@figure("he-profile")
def _():
    f = Fig(560, 300, "Five curves of temperature across a roast of 6 centimetres. Both ends stand at 80 degrees. The curve for 0 minutes is flat at 10, the later ones sag less and less, and after 65 minutes the middle reaches 60.")
    ax = _Open(f, (56, 20, 420, 228), (0, 6), (0, 90))
    _frame(f, ax, 6, 90, (0, 1, 2, 3, 4, 5, 6), (10, 40, 60, 80))
    f.text(ax.X(3), 291, "centimetres from the left face", "ink", 13, "middle")
    f.text(ax.X(0) - 8, ax.Y(90) + 2, "°C", "ink", 13, "end")
    f.line(ax.X(0), ax.Y(60), ax.X(6), ax.Y(60), "muted", 1.4, dash=True)
    for minutes, colour, width in ((0, "muted", 3), (10, "compare", 2.6), (30, "compare", 2.6), (65.4, "active", 3.2), (130, "done", 2.6)):
        points = [(x, 80 - 70 * _missing(x / 6, minutes / 43.77)) for x, _y in _along(lambda x: 0, 0, 6)]
        if minutes == 0:
            points = [(0, 80), (0.001, 10), (5.999, 10), (6, 80)]
        _path(f, ax, points, colour, width)
    for name, y in (("130 min", 76.5), ("65 min", 61), ("30 min", 36), ("10 min", 15.5), ("0 min", 5)):
        f.text(ax.X(3), ax.Y(y) + (-7 if name != "0 min" else 7), name, "ink", 12.5, "middle", bold=name == "65 min")
    return f


@figure("he-slice")
def _():
    f = Fig(560, 236, "Three slices side by side with the temperatures 60, 40 and 34. An arrow goes from the first into the second, a smaller one from the second into the third. A dashed line at 47 marks the mean of the outer two, above the 40 of the middle one.")
    base, high = 200, 2.6
    for k, (t, name, colour) in enumerate(((60, "A = 60", "compare"), (40, "T = 40", "active"), (34, "B = 34", "compare"))):
        x = 90 + 130 * k
        f.rect(x, base - high * t, 118, high * t, colour, colour, 2)
        f.text(x + 59, base + 20, name, "ink", 14, "middle", bold=k == 1)
    f.line(212, base - high * 47, 480, base - high * 47, "ink", 1.8, dash=True)
    f.text(488, base - high * 47 + 5, "mean 47", "ink", 13, "start")
    _tip(f, 178, 132, 262, 132, "path", 6, 15)
    _tip(f, 328, 160, 372, 160, "path", 3.2, 10)
    f.text(160, 137, "20 r", "ink", 13.5, "middle")
    f.text(310, 165, "6 r", "ink", 13.5, "middle")
    return f


@figure("he-two")
def _():
    f = Fig(560, 226, "Two bars, the second twice as wide as the first, each cut into six slices with the same temperatures 80, 54, 41, 28, 41, 54, 80 written at the cuts. Under the first stands 24 minutes, under the second 96 minutes.")
    values = (80, 54, 41, 28, 41, 54, 80)
    for x0, y0, wide, name, when in ((120, 22, 26, "6 cm", "after 24 min"), (120, 128, 52, "12 cm", "after 96 min")):
        for k in range(6):
            f.rect(x0 + k * wide, y0, wide, 44, "compare", "compare", 1.6)
        for k, v in enumerate(values):
            f.dot(x0 + k * wide, y0 + 22, "active", 4)
            f.text(x0 + k * wide, y0 + 62, str(v), "ink", 12.5, "middle")
        f.text(x0 - 22, y0 + 27, name, "ink", 14, "end", bold=True)
        f.text(x0 + 6 * wide + 18, y0 + 27, when, "ink", 14, "start")
    return f


@figure("he-bend")
def _():
    f = Fig(560, 270, "A curve with a round hill on the left, a long straight slope in the middle and a round valley on the right. Arrows point down at the hill and up in the valley. On the straight slope there are dots without arrows.")
    ax = _Open(f, (40, 20, 480, 210), (0, 10), (0, 86))

    def slope(x):
        """The slope falls from +s to -s over the hill, stays, then rises again over the valley."""
        s, soft = 13.0, 0.75
        return -s * (math.tanh((x - 2.4) / soft) - math.tanh((x - 7.6) / soft) - 1.0)

    points, y, n = [], 34.0, 500
    for k in range(n + 1):
        x = 10 * k / n
        points.append((x, y))
        y += slope(x + 5 / n) * 10 / n
    f.line(ax.X(0), ax.Y(0), ax.X(10), ax.Y(0), "ink", 2)
    f.text(ax.X(10), ax.Y(0) + 20, "place", "ink", 13, "end")
    _path(f, ax, points, "path", 3.4)
    for x in (1.5, 1.95, 2.4, 2.85, 3.3, 6.7, 7.15, 7.6, 8.05, 8.5):
        k = round(x * n / 10)
        bend = (slope(x + 0.02) - slope(x - 0.02)) / 0.04
        px, py = ax.X(x), ax.Y(points[k][1])
        if abs(bend) > 1.5:
            _tip(f, px, py, px, py - 3.0 * bend, "active", 2.6, 8)
    for x in (4.3, 5.0, 5.7):
        f.dot(ax.X(x), ax.Y(points[round(x * n / 10)][1]), "ink", 4.5)
    f.text(ax.X(5.25), ax.Y(points[250][1]) - 12, "steep, but it stays", "ink", 13, "start")
    return f


@figure("he-shapes")
def _():
    f = Fig(560, 214, "Three small panels with one, three and five half waves. In each a pale curve shows the start and a strong one the shape 5 minutes later: nearly as high in the first, about a third in the second, almost flat in the third.")
    for k, (n, left) in enumerate(((1, 0.892), (3, 0.358), (5, 0.0575))):
        ax = _Open(f, (24 + 182 * k, 26, 150, 140), (0, 1), (-1.1, 1.1))
        f.line(ax.X(0), ax.Y(0), ax.X(1), ax.Y(0), "muted", 1.4)
        _curve(ax, lambda x, n=n: math.sin(n * math.pi * x), 0, 1, "compare", 2.4, 90)
        _curve(ax, lambda x, n=n, left=left: left * math.sin(n * math.pi * x), 0, 1, "active", 3.4, 90)
        f.text(ax.X(0.5), 192, f"n = {n}: {('89', '36', '6')[k]} % left", "ink", 13.5, "middle")
    return f


@figure("he-sum")
def _():
    f = Fig(560, 262, "Two panels. On the left a flat line at 70 and three sums: one hump that rises to 89, a curve with three humps, and a curve with fifteen shapes that hugs the flat line. On the right the three sums after 20 minutes lie almost on one another.")
    for k, (clocks, name) in enumerate(((0.0, "at the start"), (20 / 43.77, "after 20 minutes"))):
        ax = _Open(f, (46 + 270 * k, 22, 222, 186), (0, 6), (0, 96))
        _frame(f, ax, 6, 96, (0, 3, 6), (0, 70))
        f.text(ax.X(3), 250, name, "ink", 13.5, "middle")
        for terms, colour, width in ((1, "compare", 2.8), (3, "path", 2.4), (15, "active", 2.4)):
            _curve(ax, lambda x, terms=terms, clocks=clocks: 70 * _missing(x / 6, clocks, terms), 0, 6, colour, width, 240)
        if k == 0:
            f.line(ax.X(0), ax.Y(70), ax.X(6), ax.Y(70), "ink", 1.4, dash=True)
            f.text(ax.X(3), ax.Y(89) - 6, "1", "ink", 13, "middle", bold=True)
            f.text(ax.X(1.62), ax.Y(53) + 8, "3", "ink", 13, "middle", bold=True)
    return f


def _hump(x):
    return math.exp(-((x - 5) ** 2) / (2 * 0.45**2))


@figure("he-hump")
def _():
    f = Fig(560, 330, "Two columns of three small panels, one above the other. On the left a narrow hump gets lower and broader. On the right the same hump splits into two humps of half the height that move apart and keep their width.")
    for col, name in enumerate(("heat", "wave")):
        f.text(150 + 270 * col, 18, name, "ink", 14, "middle", bold=True)
        for row, step in enumerate((0, 1, 2)):
            ax = _Open(f, (30 + 270 * col, 30 + 98 * row, 240, 80), (0, 10), (0, 1.08))
            f.line(ax.X(0), ax.Y(0), ax.X(10), ax.Y(0), "muted", 1.5)
            if row:
                _curve(ax, _hump, 0, 10, "muted", 1.5, 200)
            if col == 0:
                var = 0.45**2 + 0.75 * step
                _curve(ax, lambda x, var=var: 0.45 / math.sqrt(var) * math.exp(-((x - 5) ** 2) / (2 * var)), 0, 10, "active", 3.2, 200)
            else:
                _curve(ax, lambda x, s=1.7 * step: (_hump(x - s) + _hump(x + s)) / 2, 0, 10, "path", 3.2, 240)
    return f


@figure("he-pluck")
def _():
    f = Fig(560, 250, "Two rows. On the left the string as a triangle, with its corner in the middle above and at one fifth below. On the right five bars each: above, only the first, third and fifth are there. Below, the first four are there and the fifth is missing.")
    for row, p in enumerate((0.5, 0.2)):
        top = 20 + 118 * row
        ax = _Open(f, (24, top, 230, 76), (0, 1), (0, 1.1))
        f.poly([(ax.X(0), ax.Y(0)), (ax.X(p), ax.Y(1)), (ax.X(1), ax.Y(0))], "path", None, 3.2)
        f.line(ax.X(0), ax.Y(0), ax.X(1), ax.Y(0), "muted", 1.5)
        for x in (0, 1):
            f.dot(ax.X(x), ax.Y(0), "ink", 4.5)
        f.text(ax.X(p) + 16, ax.Y(1) + 1, "the middle" if row == 0 else "one fifth", "ink", 13, "start")
        base = top + 76
        f.line(300, base, 540, base, "ink", 1.8)
        for n in range(1, 6):
            size = abs(math.sin(n * math.pi * p)) / n**2 / math.sin(math.pi * p)
            x = 312 + 45 * (n - 1)
            if size > 1e-9:
                f.rect(x, base - 72 * size, 28, 72 * size, "active", "active", 2)
            f.text(x + 14, base + 17, str(n), "ink", 13, "middle")
    return f


@figure("he-floor")
def _():
    f = Fig(292, 232, "A curve that rises from zero at the top face of the floor to its highest value at the sheet, where it is level, and then falls again in the mirror image, dashed, to zero.")
    ax = _Open(f, (24, 34, 244, 140), (0, 2), (0, 1.1))
    f.line(ax.X(0), ax.Y(0), ax.X(2), ax.Y(0), "ink", 2)
    f.line(ax.X(1), ax.Y(0), ax.X(1), ax.Y(1.08), "ink", 2.4)
    _curve(ax, lambda x: math.sin(math.pi * x / 2), 0, 1, "active", 3.4, 80)
    _path(f, ax, _along(lambda x: math.sin(math.pi * x / 2), 1, 2, 160), "muted", 2.8, dash=True)
    f.text(ax.X(1), 26, "sheet", "ink", 13, "middle")
    f.text(ax.X(0), 194, "air", "ink", 13, "start")
    f.text(ax.X(0.52), 194, "floor", "ink", 13, "middle", bold=True)
    f.text(ax.X(1.5), 194, "mirror image", "ink", 13, "middle")
    f.text(ax.X(1), 218, "how much moisture is left", "ink", 13, "middle")
    return f


@figure("he-cable")
def _():
    f = Fig(292, 292, "A chart with length and time, both logarithmic. Three points rise from 83 miles and 0.08 seconds to 1,020 miles and 1.42 seconds. A dashed line through the first point rises much more steeply and leaves the others far below.")
    ax = _Open(f, (54, 20, 214, 216), (math.log10(60), math.log10(1500)), (math.log10(0.05), math.log10(20)))
    f.line(54, 20, 54, 236, "ink", 1.6)
    f.line(54, 236, 268, 236, "ink", 1.6)
    for v in (100, 300, 1000):
        x = ax.X(math.log10(v))
        f.line(x, 236, x, 241, "ink", 1.5)
        f.text(x, 256, f"{v:,}", "ink", 12.5, "middle")
    for v in (0.1, 1, 10):
        y = ax.Y(math.log10(v))
        f.line(ax.X(math.log10(60)), y, ax.X(math.log10(1500)), y, "muted", 1)
        f.text(ax.X(math.log10(60)) - 7, y + 5, f"{v:g} s", "ink", 12.5, "end")
    f.text(ax.X(math.log10(300)), 282, "length in miles", "ink", 13, "middle")
    a, b = (83, 0.08), (1020, 0.08 * (1020 / 83) ** 2)
    f.line(ax.X(math.log10(a[0])), ax.Y(math.log10(a[1])), ax.X(math.log10(b[0])), ax.Y(math.log10(b[1])), "compare", 2.6, dash=True)
    points = [(ax.X(math.log10(u)), ax.Y(math.log10(v))) for u, v in ((83, 0.08), (498, 0.79), (1020, 1.42))]
    f.poly(points, "active", None, 2.6)
    for x, y in points:
        f.dot(x, y, "active", 5)
    f.text(ax.X(math.log10(250)), ax.Y(math.log10(3.2)), "slope 2", "ink", 13, "middle")
    f.text(points[2][0] + 2, points[2][1] + 50, "measured", "ink", 13, "end")
    return f


@figure("he-lake")
def _():
    f = Fig(292, 176, "A box of water. The surface slopes from high on the left to low on the right, and dashed the other way round. Both cross in the middle.")
    ax = _Open(f, (24, 20, 244, 110), (0, 1), (0, 1.3))
    f.poly([(ax.X(0), ax.Y(1.25)), (ax.X(0), ax.Y(0)), (ax.X(1), ax.Y(0)), (ax.X(1), ax.Y(1.25))], "ink", None, 2.4)
    _curve(ax, lambda x: 0.85 + 0.22 * math.cos(math.pi * x), 0, 1, "path", 3.4, 80)
    _path(f, ax, _along(lambda x: 0.85 - 0.22 * math.cos(math.pi * x), 0, 1, 200), "muted", 2.6, dash=True)
    f.dot(ax.X(0.5), ax.Y(0.85), "active", 5.5)
    f.text(ax.X(0.5), ax.Y(0.85) + 24, "node", "ink", 13, "middle", bold=True)
    f.text(ax.X(0.5), 158, "length L", "ink", 13, "middle")
    return f


@figure("he-flux")
def _():
    f = Fig(560, 280, "Flow against the difference s from 0 to 4 K. A straight line climbs out of the picture. One curve has its top at 0.71 K and has nearly vanished at 2 K. The other has its top at K and falls slowly.")
    ax = _Open(f, (56, 20, 440, 206), (0, 4), (0, 0.85))
    _frame(f, ax, 4, 0.85, (), ())
    f.text(ax.X(4), ax.Y(0) + 20, "s", "ink", 13.5, "end")
    f.text(ax.X(0) - 8, ax.Y(0.8), "flow", "ink", 13, "end")
    for k, name in ((1 / math.sqrt(2), "0.71 K"), (1, "K"), (2, "2 K"), (3, "3 K")):
        f.line(ax.X(k), ax.Y(0), ax.X(k), ax.Y(0) + 5, "ink", 1.5)
        f.text(ax.X(k) + (-8 if k < 0.9 else 4 if k == 1 else 0), ax.Y(0) + 20, name, "ink", 12.5, "middle")
    f.line(ax.X(0), ax.Y(0), ax.X(0.82), ax.Y(0.82), "muted", 2.4)
    first = lambda s: s * math.exp(-s * s)  # noqa: E731
    second = lambda s: s / (1 + s * s)  # noqa: E731
    _curve(ax, first, 0, 4, "compare", 3, 160)
    _curve(ax, second, 0, 4, "active", 3.2, 160)
    for k, fn, colour in ((1 / math.sqrt(2), first, "compare"), (1, second, "active")):
        f.line(ax.X(k), ax.Y(0), ax.X(k), ax.Y(fn(k)), colour, 1.5, dash=True)
        f.dot(ax.X(k), ax.Y(fn(k)), colour, 5)
    f.text(ax.X(0.9), ax.Y(0.76), "plain blurring", "ink", 13, "start")
    f.text(ax.X(2.45), ax.Y(0.42), "1/(1 + (s/K)²)", "ink", 13, "start")
    f.text(ax.X(1.72), ax.Y(0.13), "exp(−(s/K)²)", "ink", 13, "start")
    return f


# -- 15.11 from words to an equation -------------------------------------------


@figure("wo-budget")
def _():
    f = Fig(560, 262, "A closed box full of air with a small gap in its right wall. A long thin plug of air comes out of the gap. Below, a long bar stands for the air before, and under it a slightly shorter bar for the air after. The missing piece is the plug.")
    f.rect(40, 24, 250, 112, "compare", "compare", 3)
    f.rect(284, 70, 12, 18, "ink", "solid-active", 0)
    f.rect(296, 71, 120, 16, "active", "active", 2)
    _tip(f, 424, 79, 470, 79, "active", 3.2, 11)
    f.text(165, 76, "m(t) kilograms", "ink", 15, "middle", bold=True)
    f.text(165, 98, "in 1,000 cubic metres", "ink", 13, "middle")
    f.text(356, 58, "200 h metres long", "ink", 13, "middle")
    f.text(356, 108, "out: (m/442) h", "ink", 14, "middle", bold=True)
    for y, wide, name in ((166, 400, "before"), (208, 356, "after")):
        f.rect(96, y, wide, 24, "compare", "compare", 2)
        f.text(88, y + 17, name, "ink", 13.5, "end")
    f.rect(452, 166, 44, 24, "active", "active", 2)
    f.line(452, 192, 452, 238, "muted", 1.4, dash=True)
    f.text(474, 224, "out", "ink", 13.5, "middle")
    f.text(296, 253, "after = before + in − out", "ink", 13.5, "middle")
    return f


@figure("wo-fall")
def _():
    f = Fig(560, 286, "Pressure over twelve hours. The line for the whole station falls from 760 to about 740. The curve for the small room falls to 280 within less than three hours and is near zero at the end.")
    ax = _Open(f, (64, 24, 440, 210), (0, 12), (0, 800))
    _frame(f, ax, 12, 800, (0, 2, 4, 6, 8, 10, 12), (200, 526, 760))
    f.line(ax.X(0), ax.Y(526), ax.X(12), ax.Y(526), "muted", 1.4, dash=True)
    _curve(ax, lambda t: 760 * math.exp(-t / 442), 0, 12, "compare", 3)
    _curve(ax, lambda t: 760 * math.exp(-t / 2.655), 0, 12, "active", 3.4)
    f.text(ax.X(8), ax.Y(748) + 22, "whole station: clock 442 hours", "ink", 13.5, "middle")
    f.text(ax.X(3.4), ax.Y(290), "small room: clock 2.65 hours", "ink", 13.5, "start")
    f.text(ax.X(9.9), ax.Y(526) - 7, "3,000 m high", "ink", 12.5, "middle")
    f.text(ax.X(6), 277, "hours", "ink", 13, "middle")
    f.text(ax.X(0) + 8, ax.Y(800) - 2, "pressure", "ink", 13, "start")
    return f


@figure("wo-words")
def _():
    f = Fig(560, 300, "Six small graphs of a stream over the amount x: a flat line, a rising line, a falling line that reaches zero at a, a curve that rises and bends over, an arch that is zero at both ends, and a line that rises and then stays flat.")
    stories = (
        ("steady", "q", lambda x: 0.55),
        ("each one", "kx", lambda x: 0.9 * x),
        ("the difference", "k(a − x)", lambda x: 0.85 - 1.15 * x),
        ("the surface", "k ∛(x²)", lambda x: 0.85 * x ** (2 / 3)),
        ("until it is full", "kx(1 − x/K)", lambda x: 3.6 * x * (1 - x)),
        ("not more than c", "min(kx, c)", lambda x: min(1.8 * x, 0.72)),
    )
    for k, (name, term, fn) in enumerate(stories):
        x0, y0 = 26 + 182 * (k % 3), 18 + 146 * (k // 3)
        ax = _Open(f, (x0, y0, 142, 84), (0, 1), (0, 1))
        f.line(x0, ax.Y(0), x0 + 142, ax.Y(0), "ink", 1.5)
        f.line(x0, ax.Y(0), x0, ax.Y(1), "ink", 1.5)
        _path(f, ax, [(x, fn(x)) for x, _y in _along(fn, 0, 1, 100) if fn(x) >= 0], "active", 3.2)
        f.text(x0 + 71, y0 + 102, name, "ink", 13, "middle", bold=True)
        f.text(x0 + 71, y0 + 120, term, "ink", 13, "middle")
    return f


@figure("wo-rest")
def _():
    f = Fig(560, 280, "Two streams over the amount of air. The stream from the tank is a flat line at 2 kilograms an hour. The stream through the hole rises evenly from zero. They cross at 884 kilograms. Arrows on the axis point to the crossing from both sides.")
    ax = _Open(f, (56, 24, 430, 196), (0, 1400), (0, 3.4))
    _frame(f, ax, 1400, 3.4, (0, 400, 884, 1200), (1, 2, 3))
    f.line(ax.X(0), ax.Y(2), ax.X(1400), ax.Y(2), "done", 3.2)
    f.line(ax.X(0), ax.Y(0), ax.X(1400), ax.Y(1400 / 442), "warn", 3.2)
    f.line(ax.X(884), ax.Y(0), ax.X(884), ax.Y(2), "muted", 1.4, dash=True)
    f.dot(ax.X(884), ax.Y(2), "active", 6)
    for a, b in ((150, 330), (560, 740), (1330, 1210), (1100, 980)):
        _tip(f, ax.X(a), ax.Y(0) - 12, ax.X(b), ax.Y(0) - 12, "active", 3.2, 10)
    f.text(ax.X(250), ax.Y(2) - 9, "in: from the tank", "ink", 13.5, "middle")
    f.text(ax.X(1175), ax.Y(3.05), "out: through the hole", "ink", 13.5, "end")
    f.text(ax.X(700), 268, "kilograms of air in the station", "ink", 13, "middle")
    f.text(ax.X(0) + 8, ax.Y(3.4) - 2, "kilograms an hour", "ink", 13, "start")
    return f


@figure("wo-rink")
def _():
    f = Fig(560, 286, "People on the ice over five hours. In story one the number rises in a straight line to 360 after an hour and a half and stays there. In story two it rises in a curve that comes near 360 slowly. The level of 300 is crossed at 1.25 hours and at 2.7 hours.")
    ax = _Open(f, (56, 24, 440, 210), (0, 5), (0, 400))
    _frame(f, ax, 5, 400, (0, 1, 2, 3, 4, 5), (100, 200, 300))
    f.line(ax.X(0), ax.Y(300), ax.X(5), ax.Y(300), "muted", 1.4, dash=True)
    f.poly([(ax.X(0), ax.Y(0)), (ax.X(1.5), ax.Y(360)), (ax.X(5), ax.Y(360))], "compare", None, 3.2)
    _curve(ax, lambda t: 360 * (1 - math.exp(-t / 1.5)), 0, 5, "active", 3.2)
    f.dot(ax.X(1.25), ax.Y(300), "compare", 5.5)
    f.dot(ax.X(1.5 * math.log(6)), ax.Y(300), "active", 5.5)
    f.text(ax.X(1.75), ax.Y(360) - 9, "story one: a ticket for exactly 1.5 hours", "ink", 13.5, "start")
    f.text(ax.X(1.95), ax.Y(196), "story two: each one with the same chance", "ink", 13.5, "start")
    f.text(ax.X(4.95), ax.Y(300) + 18, "300 pairs of skates", "ink", 13, "end")
    f.text(ax.X(2.5), 277, "hours after the opening", "ink", 13, "middle")
    return f


@figure("wo-post")
def _():
    f = Fig(560, 292, "The upper half of a round post with a rope on it. A short piece of the rope is marked. At its left end an arrow pulls along the rope with T plus a little, at its right end one with T. A third arrow presses from the piece towards the middle of the post. Two rays from the middle to the ends of the piece enclose the angle h.")
    cx, cy, r = 280, 270, 158
    half = math.radians(17)
    f.arc(cx, cy, r, 0, 180, "muted", 2)
    f.line(cx - r, cy, cx + r, cy, "muted", 2)
    f.arc(cx, cy, r + 9, 107, 180, "compare", 9)
    f.arc(cx, cy, r + 9, 0, 73, "compare", 9)
    f.arc(cx, cy, r + 9, 73, 107, "active", 13)
    for s in (-1, 1):
        x, y = cx + s * (r + 9) * math.sin(half), cy - (r + 9) * math.cos(half)
        f.line(cx, cy, cx + s * r * math.sin(half), cy - r * math.cos(half), "muted", 1.5, dash=True)
        long = 118 if s < 0 else 92
        _tip(f, x, y, x + s * long * math.cos(half), y + long * math.sin(half) - 0, "path", 3.4, 13)
    _tip(f, cx, cy - r + 12, cx, cy - r + 66, "warn", 3.4, 13)
    f.arc(cx, cy, 62, 73, 107, "ink", 1.8)
    f.text(cx, cy - 70, "h", "ink", 15, "middle", bold=True)
    f.text(cx + 12, cy - r + 60, "T h", "ink", 15, "start", bold=True)
    f.text(cx + 158, cy - r + 6, "T", "ink", 16, "start", bold=True)
    f.text(cx - 176, cy - r + 8, "T + μ T h", "ink", 16, "end", bold=True)
    f.text(20, 40, "to the ship", "ink", 13.5, "start")
    f.text(540, 40, "to the hand", "ink", 13.5, "end")
    f.text(cx - 100, cy - 14, "post", "ink", 13.5, "middle")
    return f


@figure("wo-ball")
def _():
    f = Fig(560, 292, "The weight of the ball over 150 days in three stories. All start at 4 grams and pass 2 grams after 30 days. The straight line is at zero after 60 days, the surface curve after 145 days, and the half-life curve never.")
    ax = _Open(f, (48, 22, 460, 218), (0, 160), (0, 4.2))
    _frame(f, ax, 160, 4.2, (0, 30, 60, 90, 120, 145), (1, 2, 3, 4))
    f.line(ax.X(0), ax.Y(4), ax.X(60), ax.Y(0), "muted", 2.8)
    _curve(ax, lambda t: 4 * 0.5 ** (t / 30), 0, 160, "compare", 2.8)
    _curve(ax, lambda t: 4 * max(0.0, 1 - 0.2063 * t / 30) ** 3, 0, 160, "active", 3.4)
    f.dot(ax.X(0), ax.Y(4), "ink", 5)
    f.dot(ax.X(30), ax.Y(2), "ink", 5)
    f.hollow(ax.X(60), ax.Y(0.81), "active", 5)
    f.hollow(ax.X(60), ax.Y(1), "compare", 5)
    f.hollow(ax.X(60), ax.Y(0), "muted", 5)
    f.text(ax.X(36), ax.Y(2.05), "both weighings", "ink", 13.5, "start")
    for k, (name, colour) in enumerate((("the same loss every day", "muted"), ("each grain with the same chance", "compare"), ("through the surface", "active"))):
        f.line(ax.X(68), ax.Y(3.9 - 0.42 * k), ax.X(77), ax.Y(3.9 - 0.42 * k), colour, 3.4)
        f.text(ax.X(80), ax.Y(3.9 - 0.42 * k) + 5, name, "ink", 13.5, "start")
    f.text(ax.X(80), 283, "days", "ink", 13, "middle")
    f.text(ax.X(0) + 10, ax.Y(4.2) + 4, "grams", "ink", 13, "start")
    return f


@figure("wo-pile")
def _():
    f = Fig(290, 236, "Work in and work done per week over the pile. Done is a flat dashed line at 60. In is a line that rises from 40 and crosses it at 400. Arrows on the axis point away from the crossing.")
    ax = _Open(f, (34, 18, 240, 168), (0, 800), (0, 90))
    _frame(f, ax, 800, 90, (0, 400, 800), (40, 60, 80), 12.5)
    f.line(ax.X(0), ax.Y(40), ax.X(800), ax.Y(80), "warn", 3)
    f.line(ax.X(0), ax.Y(60), ax.X(800), ax.Y(60), "done", 3, dash=True)
    f.hollow(ax.X(400), ax.Y(60), "active", 6)
    f.line(ax.X(400), ax.Y(0), ax.X(400), ax.Y(56), "muted", 1.3, dash=True)
    for a, b in ((330, 200), (150, 40), (470, 600), (640, 760)):
        _tip(f, ax.X(a), ax.Y(0) - 13, ax.X(b), ax.Y(0) - 13, "active", 3, 9)
    f.text(ax.X(110), ax.Y(60) - 8, "done", "ink", 13, "middle")
    f.text(ax.X(640), ax.Y(80) - 4, "in", "ink", 13, "middle")
    f.text(ax.X(400), 226, "applications on the shelves", "ink", 12.5, "middle")
    return f


@figure("wo-wagon")
def _():
    f = Fig(560, 268, "Speed of three wagons over twenty minutes. The one that loses sand stays at 3. The one that collects rain falls to 2. The one that lets the rain run out again falls to 1.8.")
    ax = _Open(f, (48, 20, 330, 196), (0, 20), (0, 3.5))
    _frame(f, ax, 20, 3.5, (0, 5, 10, 15, 20), (1, 2, 3))
    _curve(ax, lambda t: 3.0, 0, 20, "done", 3.2)
    _curve(ax, lambda t: 60 / (20 + 0.5 * t), 0, 20, "compare", 3.2)
    _curve(ax, lambda t: 3 * math.exp(-t / 40), 0, 20, "active", 3.2)
    f.text(ax.X(20) + 10, ax.Y(3) + 5, "loses sand", "ink", 13.5, "start")
    f.text(ax.X(20) + 10, ax.Y(2) - 2, "collects rain", "ink", 13.5, "start")
    f.text(ax.X(20) + 10, ax.Y(1.82) + 12, "rain with open tap", "ink", 13.5, "start")
    f.text(ax.X(10), 259, "minutes", "ink", 13, "middle")
    f.text(ax.X(0) + 8, ax.Y(3.5) + 4, "metres a second", "ink", 13, "start")
    return f


@figure("wo-lift")
def _():
    f = Fig(290, 318, "Two graphs above each other over the hours from 8 to 12. Above, the arrivals form an arch with its top of 1,200 at 10 o'clock and cross the line of 900 at 9 and at 11. Below, the queue begins at 9, is longest with 400 at 11 and is gone at 12.")
    ax = _Open(f, (46, 18, 226, 112), (0, 4), (0, 1300))
    bx = _Open(f, (46, 164, 226, 112), (0, 4), (0, 450))
    _frame(f, ax, 4, 1300, (), (900, 1200), 12.5)
    _frame(f, bx, 4, 450, (), (200, 400), 12.5)
    for k in range(5):
        f.text(bx.X(k), bx.Y(0) + 18, str(8 + k), "ink", 12.5)
    points = [(t, 300 * t * (4 - t)) for t, _y in _along(lambda t: t, 1, 3)]
    f.poly([(ax.X(t), ax.Y(a)) for t, a in points], "active", "active", 1)
    _curve(ax, lambda t: 300 * t * (4 - t), 0, 4, "active", 3)
    f.line(ax.X(0), ax.Y(900), ax.X(4), ax.Y(900), "done", 2.8, dash=True)
    _curve(bx, lambda t: 100 * (t - 1) ** 2 * (4 - t) if t > 1 else 0, 0, 4, "path", 3)
    for t in (1, 3):
        f.line(ax.X(t), ax.Y(900), ax.X(t), bx.Y(0), "muted", 1.3, dash=True)
    f.dot(bx.X(3), bx.Y(400), "path", 5)
    f.text(ax.X(2), ax.Y(420), "arrive per hour", "ink", 13, "middle")
    f.text(bx.X(1.9), bx.Y(320), "queue", "ink", 13, "middle")
    f.text(bx.X(2), 309, "o'clock", "ink", 12.5, "middle")
    return f


@figure("wo-duck")
def _():
    f = Fig(290, 214, "A river from above, 60 metres wide. The bread is at the left bank, the duck starts at the right bank opposite. With the slower current its path bends downstream by about 12 metres and comes back to the bread. With the faster one it ends at the left bank 30 metres downstream.")
    ax = _Open(f, (34, 30, 222, 136), (0, 60), (36.8, 0))
    f.line(ax.X(0), 14, ax.X(0), 178, "ink", 2.4)
    f.line(ax.X(60), 14, ax.X(60), 178, "ink", 2.4)
    slow = []
    for k in range(121):
        q = 60 * (1 - k / 120) ** 3
        p = 60 * (q / 60) ** (1 / 3)
        slow.append((math.sqrt(p * q), (p - q) / 2))
    _path(f, ax, slow, "active", 3)
    _path(f, ax, [(math.sqrt(max(0.0, 3600 - 120 * y)), y) for _t, y in _along(lambda y: y, 0, 30, 160)], "compare", 3)
    f.dot(ax.X(0), ax.Y(0), "done", 7)
    f.dot(ax.X(60), ax.Y(0), "ink", 5.5)
    f.hollow(ax.X(0), ax.Y(30), "compare", 5.5)
    f.text(ax.X(0) + 14, ax.Y(0) - 8, "bread", "ink", 13, "start")
    f.text(ax.X(60) - 10, ax.Y(0) - 8, "duck", "ink", 13, "end")
    f.text(ax.X(19), ax.Y(10.4) - 8, "w = ½", "ink", 13, "middle")
    f.text(ax.X(33), ax.Y(24) + 8, "w = 1", "ink", 13, "middle")
    _tip(f, ax.X(50), ax.Y(25), ax.X(50), ax.Y(34), "path", 3, 9)
    f.text(ax.X(46), ax.Y(34) + 2, "current", "ink", 12.5, "end")
    f.text(ax.X(30), 200, "60 metres", "ink", 12.5, "middle")
    return f


@figure("wo-files")
def _():
    f = Fig(560, 336, "The map of downloaders and seeds. A dashed line rises from the origin with the slope 0.6. Three paths, one from the origin, one from the upper left and one from the lower right, end at the point with 1,500 downloaders and 500 seeds, below the dashed line.")

    def rule(x, y):
        done = min(0.002 * x, 0.00125 * (x + y))
        return 4 - 0.001 * x - done, done - 0.005 * y

    box = (66, 20, 440, 256)
    ax = _plane(f, box, (0, 2800), (0, 1200), rule, ((2, 1), (0, 1100), (2700, 60)), 3000, "path", 3, n=3000, far=1e9)
    _frame(f, ax, 2800, 1200, (0, 500, 1000, 1500, 2000, 2500), (500, 1000))
    f.line(ax.X(0), ax.Y(0), ax.X(2000), ax.Y(1200), "warn", 2.2, dash=True)
    f.dot(ax.X(1500), ax.Y(500), "active", 7)
    f.text(ax.X(1560), ax.Y(500) + 22, "rest", "ink", 14, "start", bold=True)
    f.text(ax.X(1290), ax.Y(1060), "the lines are the neck", "ink", 13.5, "end")
    f.text(ax.X(2050), ax.Y(860), "the offer is the neck", "ink", 13.5, "middle")
    f.text(ax.X(1400), 326, "downloaders", "ink", 13, "middle")
    f.text(ax.X(0) + 8, ax.Y(1200) - 5, "seeds", "ink", 13, "start")
    return f


# -- 15.12 mixed practice ---------------------------------------------------


def _small(f, xr, yr, box=(38, 12, 240, 170)):
    """Axes for a picture that stands inside a solution."""
    ax = _Open(f, box, xr, yr)
    f.line(ax.X(xr[0]), ax.Y(yr[0]), ax.X(xr[1]), ax.Y(yr[0]), "ink", 1.5)
    f.line(ax.X(xr[0]), ax.Y(yr[0]), ax.X(xr[0]), ax.Y(yr[1]), "ink", 1.5)
    return ax


@figure("jn-milk")
def _():
    f = Fig(290, 222, "The rate in doublings an hour over eight hours. It climbs from an eighth to one and a half in two hours, stays there for an hour and falls back in two hours. A dashed block of the same height lasts from hour 1 to hour 4 and has the same area.")
    ax = _small(f, (0, 8), (0, 1.75))
    f.poly([(ax.X(x), ax.Y(y)) for x, y in ((0, 0.125), (2, 1.5), (3, 1.5), (5, 0.125))], "path", "path", 0, closed=True)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in ((0, 0.125), (2, 1.5), (3, 1.5), (5, 0.125), (8, 0.125))], "path", None, 2.8)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in ((1, 0.125), (1, 1.5), (4, 1.5), (4, 0.125))], "warn", None, 2, closed=False)
    for t in (0, 2, 3, 5, 8):
        f.text(ax.X(t), 200, str(t), "ink", 12.5)
    f.text(ax.X(0) - 7, ax.Y(1.5) + 4, "1.5", "ink", 12.5, "end")
    f.text(ax.X(2.5), ax.Y(0.6), "same area", "ink", 13.5, bold=True)
    f.text(ax.X(4.25), ax.Y(1.36), "warm at once", "warn", 13, "start", bold=True)
    f.text(ax.X(5.1), ax.Y(0.36), "slow", "path", 13, "start", bold=True)
    f.text(158, 218, "hours", "ink", 13)
    return f


@figure("jn-six")
def _():
    f = Fig(340, 452, "Six small charts, numbered 1 to 6. 1 rises slowly, then steeply, then flattens at a level. 2 swings up and down, first wider, then narrower, then wider again. 3 falls in a bend to the line and stays on it. 4 swings wider and wider, with straight borders. 5 rises steeply at once and flattens at a level. 6 swings and fades.")
    k = math.sqrt(3.96)
    pictures = [
        (lambda t: 3 / (1 + 29 * math.exp(-t)), 10, (0, 3.5)),
        (lambda t: (math.cos(2 * t) - math.cos(2.4 * t)) / 1.76, 32, (-1.35, 1.35)),
        (lambda t: max(2 - t / 2, 0) ** 2, 7, (0, 4.6)),
        (lambda t: t * math.sin(2 * t) / 4, 14, (-3.9, 3.9)),
        (lambda t: 4 - 4 * math.exp(-0.5 * t), 10, (0, 4.6)),
        (lambda t: math.exp(-0.2 * t) * (math.cos(k * t) + 0.2 / k * math.sin(k * t)), 14, (-1.1, 1.1)),
    ]
    for i, (fn, end, yr) in enumerate(pictures):
        x, y = 12 + 168 * (i % 2), 10 + 150 * (i // 2)
        f.rect(x, y, 148, 120, "muted", None, 1.2)
        ax = _Open(f, (x + 8, y + 8, 132, 104), (0, end), yr)
        f.line(ax.X(0), ax.Y(0), ax.X(end), ax.Y(0), "ink", 1.3)
        _curve(ax, fn, 0, end, "path", 2.6, 400)
        f.text(x + 74, y + 137, str(i + 1), "ink", 15, bold=True)
    return f


@figure("jn-radon")
def _():
    f = Fig(290, 236, "Radon over three days. A saw: each morning it falls from 257 to 6 and climbs back in a bend. A level line at 78 for the small window, and a dashed line at 300.")
    ax = _small(f, (0, 72), (0, 330))
    f.line(ax.X(0), ax.Y(300), ax.X(72), ax.Y(300), "muted", 1.6, dash=True)
    points = []
    for day in range(3):
        for i in range(21):
            t = i / 20
            points.append((24 * day + t, 3.994 + (256.51 - 3.994) * math.exp(-5.00756 * t)))
        for i in range(1, 41):
            t = 23 * i / 40
            points.append((24 * day + 1 + t, 347.46 - (347.46 - 5.68) * math.exp(-0.05756 * t)))
    f.poly([(ax.X(x), ax.Y(y)) for x, y in points], "warn", None, 2.8)
    f.line(ax.X(0), ax.Y(77.65), ax.X(72), ax.Y(77.65), "path", 2.8)
    for t in (0, 24, 48, 72):
        f.text(ax.X(t), 200, str(t), "ink", 12.5)
    for v in (100, 200, 300):
        f.text(ax.X(0) - 7, ax.Y(v) + 4, str(v), "ink", 12.5, "end")
    f.text(ax.X(9), ax.Y(274), "one hour wide open", "warn", 13, "start", bold=True)
    f.text(ax.X(31), ax.Y(50), "a crack", "path", 13, "start", bold=True)
    f.text(158, 226, "hours", "ink", 13)
    return f


@figure("jn-squirrels")
def _():
    f = Fig(290, 300, "Red squirrels across, grey ones upwards, both from 0 to 5 hundred. Paths run to the point with 500 red ones or to the point with 400 grey ones. A dashed line through the rest at 300 red and 100 grey separates them. A path from 200 red and 100 grey first goes up and to the right, then turns to the greys.")
    law = lambda r, g: (r * (5 - r - 2 * g), g * (4 - g - r))  # noqa: E731
    box = (34, 12, 240, 240)
    starts = [(0.25, 0.05), (0.1, 0.25), (5, 0.9), (5, 2.6), (2.2, 5), (1, 0.15), (0.5, 2)]
    ax = _plane(f, box, (0, 5), (0, 5), law, starts, end=9, colour="muted", width=1.8)
    for way in (1, -1):
        edge = [(p, q) for p, q in _drift(law, (3 + 0.01 * way, 1 + 0.002743 * way), -6, 3000, 12) if 0 <= p <= 5]
        f.poly([(ax.X(p), ax.Y(q)) for p, q in edge[::12]], "warn", None, 2.6, dash=True)
    f.poly([(ax.X(p), ax.Y(q)) for p, q in _drift(law, (2, 1), 9, 900, 60)[::3]], "path", None, 3)
    f.dot(ax.X(2), ax.Y(1), "path", 5)
    for p, q in ((5, 0), (0, 4)):
        f.dot(ax.X(p), ax.Y(q), "done", 6)
    f.hollow(ax.X(3), ax.Y(1), "warn", 5)
    for v in (0, 1, 2, 3, 4, 5):
        f.text(ax.X(v), 270, str(v), "ink", 12.5)
        if v:
            f.text(26, ax.Y(v) + 4, str(v), "ink", 12.5, "end")
    f.text(154, 292, "red, in hundreds", "ink", 13)
    f.text(40, 26, "grey", "ink", 13, "start")
    return f


@figure("jn-clock")
def _():
    f = Fig(290, 216, "Two jars cut open. The left one has straight walls and marks at 25, 16, 9, 4 and 1 centimetres. The right one is curved, wider at the top, and has marks at equal distances.")
    low, tall = 178, 150
    for middle, curved in ((72, False), (216, True)):
        wide = (lambda s: 52 * s**0.25) if curved else (lambda s: 46)
        side = [(s / 60) ** 2 for s in range(1, 61)]
        points = [(middle - wide(s), low - tall * s) for s in side]
        f.poly([(middle - 4, low), *points], "ink", None, 2.6)
        f.poly([(middle + 4, low), *[(2 * middle - x, y) for x, y in points]], "ink", None, 2.6)
        for i in range(5):
            s = (1 - i / 5) if curved else (1 - i / 5) ** 2
            y = low - tall * s
            f.line(middle - wide(s) + 2, y, middle + wide(s) - 2, y, "path", 2.4)
            f.text(middle + wide(s) + 7, y + 4, str(10 * i), "path", 12.5, "start", bold=True)
    f.text(72, 200, "straight", "ink", 13.5)
    f.text(216, 200, "curved", "ink", 13.5)
    return f


@figure("jn-launch")
def _():
    f = Fig(290, 236, "Speed over 300 seconds. A solid curve starts flat, bends upwards and then runs just below a dashed curve that looks like a root. A thin curve without a brake leaves upwards. Five dots at 0, 25, 50, 75 and 100 seconds lie on the solid curve.")
    ax = _small(f, (0, 300), (0, 6.8))
    path = _drift(lambda t, v: (1, 0.001 * t - 0.008 * v * v), (0, 0), 300, 300, 999)
    _curve(ax, lambda t: 0.0005 * t * t, 0, 112, "muted", 1.8, 80)
    f.poly([(ax.X(3 * i), ax.Y(math.sqrt(3 * i / 8))) for i in range(101)], "warn", None, 2.2, dash=True)
    f.poly([(ax.X(t), ax.Y(v)) for t, v in path], "path", None, 3)
    for t, v in ((0, 0), (25, 0.313), (50, 1.174), (75, 2.185), (100, 2.973)):
        f.dot(ax.X(t), ax.Y(v), "active", 4.5)
    for t in (0, 100, 200, 300):
        f.text(ax.X(t), 200, str(t), "ink", 12.5)
    for v in (2, 4, 6):
        f.text(ax.X(0) - 7, ax.Y(v) + 4, str(v), "ink", 12.5, "end")
    f.text(ax.X(100), ax.Y(6.1), "no brake", "muted", 13, "end", bold=True)
    f.text(ax.X(185), ax.Y(6.15), "push = brake", "warn", 13, "middle", bold=True)
    f.text(ax.X(210), ax.Y(3.6), "the launch", "path", 13.5, "middle", bold=True)
    f.text(158, 226, "seconds", "ink", 13)
    return f


@figure("jn-onions")
def _():
    f = Fig(290, 236, "Two curves over five hours. The kitchen rises to 0.86 in the first hour and falls quickly. The hall rises more slowly, has its top of 0.46 where the two curves cross, at 1.31 hours, and then fades slowly.")
    ax = _small(f, (0, 5), (0, 1))
    f.rect(ax.X(0), ax.Y(0) - 7, ax.X(1) - ax.X(0), 6, "muted", "muted", 0)
    kitchen = lambda t: 1 - math.exp(-2 * t) if t < 1 else (1 - math.exp(-2)) * math.exp(-2 * (t - 1))  # noqa: E731
    warm = lambda t: (1 - math.exp(-t)) ** 2 if t > 0 else 0  # noqa: E731
    _curve(ax, kitchen, 0, 5, "warn", 2.8, 300)
    _curve(ax, lambda t: warm(t) - warm(t - 1), 0, 5, "path", 3, 300)
    f.dot(ax.X(1.3133), ax.Y(0.4621), "active", 5)
    for t in (0, 1, 2, 3, 4, 5):
        f.text(ax.X(t), 200, str(t), "ink", 12.5)
    f.text(ax.X(0) - 7, ax.Y(0.5) + 4, "0.5", "ink", 12.5, "end")
    f.text(ax.X(0) - 7, ax.Y(1) + 4, "1", "ink", 12.5, "end")
    f.text(ax.X(1.2), ax.Y(0.82), "kitchen", "warn", 13.5, "start", bold=True)
    f.text(ax.X(2.15), ax.Y(0.37), "hall", "path", 13.5, "start", bold=True)
    f.text(158, 226, "hours", "ink", 13)
    return f


@figure("jn-ham")
def _():
    f = Fig(290, 236, "Salt across a ham of 20 centimetres. After 20 days in salt the curve is 1 at both edges and nearly 0 in the middle. After 20 more days without salt it is a shallow bowl, and after 60 more days nearly a level line at 0.36.")
    ax = _small(f, (0, 20), (0, 1.05))
    old = lambda x: 1 - 4 / math.pi * sum(math.sin((2 * j + 1) * math.pi * x / 20) / (2 * j + 1) * math.exp(-((2 * j + 1) ** 2) * 0.24674) for j in range(12))  # noqa: E731
    parts = []
    for m in range(0, 26, 2):
        n = 800
        parts.append(sum(old(20 * (i + 0.5) / n) * math.cos(m * math.pi * (i + 0.5) / n) for i in range(n)) * (1 if m == 0 else 2) / n)
    later = lambda x, days: sum(p * math.cos(2 * j * math.pi * x / 20) * math.exp(-((2 * j) ** 2) * days / 81.057) for j, p in enumerate(parts))  # noqa: E731
    _curve(ax, old, 0, 20, "warn", 3, 200)
    _curve(ax, lambda x: later(x, 20), 0, 20, "path", 2.6, 200)
    _curve(ax, lambda x: later(x, 60), 0, 20, "done", 2.6, 200)
    for v in (0, 5, 10, 15, 20):
        f.text(ax.X(v), 200, str(v), "ink", 12.5)
    f.text(ax.X(0) - 7, ax.Y(0.5) + 4, "0.5", "ink", 12.5, "end")
    f.text(ax.X(0) - 7, ax.Y(1) + 4, "1", "ink", 12.5, "end")
    f.text(ax.X(10), ax.Y(0.92), "out of the salt", "warn", 13, bold=True)
    f.text(ax.X(10), ax.Y(0.42), "after 60 days", "done", 13, bold=True)
    f.text(ax.X(10), ax.Y(0.13), "20 days", "path", 13, bold=True)
    f.text(158, 226, "cm across the ham", "ink", 13)
    return f


@figure("jn-swings")
def _():
    f = Fig(290, 262, "Two charts over 35 seconds. Above, quick swings that begin at full height, die down at 16.5 seconds and return. Below, quick swings that begin at nothing, are at full height at 16.5 seconds and die down again.")
    for y, colour, name, fn in (
        (10, "path", "first", lambda t: (math.cos(2 * t) + math.cos(math.sqrt(4.8) * t)) / 2),
        (124, "compare", "second", lambda t: (math.cos(2 * t) - math.cos(math.sqrt(4.8) * t)) / 2),
    ):
        ax = _Open(f, (14, y, 264, 94), (0, 35), (-1.1, 1.1))
        f.line(ax.X(0), ax.Y(0), ax.X(35), ax.Y(0), "ink", 1.2)
        _curve(ax, fn, 0, 35, colour, 2, 700)
        f.text(ax.X(17.2 if name == "first" else 33), y + 14, name, colour, 13.5, "start" if name == "first" else "end", bold=True)
    f.line(ax.X(16.46), 10, ax.X(16.46), 218, "muted", 1.4, dash=True)
    for t in (0, 16.5, 33):
        f.text(ax.X(t), 236, str(t), "ink", 12.5, "start" if t == 0 else "middle")
    f.text(146, 256, "seconds", "ink", 13)
    return f


@figure("jn-ruler")
def _():
    f = Fig(290, 268, "The map of the ruler, place across from -1.9 to 1.9, speed upwards from -1.4 to 1.7. Three paths start above the rest at -1. The lowest winds back into -1. The middle one passes over 0 and winds into 1. The highest passes over, goes round 1, comes back below and winds into -1.")
    box = (14, 10, 262, 206)
    law = lambda x, v: (v, -0.2 * v + x - x**3)  # noqa: E731
    ax = _Open(f, box, (-1.95, 1.95), (-1.45, 1.75))
    f.rect(*box, "muted", None, 1.2)
    f.line(14, ax.Y(0), 276, ax.Y(0), "muted", 1.2)
    for v, colour, width in ((1.6, "warn", 2), (1.0, "path", 2.8), (0.6, "compare", 2.4)):
        points = _drift(law, (-1, v), 26, 1600, 60)
        f.poly([(ax.X(p), ax.Y(q)) for p, q in points], colour, None, width)
        f.dot(ax.X(-1), ax.Y(v), colour, 4.5)
        near = v < 1
        f.text(ax.X(-1) + (6 if near else -9), ax.Y(v) - (7 if near else -4), f"{v:.1f}", colour, 13.5, "start" if near else "end", bold=True)
    for p in (-1, 1):
        f.dot(ax.X(p), ax.Y(0), "ink", 5)
    f.hollow(ax.X(0), ax.Y(0), "ink", 5)
    for p in (-1, 0, 1):
        f.text(ax.X(p), 234, "−1" if p < 0 else str(p), "ink", 13)
    f.text(145, 258, "place of the middle of the ruler", "ink", 13)
    return f




# -- 15.13 paper lab ----------------------------------------------------------

_TOPS = [
    483, 287, 288, 289, 290, 292, 293, 295, 296, 298, 300, 302, 304, 307, 309, 312, 315, 319, 323, 328, 333, 339, 347, 357, 371, 396,
    401, 391, 413, 370, 393, 408, 379, 415, 368, 389, 423, 357, 371, 395, 402, 388, 426, 352, 365, 383, 435, 342, 350, 361, 378, 413,
    370, 394, 407, 380, 421, 359, 375, 404, 385, 450, 324, 329, 334, 341, 349, 360, 376, 406, 381, 422, 358, 372, 397, 399, 394, 405,
    384, 443, 332, 339, 346,
]


def _calendar(gives, people=1000, first=10, days=40):
    """New cases per day when somebody of the age k + 1 gives off gives[k]."""
    left, new = people - first, [first]
    for t in range(1, days + 1):
        danger = sum(g * new[t - 1 - k] for k, g in enumerate(gives) if t - 1 - k >= 0)
        new.append(left * (1 - math.exp(-danger)))
        left -= new[-1]
    return new


def _air(p):
    x, y, z = p
    return 10 * (y - x), x * (28 - z) - y, x * y - 8 * z / 3


def _double(p, n, h=0.01):
    """Lorenz's own walk: the double approximation."""
    path = [p]
    for _ in range(n):
        once = [a + h * v for a, v in zip(p, _air(p))]
        twice = [a + h * v for a, v in zip(once, _air(once))]
        p = [(a + b) / 2 for a, b in zip(p, twice)]
        path.append(p)
    return path


@figure("lab15-waves")
def _():
    f = Fig(292, 236, "New cases per day over 30 days. The quick disease rises to 156 on day 6 and is over by day 14. The other one rises to 80 on day 11 and is over by day 24.")
    ax = _Open(f, (38, 12, 240, 176), (0, 30), (0, 168))
    _frame(f, ax, 30, 168, (0, 10, 20, 30), (0, 50, 100, 150), 12.5)
    for gives, colour in (((0.0005, 0.001, 0.0005), "path"), ((0.002,), "warn")):
        new = _calendar(gives)
        f.poly([(ax.X(t), ax.Y(new[t])) for t in range(31)], colour, None, 2.6, closed=False)
        for t in range(0, 31):
            f.dot(ax.X(t), ax.Y(new[t]), colour, 2.8)
    f.text(ax.X(8.6), ax.Y(146), "the quick one", "warn", 13.5, "start", bold=True)
    f.text(ax.X(14.6), ax.Y(72), "the first one", "path", 13.5, "start", bold=True)
    f.text(ax.X(15), 226, "days", "ink", 13)
    return f


@figure("lab15-hill")
def _():
    f = Fig(292, 250, "The hill x times e to the minus x over 500, from 0 to 1,700, with its top at 500. Level lines join 600 with 412, 1,000 with 203 and 1,500 with 89.")
    ax = _Open(f, (16, 12, 262, 182), (0, 1700), (0, 200))
    f.line(ax.X(0), ax.Y(0), ax.X(1700), ax.Y(0), "ink", 1.6)
    f.line(ax.X(500), ax.Y(0), ax.X(500), ax.Y(184), "muted", 1.4, dash=True)
    hill = lambda x: x * math.exp(-x / 500)  # noqa: E731
    _curve(ax, hill, 0, 1700, "ink", 2.4, 200)
    for start, end, colour in ((600, 411.78, "done"), (1000, 203.19, "path"), (1500, 89.28, "warn")):
        y = ax.Y(hill(start))
        _tip(f, ax.X(start) - 4, y, ax.X(end) + 6, y, colour, 2.2, 8)
        f.dot(ax.X(start), y, colour, 5)
        f.hollow(ax.X(end), y, colour, 4.5)
        f.text(ax.X(start) + (9 if start < 1500 else -10), y - (5 if start < 1500 else 9), f"{start:,}", colour, 13.5, "start", bold=True)
    f.text(ax.X(203) - 9, ax.Y(hill(203.19)) + 2, "203", "path", 13, "end", bold=True)
    f.text(ax.X(89) + 7, ax.Y(hill(89.28)) + 18, "89", "warn", 13, "start", bold=True)
    f.text(ax.X(412) - 12, ax.Y(hill(411.78)) - 2, "412", "done", 13, "end", bold=True)
    f.text(ax.X(500), 212, "500", "ink", 13)
    f.text(ax.X(850), 238, "people who have not had it", "ink", 13)
    return f


@figure("lab15-plague")
def _():
    f = Fig(292, 240, "Deaths per week over 32 weeks. The curve of the paper has its top of 890 in week 17. The full law has a top of 989 a little later and falls more slowly.")
    ax = _Open(f, (46, 12, 234, 178), (0, 32), (0, 1050))
    _frame(f, ax, 32, 1050, (0, 10, 20, 30), (0, 500, 1000), 12.5)
    _curve(ax, lambda t: 890 / math.cosh(0.2 * t - 3.4) ** 2, 0, 32, "path", 3, 200)
    start, ill, points = 21777.3, 3.956, []
    x, y, h = start, ill, 0.01
    rate = 1.39911 / start
    for i in range(3201):
        if i % 10 == 0:
            points.append((i * h, y))
        a = (-rate * x * y, rate * x * y - y)
        u, v = x + h * a[0] / 2, y + h * a[1] / 2
        x, y = x - h * rate * u * v, y + h * (rate * u * v - v)
    _path(f, ax, points, "warn", 2.4)
    f.text(ax.X(11.4), ax.Y(700), "paper", "path", 13.5, "end", bold=True)
    f.text(ax.X(21.6), ax.Y(860), "full law", "warn", 13.5, "start", bold=True)
    f.text(ax.X(16), 230, "weeks since 17 December 1905", "ink", 13)
    return f


@figure("lab15-rolls")
def _():
    f = Fig(560, 208, "A flat layer between a cold plate above and a warm plate below. Four rolls lie side by side. Neighbours turn in opposite directions, so warm air rises between the first and second and between the third and fourth, and cold air sinks between the second and third.")
    f.rect(30, 26, 500, 14, "path", "path", 1.4)
    f.rect(30, 160, 500, 14, "warn", "warn", 1.4)
    for i in range(4):
        x, y, turn = 92.5 + 125 * i, 100, 1 if i % 2 == 0 else -1
        for r in (48, 27):
            for k in (0, 1):
                a0 = 20 + 180 * k
                f.arc(x, y, r, a0, a0 + 140, "ink", 2.4 if r > 30 else 1.8)
                end = math.radians(a0 + 140 if turn > 0 else a0)
                px, py = x + r * math.cos(end), y - r * math.sin(end)
                dx, dy = -math.sin(end) * turn, -math.cos(end) * turn
                _tip(f, px - 3 * dx, py - 3 * dy, px + 7 * dx, py + 7 * dy, "ink", 2.4, 9)
    for x, word, colour in ((155, "warm", "warn"), (280, "cold", "path"), (405, "warm", "warn")):
        up = colour == "warn"
        _tip(f, x, 146 if up else 54, x, 54 if up else 146, colour, 3.2, 11)
        f.text(x, 196 if up else 18, word, colour, 14, bold=True)
    return f


@figure("lab15-wings")
def _():
    f = Fig(560, 330, "The path in the plane of Y and Z. It spirals outwards round C dash on the left, crosses to the right, makes a wide loop round C, and comes back to the left.")
    ax = _Open(f, (40, 14, 490, 276), (-27, 27), (3, 46))
    f.line(ax.X(-27), ax.Y(3), ax.X(27), ax.Y(3), "ink", 1.6)
    f.line(ax.X(0), ax.Y(3), ax.X(0), ax.Y(46), "muted", 1.4, dash=True)
    path = _double([0.0, 1.0, 0.0], 1900)[1400:]
    points = [(ax.X(y), ax.Y(z)) for _, y, z in path]
    f.poly(points, "path", None, 2.4, closed=False)
    for i in (60, 285, 335, 455):
        _tip(f, *points[i - 3], *points[i], "path", 2.6, 10)
    for sign, name in ((-1, "C′"), (1, "C")):
        x = ax.X(sign * math.sqrt(72))
        f.dot(x, ax.Y(27), "ink", 5)
        f.text(x + 10, ax.Y(27) + 5, name, "ink", 15, "start", bold=True)
    f.dot(*points[0], "done", 5.5)
    f.text(points[0][0] + 4, points[0][1] - 11, "1,400", "done", 14, bold=True)
    f.dot(*points[-1], "warn", 5.5)
    f.text(points[-1][0] - 8, points[-1][1] - 22, "1,900", "warn", 14, "end", bold=True)
    for v in (-20, -10, 0, 10, 20):
        f.text(ax.X(v), 309, str(v).replace("-", "−"), "ink", 13)
    for v in (10, 20, 30, 40):
        f.text(ax.X(-27) - 6, ax.Y(v) + 5, str(v), "ink", 13, "end")
    f.text(548, 309, "Y", "ink", 14, bold=True)
    f.text(26, 16, "Z", "ink", 14, bold=True)
    return f


@figure("lab15-part")
def _():
    f = Fig(560, 236, "X over the steps 1,500 to 3,000 for two starts. The two lines lie on each other until about step 2,250. After step 2,550 they swing without any relation.")
    ax = _Open(f, (38, 14, 506, 170), (1500, 3000), (-20, 20))
    f.line(ax.X(1500), ax.Y(0), ax.X(3000), ax.Y(0), "muted", 1.2)
    f.line(ax.X(1500), ax.Y(-20), ax.X(1500), ax.Y(20), "ink", 1.6)
    for first, colour, width in ((1.0, "path", 4), (1.001, "warn", 2)):
        path = _double([0.0, first, 0.0], 3000)
        f.poly([(ax.X(n), ax.Y(path[n][0])) for n in range(1500, 3001, 3)], colour, None, width, closed=False)
    for n in (1500, 2000, 2500, 3000):
        f.text(ax.X(n), 204, f"{n:,}", "ink", 13, "end" if n == 3000 else "middle")
    for v in (-10, 0, 10):
        f.text(ax.X(1500) - 6, ax.Y(v) + 5, str(v).replace("-", "−"), "ink", 13, "end")
    f.text(ax.X(1560), 228, "thick: Y = 1", "path", 13.5, "start", bold=True)
    f.text(ax.X(1980), 228, "thin: Y = 1.001", "warn", 13.5, "start", bold=True)
    f.text(ax.X(2720), 228, "step", "ink", 13)
    return f


@figure("lab15-tops")
def _():
    f = Fig(560, 356, "Dots for pairs of tops. They rise along a curve from 287 to a sharp point above 385, at a height of 450, and fall again to 324 at the right. A dashed line at 45 degrees crosses the falling part near 398.")
    ax = _Open(f, (52, 14, 480, 288), (280, 460), (280, 462))
    f.line(ax.X(280), ax.Y(280), ax.X(460), ax.Y(280), "ink", 1.6)
    f.line(ax.X(280), ax.Y(280), ax.X(280), ax.Y(462), "ink", 1.6)
    f.line(ax.X(280), ax.Y(280), ax.X(460), ax.Y(460), "muted", 1.6, dash=True)
    for a, b in zip(_TOPS[1:], _TOPS[2:]):
        f.dot(ax.X(a), ax.Y(b), "path", 4)
    f.hollow(ax.X(398), ax.Y(398), "warn", 9)
    f.text(ax.X(398) + 32, ax.Y(398) + 9, "398: the same again", "warn", 14, "start", bold=True)
    f.text(ax.X(385) - 10, ax.Y(450) + 5, "385", "ink", 14, "end", bold=True)
    for v in (300, 350, 400, 450):
        f.text(ax.X(v), 322, str(v), "ink", 13)
        f.text(ax.X(280) - 8, ax.Y(v) + 5, str(v), "ink", 13, "end")
    f.text(ax.X(370), 347, "height of a top", "ink", 14)
    f.text(ax.X(286), ax.Y(455), "height of the next one", "ink", 14, "start")
    return f


@figure("lab15-layers")
def _():
    f = Fig(292, 250, "Four walks from 1. Four layers end at 5.06, eight at 5.96, sixteen at 6.58, below the smooth curve that ends at 7.39. A dashed walk of eight layers with the full change leaves the picture at the top.")
    ax = _Open(f, (30, 12, 214, 194), (0, 4), (0, 8))
    _frame(f, ax, 4, 8, (0, 1, 2, 3, 4), (0, 2, 4, 6, 8), 12.5)
    _curve(ax, lambda t: math.exp(t / 2), 0, 4, "ink", 3, 100)
    for layers, colour in ((4, "warn"), (8, "compare"), (16, "path")):
        h = 4 / layers
        points = [(k * h, (1 + h / 2) ** k) for k in range(layers + 1)]
        f.poly([(ax.X(t), ax.Y(y)) for t, y in points], colour, None, 2, closed=False)
        for t, y in points:
            f.dot(ax.X(t), ax.Y(y), colour, 3)
        f.text(ax.X(4) + 7, ax.Y(points[-1][1]) + 5, str(layers), colour, 13.5, "start", bold=True)
    steep = [(k / 2, 1.5**k) for k in range(6)]
    for (a, b), (c, d) in zip(steep, steep[1:]):
        f.line(ax.X(a), ax.Y(b), ax.X(c), ax.Y(d), "muted", 2.2, dash=True)
    f.text(ax.X(4) + 7, ax.Y(7.39) - 2, "7.39", "ink", 13.5, "start", bold=True)
    f.text(137, 242, "depth t", "ink", 13)
    return f


@figure("lab15-cross")
def _():
    f = Fig(292, 196, "Left: a line from 1 down to minus 1 and a line from minus 1 up to 1 cross in the middle. Right: a circle on which one point runs from the right over the top to the left, and the other from the left under the bottom to the right.")
    ax = _Open(f, (30, 20, 96, 130), (0, 1), (-1.25, 1.25))
    f.line(ax.X(0), ax.Y(-1.25), ax.X(0), ax.Y(1.25), "ink", 1.5)
    for v, colour in ((1, "path"), (-1, "warn")):
        s = [(ax.X(i / 20), ax.Y(v * math.cos(math.pi * i / 20))) for i in range(21)]
        f.poly(s, colour, None, 2.8, closed=False)
        _tip(f, *s[-2], *s[-1], colour, 2.8, 9)
        f.dot(ax.X(0), ax.Y(v), colour, 5)
        f.text(ax.X(0) - 8, ax.Y(v) + 5, str(v).replace("-", "−"), "ink", 13, "end")
    f.circle(ax.X(0.5), ax.Y(0), 11, "ink", None, 1.8)
    f.text(78, 186, "on a line", "ink", 13.5)
    x, y, r = 218, 85, 48
    f.line(x - 62, y, x + 62, y, "muted", 1.3)
    for a0, colour in ((0, "path"), (180, "warn")):
        s = [(x + r * math.cos(math.radians(a0 + 9 * i)), y - r * math.sin(math.radians(a0 + 9 * i))) for i in range(20)]
        f.poly(s, colour, None, 2.8, closed=False)
        _tip(f, *s[-2], *s[-1], colour, 2.8, 9)
        f.dot(*s[0], colour, 5)
    f.text(x, 186, "in a plane", "ink", 13.5)
    return f


@figure("lab15-price")
def _():
    f = Fig(292, 262, "Two charts from depth 0 to 1. Above, the state z rises from 2 to 3.30, with an arrow to the right. Below, the price a falls from 0.49 to 0.30 from left to right, with an arrow to the left.")
    for y, top, fn, colour, word, ends in (
        (14, 3.6, lambda t: 2 * math.exp(t / 2), "path", "state z", ("2", "3.30")),
        (134, 0.54, lambda t: 0.29744 * math.exp((1 - t) / 2), "warn", "price a", ("0.49", "0.30")),
    ):
        ax = _Open(f, (40, y, 206, 92), (0, 1), (0, top))
        f.line(ax.X(0), ax.Y(0), ax.X(1), ax.Y(0), "ink", 1.5)
        _curve(ax, fn, 0, 1, colour, 3, 60)
        f.text(ax.X(0) - 7, ax.Y(fn(0)) + 5, ends[0], colour, 13, "end", bold=True)
        f.text(ax.X(1) + 7, ax.Y(fn(1)) + 5, ends[1], colour, 13, "start", bold=True)
        a, b = (0.3, 0.7) if colour == "path" else (0.7, 0.3)
        _tip(f, ax.X(a), ax.Y(0) - 14, ax.X(b), ax.Y(0) - 14, colour, 2.6, 10)
        f.text(ax.X(0.5), ax.Y(0) - 24, word, colour, 13.5, bold=True)
    f.text(40, 244, "0", "ink", 13)
    f.text(246, 244, "1", "ink", 13)
    f.text(143, 254, "depth t", "ink", 13)
    return f
