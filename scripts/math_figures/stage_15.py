"""Figures of Stage 15, Differential equations."""

from __future__ import annotations

import math

from . import Fig, figure
from .stage_12 import _Open
from .stage_13 import _curve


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
