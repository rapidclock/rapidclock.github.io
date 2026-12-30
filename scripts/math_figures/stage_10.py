"""Figures of Stage 10, Integral calculus."""

from __future__ import annotations

import math
from random import Random

from . import Axes, Fig, figure, show


def _thousands(v):
    """6500 as 6,500."""
    return f"{v:,.0f}".replace("-", "−")


def _panel(f, box, xr, yr, grid, xs=(), ys=(), fx=show, fy=show):
    """A box with a grid and axes, with chosen numbers along its lower and left edge."""
    ax = Axes(f, box, xr, yr, grid=grid, ticks=grid, xname="", yname="", tick_labels=False)
    for v in xs:
        f.text(ax.X(v), ax.y + ax.h + 14, fx(v), "muted", 11)
    for v in ys:
        f.text(ax.x - 8, ax.Y(v), fy(v), "muted", 11, "end")
    return ax


def _under(ax, fn, a, b, colour, samples=120):
    """Fill the area between a curve and the axis from a to b."""
    xs = [a + (b - a) * k / samples for k in range(samples + 1)]
    ax.area([(a, 0)] + [(x, fn(x)) for x in xs] + [(b, 0)], colour)


def _column(ax, a, b, height, colour, width=1.2):
    """One column of a sum: a filled box from the axis to a height."""
    ax.area([(a, 0), (a, height), (b, height), (b, 0)], colour)
    for p, q in (((a, 0), (a, height)), ((a, height), (b, height)), ((b, height), (b, 0))):
        ax.seg(*p, *q, colour, width)


# -- 10.1 adding up change ------------------------------------------------------


def _ferry101(m):
    """The ferry's speed in metres per second, m minutes after the start."""
    return 8 * (1 - math.exp(-m / 12))


_LOG101 = ((0, 0), (5, 2.73), (10, 4.52), (15, 5.71), (20, 6.49), (25, 7.00), (30, 7.34))


@figure("au-ferry")
def _():
    f = Fig(660, 340, "The speed of a ferry in metres per second against the minutes since she left. Seven dots, at 0, 5, 10 and so on to 30 minutes, with the heights 0, 2.73, 4.52, 5.71, 6.49, 7.00 and 7.34. A dashed curve runs through them. It climbs steeply at first and then less and less. The space between the curve and the axis is shaded and carries a question mark and the word metres.")
    ax = _panel(f, (64, 40, 560, 250), (0, 31), (0, 8.4), (5, 2), (0, 5, 10, 15, 20, 25, 30), (0, 2, 4, 6, 8))
    _under(ax, _ferry101, 0, 30, "path")
    ax.plot(_ferry101, "path", 2.2, domain=(0, 30), dash=True)
    for m, v in _LOG101:
        ax.dot(m, v, "ink")
        if m:
            ax.label(m, v, f"{v:.2f}", "ink", 12, "end", dx=-4, dy=-15)
    ax.label(17, 2.6, "how many metres?", "path", 16, bold=True)
    ax.label(0, 8.4, "metres per second", "ink", 13, "start", dx=10, dy=-12)
    ax.label(31, 0, "minutes", "ink", 13, "end", dy=33)
    return f


@figure("au-stairs")
def _():
    f = Fig(680, 320, "Two panels with the same rising curve of the ferry's speed over 30 minutes. Left: six columns, each as high as the speed at the start of its piece. The first has no height at all, and the steps stay below the curve. The sum is 7,935 metres. Right: six columns, each as high as the speed at the end of its piece. The steps stand above the curve, and the sum is 10,137 metres.")
    for i, (x0, colour, title) in enumerate(((44, "compare", "start of each piece: 7,935 m"), (384, "warn", "end of each piece: 10,137 m"))):
        ax = _panel(f, (x0, 44, 276, 226), (0, 30), (0, 8), (5, 2), (0, 5, 10, 15, 20, 25, 30), (0, 2, 4, 6, 8))
        for k in range(6):
            _column(ax, 5 * k, 5 * k + 5, _LOG101[k + i][1], colour)
        ax.plot(_ferry101, "path", 3)
        for m, v in _LOG101[i:6 + i]:
            ax.dot(m, v, "ink")
        ax.label(0, 8, title, colour, 13, "start", dx=8, dy=-14, bold=True)
        ax.label(30, 0, "minutes", "ink", 13, "end", dy=33)
    return f


@figure("au-four")
def _():
    f = Fig(700, 250, "Four small panels, each with the same piece of the ferry's curve from minute 5 to minute 10, which rises from 2.73 to 4.52. First: a column as high as the start of the curve. Second: a column as high as its end. Third: a column with a slanting roof from the start to the end of the curve, just below it. Fourth: a column as high as the curve in the middle of the piece, 3.72, which cuts the curve there.")
    for i, (title, colour) in enumerate((("left", "compare"), ("right", "warn"), ("trapezoid", "new"), ("midpoint", "done"))):
        ax = Axes(f, (34 + i * 170, 50, 140, 150), (4, 11), (0, 5), grid=99, ticks=99, xname="", yname="", tick_labels=False)
        a, b, m = _ferry101(5), _ferry101(10), _ferry101(7.5)
        if i == 2:
            ax.area([(5, 0), (5, a), (10, b), (10, 0)], colour)
            ax.seg(5, a, 10, b, colour, 2)
            ax.seg(5, 0, 5, a, colour, 1.2)
            ax.seg(10, 0, 10, b, colour, 1.2)
        else:
            _column(ax, 5, 10, (a, b, None, m)[i], colour)
        ax.plot(_ferry101, "path", 3, domain=(4.2, 10.9))
        for t in ((5,), (10,), (5, 10), (7.5,))[i]:
            ax.dot(t, _ferry101(t), "ink")
        ax.label(5, 0, "5", "muted", 12, dy=14)
        ax.label(10, 0, "10", "muted", 12, dy=14)
        ax.label(7.5, 5, title, colour, 14, dy=-22, bold=True)
        ax.label(7.5, 0, ("819 m", "1,356 m", "1,088 m", "1,116 m")[i], colour, 13, dy=34)
    return f


@figure("au-dome")
def _():
    f = Fig(680, 330, "Two panels with the same piece of a curve that bends like a dome, over one piece of the axis. Left: a straight line joins the two ends of the curve and runs below it. The sliver between them is marked as missing. Right: a straight line touches the curve at the middle of the piece and runs above it at both ends. A level line passes through the same point. The two small triangles between the slanting and the level line are equal, one above and one below it.")
    g = lambda x: 1 + 3.6 * (1 - math.exp(-x / 1.1))  # noqa: E731
    slope = 3.6 / 1.1 * math.exp(-1 / 1.1)
    for i in range(2):
        ax = Axes(f, (36 + i * 336, 50, 290, 220), (-0.25, 2.25), (0, 5), grid=99, ticks=99, xname="", yname="", tick_labels=False)
        if i == 0:
            ax.area([(0, g(0))] + [(2 * k / 60, g(2 * k / 60)) for k in range(61)], "warn")
            ax.area([(0, 0), (0, g(0)), (2, g(2)), (2, 0)], "new")
            ax.seg(0, g(0), 2, g(2), "new", 2.2)
            ax.label(1.05, 3.15, "missing", "warn", 13, "end", dx=-46, dy=-34, bold=True)
            ax.label(1, 5, "the chord is too low", "new", 14, dy=-22, bold=True)
        else:
            lo, hi = g(1) - slope, g(1) + slope
            ax.area([(0, 0), (0, lo), (2, hi), (2, 0)], "done")
            ax.area([(1, g(1)), (2, g(1)), (2, hi)], "compare")
            ax.area([(1, g(1)), (0, g(1)), (0, lo)], "compare")
            ax.seg(0, lo, 2, hi, "done", 2.2)
            ax.seg(0, g(1), 2, g(1), "compare", 1.6, dash=True)
            ax.dot(1, g(1), "ink")
            ax.label(1, 5, "the tangent is too high", "done", 14, dy=-22, bold=True)
            ax.label(1, 1.2, "tilted roof and flat roof: same area", "ink", 12.5)
        for x in (0, 2):
            ax.seg(x, 0, x, g(x), "muted", 1.2)
        ax.plot(g, "path", 3, domain=(-0.15, 2.2))
        ax.label(1, 0, "one piece", "ink", 13, dy=18)
    return f


@figure("au-engine")
def _():
    f = Fig(660, 300, "The velocity of a shunting engine in metres per second against the time in seconds. From 0 to 30 seconds it is 4: a box above the axis, marked plus 120 metres. From 30 to 40 seconds it is 0. From 40 to 80 seconds it is minus 2.5: a box below the axis, marked minus 100 metres.")
    ax = _panel(f, (56, 34, 560, 220), (0, 84), (-3, 5), (10, 1), (), (-2, 0, 2, 4))
    _column(ax, 0, 30, 4, "done", 2)
    _column(ax, 40, 80, -2.5, "warn", 2)
    ax.seg(30, 0, 40, 0, "ink", 3)
    ax.label(15, 2, "+120 m", "done", 17, bold=True)
    ax.label(60, -1.25, "−100 m", "warn", 17, bold=True)
    for v in (10, 20, 30, 40, 50, 60, 70, 80):
        ax.label(v, 0, str(v), "muted", 11, dy=14 if v <= 40 else -13)
    ax.label(0, 5, "metres per second", "ink", 13, "start", dx=10, dy=-10)
    ax.label(84, 0, "seconds", "ink", 13, "end", dy=-30)
    ax.label(84, 4, "ahead of the start: 20 m", "ink", 13.5, "end", dy=0)
    ax.label(84, 3, "driven: 220 m", "ink", 13.5, "end", dy=0)
    return f


@figure("au-errors")
def _():
    f = Fig(680, 370, "How far four errors put the ferry's distance off, in metres, against the number of pieces, both on logarithmic scales, from 6 to 6,000 pieces. The error of the left sum falls along a line from 1,178 metres to about 1. The error of the midpoint sum falls twice as steeply, from 38 metres at 6 pieces to 0.004 at 600. The jitter falls half as steeply as the left sum, from 37 metres to about 1. The offset is a level line at 540 metres.")
    p = lambda v: math.log10(v)  # noqa: E731
    ax = _panel(f, (66, 40, 470, 270), (p(5), p(8000)), (-2.3, 3.4), (99, 1), (), (-2, -1, 0, 1, 2, 3), show, lambda v: ("0.01", "0.1", "1", "10", "100", "1,000")[int(v) + 2])
    for n in (6, 60, 600, 6000):
        f.line(ax.X(p(n)), ax.y, ax.X(p(n)), ax.y + ax.h, "muted", 0.6)
        f.text(ax.X(p(n)), ax.y + ax.h + 14, f"{n:,}", "muted", 11)
    true = 8 * 1800 - 5760 * (1 - math.exp(-2.5))

    def miss(n, place):
        h = 1800 / n
        return abs(h * math.fsum(_ferry101((k + place) * h / 60) for k in range(n)) - true)

    ns = (6, 12, 30, 60, 120, 300, 600, 1200, 3000, 6000)
    f.poly([(ax.X(p(n)), ax.Y(p(miss(n, 0)))) for n in ns], "compare", None, 2.5)
    f.poly([(ax.X(p(n)), ax.Y(p(miss(n, 0.5)))) for n in ns if miss(n, 0.5) > 0.0052], "done", None, 2.5)
    ax.seg(p(6), p(90 / math.sqrt(6)), p(6000), p(90 / math.sqrt(6000)), "new", 2.5)
    ax.seg(p(6), p(540), p(6000), p(540), "warn", 2.5)
    ax.label(p(6000), p(540), "offset", "warn", 13, "start", dx=12, bold=True)
    ax.label(p(6000), p(1.16), "jitter", "new", 13, "start", dx=12, dy=-4, bold=True)
    ax.label(p(6000), p(1.1), "left sum", "compare", 13, "start", dx=12, dy=14, bold=True)
    ax.label(p(430), p(0.0075), "midpoint", "done", 13, "end", dx=-6, dy=0, bold=True)
    ax.label(p(5), 3.4, "metres off", "ink", 13, "start", dx=10, dy=-10)
    ax.label(p(8000), -2.3, "pieces", "ink", 13, "end", dy=33)
    return f


_BREATH101 = ((0, 0), (0.1, 6.4), (0.2, 5.2), (0.4, 3.6), (0.6, 2.5), (0.8, 1.9), (1, 1.5), (1.5, 1), (2, 0.7), (3, 0.4), (4, 0.2), (5, 0.1), (6, 0))


@figure("au-breath")
def _():
    f = Fig(700, 330, "Two panels: the flow of a breath in litres per second against the time. Left: all six seconds. The flow jumps to 6.4 within a tenth of a second, falls fast to 1.5 at one second and then slowly to 0 at six seconds. Dots mark the thirteen readings, straight lines join them, and the area of the first second is shaded differently from the rest. Right: the first second enlarged, with a dashed line from 0 up to 3.0 at half a second and down to 1.5 at one second. The dashed line misses the peak completely.")
    ax = _panel(f, (40, 44, 300, 230), (0, 6.2), (0, 7), (1, 1), (0, 1, 2, 3, 4, 5, 6), (0, 2, 4, 6))
    ax.area([(0, 0), *_BREATH101[:7], (1, 0)], "warn")
    ax.area([(1, 0), *_BREATH101[6:], (6, 0)], "path")
    f.poly([(ax.X(t), ax.Y(v)) for t, v in _BREATH101], "path", None, 2.2)
    for t, v in _BREATH101:
        f.dot(ax.X(t), ax.Y(v), "ink", 3)
    ax.label(0, 7, "litres per second", "ink", 13, "start", dx=8, dy=-14)
    ax.label(1.2, 4.6, "first second: 3.17 litres", "warn", 13, "start", bold=True)
    ax.label(2.4, 1.9, "the rest: 2.10 litres", "path", 13, "start", bold=True)
    ax.label(6.2, 0, "seconds", "ink", 13, "end", dy=33)
    bx = _panel(f, (400, 44, 276, 230), (0, 1.04), (0, 7), (0.2, 1), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 2, 4, 6))
    for (a, u), (b, v) in zip(_BREATH101[:6], _BREATH101[1:7]):
        _column(bx, a, b, max(u, v), "warn", 0.8)
        _column(bx, a, b, min(u, v), "path", 0.8)
    f.poly([(bx.X(t), bx.Y(v)) for t, v in _BREATH101[:7]], "path", None, 2.4)
    f.poly([(bx.X(t), bx.Y(v)) for t, v in ((0, 0), (0.5, 3), (1, 1.5))], "ink", None, 1.8, dash=True)
    for t, v in _BREATH101[:7]:
        f.dot(bx.X(t), bx.Y(v), "ink", 3.5)
    bx.label(0.32, 6.2, "walls: 2.42 and 3.92 litres", "warn", 13, "start", dy=0, bold=True)
    bx.label(0.5, 4.5, "dashed: every half second", "ink", 12.5, "start")
    bx.label(1.04, 0, "seconds", "ink", 13, "end", dy=33)
    return f


_POWER101 = (-0.4, 0.2, 1.4, 2.4, 2.2, 1.0, -0.8, -1.8, -1.0, -0.5)


@figure("au-battery")
def _():
    f = Fig(700, 330, "Two panels over the hours 6 to 24. Left: the power into a battery in kilowatts, ten dots joined by straight lines. It starts at −0.4, rises to 2.4 at 12 o'clock, stays high at 14, crosses zero soon after 17 and falls to −1.8 at 20. The parts above the axis and below it are shaded in two tones. Right: the content of the battery in kilowatt-hours. A solid line rises from 3.0 to 10, reaches 10 shortly before 13 o'clock, stays level until after 17 and falls to 2.7 at midnight. A dashed line that ignores the limit goes on to 16.6 and ends at 9.3.")
    ax = _panel(f, (44, 44, 280, 230), (6, 24.6), (-2, 3), (2, 1), (), (-2, -1, 0, 1, 2, 3))
    pts = [(6 + 2 * k, p) for k, p in enumerate(_POWER101)]
    up = [(6 + 2 * 0.4 / 0.6, 0), *pts[1:6], (16 + 2 * 1 / 1.8, 0)]
    ax.area(up, "done")
    ax.area([(6, 0), pts[0], up[0]], "warn")
    ax.area([up[-1], *pts[6:], (24, 0)], "warn")
    f.poly([(ax.X(t), ax.Y(p)) for t, p in pts], "path", None, 2.4)
    for t, p in pts:
        f.dot(ax.X(t), ax.Y(p), "ink", 3.5)
    for t in (6, 9, 12, 15, 18, 21, 24):
        f.text(ax.X(t), ax.y + ax.h + 14, str(t), "muted", 11)
    ax.label(6, 3, "kilowatts offered to the battery", "ink", 13, "start", dx=8, dy=-14)
    ax.label(24.6, -2, "o'clock", "ink", 13, "end", dy=33)
    bx = _panel(f, (394, 44, 280, 230), (6, 24.6), (0, 18), (2, 2), (6, 9, 12, 15, 18, 21, 24), (0, 5, 10, 15))

    def power(t):
        k = min(int((t - 6) / 2), 8)
        return _POWER101[k] + (_POWER101[k + 1] - _POWER101[k]) * (t - 6 - 2 * k) / 2

    free, held, a, b = [(6, 3.0)], [(6, 3.0)], 3.0, 3.0
    for k in range(1800):
        t = 6 + (k + 0.5) / 100
        a += power(t) / 100
        b = min(10, b + power(t) / 100)
        if k % 10 == 9:
            free.append((t + 0.005, a))
            held.append((t + 0.005, b))
    f.poly([(bx.X(t), bx.Y(v)) for t, v in free], "compare", None, 1.8, dash=True)
    f.poly([(bx.X(t), bx.Y(v)) for t, v in held], "path", None, 3)
    bx.label(6, 18, "kilowatt-hours in the battery", "ink", 13, "start", dx=8, dy=-14)
    bx.label(12.4, 11.3, "full at 12:46", "path", 12.5, "end", bold=True)
    bx.label(24.6, 15.4, "on paper: 9.3", "compare", 12.5, "end", bold=True)
    bx.label(23.6, 2.74, "2.7", "path", 13, "end", dx=-8, dy=2, bold=True)
    bx.label(24.6, 0, "o'clock", "ink", 13, "end", dy=33)
    return f


_LAKE101 = (312.0, 312.3, 311.9, 312.1, 312.5, 312.2, 311.8, 312.0, 312.4, 312.1, 312.2, 311.9, 312.1)


@figure("au-lake")
def _():
    f = Fig(660, 330, "Thirteen readings of a watch's altimeter, one each second, between 311.8 and 312.5 metres. A thin line joins them all and jumps up and down. A thick line joins every fourth reading and is much calmer. Seven arrows pointing up mark the rises: 0.3, 0.2, 0.4, 0.2, 0.4, 0.1 and 0.2 metres. A dashed level line at 312 metres is marked as the path.")
    ax = _panel(f, (64, 40, 560, 230), (0, 12.4), (311.6, 312.7), (1, 0.1), tuple(range(13)), (311.6, 311.8, 312.0, 312.2, 312.4, 312.6), show, lambda v: f"{v:.1f}")
    ax.seg(0, 312, 12.4, 312, "done", 2, dash=True)
    f.poly([(ax.X(k), ax.Y(v)) for k, v in enumerate(_LAKE101)], "path", None, 1.6)
    f.poly([(ax.X(k), ax.Y(_LAKE101[k])) for k in (0, 4, 8, 12)], "compare", None, 3)
    for k in range(1, 13):
        rise = _LAKE101[k] - _LAKE101[k - 1]
        if rise > 0:
            ax.seg(k, _LAKE101[k - 1], k, _LAKE101[k], "warn", 2.2, arrow=True)
            anchor, dx, dy = {10: ("end", -7, 24), 12: ("start", 6, -10)}.get(k, ("end", -7, -9))
            ax.label(k, _LAKE101[k], f"{rise:.1f}", "warn", 12.5, anchor, dx=dx, dy=dy, bold=True)
    for k, v in enumerate(_LAKE101):
        ax.dot(k, v, "ink")
    ax.label(0, 312.7, "metres above the sea", "ink", 13, "start", dx=10, dy=-12)
    ax.label(0, 312, "the path", "done", 13, "start", dx=10, dy=14, bold=True)
    ax.label(12.4, 311.6, "seconds", "ink", 13, "end", dy=33)
    return f


@figure("au-shapes")
def _():
    f = Fig(700, 220, "Four small panels with one curve each. A rises and gets steeper. B rises and gets flatter. C falls, steeply at first and then less. D falls, slowly at first and then steeply.")
    shapes = (("A", lambda x: 0.4 + 0.9 * x * x), ("B", lambda x: 0.4 + 3.6 * math.sin(math.pi * x / 4)), ("C", lambda x: 0.4 + 0.9 * (2 - x) ** 2), ("D", lambda x: 0.4 + 3.6 * math.cos(math.pi * x / 4)))
    for i, (name, g) in enumerate(shapes):
        ax = Axes(f, (32 + i * 170, 48, 138, 130), (0, 2.1), (0, 4.4), grid=99, ticks=99, xname="", yname="", tick_labels=False)
        _under(ax, g, 0, 2, "path")
        ax.plot(g, "path", 3, domain=(0, 2))
        ax.label(1.05, 0, name, "ink", 16, dy=20, bold=True)
    return f


@figure("au-oil")
def _():
    f = Fig(660, 320, "The flow of the well in thousands of barrels a day against the days from 0 to 85. The vertical axis starts at 0. A straight line falls from 62 to 53. A dashed curve falls faster at first and then slowly, from 62 to 53, and stays below the line. Two level lines, at 62 and at 53, are the two walls.")
    ax = _panel(f, (64, 40, 440, 230), (0, 90), (0, 70), (10, 10), (0, 20, 40, 60, 80), (0, 20, 40, 60))
    ax.area([(0, 0), (0, 53), (85, 53), (85, 0)], "path")
    ax.area([(0, 53), (0, 62), (85, 62), (85, 53)], "warn")
    ax.seg(0, 62, 85, 53, "done", 2.6)
    ax.plot(lambda t: 52.7 + 9.3 * math.exp(-t / 25), "compare", 2, domain=(0, 85), dash=True)
    ax.label(85, 62, "upper wall: 5.27 million", "warn", 12.5, "start", dx=10, dy=-6, bold=True)
    ax.label(85, 57.5, "line: 4.89 million", "done", 12.5, "start", dx=10, bold=True)
    ax.label(85, 53, "lower wall: 4.51 million", "path", 12.5, "start", dx=10, dy=8, bold=True)
    ax.label(0, 70, "thousand barrels a day", "ink", 13, "start", dx=10, dy=-10)
    ax.label(90, 0, "days", "ink", 13, "end", dy=33)
    return f


@figure("au-ratio")
def _():
    f = Fig(680, 310, "The curve 1/x with two sets of four columns below it. The first stands between 1 and 2, the second between 5 and 10. The columns get wider from left to right, and each has the same proportion between its two ends, 1.19. The second set is five times as wide and five times as low as the first. All eight columns have the same area, 0.189.")
    ax = _panel(f, (50, 40, 600, 220), (0, 10.4), (0, 1.1), (1, 0.2), (1, 2, 3, 4, 5, 6, 7, 8, 9, 10), (0, 0.2, 0.4, 0.6, 0.8, 1))
    q = 2 ** 0.25
    for start, colour in ((1, "compare"), (5, "done")):
        for k in range(4):
            _column(ax, start * q**k, start * q ** (k + 1), 1 / (start * q**k), colour)
    ax.plot(lambda x: 1 / x, "path", 3, domain=(0.93, 10.2))
    ax.label(2.3, 0.72, "from 1 to 2: four columns of 0.189", "compare", 13, "start", bold=True)
    ax.label(5, 0.36, "from 5 to 10: four columns of 0.189", "done", 13, "start", bold=True)
    ax.label(0, 1.1, "1/*x*", "ink", 13, "start", dx=10, dy=-10)
    return f


@figure("au-drift")
def _():
    f = Fig(700, 300, "Three panels over ten seconds. First: the false acceleration, a level line at 0.171 metres per second squared, with the area below it shaded. Second: the error of the velocity, a straight line from 0 to 1.71 metres per second, with a dashed saw-tooth line that returns to 0 every two seconds and never exceeds 0.34. Third: the error of the location, a curve that bends upwards from 0 to 8.56 metres, with a dashed line that climbs in five small bows to 1.71 metres.")
    a = 0.171208
    panels = (("acceleration", (0, 0.2), 0.05, (0, 0.1, 0.2)), ("velocity", (0, 2), 0.5, (0, 1, 2)), ("location", (0, 10), 2.5, (0, 5, 10)))
    for i, (name, yr, gy, ys) in enumerate(panels):
        ax = _panel(f, (38 + i * 228, 48, 180, 196), (0, 10.4), yr, (2, gy), (0, 2, 4, 6, 8, 10), ys)
        fn = (lambda t: a, lambda t: a * t, lambda t: a * t * t / 2)[i]
        if i < 2:
            _under(ax, fn, 0, 10, "warn", 2)
        ax.plot(fn, "warn", 3, domain=(0, 10))
        if i == 1:
            f.poly([(ax.X(t), ax.Y(v)) for k in range(5) for t, v in ((2 * k, 0), (2 * k + 2, 2 * a))], "done", None, 2, dash=True)
        if i == 2:
            f.poly([(ax.X(2 * k + s / 5), ax.Y(2 * a * k + a * (s / 5) ** 2 / 2)) for k in range(5) for s in range(11)], "done", None, 2, dash=True)
        ax.label(5.2, yr[1], name, "ink", 14, dy=-22, bold=True)
        ax.label(10.4, 0, "seconds", "ink", 12.5, "end", dy=33)
        if i:
            ax.dot(10, fn(10), "warn")
            ax.label(10, fn(10), ("", "1.71 m/s", "8.56 m")[i], "warn", 12.5, "end", dx=-10, dy=-8, bold=True)
        else:
            ax.label(5, a, "0.171 m/s², always", "warn", 12.5, dy=-12, bold=True)
    return f


# -- 10.2 the definite integral --------------------------------------------------


def _hollow102(x):
    return x * x / 12


@figure("di-terrace")
def _():
    f = Fig(730, 290, "Two panels with the same cross-section. The terrace is the level line at the top. The ground leaves it at the left and curves down to a depth of 3 metres at a distance of 6 metres, where a wall stands. Left: the hollow is cut into six upright strips with slanting floors, 1 metre wide. Right: it is cut into three layers, 1 metre high, each reaching from the ground to the wall.")
    for i in range(2):
        ax = _panel(f, (54 + i * 340, 44, 276, 190), (0, 6), (-3.3, 0.35), (1, 1), (0, 1, 2, 3, 4, 5, 6), (0, -1, -2, -3), show, lambda v: show(-v))
        g = lambda x: -_hollow102(x)  # noqa: E731
        if i == 0:
            for k in range(6):
                ax.area([(k, 0), (k, g(k)), (k + 1, g(k + 1)), (k + 1, 0)], "compare")
                ax.seg(k, g(k), k + 1, g(k + 1), "compare", 1.6)
                ax.seg(k + 1, 0, k + 1, g(k + 1), "compare", 1.6)
        else:
            left = lambda y: math.sqrt(12 * y)  # noqa: E731
            for k in range(3):
                ax.area([(left(k), -k), (6, -k), (6, -k - 1), (left(k + 1), -k - 1)], ("done", "new", "done")[k])
                ax.seg(left(k), -k, 6, -k, "done", 1.6)
                ax.seg(left(k), -k, left(k + 1), -k - 1, "done", 1.6)
            for k, s in ((0, "6"), (1, "2.54"), (2, "1.10")):
                ax.label(6, -k, s + " m", "done", 12, "start", dx=9, dy=2, bold=True)
        ax.plot(g, "path", 3)
        ax.seg(6, 0.2, 6, -3.3, "ink", 4)
        ax.label(0, 0.35, ("Ana: columns", "Ben: layers")[i], ("compare", "done")[i], 13.5, "start", dx=10, dy=-14, bold=True)
        ax.label(6, -3.3, "metres from the terrace", "ink", 12.5, "end", dy=32)
        ax.label(1.5, -1.6, "ground", "path", 13)
    return f


@figure("di-squeeze")
def _():
    f = Fig(690, 300, "Two panels with the rising curve x squared over 12 from 0 to 6. Left: six pieces. The columns inside the curve are dark, and a light block stands on each of them up to the largest value in the piece. To the right of the curve all six light blocks are stacked into one column, 3 high and 1 wide. Right: the same with 24 pieces. The stacked column is again 3 high, but only a quarter as wide.")
    for i, n in enumerate((6, 24)):
        ax = _panel(f, (44 + i * 344, 44, 286, 200), (0, 7.6), (0, 3.2), (1, 1), (0, 1, 2, 3, 4, 5, 6), (0, 1, 2, 3))
        h = 6 / n
        for k in range(n):
            lo, hi = _hollow102(k * h), _hollow102(k * h + h)
            _column(ax, k * h, k * h + h, lo, "path", 0.8)
            for x, colour in ((k * h, "warn"), (6.4, "warn")):
                ax.area([(x, lo), (x, hi), (x + h, hi), (x + h, lo)], colour)
                for p, q in (((x, lo), (x, hi)), ((x, hi), (x + h, hi)), ((x + h, hi), (x + h, lo)), ((x, lo), (x + h, lo))):
                    ax.seg(*p, *q, colour, 0.8)
        ax.plot(_hollow102, "path", 3, domain=(0, 6))
        ax.label(0, 3.2, f"{n} pieces: {('4.58', '5.63')[i]} to {('7.58', '6.38')[i]}", "ink", 13.5, "start", dx=10, dy=-14, bold=True)
        ax.label(6.4 + h / 2, 3, "doubt", "warn", 12.5, dy=-10, bold=True)
    return f


@figure("di-who")
def _():
    f = Fig(700, 240, "Three small panels. First: a function with one jump, a low level piece and a high level piece. In the narrow piece around the jump a block marks the doubt. Second: a box between the heights 0 and 1, filled completely, with two dotted lines, one along the bottom and one along the top. Third: a curve that rises without end as it comes near the vertical axis, with an open question at the top.")
    for i in range(3):
        ax = Axes(f, (34 + i * 226, 44, 190, 150), (0, 2.1), (0, 3), grid=99, ticks=99, xname="", yname="", tick_labels=False)
        if i == 0:
            _column(ax, 0, 0.9, 0.8, "path", 0.8)
            _column(ax, 0.9, 1.1, 0.8, "path", 0.8)
            _column(ax, 1.1, 2, 2.2, "path", 0.8)
            ax.area([(0.9, 0.8), (0.9, 2.2), (1.1, 2.2), (1.1, 0.8)], "warn")
            ax.seg(0.9, 2.2, 1.1, 2.2, "warn", 1.4)
            ax.seg(0.9, 0.8, 0.9, 2.2, "warn", 1.4)
            ax.seg(0, 0.8, 1, 0.8, "path", 3)
            ax.seg(1, 2.2, 2, 2.2, "path", 3)
        elif i == 1:
            ax.area([(0, 0), (0, 2), (2, 2), (2, 0)], "warn")
            for k in range(41):
                ax.f.dot(ax.X(k / 20), ax.Y(2), "path", 2)
                ax.f.dot(ax.X(k / 20), ax.Y(0), "path", 2)
            ax.label(1, 1, "all of it is doubt", "warn", 13, bold=True)
        else:
            _under(ax, lambda x: 0.4 / x, 0.134, 2, "path")
            ax.plot(lambda x: 0.4 / x, "path", 3, domain=(0.134, 2))
            ax.label(0.2, 2.7, "how high?", "warn", 13, "start", dx=12, bold=True)
        ax.label(1.05, 0, ("one jump: yes", "jumps everywhere: no", "no ceiling: no")[i], "ink", 13.5, dy=22, bold=True)
    return f


@figure("di-signed")
def _():
    f = Fig(660, 300, "A curve over the axis from 0 to 10. From 0 to 2 a straight line falls from 2 to 0, a triangle with the area 2. From 2 to 6 a half circle hangs below the axis, with the radius 2 and the area minus 2 pi. From 6 to 10 a straight line rises from 0 to 3, a triangle with the area 6. Below: the integral is 2 minus 6.28 plus 6, which is 1.72.")
    ax = _panel(f, (40, 34, 590, 220), (0, 10.6), (-2.3, 3.4), (1, 1), (), (-2, -1, 0, 1, 2, 3))
    circle = lambda x: -math.sqrt(max(0, 4 - (x - 4) ** 2))  # noqa: E731
    ax.area([(0, 0), (0, 2), (2, 0)], "done")
    _under(ax, circle, 2, 6, "warn")
    ax.area([(6, 0), (10, 3), (10, 0)], "done")
    ax.seg(0, 2, 2, 0, "path", 3)
    ax.plot(circle, "path", 3, domain=(2, 6))
    ax.seg(6, 0, 10, 3, "path", 3)
    ax.label(0.62, 0.55, "+2", "done", 16, bold=True)
    ax.label(4, -0.95, "−2π", "warn", 16, bold=True)
    ax.label(8.8, 0.9, "+6", "done", 16, bold=True)
    for v in (2, 6, 10):
        ax.label(v, 0, str(v), "muted", 12, dx=6 if v == 2 else 0, dy=15 if v == 10 else -14)
    ax.label(3.2, 2.6, "2 − 6.28 + 6 = 1.72", "ink", 15, bold=True)
    return f


@figure("di-rules")
def _():
    f = Fig(700, 400, "Six small panels. First: the area from a to b and the area from b to c lie side by side below one curve. Second: a curve g stands on top of a curve f. Third: a curve that is the same on both sides of the vertical axis, with two equal areas. Fourth: a curve that is turned over on the left side, with one area above and one below the axis. Fifth: a hump and the same hump further to the right. Sixth: a wavy curve between a low level line m and a high level line M.")
    hump = lambda x: 2.2 * math.exp(-1.6 * (x - 1) ** 2)  # noqa: E731
    titles = ("one after the other", "columns on columns", "even: twice", "odd: zero", "shifted: the same", "between floor and ceiling")
    for i in range(6):
        x0, y0 = 26 + (i % 3) * 228, 34 + (i // 3) * 194
        sym = i in (2, 3)
        ax = Axes(f, (x0, y0, 196, 124), (-2.1, 2.1) if sym else (0, 4.2), (-1.7, 1.7) if i == 3 else (0, 3.2), grid=99, ticks=99, xname="", yname="", tick_labels=False)
        if i == 0:
            g = lambda x: 1.3 + 0.8 * math.sin(1.5 * x)  # noqa: E731
            _under(ax, g, 0.5, 2.2, "path")
            _under(ax, g, 2.2, 3.8, "done")
            ax.plot(g, "ink", 2.4, domain=(0.3, 4))
            for v, s in ((0.5, "*a*"), (2.2, "*b*"), (3.8, "*c*")):
                ax.label(v, 0, s, "ink", 13, dy=13)
        elif i == 1:
            g = lambda x: 0.8 + 0.15 * x  # noqa: E731
            k = lambda x: g(x) + 0.5 + 0.6 * math.sin(x)  # noqa: E731
            _under(ax, k, 0.4, 3.8, "done")
            _under(ax, g, 0.4, 3.8, "path")
            ax.plot(g, "path", 2.4, domain=(0.4, 3.8))
            ax.plot(k, "done", 2.4, domain=(0.4, 3.8))
            ax.label(2.1, 0.55, "*f*", "path", 14)
            ax.label(1.6, 1.55, "*g*", "done", 14)
        elif i == 2:
            g = lambda x: 0.5 + 0.55 * x * x  # noqa: E731
            _under(ax, g, -1.9, 0, "path")
            _under(ax, g, 0, 1.9, "path")
            ax.plot(g, "path", 2.6, domain=(-1.9, 1.9))
        elif i == 3:
            g = lambda x: 0.7 * x + 0.3 * math.sin(3 * x)  # noqa: E731
            _under(ax, g, -1.9, 0, "warn")
            _under(ax, g, 0, 1.9, "done")
            ax.plot(g, "ink", 2.6, domain=(-1.9, 1.9))
            ax.label(-1.2, -0.42, "−", "warn", 17, bold=True)
            ax.label(1.2, 0.4, "+", "done", 17, bold=True)
        elif i == 4:
            _under(ax, hump, 0.1, 1.9, "path")
            _under(ax, lambda x: hump(x - 2.1), 2.2, 4, "path")
            ax.plot(hump, "path", 2.6, domain=(0, 2))
            ax.plot(lambda x: hump(x - 2.1), "path", 2.6, domain=(2.1, 4.1))
            ax.f.line(ax.X(1.2), ax.Y(2.75), ax.X(3), ax.Y(2.75), "ink", 1.4, arrow=True)
            ax.label(2.1, 2.75, "*s*", "ink", 13, dy=-10)
        else:
            g = lambda x: 1.7 + 0.8 * math.sin(2.1 * x + 0.3)  # noqa: E731
            ax.area([(0.3, 0), (0.3, 2.5), (3.9, 2.5), (3.9, 0)], "warn")
            ax.area([(0.3, 0), (0.3, 0.9), (3.9, 0.9), (3.9, 0)], "path")
            ax.seg(0.3, 2.5, 3.9, 2.5, "warn", 1.8)
            ax.seg(0.3, 0.9, 3.9, 0.9, "path", 1.8)
            ax.plot(g, "ink", 2.6, domain=(0.3, 3.9))
            ax.label(3.9, 2.5, "*M*", "warn", 13, "start", dx=4)
            ax.label(3.9, 0.9, "*m*", "path", 13, "start", dx=4)
        f.text(x0 + 98, y0 + 124 + 27, titles[i], "ink", 13, bold=True)
    return f


@figure("di-fermat")
def _():
    f = Fig(660, 310, "The curve of the square root from 0 to 10 with columns below and slightly above it. The first column from the right reaches from 8 to 10, the next from 6.4 to 8, then from 5.12 to 6.4 and so on. The columns get narrower and lower towards 0, always in the same proportion. The three largest are labelled with their widths 2, 1.6 and 1.28.")
    ax = _panel(f, (46, 30, 584, 220), (0, 10.4), (0, 3.6), (1, 1), (0, 2, 4, 6, 8, 10), (0, 1, 2, 3))
    x = 10
    for k in range(22):
        _column(ax, 0.8 * x, x, math.sqrt(x), "path" if k % 2 else "compare", 0.8)
        if k < 3:
            ax.label(0.9 * x, 0, show(0.2 * x), "ink", 13, dy=-16, bold=True)
        x *= 0.8
    ax.plot(math.sqrt, "ink", 3, domain=(0, 10.2), samples=800)
    ax.label(1.2, 3.35, "each column is 0.716 times the one to its right", "ink", 13, "start")
    ax.label(0, 3.6, "√*x*", "ink", 13, "start", dx=10, dy=-6)
    return f


@figure("di-pool")
def _():
    f = Fig(700, 310, "Two panels. Left: the difference between water and air over 24 hours, a cosine wave around the level 12, between 6 and 18. The area between the wave and the level line is shaded, above it from 0 to 6 and from 18 to 24, below it from 6 to 18, and the two are equal. Right: one hump of a cosine from −6 to 6 hours with the height 1. A triangle fits inside it. Two level lines at the height 0.71, one for each half, belong to two tangents that pass above the hump.")
    d = lambda s: 12 + 6 * math.cos(math.pi * s / 12)  # noqa: E731
    ax = _panel(f, (46, 44, 290, 210), (0, 24.6), (0, 20), (3, 2), (0, 6, 12, 18, 24), (0, 6, 12, 18))
    ax.area([(0, 12)] + [(s / 5, d(s / 5)) for s in range(31)] + [(6, 12)], "done")
    ax.area([(6, 12)] + [(s / 5, d(s / 5)) for s in range(30, 91)] + [(18, 12)], "warn")
    ax.area([(18, 12)] + [(s / 5, d(s / 5)) for s in range(90, 121)] + [(24, 12)], "done")
    ax.seg(0, 12, 24, 12, "ink", 1.6, dash=True)
    ax.plot(d, "path", 3, domain=(0, 24))
    ax.label(12, 12, "mean 12", "ink", 12.5, dy=-10)
    ax.label(0, 20, "degrees", "ink", 13, "start", dx=8, dy=-12)
    ax.label(24.6, 0, "hours after 4 o'clock", "ink", 12.5, "end", dy=33)
    c = lambda s: math.cos(math.pi * s / 12)  # noqa: E731
    bx = _panel(f, (404, 44, 270, 210), (-6.4, 6.4), (0, 1.25), (2, 0.25), (-6, -3, 0, 3, 6), (0, 0.5, 1))
    m = c(3)
    slope = -math.pi / 12 * math.sin(math.pi / 4)
    bx.area([(-6, 0), (0, 1), (6, 0)], "done")
    bx.plot(c, "path", 3, domain=(-6, 6))
    bx.seg(-6, 0, 0, 1, "done", 1.8)
    bx.seg(0, 1, 6, 0, "done", 1.8)
    for sign in (-1, 1):
        bx.seg(0, m - 3 * slope, sign * 6, m + 3 * slope, "warn", 1.8)
        bx.seg(0, m, sign * 6, m, "warn", 1.4, dash=True)
        bx.dot(sign * 3, m, "warn")
    bx.label(6.2, m, "0.71", "warn", 12.5, "end", dy=-10, bold=True)
    bx.label(0, 0.3, "triangle: 6", "done", 13.5, bold=True)
    bx.label(-6.4, 1.25, "tangents: 8.49", "warn", 13, "start", dx=0, dy=-12, bold=True)
    bx.label(6.4, 0, "hours", "ink", 12.5, "end", dy=33)
    return f


@figure("di-plate")
def _():
    f = Fig(660, 320, "The force on the plate in newtons against the time in seconds, straight lines between six readings: 700 at 0, 350 at 0.15, 700 at 0.30, 1,650 at 0.45, 1,500 at 0.60 and 0 at 0.70. A dashed level line at 700 is the weight. The area below this line, from 0 to 0.30 and at the very end, is shaded and marked −52.5 and −16. The large area above it is marked +224.")
    ax = _panel(f, (66, 36, 560, 230), (0, 0.76), (0, 1800), (0.05, 200), (0, 0.15, 0.3, 0.45, 0.6, 0.7), (0, 400, 800, 1200, 1600), show, _thousands)
    pts = ((0, 700), (0.15, 350), (0.3, 700), (0.45, 1650), (0.6, 1500), (0.7, 0))
    z = 0.6 + 0.1 * 800 / 1500
    ax.area([(0, 700), (0.15, 350), (0.3, 700)], "warn")
    ax.area([(0.3, 700), (0.45, 1650), (0.6, 1500), (z, 700)], "done")
    ax.area([(z, 700), (0.7, 0), (0.7, 700)], "warn")
    ax.seg(0, 700, 0.7, 700, "ink", 1.6, dash=True)
    f.poly([(ax.X(t), ax.Y(v)) for t, v in pts], "path", None, 3)
    for t, v in pts:
        ax.dot(t, v, "ink")
    ax.label(0.15, 590, "−52.5", "warn", 14.5, bold=True)
    ax.label(0.48, 1130, "+224", "done", 17, bold=True)
    ax.label(0.7, 520, "−16", "warn", 14.5, "start", dx=6, bold=True)
    ax.label(0.01, 700, "weight", "ink", 13, "start", dy=-12)
    ax.label(0, 1800, "newtons", "ink", 13, "start", dx=10, dy=-10)
    ax.label(0.76, 0, "seconds", "ink", 13, "end", dy=33)
    return f


@figure("di-tariff")
def _():
    f = Fig(660, 440, "Three panels below each other over the hours 0 to 24, all with level pieces. Top: the price, 0.10 euros until 6, 0.30 until 17, 0.60 until 21, then 0.30. Middle: the power, 0.2 kilowatts until 6, 0.4 until 17, 2.0 until 21, then 0.6. Bottom: their product, 0.02, 0.12, 1.20 and 0.18 euros per hour. The areas of its pieces are 0.12, 1.32, 4.80 and 0.54 euros.")
    hours, p, w = (0, 6, 17, 21, 24), (0.1, 0.3, 0.6, 0.3), (0.2, 0.4, 2.0, 0.6)
    rows = ((p, 0.7, (0, 0.3, 0.6), "price: euros per kilowatt-hour", "compare"), (w, 2.3, (0, 1, 2), "power: kilowatts", "path"), ([a * b for a, b in zip(p, w)], 1.4, (0, 0.6, 1.2), "cost: euros per hour", "warn"))
    for i, (vals, top, ys, title, colour) in enumerate(rows):
        ax = _panel(f, (56, 34 + i * 138, 570, 84), (0, 24.5), (0, top), (2, ys[1]), (0, 6, 12, 17, 21, 24), ys)
        for a, b, v in zip(hours, hours[1:], vals):
            _column(ax, a, b, v, colour, 2)
        ax.label(0, top, title, colour, 13, "start", dx=10, dy=-10, bold=True)
        if i == 2:
            for a, b, v, s in zip(hours, hours[1:], vals, ("0.12", "1.32", "4.80", "0.54")):
                ax.label((a + b) / 2, min(v, 0.5), s, "ink", 13, dy=-11 if v < 1 else 0, bold=True)
    return f


@figure("di-flood")
def _():
    f = Fig(660, 290, "The flow of a river in cubic metres per second over 26 hours. It stands at 20, rises along a straight line to 140 at hour 6 after the start of the storm and falls back to 20 at hour 21. A dashed line at 80 cuts off the tip of the triangle, from hour 3 to hour 13.5. The tip is marked with 1.13 million cubic metres.")
    ax = _panel(f, (58, 34, 570, 200), (-2, 24), (0, 150), (2, 20), (0, 3, 6, 13.5, 21), (0, 20, 80, 140))
    ax.area([(0, 20), (3, 80), (13.5, 80), (21, 20)], "path")
    ax.area([(3, 80), (6, 140), (13.5, 80)], "warn")
    ax.seg(-2, 80, 24, 80, "ink", 1.6, dash=True)
    f.poly([(ax.X(t), ax.Y(v)) for t, v in ((-2, 20), (0, 20), (6, 140), (21, 20), (24, 20))], "path", None, 3)
    ax.label(7.2, 98, "basin: 1.13 million m³", "warn", 13, dy=0, bold=True)
    ax.label(9.5, 50, "carried by the bed", "path", 13, bold=True)
    ax.label(24, 80, "the bed is full", "ink", 12.5, "end", dy=-10)
    ax.label(0, 150, "cubic metres per second", "ink", 13, "start", dx=10, dy=-10)
    ax.label(24, 0, "hours", "ink", 13, "end", dy=33)
    return f


@figure("di-wait")
def _():
    f = Fig(700, 310, "Two panels. Left: ten level bars on top of each other, each a tenth high, sorted by length, the longest at the bottom. An upright dashed line at 8 minutes meets three of them. Right: the share of callers still waiting, falling from 1 at 0 minutes through 0.7, 0.4, 0.2 and 0.05 to 0 at 30 minutes, joined by straight lines. The area below is shaded and marked 6.35 minutes.")
    ax = _panel(f, (46, 40, 290, 210), (0, 21), (0, 1.05), (5, 0.1), (0, 5, 10, 15, 20), (0, 0.5, 1))
    for k, t in enumerate((19, 13, 9, 6, 4.5, 3.5, 2.5, 1.8, 1.2, 0.6)):
        ax.area([(0, k / 10), (t, k / 10), (t, k / 10 + 0.1), (0, k / 10 + 0.1)], "path" if k % 2 else "done")
        ax.seg(t, k / 10, t, k / 10 + 0.1, "ink", 2)
        ax.seg(0, k / 10 + 0.1, t, k / 10 + 0.1, "ink", 0.7)
    ax.seg(8, 0, 8, 1, "warn", 1.8, dash=True)
    ax.label(8, 0.72, "still waiting after 8: three", "warn", 12.5, "start", dx=8, bold=True)
    ax.label(0, 1.05, "callers", "ink", 13, "start", dx=8, dy=-10)
    ax.label(21, 0, "minutes", "ink", 12.5, "end", dy=33)
    pts = ((0, 1), (2, 0.7), (5, 0.4), (10, 0.2), (20, 0.05), (30, 0))
    bx = _panel(f, (394, 40, 280, 210), (0, 31), (0, 1.05), (5, 0.1), (0, 2, 5, 10, 20, 30), (0, 0.5, 1))
    bx.area([(0, 0), *pts], "path")
    f.poly([(bx.X(t), bx.Y(v)) for t, v in pts], "path", None, 3)
    for t, v in pts:
        bx.dot(t, v, "ink")
    bx.label(8, 0.55, "area: 6.35 minutes", "path", 14, "start", bold=True)
    bx.label(0, 1.05, "share still waiting", "ink", 13, "start", dx=8, dy=-10)
    bx.label(31, 0, "minutes", "ink", 12.5, "end", dy=33)
    return f


@figure("di-gini")
def _():
    f = Fig(690, 330, "Two square panels with the share of the people on the lower edge and the share of the income on the left edge, both from 0 to 1, and a diagonal. Left: the curve x squared below the diagonal, with dots at 0.2, 0.4, 0.6 and 0.8 joined by straight lines, and the area between the diagonal and the lines shaded. Right: two broken lines. One goes from the corner through the point 0.8 and 0.5 to the upper right corner. The other stays at 0 until 0.3 and then rises straight to the upper right corner.")
    for i in range(2):
        ax = _panel(f, (52 + i * 336, 34, 240, 240), (0, 1), (0, 1), (0.2, 0.2), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.2, 0.4, 0.6, 0.8, 1))
        if i == 0:
            pts = [(k / 5, (k / 5) ** 2) for k in range(6)]
            ax.area(pts, "warn")
            ax.plot(lambda x: x * x, "path", 3)
            f.poly([(ax.X(x), ax.Y(y)) for x, y in pts], "warn", None, 1.6)
            for x, y in pts[1:5]:
                ax.dot(x, y, "ink")
            ax.label(0.52, 0.41, "0.16", "warn", 14, bold=True)
            ax.label(0.97, 0.1, "*L*(*x*) = *x*²", "path", 14, "end")
        else:
            for pts, colour in ((((0, 0), (0.8, 0.5), (1, 1)), "compare"), (((0, 0), (0.3, 0), (1, 1)), "done")):
                f.poly([(ax.X(x), ax.Y(y)) for x, y in pts], colour, None, 3)
            ax.dot(0.8, 0.5, "compare")
            ax.dot(0.3, 0, "done")
            ax.label(0.03, 0.88, "both: 0.3", "ink", 14, "start", bold=True)
        ax.seg(0, 0, 1, 1, "muted", 1.6, dash=True)
        ax.label(0, 1, "share of the income", "ink", 12.5, "start", dx=8, dy=-14)
        ax.label(1, 0, "share of the people, poorest first", "ink", 12.5, "end", dy=33)
    return f


@figure("di-needle")
def _():
    f = Fig(700, 300, "Left: three floor boards, separated by upright lines, with a toothpick as long as a board is wide lying across one of the lines. Its angle to the line is marked theta, and an arrow below shows the width that it covers, d times the sine of theta. Right: a box, 180 degrees wide and d high, with the hump of the sine in it. The area below the hump is shaded and marked crosses. The corners above it are marked misses.")
    d, x0 = 84, 40
    for k in range(4):
        f.line(x0 + k * d, 36, x0 + k * d, 230, "ink", 2)
    th = math.radians(50)
    ax0, ay0 = x0 + 1.55 * d, 190
    bx0, by0 = ax0 + d * math.sin(th), ay0 - d * math.cos(th)
    f.line(ax0, ay0, bx0, by0, "warn", 6)
    f.line(ax0, ay0, ax0, ay0 - 60, "muted", 1.4, dash=True)
    f.arc(ax0, ay0, 34, 40, 90, "ink", 1.6)
    f.text(ax0 + 17, ay0 - 47, "θ", "ink", 15)
    f.brace(ax0, bx0, ay0 + 14, "", "warn")
    f.text(bx0 + 10, ay0 + 20, "*d* sin θ", "warn", 13, "start")
    f.brace(x0, x0 + d, 236, "*d*")
    ax = _panel(f, (394, 40, 276, 190), (0, math.pi), (0, 1), (math.pi / 6, 0.25), (0, math.pi / 2, math.pi), (0, 1), lambda v: f"{math.degrees(v):.0f}°", lambda v: "0" if v == 0 else "*d*")
    ax.area([(0, 0), (0, 1), (math.pi, 1), (math.pi, 0)], "path")
    _under(ax, math.sin, 0, math.pi, "warn")
    ax.plot(math.sin, "warn", 3)
    for s, t in ((0.21, 0.33), (0.52, 0.12), (0.8, 0.51), (1.1, 0.8), (1.3, 0.25), (1.6, 0.62), (1.9, 0.41), (2.2, 0.7), (2.5, 0.22), (2.75, 0.61), (0.3, 0.8), (2.95, 0.45), (0.45, 0.62), (2.4, 0.88), (1.0, 0.14)):
        ax.f.dot(ax.X(s), ax.Y(t), "ink", 3)
    ax.label(math.pi / 2, 0.4, "crosses", "warn", 14, dy=8, bold=True)
    ax.label(0.03, 0.93, "misses", "path", 13, "start", dx=2, bold=True)
    ax.label(0, 1, "distance to the next joint", "ink", 12.5, "start", dx=8, dy=-14)
    ax.label(math.pi, 0, "angle θ", "ink", 12.5, "end", dy=33)
    return f


@figure("di-roc")
def _():
    f = Fig(660, 400, "A square of ten by ten small squares. A staircase climbs from the lower left corner to the upper right: up two, right one, up three, right two, up one, right one, up one, right one, up one, right three, up one, right one, up one, right one. The 68 small squares below the staircase are shaded. Over the columns stand their heights: 2, 5, 5, 6, 7, 8, 8, 8, 9, 10. Beside the rows, from the bottom to the top, stand their lengths: 10, 10, 9, 9, 9, 7, 6, 5, 2, 1.")
    x0, y0, c = 120, 48, 29
    order = "ppnpppnnpnpnpnnnpnpn"
    heights = [order[:i].count("p") for i, k in enumerate(order) if k == "n"]
    lengths = [order[i:].count("n") for i, k in enumerate(order) if k == "p"]
    for j, h in enumerate(heights):
        for i in range(10):
            f.rect(x0 + j * c, y0 + (9 - i) * c, c, c, "muted", "path" if i < h else None, 0.8)
        f.text(x0 + (j + 0.5) * c, y0 - 12, str(h), "compare", 13, bold=True)
    for i, n in enumerate(lengths):
        f.text(x0 + 10 * c + 14, y0 + (9.5 - i) * c, str(n), "done", 13, bold=True)
    pts, x, y = [(x0, y0 + 10 * c)], x0, y0 + 10 * c
    for k in order:
        x, y = (x + c, y) if k == "n" else (x, y - c)
        pts.append((x, y))
    f.poly(pts, "path", None, 3.5)
    f.text(x0 + 5 * c, y0 - 32, "heights of the columns: 68", "compare", 13, bold=True)
    f.text(x0 + 10 * c + 34, y0 + 4.6 * c, "lengths of the", "done", 13, "start", bold=True)
    f.text(x0 + 10 * c + 34, y0 + 5.2 * c, "layers: 68", "done", 13, "start", bold=True)
    f.text(x0 + 5 * c, y0 + 10 * c + 18, "well people, by score", "ink", 13)
    f.text(x0 - 12, y0 + 5 * c, "ill people,", "ink", 13, "end")
    f.text(x0 - 12, y0 + 5 * c + 17, "by score", "ink", 13, "end")
    return f


# -- 10.3 the fundamental theorem of calculus -------------------------------------


def _road103(x):
    """The gradient of the road, in metres per kilometre."""
    return 30 * x - 3 * x * x


def _pass103(x):
    """Its height above the village, in metres."""
    return 15 * x * x - x**3


@figure("ft-road")
def _():
    f = Fig(680, 470, "Two panels above each other over the distance from 0 to 12 kilometres. Top: the gradient of the road. It rises from 0 to 75 at 5 kilometres, falls to 0 at 10 and to −72 at 12. The area above the axis is marked +500, the small area below it −68. Bottom: the height above the village. It rises, most steeply at 5 kilometres, to 500 metres at 10 kilometres, the pass, and falls to 432 metres at 12.")
    ax = _panel(f, (64, 40, 580, 170), (0, 12.4), (-80, 90), (1, 20), (0, 2, 4, 5, 6, 8, 10, 12), (-60, 0, 40, 80))
    _under(ax, _road103, 0, 10, "done")
    _under(ax, _road103, 10, 12, "warn")
    ax.plot(_road103, "path", 3, domain=(0, 12))
    ax.label(4.6, 30, "+500", "done", 18, bold=True)
    ax.label(11.5, -22, "−68", "warn", 14, bold=True)
    ax.label(0, 90, "gradient g, metres per kilometre", "path", 13, "start", dx=10, dy=-12, bold=True)
    bx = _panel(f, (64, 270, 580, 150), (0, 12.4), (0, 540), (1, 100), (0, 2, 4, 5, 6, 8, 10, 12), (0, 200, 400))
    bx.plot(_pass103, "active", 3, domain=(0, 12))
    for x, s, anchor, dx, dy in ((5, "250, steepest", "end", -12, -4), (10, "pass: 500", "middle", 0, 18), (12, "432", "middle", -4, 20)):
        bx.dot(x, _pass103(x), "ink")
        bx.label(x, _pass103(x), s, "ink", 12.5, anchor, dx=dx, dy=dy, bold=True)
    bx.label(0, 540, "height A, metres above the village", "active", 13, "start", dx=10, dy=-10, bold=True)
    bx.label(12.4, 0, "kilometres from the village", "ink", 12.5, "end", dy=33)
    for x in (5, 10):
        f.line(ax.X(x), ax.Y(-80), bx.X(x), bx.Y(_pass103(x)), "muted", 1.2, dash=True)
    return f


@figure("ft-strip")
def _():
    f = Fig(660, 300, "Two panels. Left: a wavy curve f with the area from a to x shaded, and next to it a narrow strip from x to x plus h. Right: this strip, much enlarged. The curve goes up and down in it. A box with a level top has the same area as the strip. Its top meets the curve at a place c between x and x plus h.")
    w = lambda x: 2.2 + 0.7 * math.sin(1.3 * x) + 0.25 * math.sin(5 * x)  # noqa: E731
    ax = Axes(f, (44, 44, 280, 200), (0, 6), (0, 3.6), grid=99, ticks=99, xname="", yname="", tick_labels=False)
    _under(ax, w, 0.6, 4, "done")
    _under(ax, w, 4, 4.5, "active")
    ax.plot(w, "path", 3, domain=(0.2, 5.8))
    ax.label(2.3, 1.1, "*A*(*x*)", "done", 17, bold=True)
    for x, s in ((0.6, "*a*"), (3.93, "*x*"), (4.75, "*x* + *h*")):
        ax.label(x, 0, s, "ink", 13, dy=16)
    ax.label(1, w(1), "*f*", "path", 16, dy=-16, bold=True)
    z = lambda x: 2 + 0.75 * math.sin(2.6 * x + 0.4) + 0.25 * x  # noqa: E731
    n = 400
    mean = sum(z(3 * (k + 0.5) / n) for k in range(n)) / n
    c = next(3 * k / n for k in range(n) if k > 100 and (z(3 * k / n) - mean) * (z(3 * (k + 1) / n) - mean) <= 0)
    bx = Axes(f, (392, 44, 240, 200), (0, 3), (0, 3.9), grid=99, ticks=99, xname="", yname="", tick_labels=False)
    _under(bx, z, 0, 3, "active")
    bx.plot(z, "path", 3, domain=(0, 3))
    bx.seg(0, mean, 3, mean, "warn", 2.4)
    bx.seg(3, 0, 3, mean, "warn", 1.6)
    bx.seg(c, 0, c, mean, "warn", 1.6, dash=True)
    bx.dot(c, mean, "warn")
    for x, s in ((0, "*x*"), (c, "*c*"), (2.95, "*x* + *h*")):
        bx.label(x, 0, s, "warn" if x == c else "ink", 13.5, dy=16, bold=x == c)
    bx.label(2, 0.8, "strip = *h* · *f*(*c*)", "ink", 13.5, bold=True)
    return f


@figure("ft-shift")
def _():
    f = Fig(660, 310, "Four copies of one curve, shifted up and down. At a and at b there are vertical lines. On each curve a bracket shows the rise from a to b, and all four rises are equal.")
    g = lambda x: 0.55 * (x - 1.2 * math.cos(1.1 * x))  # noqa: E731
    ax = Axes(f, (50, 24, 560, 240), (0, 6.6), (-1.2, 6.8), grid=99, ticks=99, xname="", yname="", tick_labels=False)
    a, b = 1.2, 5
    for x, s in ((a, "*a*"), (b, "*b*")):
        ax.seg(x, -1.2, x, 6.7, "muted", 1.2, dash=True)
        ax.label(x, 0, s, "ink", 15, dx=-11, dy=15, bold=True)
    for i, c in enumerate((-0.5, 0.75, 2, 3.25)):
        h = lambda x, c=c: g(x) + c  # noqa: E731
        ax.plot(h, "active", 2.8, domain=(0.1, 6.2))
        ax.seg(a, h(a), b, h(a), "done", 1.4, dash=True)
        ax.seg(b, h(a), b, h(b), "done", 4)
        ax.dot(a, h(a), "ink")
        ax.dot(b, h(b), "ink")
    ax.label(b, 1.3, "always", "done", 13.5, "start", dx=12, bold=True)
    ax.label(b, 0.7, "*F*(*b*) − *F*(*a*)", "done", 13.5, "start", dx=12, bold=True)
    return f


@figure("ft-collapse")
def _():
    f = Fig(690, 320, "Left: the gradient curve from 0 to 10 with five columns, 2 kilometres wide, and in each the number of metres that the road rises on it: 52, 124, 148, 124 and 52. Right: the height curve of the road. The same five numbers stand as upright steps of a staircase that follows the curve. At the right edge the five steps are stacked on each other and reach from 0 to 500.")
    cuts = (0, 2, 4, 6, 8, 10)
    tones = ("path", "done", "compare", "active", "new")
    ax = _panel(f, (46, 40, 260, 230), (0, 10.4), (0, 86), (2, 20), cuts, (0, 40, 80))
    bx = _panel(f, (386, 40, 230, 230), (0, 10.4), (0, 540), (2, 100), cuts, (0, 100, 300, 500))
    ax.plot(_road103, "ink", 2.4, domain=(0, 10))
    for tone, u, v in zip(tones, cuts, cuts[1:]):
        rise = _pass103(v) - _pass103(u)
        _column(ax, u, v, rise / 2, tone, 1.6)
        ax.label((u + v) / 2, 8, f"{rise:.0f}", tone, 14, bold=True)
        bx.seg(u, _pass103(u), v, _pass103(u), "muted", 1.2, dash=True)
        bx.seg(v, _pass103(u), v, _pass103(v), tone, 5)
        top, low = bx.Y(_pass103(v)), bx.Y(_pass103(u))
        f.rect(640, top, 26, low - top, tone, tone, 1.4)
        f.text(653, (top + low) / 2, f"{rise:.0f}", tone, 12.5, bold=True)
    ax.plot(_road103, "ink", 2.4, domain=(0, 10))
    bx.plot(_pass103, "ink", 2.4, domain=(0, 10))
    ax.label(0, 86, "gradient × 2 km", "ink", 13, "start", dx=8, dy=-12, bold=True)
    bx.label(0, 540, "height", "ink", 13, "start", dx=8, dy=-12, bold=True)
    f.text(653, 30, "500", "ink", 14, bold=True)
    return f


@figure("ft-window")
def _():
    f = Fig(660, 270, "A curve and a window under it from the place v to the place u. The window is shaded. At its front, on the right, a narrow strip is marked with a plus. At its back, on the left, a narrow strip is marked with a minus. An arrow shows that the window moves to the right.")
    w = lambda x: 2.1 + 0.9 * math.sin(0.9 * x + 0.3)  # noqa: E731
    ax = Axes(f, (40, 44, 580, 170), (0, 8), (0, 3.4), grid=99, ticks=99, xname="", yname="", tick_labels=False)
    _under(ax, w, 1.8, 5.6, "path")
    _under(ax, w, 1.4, 1.8, "warn")
    _under(ax, w, 5.6, 6, "done")
    ax.plot(w, "ink", 2.8, domain=(0.2, 7.8))
    ax.label(1.6, 1.3, "−", "warn", 24, bold=True)
    ax.label(5.8, 0.75, "+", "done", 24, bold=True)
    ax.label(3.7, 0.9, "stays", "path", 14.5, bold=True)
    ax.label(1.4, 0, "back *v*", "ink", 13.5, dy=17)
    ax.label(5.6, 0, "front *u*", "ink", 13.5, dy=17)
    ax.seg(3, 3.3, 4.6, 3.3, "ink", 2, arrow=True)
    ax.label(3.8, 3.3, "moves on", "ink", 13, dy=-13)
    return f


@figure("ft-hole")
def _():
    f = Fig(690, 300, "Left: the curve 1 over x squared from −1 to 1. It is positive everywhere and shoots up without end on both sides of 0. The area below it is shaded, with a question mark. Right: the curve −1 over x. On the left it rises from 1 at −1 to infinity. On the right it comes from minus infinity and rises to −1 at 1. The two end points are marked, and an arrow shows that the right one lies 2 lower.")
    ax = _panel(f, (46, 36, 270, 220), (-1.15, 1.15), (0, 16), (0.5, 4), (-1, 0, 1), (0, 4, 8, 12))
    g = lambda x: 1 / (x * x)  # noqa: E731
    for a, b in ((-1, -0.25), (0.25, 1)):
        _under(ax, g, a, b, "done")
        ax.plot(g, "path", 3, domain=(a, b))
    ax.area([(-0.25, 0), (-0.25, 16), (0.25, 16), (0.25, 0)], "warn")
    ax.label(0, 6, "?", "warn", 26, bold=True)
    ax.label(0.62, 9, "1/*x*²", "path", 15, bold=True)
    bx = _panel(f, (386, 36, 270, 220), (-1.15, 1.15), (-9, 9), (0.5, 3), (-1, 0, 1), (-6, 0, 6))
    k = lambda x: -1 / x  # noqa: E731
    bx.plot(k, "active", 3, domain=(-1, -0.112))
    bx.plot(k, "active", 3, domain=(0.112, 1))
    bx.seg(0, -9, 0, 9, "warn", 1.8, dash=True)
    bx.seg(-1, 1, 1, 1, "muted", 1.2, dash=True)
    bx.seg(1, 1, 1, -1, "warn", 3)
    bx.dot(-1, 1, "ink")
    bx.dot(1, -1, "ink")
    bx.label(1, 1, "−2", "warn", 15, dy=-14, bold=True)
    bx.label(-0.62, 5, "−1/*x*", "active", 15, bold=True)
    return f


@figure("ft-secant")
def _():
    f = Fig(620, 300, "One piece of a rising curve F between two cuts. The chord joins its two ends. At a place c between the cuts the tangent is parallel to the chord. The upright side of the triangle under the chord is the rise, and it is marked f of c times the width.")
    g = lambda x: 0.5 + 0.2 * x + 0.13 * x * x  # noqa: E731
    ax = Axes(f, (44, 26, 480, 220), (0, 6.2), (0, 6), grid=99, ticks=99, xname="", yname="", tick_labels=False)
    a, b = 1.2, 5.2
    c = (a + b) / 2
    s = (g(b) - g(a)) / (b - a)
    ax.plot(g, "path", 3, domain=(0.1, 5.8))
    ax.seg(a, g(a), b, g(b), "done", 2.4)
    ax.seg(a, g(a), b, g(a), "done", 1.4, dash=True)
    ax.seg(b, g(a), b, g(b), "done", 4)
    ax.seg(c - 1.5, g(c) - 1.5 * s, c + 1.5, g(c) + 1.5 * s, "warn", 2.4)
    ax.dot(c, g(c), "warn")
    ax.seg(c, 0, c, g(c), "warn", 1.2, dash=True)
    for x, t in ((a, "start"), (c, "*c*"), (b, "end")):
        ax.label(x, 0, t, "warn" if x == c else "ink", 14, dy=16, bold=x == c)
    ax.label(5.7, g(5.7), "*F*", "path", 17, "start", dx=6, dy=4, bold=True)
    ax.label(b, (g(a) + g(b)) / 2, "rise =", "done", 13.5, "start", dx=12, dy=-9, bold=True)
    ax.label(b, (g(a) + g(b)) / 2, "*f*(*c*) · width", "done", 13.5, "start", dx=12, dy=9, bold=True)
    return f
@figure("ft-heater")
def _():
    f = Fig(660, 310, "The heat for one kilogram and one degree against the temperature in kelvin, from 350 to 900. The curve rises from 1.00 to 1.20, quickly at first and then more slowly. The area under it is divided by an upright line at 636 kelvin into two equal halves. A dashed line at 625, the middle of the stretch, stands a little to the left of it.")
    c = lambda t: 1.06 + 0.00018 * t - 15000 / (t * t)  # noqa: E731
    ax = _panel(f, (58, 40, 560, 220), (330, 920), (0, 1.35), (50, 0.2), (350, 450, 550, 636, 700, 800, 900), (0, 0.4, 0.8, 1.2))
    _under(ax, c, 350, 636, "path")
    _under(ax, c, 636, 900, "done")
    ax.plot(c, "warn", 3, domain=(350, 900))
    ax.seg(636, 0, 636, c(636), "ink", 2.2)
    ax.seg(625, 0, 625, c(625), "muted", 1.4, dash=True)
    ax.label(490, 0.55, "309 kJ", "path", 17, bold=True)
    ax.label(770, 0.55, "309 kJ", "done", 17, bold=True)
    ax.label(330, 1.35, "kilojoules per kilogram and degree", "ink", 13, "start", dx=8, dy=-12)
    ax.label(920, 0, "kelvin", "ink", 13, "end", dy=33)
    return f


@figure("ft-bow")
def _():
    f = Fig(640, 320, "Force in newtons against the draw in metres, from 0 to 0.5. The curve of the bow rises steeply at first and flattens towards 180 newtons at 0.5 metres. The straight line of a spring goes from 0 to the same point. The triangle below the line is marked 45 joules, the region between line and curve 10 joules.")
    b = lambda x: 600 * x - 480 * x * x  # noqa: E731
    ax = _panel(f, (62, 36, 530, 230), (0, 0.54), (0, 200), (0.1, 40), (0, 0.1, 0.2, 0.3, 0.4, 0.5), (0, 40, 80, 120, 160))
    ax.area([(0, 0), (0.5, 180), (0.5, 0)], "path")
    ax.area([(0, 0)] + [(k / 100, b(k / 100)) for k in range(51)], "done")
    ax.seg(0, 0, 0.5, 180, "path", 2.4)
    ax.plot(b, "done", 3, domain=(0, 0.5))
    ax.dot(0.5, 180, "ink")
    ax.label(0.37, 48, "spring: 45 J", "path", 15.5, bold=True)
    ax.label(0.25, 105, "+10 J", "done", 14.5, bold=True)
    ax.label(0.2, b(0.2), "bow", "done", 15, "end", dx=-8, dy=-12, bold=True)
    ax.label(0, 200, "newtons", "ink", 13, "start", dx=10, dy=-10)
    ax.label(0.54, 0, "metres of draw", "ink", 13, "end", dy=33)
    return f


@figure("ft-joint")
def _():
    f = Fig(660, 470, "Two panels above each other over the angle of the first shaft from 0 to 180 degrees. Top: the rate of the second shaft. It falls from 1.25 to 0.8 at 90 degrees and rises to 1.25 again. The area below it is shaded. Bottom: the antiderivative of the program. It rises from 0 to 90 degrees, jumps down to −90 at the middle and rises to 0. A dashed copy of the right-hand branch, lifted by 180 degrees, continues the left-hand branch without a jump and reaches 180.")
    r = lambda d: 0.8 / (0.64 * math.cos(math.radians(d)) ** 2 + math.sin(math.radians(d)) ** 2)  # noqa: E731
    F = lambda d: math.degrees(math.atan(1.25 * math.tan(math.radians(d))))  # noqa: E731
    marks = (0, 45, 90, 120, 180)
    ax = _panel(f, (62, 36, 560, 120), (0, 186), (0, 1.5), (15, 0.5), marks, (0, 0.8, 1.25))
    _under(ax, r, 0, 180, "done")
    ax.plot(r, "path", 3, domain=(0, 180))
    ax.label(0, 1.5, "rate of the second shaft", "path", 13, "start", dx=10, dy=-11, bold=True)
    bx = _panel(f, (62, 216, 560, 206), (0, 186), (-95, 190), (15, 45), marks, (-90, 0, 90, 180))
    bx.plot(F, "warn", 3, domain=(0, 89.9))
    bx.plot(F, "warn", 3, domain=(90.1, 180))
    bx.plot(lambda d: F(d) + 180, "done", 3, domain=(90.1, 180), dash=True)
    bx.seg(90, -90, 90, 90, "warn", 1.4, dash=True)
    bx.dot(90, 90, "warn", hollow=True)
    bx.dot(90, -90, "warn", hollow=True)
    bx.dot(120, F(120), "warn")
    bx.dot(120, F(120) + 180, "done")
    bx.label(120, F(120), "−65.2°", "warn", 13, "start", dx=8, dy=12, bold=True)
    bx.label(120, F(120) + 180, "114.8°", "done", 13, "start", dx=10, dy=10, bold=True)
    bx.label(140, 172, "repaired", "done", 13.5, "end", dx=-10, bold=True)
    bx.label(45, 100, "the program's *F*", "warn", 13.5, bold=True)
    bx.label(186, -95, "degrees of the first shaft", "ink", 12.5, "end", dy=33)
    return f


_POND103 = ((0, 0), (2, 4), (4, 0), (6, -2), (8, -2), (9, 0), (10, 2))


@figure("ft-pond")
def _():
    f = Fig(660, 280, "The net flow into a pond in cubic metres per hour over ten hours, made of straight pieces: from 0 up to 4 at 2 hours, down through 0 at 4 hours to −2 at 6 hours, level at −2 until 8 hours, then up through 0 at 9 hours to 2 at 10 hours.")
    ax = _panel(f, (52, 30, 570, 200), (0, 10.3), (-2.6, 4.6), (1, 1), (2, 4, 6, 8, 9, 10), (-2, 0, 2, 4))
    ax.area([(0, 0), (2, 4), (4, 0)], "done")
    ax.area([(4, 0), (6, -2), (8, -2), (9, 0)], "warn")
    ax.area([(9, 0), (10, 2), (10, 0)], "done")
    f.poly([(ax.X(x), ax.Y(y)) for x, y in _POND103], "path", None, 3)
    ax.label(0, 4.6, "cubic metres per hour", "ink", 13, "start", dx=10, dy=-8)
    ax.label(10.3, -2.6, "hours", "ink", 13, "end", dy=33)
    ax.label(6.6, 2.4, "*f*", "path", 18, bold=True)
    return f


@figure("ft-pond2")
def _():
    f = Fig(660, 280, "The area so far. It starts at 0, bends upwards to 4 at 2 hours, bends over to its hill of 8 at 4 hours, falls to 6 at 6 hours, runs down a straight line to 2 at 8 hours, reaches its valley of 1 at 9 hours and rises to 2 at 10 hours.")

    def area(x):
        total = 0.0
        for (a, u), (b, v) in zip(_POND103, _POND103[1:]):
            e = min(max(x, a), b)
            total += (e - a) * (u + (u + (v - u) * (e - a) / (b - a))) / 2
        return total

    ax = _panel(f, (52, 30, 570, 200), (0, 10.3), (0, 9), (1, 1), (0, 2, 4, 6, 8, 9, 10), (0, 2, 4, 6, 8))
    ax.plot(area, "active", 3, domain=(0, 10))
    for x, _u in _POND103:
        ax.dot(x, area(x), "ink")
    ax.label(4, 8, "hill", "ink", 13.5, dy=-14, bold=True)
    ax.label(9, 1, "valley", "ink", 13.5, dy=-16, bold=True)
    ax.label(2, 4, "steepest", "ink", 13.5, "end", dx=-10, dy=-6, bold=True)
    ax.label(7, 4, "straight", "ink", 13.5, "start", dx=12, dy=-6, bold=True)
    ax.label(0, 9, "cubic metres", "ink", 13, "start", dx=10, dy=-10)
    ax.label(10.3, 0, "hours", "ink", 13, "end", dy=33)
    return f


@figure("ft-layers")
def _():
    f = Fig(690, 270, "Three drawings. First: a dark disc for the nut with rings around it up to a radius of 9 millimetres, one ring shaded and marked with its thickness dr. Second: a square with the side s and two strips, one on the right and one at the top. Third: a square with its centre marked and half side r. It has strips on all four sides.")
    x, y, k = 120, 126, 11
    for r in (9, 8.5, 8, 7.5):
        f.circle(x, y, r * k, "active", "active" if r == 9 else None, 1.4)
    f.circle(x, y, 7 * k, "warn", "warn", 2)
    f.text(x, y, "nut, 7 mm", "warn", 14, bold=True)
    f.text(x, 246, "out to 9 mm", "active", 13, bold=True)
    x0, y0, s, d = 300, 66, 130, 16
    f.rect(x0, y0, s, s, "path", "path", 2)
    f.poly([(x0, y0), (x0, y0 - d), (x0 + s, y0 - d), (x0 + s, y0)], "done", "done", 1.4, closed=True)
    f.poly([(x0 + s, y0), (x0 + s + d, y0), (x0 + s + d, y0 + s), (x0 + s, y0 + s)], "done", "done", 1.4, closed=True)
    f.dot(x0, y0 + s, "ink", 5)
    f.text(x0 + s / 2, y0 + s / 2, "*s*²", "path", 18, bold=True)
    f.text(x0 + s / 2, y0 + s + 18, "*s*", "ink", 15)
    f.text(x0 + s / 2 + 8, 246, "two strips: 2*s* · *ds*", "done", 13, bold=True)
    x0 = 512
    f.rect(x0, y0, s, s, "path", "path", 2)
    for pts in (((0, 0), (0, -d), (s, -d), (s, 0)), ((s, 0), (s + d, 0), (s + d, s), (s, s)), ((0, s), (0, s + d), (s, s + d), (s, s)), ((0, 0), (-d, 0), (-d, s), (0, s))):
        f.poly([(x0 + a, y0 + b) for a, b in pts], "done", "done", 1.4, closed=True)
    f.dot(x0 + s / 2, y0 + s / 2, "ink", 5)
    f.line(x0 + s / 2, y0 + s / 2, x0 + s, y0 + s / 2, "ink", 1.6)
    f.text(x0 + 0.75 * s, y0 + s / 2 - 12, "*r*", "ink", 15)
    f.text(x0 + s / 2, 246, "four strips: 8*r* · *dr*", "done", 13, bold=True)
    return f


@figure("ft-average")
def _():
    f = Fig(660, 290, "Sales in euros a day over the days from −5 to 12. The rate of the sales is level at 2,000 until day 0, jumps to 1,400 and stays there. The average over seven days is level at 2,000 until day 0, falls along a straight line to 1,400 at day 7 and is level after that.")
    ax = _panel(f, (66, 30, 560, 200), (-5, 12.4), (1200, 2150), (1, 200), (-4, 0, 3.5, 7, 12), (1400, 1700, 2000), show, _thousands)
    ax.seg(-5, 2000, 0, 2000, "path", 3)
    ax.seg(0, 2000, 0, 1400, "path", 1.4, dash=True)
    ax.seg(0, 1400, 12, 1400, "path", 3)
    f.poly([(ax.X(x), ax.Y(y) - 4) for x, y in ((-5, 2000), (0, 2000), (7, 1400), (12, 1400))], "warn", None, 3)
    ax.label(3.5, 1700, "average *M*", "warn", 14.5, "start", dx=14, dy=-8, bold=True)
    ax.label(0, 1400, "sales *f*", "path", 14.5, "end", dx=-10, dy=-4, bold=True)
    ax.label(12.4, 1200, "days since the opening next door", "ink", 12.5, "end", dy=33)
    return f


@figure("ft-path")
def _():
    f = Fig(560, 330, "The plane of the two features. x1 runs to the right from 0 to 4, x2 upwards from 0 to 2. The region to the right of the slanting line x1 minus x2 equals 1 is shaded: there the network answers. A straight arrow goes from the baseline at (0, 0) to the input at (3, 1). It crosses the slanting line at (1.5, 0.5), exactly in its middle.")
    ax = _panel(f, (50, 30, 470, 240), (0, 4), (0, 2.04), (1, 1), (0, 1, 2, 3, 4), (0, 1, 2))
    ax.area([(1, 0), (3.04, 2.04), (4, 2.04), (4, 0)], "done")
    ax.seg(1, 0, 3.04, 2.04, "done", 2.4)
    ax.seg(0, 0, 3, 1, "path", 3, arrow=True)
    ax.dot(0, 0, "ink")
    ax.dot(1.5, 0.5, "warn")
    ax.dot(3, 1, "ink")
    ax.label(1.5, 0.5, "α = ½", "warn", 14, "end", dx=-8, dy=-14, bold=True)
    ax.label(3, 1, "input (3, 1)", "ink", 13.5, dy=-16, bold=True)
    ax.label(0, 0, "baseline", "ink", 13.5, "start", dx=10, dy=-52, bold=True)
    ax.label(3.2, 0.35, "answers: *x*₁ − 1 − *x*₂", "done", 13.5, bold=True)
    ax.label(0.9, 1.5, "silent: 0", "muted", 15, bold=True)
    ax.label(4, 0, "feature *x*₁", "ink", 13, "end", dy=34)
    ax.label(0, 2.04, "feature *x*₂", "ink", 13, "start", dx=8, dy=-12)
    return f


@figure("ft-stairs")
def _():
    f = Fig(600, 340, "The devil's staircase from (0, 0) to (1, 1). The longest level piece lies at the height one half, from one third to two thirds. Two shorter ones lie at one quarter and three quarters, four still shorter ones at one eighth, three eighths and so on. Between them the curve climbs through smaller and smaller copies of the same picture.")
    ax = _panel(f, (56, 26, 490, 260), (0, 1), (0, 1.02), (1 / 9, 0.25), (0, 1 / 3, 2 / 3, 1), (0, 0.25, 0.5, 0.75, 1), lambda v: {0: "0", 1: "1"}.get(v, "⅓" if v < 0.5 else "⅔"), lambda v: {0: "0", 0.25: "¼", 0.5: "½", 0.75: "¾", 1: "1"}[v])
    flats, points = [], []

    def build(a, b, low, high, depth):
        if depth == 0:
            points.extend([(a, low), (b, high)])
            return
        third, mid = (b - a) / 3, (low + high) / 2
        build(a, a + third, low, mid, depth - 1)
        flats.append((a + third, b - third, mid, depth))
        build(b - third, b, mid, high, depth - 1)

    build(0, 1, 0, 1, 7)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in points], "path", None, 2)
    for a, b, h, depth in flats:
        if depth >= 4:
            ax.seg(a, h, b, h, "warn", 3)
    ax.label(0.5, 0.5, "level: ⅓", "warn", 13.5, dy=-13, bold=True)
    ax.label(2 / 9 - 1 / 18, 0.25, "¹⁄₉", "warn", 13, dy=-13, bold=True)
    ax.label(8 / 9 - 1 / 18, 0.75, "¹⁄₉", "warn", 13, dy=-13, bold=True)
    return f


# -- 10.4 antiderivatives ---------------------------------------------------------


@figure("ad-quake")
def _():
    f = Fig(680, 420, "Two panels above each other over 20 seconds. Top: the acceleration, a dense wave between −1.5 and 1.5 metres per second squared. Bottom: two curves for the position. One is a wave between 0 and 5 centimetres that ends at 0. The other is the same wave on a parabola that climbs to 80 centimetres after 20 seconds.")
    w = 2.5 * math.pi
    ax = _panel(f, (64, 36, 580, 120), (0, 20.6), (-2, 2), (2, 1), (0, 5, 10, 15, 20), (-1.5, 0, 1.5))
    ax.plot(lambda t: 1.5 * math.cos(w * t) + 0.004, "path", 1.3, domain=(0, 20), samples=1600)
    ax.label(0, 2, "acceleration, m/s²", "path", 13, "start", dx=10, dy=-11, bold=True)
    bx = _panel(f, (64, 212, 580, 160), (0, 20.6), (0, 92), (2, 20), (0, 5, 10, 15, 20), (0, 20, 40, 60, 80))
    true = lambda t: 100 * 1.5 / w**2 * (1 - math.cos(w * t))  # noqa: E731
    bx.plot(lambda t: true(t) + 0.2 * t * t, "warn", 1.6, domain=(0, 20), samples=1600)
    bx.plot(true, "done", 1.6, domain=(0, 20), samples=1600)
    bx.label(13, 62, "what the program says", "warn", 14, bold=True)
    bx.label(17.4, 13, "the pier", "done", 14, bold=True)
    bx.label(0, 92, "position, cm", "ink", 13, "start", dx=10, dy=-11, bold=True)
    bx.label(20.6, 0, "seconds", "ink", 12.5, "end", dy=33)
    return f


@figure("ad-log")
def _():
    f = Fig(690, 300, "Left: the curve 1 over x with its two branches, one above the axis for positive x and one below it for negative x. Right: the logarithm of the size of x. Its right branch rises, its left branch falls. The left branch is drawn at three heights, the right branch at two others, to show that the two constants are independent.")
    ax = _panel(f, (40, 36, 280, 220), (-4.2, 4.2), (-4, 4), (1, 1), (-4, -2, 2, 4), (-3, 3))
    for a, b in ((-4.2, -0.25), (0.25, 4.2)):
        ax.plot(lambda x: 1 / x, "path", 3, domain=(a, b))
    ax.label(1.6, 1.7, "1/*x*", "path", 16, bold=True)
    bx = _panel(f, (376, 36, 280, 220), (-4.2, 4.2), (-4, 4), (1, 1), (-4, -2, 2, 4), (-3, 3))
    for c, tone, width in ((-1.6, "done", 1.8), (0, "done", 3), (1.4, "done", 1.8)):
        bx.plot(lambda x, c=c: math.log(-x) + c, tone, width, domain=(-4.2, -0.02))
    for c, tone, width in ((0, "active", 3), (2, "active", 1.8)):
        bx.plot(lambda x, c=c: math.log(x) + c, tone, width, domain=(0.02, 4.2))
    bx.seg(0, -4, 0, 4, "warn", 1.8, dash=True)
    bx.label(-2.1, -2.6, "ln(−*x*) + *C*", "done", 14.5, bold=True)
    bx.label(2.4, -1.3, "ln *x* + *D*", "active", 14.5, bold=True)
    return f


@figure("ad-drift")
def _():
    f = Fig(700, 280, "Three panels over 20 seconds: acceleration, velocity and position. In each the true wave is drawn and, separately, what the offset has become. In the acceleration the offset is a line that cannot be told from 0. In the velocity it is a slanting straight line that reaches 0.08 metres per second at the end, a good third of the height of the wave. In the position it is a parabola that reaches 0.8 metres, sixteen times the height of the wave.")
    w = 2.5 * math.pi
    rows = (("acceleration", 1.7, lambda t: 1.5 * math.cos(w * t), lambda t: 0.004, "0.004", 1.5), ("velocity", 0.22, lambda t: 1.5 / w * math.sin(w * t), lambda t: 0.004 * t, "0.08", 0.1), ("position", 0.88, lambda t: 1.5 / w**2 * (1 - math.cos(w * t)), lambda t: 0.002 * t * t, "0.8", 0.4))
    for i, (name, top, wave, drift, end, mark) in enumerate(rows):
        ax = _panel(f, (48 + i * 226, 44, 162, 176), (0, 21), (-top * (0.12 if i == 2 else 1), top), (5, mark), (0, 10, 20), (0, mark))
        ax.plot(wave, "path", 1.1, domain=(0, 20), samples=1600)
        ax.plot(drift, "warn", 3, domain=(0, 20))
        ax.dot(20, drift(20), "warn")
        ax.label(20, drift(20), end, "warn", 13, "start", dx=8, dy=-10, bold=True)
        ax.label(0, top, name, "ink", 13.5, "start", dx=8, dy=-12, bold=True)
        ax.label(21, -top * (0.12 if i == 2 else 1), "seconds", "ink", 12, "end", dy=33)
    return f


@figure("ad-layers")
def _():
    f = Fig(620, 330, "Five curves from x = 0 to 2, all starting at the height 1. A level line, the line 1 plus x, then two curves that bend upwards more and more, and on top the exponential function. At x = 2 the heights are 1, 3, 5, 6.33 and 7.39.")
    ax = _panel(f, (48, 26, 480, 250), (0, 2.06), (0, 7.8), (0.5, 1), (0, 0.5, 1, 1.5, 2), (0, 1, 3, 5, 7))
    parts = (lambda x: 1, lambda x: 1 + x, lambda x: 1 + x + x * x / 2, lambda x: 1 + x + x * x / 2 + x**3 / 6)
    names = ("1", "1 + *x*", "+ *x*²/2", "+ *x*³/6")
    for g, s, tone in zip(parts, names, ("muted", "new", "done", "active")):
        ax.plot(g, tone, 2.6, domain=(0, 2))
        ax.label(2, g(2), s, tone, 14, "start", dx=12, bold=True)
    ax.plot(math.exp, "path", 3.2, domain=(0, 2))
    ax.label(2, math.exp(2), "*e*ˣ", "path", 16, "start", dx=12, bold=True)
    return f


@figure("ad-plank")
def _():
    f = Fig(660, 262, "A plank on two supports, 3 metres apart, seen from the side. Arrows show the load, evenly spread. The plank sags in a smooth curve, deepest in the middle, where the sag is marked with 28 millimetres. At the left support a short line shows the slope of 3 in 100.")
    x0, y0, k = 70, 96, 170
    y = lambda x: 0.03 * x - x**3 / 150 + x**4 / 900  # noqa: E731
    pts = [(x0 + k * i / 40, y0 + 10 * k * y(i / 40)) for i in range(121)]
    f.line(x0, y0, x0 + 3 * k, y0, "muted", 1.4, dash=True)
    f.poly(pts + [(x, v + 12) for x, v in reversed(pts)], "path", "path", 1.8, closed=True)
    for x in (x0, x0 + 3 * k):
        f.poly([(x, y0 + 14), (x - 16, y0 + 42), (x + 16, y0 + 42)], "ink", "ink", 1.6, closed=True)
    for i in range(13):
        x = i / 4
        px, py = x0 + k * x, y0 + 10 * k * y(x)
        f.line(px, py - 40, px, py - 5, "warn", 1.6, arrow=True)
    mx, my = x0 + 1.5 * k, y0 + 10 * k * y(1.5)
    f.line(mx + 14, y0, mx + 14, my - 2, "done", 2.4)
    f.text(mx + 14, my + 32, "28 mm", "done", 14, bold=True)
    f.line(x0, y0 + 12, x0 + 90, y0 + 12 + 0.3 * 90, "active", 2.4)
    f.text(x0 + 60, y0 + 62, "slope *C* = 0.03", "active", 13.5, "start", bold=True)
    f.text(mx, 28, "800 newtons on each metre", "warn", 13.5, bold=True)
    f.text(x0, y0 + 60, "*y* = 0", "ink", 13.5)
    f.text(x0 + 3 * k, y0 + 60, "*y* = 0", "ink", 13.5)
    f.line(x0, 226, x0 + 3 * k, 226, "ink", 1.4, arrow=True)
    f.text(x0, 244, "0", "ink", 13)
    f.text(x0 + 3 * k, 244, "3 m", "ink", 13)
    return f
@figure("ad-bottle")
def _():
    f = Fig(700, 280, "Three panels over the first second. Left: the acceleration falls along a straight line from 240 to 60 within 0.2 seconds, then it jumps to −9.8. Middle: the velocity climbs along a curve to 30 metres per second at 0.2 seconds and then falls slowly along a straight line, with a corner. Right: the height climbs smoothly from 0 through 3.6 metres at 0.2 seconds to 24 metres after one second.")
    acc = lambda t: 240 - 900 * t if t < 0.2 else -9.8  # noqa: E731
    vel = lambda t: 240 * t - 450 * t * t if t < 0.2 else 30 - 9.8 * (t - 0.2)  # noqa: E731
    hei = lambda t: 120 * t * t - 150 * t**3 if t < 0.2 else 3.6 + 30 * (t - 0.2) - 4.9 * (t - 0.2) ** 2  # noqa: E731
    for i, (name, g, lo, hi, ys) in enumerate((("acceleration, m/s²", acc, -30, 260, (0, 60, 240)), ("velocity, m/s", vel, 0, 34, (0, 15, 30)), ("height, m", hei, 0, 27, (0, 3.6, 24)))):
        ax = _panel(f, (48 + i * 226, 44, 180, 176), (0, 1.04), (lo, hi), (0.2, 60 if i == 0 else 15 if i == 1 else 6), (0, 0.2, 1), ys)
        ax.plot(g, ("warn", "path", "done")[i], 3, domain=(0, 0.1999))
        ax.plot(g, ("warn", "path", "done")[i], 3, domain=(0.2, 1))
        ax.seg(0.2, lo, 0.2, hi, "muted", 1.2, dash=True)
        ax.label(0, hi, name, "ink", 13, "start", dx=8, dy=-12, bold=True)
        ax.label(1.04, lo, "seconds", "ink", 12, "end", dy=33)
        ax.label(0.62, (120, 13, 6)[i], ("jumps", "corner", "smooth")[i], ("warn", "path", "done")[i], 13.5, bold=True)
    return f


@figure("ad-wheel")
def _():
    f = Fig(640, 310, "The angle of the wheel in radians over 6 seconds. One curve is a hill: it rises to 13.5 at 3 seconds and comes back to 0 at 6 seconds. The other rises steeply at first, then less and less, and is level at 27 at 6 seconds. A dashed branch leaves it at 4 seconds, where it stands at 24, and gets level at 25.5 after 5 seconds.")
    ax = _panel(f, (54, 30, 540, 220), (0, 6.3), (0, 30), (1, 5), (0, 1, 2, 3, 4, 5, 6), (0, 10, 20, 24, 27))
    ax.plot(lambda t: 9 * t - 1.5 * t * t, "warn", 3, domain=(0, 6))
    ax.plot(lambda t: 9 * t - 0.75 * t * t, "done", 3, domain=(0, 6))
    ax.plot(lambda t: 24 + 3 * (t - 4) - 1.5 * (t - 4) ** 2, "path", 2.6, domain=(4, 5), dash=True)
    ax.seg(5, 25.5, 6, 25.5, "path", 2.6, dash=True)
    ax.dot(4, 24, "ink")
    ax.label(3, 13.5, "speed times time", "warn", 14, dy=-13, bold=True)
    ax.label(2.3, 9 * 2.3 - 0.75 * 2.3**2, "antiderivative", "done", 14, "end", dx=-14, dy=-8, bold=True)
    ax.label(5.5, 25.5, "second brake", "path", 13, dy=17, bold=True)
    ax.label(0, 30, "radians", "ink", 13, "start", dx=10, dy=-10)
    ax.label(6.3, 0, "seconds", "ink", 13, "end", dy=33)
    return f


@figure("ad-pump")
def _():
    f = Fig(620, 330, "Three dots on each of three straight lines, over the frequencies 5, 50 and 500 hertz, with powers of ten on both scales. Acceleration: the line rises from left to right by two powers of ten. Velocity: the line is level. Position: the line falls by two powers of ten.")
    ax = _panel(f, (70, 34, 400, 230), (0.4, 3), (-1.5, 1.5), (1, 1), (), ())
    for v in (5, 50, 500):
        f.text(ax.X(math.log10(v)), ax.y + ax.h + 16, f"{v} Hz", "muted", 12)
    for v, s in ((-1, "0.1"), (0, "1"), (1, "10")):
        f.text(ax.x - 10, ax.Y(v), s, "muted", 12, "end")
    for slope, tone, name in ((1, "warn", "acceleration"), (0, "done", "velocity"), (-1, "path", "position")):
        pts = [(math.log10(v), slope * (k - 1)) for k, v in enumerate((5, 50, 500))]
        ax.seg(*pts[0], *pts[2], tone, 2.6)
        for p in pts:
            ax.dot(*p, tone)
        ax.label(*pts[2], name, tone, 14, "start", dx=14, dy=-13 if slope == 0 else 0, bold=True)
    ax.label(0.4, 1.5, "size, compared with the blades", "ink", 13, "start", dx=8, dy=-13)
    f.text(120, 306, "rotor", "ink", 13, bold=True)
    f.text(ax.X(math.log10(50)), 306, "blades", "ink", 13, bold=True)
    f.text(ax.X(math.log10(500)), 306, "bearing", "ink", 13, bold=True)
    return f


@figure("ad-boore")
def _():
    f = Fig(660, 430, "Two panels above each other over 90 seconds. Top: the correction of the acceleration. It is 0 until t1, then a negative constant until t2, then a larger negative constant until the end. Bottom: its antiderivative. It is 0 until t1, runs along a straight line down to the height of the fitted line at t2, and follows the fitted line down to about −70 at the end. The fitted line itself is drawn dashed over the whole time. The area under the velocity after t2 is divided into a box and a triangle.")
    t1, t2, tf, v0, af = 20.65, 60, 90, 45.95, -1.305
    vf = lambda t: v0 + af * t  # noqa: E731
    am = vf(t2) / (t2 - t1)
    ax = _panel(f, (64, 36, 550, 110), (0, 94), (-1.7, 0.6), (10, 0.5), (0, 90), (-1, 0))
    ax.seg(0, 0, t1, 0, "path", 3)
    ax.seg(t1, am, t2, am, "path", 3)
    ax.seg(t2, af, tf, af, "path", 3)
    for t, a, b in ((t1, 0, am), (t2, am, af)):
        ax.seg(t, a, t, b, "path", 1.3, dash=True)
    ax.label((t1 + t2) / 2, am, "in the middle", "path", 13.5, dy=-14, bold=True)
    ax.label((t2 + tf) / 2, af, "from *t*₂ on", "path", 13.5, dy=-14, bold=True)
    ax.label(0, 0.6, "correction of the acceleration, cm/s²", "ink", 13, "start", dx=10, dy=-11, bold=True)
    bx = _panel(f, (64, 206, 550, 176), (0, 94), (-80, 52), (10, 20), (0, 90), (-60, -40, -20, 0, 40))
    bx.area([(t1, 0), (t2, vf(t2)), (t2, 0)], "active")
    bx.area([(t2, 0), (t2, vf(t2)), (tf, vf(t2)), (tf, 0)], "done")
    bx.area([(t2, vf(t2)), (tf, vf(t2)), (tf, vf(tf))], "compare")
    bx.seg(0, v0, tf, vf(tf), "warn", 1.8, dash=True)
    f.poly([(bx.X(a), bx.Y(b)) for a, b in ((0, 0), (t1, 0), (t2, vf(t2)), (tf, vf(tf)))], "path", None, 3)
    bx.label(12, vf(12), "fitted line", "warn", 13.5, "start", dx=10, dy=-10, bold=True)
    for t, s in ((t1, "*t*₁"), (t2, "*t*₂")):
        bx.seg(t, -80, t, 0, "muted", 1.2, dash=True)
        bx.label(t, -80, s, "ink", 14, dy=17, bold=True)
    bx.label(0, 52, "its velocity, cm/s", "ink", 13, "start", dx=10, dy=-11, bold=True)
    bx.label(94, -80, "seconds", "ink", 12.5, "end", dy=33)
    return f


# -- 10.5 substitution ------------------------------------------------------------


@figure("sb-core")
def _():
    f = Fig(700, 300, "Two panels with eight slices each. Left: dust per metre over the depth. The slices are equally wide, 200 metres, and rise from 100 to 500 milligrams. Right: dust per year over the age. The slices are all equally high, 20 milligrams, and get wider and wider, from about 1,000 to about 4,000 years. Matching slices have the same area and the same shade.")
    age = lambda z: -10000 * math.log(1 - z / 2000)  # noqa: E731
    ax = _panel(f, (48, 40, 288, 200), (0, 1600), (0, 520), (200, 100), (0, 400, 800, 1200, 1600), (0, 100, 300, 500), _thousands)
    bx = _panel(f, (394, 40, 288, 200), (0, age(1600)), (0, 520 * 1600 / age(1600)), (2000, 10), (0, 4000, 8000, 12000, 16000), (0, 20, 40), _thousands)
    dust = lambda z: 100 / (1 - z / 2000)  # noqa: E731
    for k in range(8):
        a, b = 200 * k, 200 * (k + 1)
        tone = "done" if k % 2 == 0 else "active"
        _under(ax, dust, a, b, tone, 30)
        bx.area([(age(a), 0), (age(a), 20), (age(b), 20), (age(b), 0)], tone)
        ax.seg(b, 0, b, dust(b), "muted", 1)
        bx.seg(age(b), 0, age(b), 20, "muted", 1)
    ax.plot(dust, "path", 3)
    bx.seg(0, 20, age(1600), 20, "path", 3)
    ax.label(0, 520, "mg in one metre", "path", 13.5, "start", dx=8, dy=-13, bold=True)
    bx.label(0, 520 * 1600 / age(1600), "mg in one year", "path", 13.5, "start", dx=8, dy=-13, bold=True)
    ax.label(1600, 0, "depth, metres", "ink", 12.5, "end", dy=33)
    bx.label(age(1600), 0, "age, years", "ink", 12.5, "end", dy=33)
    return f


@figure("sb-turn")
def _():
    f = Fig(690, 280, "Left: the parabola x squared from −1 to 1 with the area under it. Right: two number lines. On the upper one x runs from −1 to 1. Lines lead from it to the lower one, the ruler u. The left half of the way is an arrow from 1 back to 0, the right half an arrow from 0 to 1. Two places of x, −0.7 and 0.7, lead to the same mark 0.49.")
    ax = _panel(f, (40, 36, 250, 190), (-1.15, 1.15), (0, 1.15), (0.5, 0.25), (-1, 0, 1), (0, 0.5, 1))
    _under(ax, lambda x: x * x, -1, 0, "compare")
    _under(ax, lambda x: x * x, 0, 1, "done")
    ax.plot(lambda x: x * x, "path", 3, domain=(-1.07, 1.07))
    left, right, top, low = 380, 660, 76, 186
    X = lambda x: (left + right) / 2 + x * (right - left) / 2  # noqa: E731
    U = lambda u: left + 60 + u * (right - left - 60)  # noqa: E731
    f.line(left - 12, top, right + 14, top, "ink", 1.6, arrow=True)
    f.line(U(0) - 24, low, right + 14, low, "ink", 1.6, arrow=True)
    f.text(left - 26, top - 2, "*x*", "ink", 16, bold=True)
    f.text(U(0) - 40, low - 2, "*u*", "ink", 16, bold=True)
    for x in (-1, 0, 1):
        f.line(X(x), top - 5, X(x), top + 5, "ink", 1.6)
        f.text(X(x), top - 18, show(x), "ink", 13)
    for u in (0, 1):
        f.line(U(u), low - 5, U(u), low + 5, "ink", 1.6)
        f.text(U(u), low + 62, show(u), "ink", 13)
    for x, tone in ((-1, "compare"), (-0.7, "compare"), (0, "muted"), (0.7, "done"), (1, "done")):
        f.line(X(x), top + 6, U(x * x), low - 6, tone, 1.5, dash=x in (-0.7, 0.7))
    f.line(X(-1), top, X(0) - 3, top, "compare", 4)
    f.line(X(0) + 3, top, X(1), top, "done", 4)
    f.line(U(1), low + 18, U(0) + 6, low + 18, "compare", 3.5, arrow=True)
    f.line(U(0), low + 38, U(1) - 6, low + 38, "done", 3.5, arrow=True)
    return f


@figure("sb-scale")
def _():
    f = Fig(620, 280, "The curve 1 over x from 0.6 to 4.4. Two areas are shaded under it, one from 1 to 2 and one from 2 to 4. The second is twice as wide. At its left end it is one half high, at its right end a quarter. The first is 1 high at its left end and one half at its right end.")
    ax = _panel(f, (44, 24, 540, 204), (0, 4.5), (0, 1.6), (0.5, 0.25), (1, 2, 4), (0, 0.25, 0.5, 1, 1.5))
    _under(ax, lambda x: 1 / x, 1, 2, "active")
    _under(ax, lambda x: 1 / x, 2, 4, "done")
    ax.plot(lambda x: 1 / x, "path", 3, domain=(0.63, 4.4))
    for x in (1, 2, 4):
        ax.seg(x, 0, x, 1 / x, "ink", 1.3)
    ax.label(1.45, 0.3, "ln 2", "ink", 16, bold=True)
    ax.label(2.85, 0.16, "ln 2", "ink", 16, bold=True)
    ax.label(1.25, 1.0, "1/*x*", "path", 17, "start", bold=True)
    return f


@figure("sb-duct")
def _():
    f = Fig(700, 300, "Left: a duct seen from the side. Arrows show the speed of the air at different distances from the middle, 12 metres per second in the middle, nearly the same over most of the width, and falling steeply to 0 at the wall. Right: the speed over the share of the cross-section that lies further inside. It falls slowly from 12 to about 9 and then steeply to 0. A level line at 9.8 cuts it at a share of 0.57.")
    ax = _panel(f, (48, 40, 270, 210), (0, 13.5), (-28, 28), (2, 7), (0, 4, 8, 12), (-25, 0, 25))
    speed = lambda r: 12 * (1 - min(1, abs(r) / 25)) ** (1 / 7)  # noqa: E731
    for y in (-25, 25):
        ax.seg(0, y, 13.5, y, "ink", 4)
    for r in (-23, -18, -12, -6, 0, 6, 12, 18, 23):
        ax.seg(0, r, speed(r) - 0.15, r, "active", 1.8, arrow=True)
    rs = [-25 + 50 * k / 1000 for k in range(1001)]
    f.poly([(ax.X(speed(r)), ax.Y(r)) for r in rs], "path", None, 3)
    ax.label(0, 28, "distance from the middle, cm", "ink", 13, "start", dx=8, dy=-13, bold=True)
    ax.label(13.5, -28, "metres per second", "ink", 12.5, "end", dy=33)
    bx = _panel(f, (400, 40, 270, 210), (0, 1.02), (0, 14), (0.25, 2), (0, 0.5, 1), (0, 4, 8, 12))
    prof = lambda s: 12 * (1 - math.sqrt(min(1, s))) ** (1 / 7)  # noqa: E731
    _under(bx, prof, 0, 1, "path", 800)
    pts = [1 - (1 - k / 400) ** 3 for k in range(401)]
    f.poly([(bx.X(s), bx.Y(prof(s))) for s in pts], "path", None, 3)
    bx.seg(0, 9.8, 1, 9.8, "warn", 2.4, dash=True)
    bx.label(0.3, 9.8, "mean 9.8", "warn", 14, dy=18, bold=True)
    bx.label(0, 14, "metres per second", "ink", 13, "start", dx=8, dy=-13, bold=True)
    bx.label(1.02, 0, "share of the area", "ink", 12.5, "end", dy=33)
    return f


@figure("sb-runway")
def _():
    f = Fig(660, 320, "Speed through the air over the distance on the ground. Three curves. Without air resistance the curve reaches 30 metres per second at 180 metres. With resistance and no wind it is at 29.2 when the strip ends at 240 metres, and would reach 30 at 259. With wind from the front it starts at 5 and reaches 30 at 187 metres.")
    ax = _panel(f, (52, 32, 570, 230), (0, 285), (0, 34), (20, 5), (0, 100, 180, 240), (0, 10, 20, 30))
    ax.area([(240, 0), (240, 34), (285, 34), (285, 0)], "warn")
    ax.seg(240, 0, 240, 34, "warn", 2.5)
    ax.seg(0, 30, 285, 30, "muted", 1.6, dash=True)
    c2 = 2.5 / 0.0015
    ax.plot(lambda x: math.sqrt(5 * x), "muted", 2.2, domain=(0, 180), dash=True, samples=600)
    ax.plot(lambda x: math.sqrt(c2 * (1 - math.exp(-0.003 * x))), "path", 3, domain=(0, 258.8), samples=600)
    c = math.sqrt(c2)
    run = lambda u: math.log((2.5 - 0.0375) / (2.5 - 0.0015 * u * u)) / 0.003 - 5 / (0.0015 * c) * (math.atanh(u / c) - math.atanh(5 / c))  # noqa: E731
    us = [5 + 25 * k / 200 for k in range(201)]
    f.poly([(ax.X(run(u)), ax.Y(u)) for u in us], "done", None, 3)
    ax.dot(run(30), 30, "done")
    ax.dot(258.8, 30, "path")
    ax.dot(180, 30, "muted")
    ax.label(5, 26, "wind from the front", "done", 13.5, "start", bold=True)
    ax.label(180, 30, "no resistance", "muted", 13, "end", dy=-13, bold=True)
    ax.label(100, 17.5, "no wind", "path", 13.5, "start", bold=True)
    ax.label(0, 34, "speed through the air, m/s", "ink", 13, "start", dx=8, dy=-12, bold=True)
    ax.label(262, 8, "no grass", "warn", 13.5, bold=True)
    ax.label(285, 0, "metres of runway", "ink", 12.5, "end", dy=33)
    return f


@figure("sb-sun")
def _():
    f = Fig(700, 300, "Two spectra of the Sun. Left: power per nanometre over the wavelength from 200 to 2,200 nanometres. The peak is at 502, inside a shaded band from 400 to 700. Right: power per terahertz over the frequency from 0 to 1,200 terahertz. The peak is at 339. The shaded band of visible light runs from 428 to 749 terahertz and lies to the right of the peak.")
    q = 2492.68
    c = 299792.458
    per_nm = lambda w: (500 / w) ** 5 / (math.exp(q / w) - 1)  # noqa: E731
    per_thz = lambda v: (v / 339.33) ** 3 / (math.exp(q * v / c) - 1)  # noqa: E731
    top_nm = per_nm(502)
    top_thz = per_thz(339.33)
    ax = _panel(f, (40, 40, 294, 200), (200, 2200), (0, 1.12), (200, 0.25), (200, 502, 1000, 1600, 2200), (), _thousands)
    bx = _panel(f, (386, 40, 294, 200), (0, 1200), (0, 1.12), (100, 0.25), (0, 339, 600, 900, 1200), (), _thousands)
    _under(ax, lambda w: per_nm(w) / top_nm, 400, 700, "done")
    _under(bx, lambda v: per_thz(v) / top_thz, c / 700, c / 400, "done")
    ax.plot(lambda w: per_nm(w) / top_nm, "path", 3, domain=(200, 2200))
    bx.plot(lambda v: per_thz(v) / top_thz, "path", 3, domain=(1, 1200))
    ax.seg(502, 0, 502, 1, "ink", 1.6, dash=True)
    bx.seg(339.33, 0, 339.33, 1, "ink", 1.6, dash=True)
    ax.dot(502, 1, "active")
    bx.dot(339.33, 1, "active")
    ax.label(550, 0.25, "visible", "ink", 13.5, bold=True)
    bx.label(570, 0.25, "visible", "ink", 13.5, bold=True)
    ax.label(200, 1.12, "power per nanometre", "path", 13.5, "start", dx=8, dy=-13, bold=True)
    bx.label(0, 1.12, "power per terahertz", "path", 13.5, "start", dx=8, dy=-13, bold=True)
    ax.label(2200, 0, "wavelength, nm", "ink", 12.5, "end", dy=33)
    bx.label(1200, 0, "frequency, THz", "ink", 12.5, "end", dy=33)
    return f


@figure("sb-disc")
def _():
    f = Fig(690, 290, "Left: the disc of a star, darker towards the edge, drawn as rings of equal area, with a small planet in the middle and another place for it at nine tenths of the radius. Right: the brightness over the ruler u from the edge to the middle. It rises from 0.4 like a root to 1. A level line marks the mean 0.8.")
    x0, y0, R = 160, 142, 112
    f.circle(x0, y0, R, "active", "active", 1.4)
    for k in range(1, 6):
        f.circle(x0, y0, R * math.sqrt(k / 6), "muted", None, 1.2)
    f.circle(x0, y0, R * 0.1, "ink", "ink", 1)
    f.circle(x0 + 0.9 * R, y0, R * 0.1, "ink", "ink", 1)
    f.text(x0, y0 + 27, "1.25%", "ink", 14, bold=True)
    f.text(x0 + 0.9 * R + 18, y0 - 26, "0.83%", "ink", 14, bold=True)
    ax = _panel(f, (376, 36, 280, 200), (0, 1), (0, 1.1), (0.25, 0.2), (0, 0.5, 1), (0, 0.4, 0.8, 1))
    _under(ax, lambda u: 0.4 + 0.6 * math.sqrt(u), 0, 1, "path", 300)
    ax.plot(lambda u: 0.4 + 0.6 * math.sqrt(u), "path", 3, samples=600)
    ax.seg(0, 0.8, 1, 0.8, "warn", 2.4, dash=True)
    ax.label(0.03, 0.8, "mean", "warn", 14, "start", dy=-12, bold=True)
    ax.label(0, 0, "edge", "ink", 12.5, "start", dx=-6, dy=33)
    ax.label(1, 0, "middle", "ink", 12.5, "end", dx=6, dy=33)
    ax.label(0.5, 0, "ruler *u*", "ink", 13, dy=33, bold=True)
    ax.label(0, 1.1, "brightness", "ink", 13, "start", dx=8, dy=-12, bold=True)
    return f


@figure("sb-seeds")
def _():
    f = Fig(690, 280, "Two panels over the distance from the trunk, 0 to 35 metres. Left: seeds per square metre. The curve starts at 40 and falls. Right: seeds per metre of distance. It starts at 0, has its peak of 1,524 at 10 metres and falls. In the right panel the area up to 11.8 metres is shaded. It is half of the whole.")
    ax = _panel(f, (44, 40, 280, 186), (0, 35), (0, 44), (5, 10), (0, 10, 20, 30), (0, 20, 40))
    bx = _panel(f, (396, 40, 280, 186), (0, 35), (0, 1700), (5, 500), (0, 10, 20, 30), (0, 500, 1000, 1500), show, _thousands)
    n = lambda r: 80 * math.pi * r * math.exp(-r * r / 200)  # noqa: E731
    ax.plot(lambda r: 40 * math.exp(-r * r / 200), "path", 3)
    _under(bx, n, 0, 11.774, "done")
    bx.plot(n, "path", 3)
    bx.seg(10, 0, 10, n(10), "ink", 1.6, dash=True)
    bx.dot(10, n(10), "active")
    ax.dot(0, 40, "active")
    ax.label(0, 44, "seeds per square metre", "path", 13.5, "start", dx=8, dy=-13, bold=True)
    bx.label(0, 1700, "seeds per metre of distance", "path", 13.5, "start", dx=8, dy=-13, bold=True)
    bx.label(6.6, 420, "half", "ink", 14, bold=True)
    for axis in (ax, bx):
        axis.label(35, 0, "metres from the trunk", "ink", 12.5, "end", dy=33)
    return f


@figure("sb-flow")
def _():
    f = Fig(660, 440, "Above: the bell curve over z from −5 to 5, 0.4 high. Below: the density of the moved numbers over the same range. It is 0.133 high in the middle, has two low hills of 0.138 near −1.8 and 1.8 and falls to nearly 0 at 5. Between the two axes lines connect each z with its new place. Lines from z between −1 and 1 spread out, to places between −2.5 and 2.5. The outer lines are shifted by nearly 2 without spreading.")
    bell = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi)  # noqa: E731
    move = lambda z: z + 2 * math.tanh(z)  # noqa: E731
    marks = (-3, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 3)
    ax = _panel(f, (48, 32, 580, 130), (-5.4, 5.4), (0, 0.44), (1, 0.1), (), (0, 0.2, 0.4))
    bx = _panel(f, (48, 262, 580, 130), (-5.4, 5.4), (0, 0.44), (1, 0.1), (-4, -2, 0, 2, 4), (0, 0.2, 0.4))
    for lo, hi, tone in ((-1, 1, "active"), (1, 3, "done"), (-3, -1, "done")):
        _under(ax, bell, lo, hi, tone)
        zs = [lo + (hi - lo) * k / 120 for k in range(121)]
        bx.area([(move(lo), 0)] + [(move(z), bell(z) / (1 + 2 / math.cosh(z) ** 2)) for z in zs] + [(move(hi), 0)], tone)
    ax.plot(bell, "path", 3)
    zs = [-3.3 + 6.6 * k / 400 for k in range(401)]
    f.poly([(bx.X(move(z)), bx.Y(bell(z) / (1 + 2 / math.cosh(z) ** 2))) for z in zs], "path", None, 3)
    for z in marks:
        y = move(z)
        f.line(ax.X(z), ax.Y(0) + 3, bx.X(y), bx.y - 4, "muted", 1.4, arrow=True)
        bx.seg(y, 0, y, 0.44, "muted", 0.9, dash=True)
    ax.label(-5.4, 0.44, "before", "path", 14, "start", dx=10, dy=-12, bold=True)
    ax.label(5.4, 0, "*z*", "ink", 15, dx=14, bold=True)
    bx.label(-5.4, 0.3, "after", "path", 14, "start", dx=10, bold=True)
    bx.label(5.4, 0, "*z*′", "ink", 15, dx=16, bold=True)
    return f


# -- 10.6 integration by parts ------------------------------------------------------


@figure("ip-ward")
def _():
    f = Fig(700, 310, "Two copies of the same area. It lies under a curve that falls from 100 patients to 8.2 over 30 days. Left: the area is cut into 15 columns. Right: it is cut into rows that begin at day 0 and end at the curve. A block at the bottom, 30 days long and 8.2 patients high, is set off from the rows.")
    n = lambda t: 100 * math.exp(-t / 12)  # noqa: E731
    left = _panel(f, (48, 40, 288, 210), (0, 31.5), (0, 106), (5, 20), (0, 10, 20, 30), (0, 20, 40, 60, 80, 100))
    right = _panel(f, (394, 40, 288, 210), (0, 31.5), (0, 106), (5, 20), (0, 10, 20, 30), (0, 20, 40, 60, 80, 100))
    for k in range(15):
        _under(left, n, 2 * k, 2 * k + 2, "active" if k % 2 else "done", 12)
        left.seg(2 * k + 2, 0, 2 * k + 2, n(2 * k + 2), "muted", 1)
    end = n(30)
    day = lambda y: -12 * math.log(y / 100)  # noqa: E731
    count = 15
    for k in range(count):
        lo = end + (100 - end) * k / count
        hi = end + (100 - end) * (k + 1) / count
        ys = [lo + (hi - lo) * j / 10 for j in range(11)]
        right.area([(0, lo)] + [(day(y), y) for y in ys] + [(0, hi)], "active" if k % 2 else "done")
        right.seg(0, hi, day(hi), hi, "muted", 1)
    right.area([(0, 0), (30, 0), (30, end), (0, end)], "warn")
    right.seg(0, end, 30, end, "warn", 2)
    right.seg(30, 0, 30, end, "warn", 2)
    for ax in (left, right):
        ax.plot(n, "path", 3, domain=(0, 30))
        ax.label(0, 106, "patients", "ink", 13, "start", dx=8, dy=-12, bold=True)
        ax.label(31.5, 0, "days", "ink", 12.5, "end", dy=33)
    left.label(16, 62, "night by night", "ink", 14, bold=True)
    right.label(16, 62, "patient by patient", "ink", 14, bold=True)
    right.label(22.5, 36, "still there: 246", "warn", 13.5, bold=True)
    return f


@figure("ip-plane")
def _():
    f = Fig(560, 360, "The plane of u and v. A small rectangle from the corner of the axes to the point (1.5, 1), a large one to the point (5, 4). A curve leads from the first point to the second. It divides the region between the two rectangles into a part below the curve and a part to the left of it.")
    ax = _panel(f, (56, 28, 440, 280), (0, 5.6), (0, 4.6), (1, 1))
    g = lambda u: 1 + 3 * ((u - 1.5) / 3.5) ** 1.6  # noqa: E731
    us = [1.5 + 3.5 * k / 100 for k in range(101)]
    pts = [(u, g(u)) for u in us]
    ax.area([(1.5, 0)] + pts + [(5, 0)], "done")
    ax.area([(0, 1)] + pts + [(0, 4)], "active")
    ax.area([(0, 0), (1.5, 0), (1.5, 1), (0, 1)], "muted")
    for a, b in (((0, 4), (5, 4)), ((5, 4), (5, 0)), ((0, 1), (1.5, 1)), ((1.5, 1), (1.5, 0))):
        ax.seg(*a, *b, "ink", 1.5)
    f.poly([(ax.X(u), ax.Y(v)) for u, v in pts], "path", None, 3.2)
    ax.dot(1.5, 1, "path")
    ax.dot(5, 4, "path")
    ax.label(3.6, 0.95, "∫ *v* d*u*", "ink", 18, bold=True)
    ax.label(1.7, 2.9, "∫ *u* d*v*", "ink", 18, bold=True)
    ax.label(0.75, 0.48, "*uv* at *a*", "ink", 13.5, bold=True)
    ax.label(5, 4, "*uv* at *b*", "ink", 13.5, "end", dx=8, dy=-17, bold=True)
    ax.label(5.6, 0, "*u*", "ink", 16, dx=4, dy=18, bold=True)
    ax.label(0, 4.6, "*v*", "ink", 16, dx=-16, dy=0, bold=True)
    return f


@figure("ip-saw")
def _():
    f = Fig(700, 380, "Four panels. Top: the saw over two and a half periods with its jumps, and the triangle with its corners. Bottom: the size of the overtones 1 to 9. For the saw 0.64, 0.32, 0.21, 0.16 and so on. For the triangle 0.81, then 0, 0.09, 0, 0.03, and after that hardly anything.")

    def tri(t):
        t %= 1
        return 4 * t if t < 0.25 else 2 - 4 * t if t < 0.75 else 4 * t - 4

    saw = _panel(f, (44, 34, 290, 110), (0, 2.5), (-1.2, 1.2), (0.5, 0.5), (1, 2), (-1, 0, 1))
    peak = _panel(f, (396, 34, 290, 110), (0, 2.5), (-1.2, 1.2), (0.5, 0.5), (1, 2), (-1, 0, 1))
    for k, end in ((0, 1), (1, 2), (2, 2.5)):
        saw.seg(k, 1, end, 1 - 2 * (end - k), "path", 3)
        if end < 2.5:
            saw.seg(end, -1, end, 1, "warn", 2, dash=True)
    peak.plot(tri, "path", 3, domain=(0, 2.5), samples=1000)
    low = _panel(f, (44, 210, 290, 120), (0, 9.8), (0, 0.9), (1, 0.2), range(1, 10), (0, 0.4, 0.8))
    high = _panel(f, (396, 210, 290, 120), (0, 9.8), (0, 0.9), (1, 0.2), range(1, 10), (0, 0.4, 0.8))
    for k in range(1, 10):
        _column(low, k - 0.3, k + 0.3, 2 / (math.pi * k), "active")
        if k % 2:
            _column(high, k - 0.3, k + 0.3, 8 / (math.pi * k) ** 2, "active")
    saw.label(0, 1.2, "saw: jumps", "path", 13.5, "start", dx=8, dy=-11, bold=True)
    peak.label(0, 1.2, "triangle: corners", "path", 13.5, "start", dx=8, dy=-11, bold=True)
    for ax in (low, high):
        ax.label(0, 0.9, "size of the overtone", "active", 13, "start", dx=8, dy=-11, bold=True)
        ax.label(9.8, 0, "number *k*", "ink", 12.5, "end", dy=33)
    return f


@figure("ip-winch")
def _():
    f = Fig(640, 320, "Force over position. From 0 to 2 metres the force falls along a slanting line from 900 to 800 newtons, then drops to 300 and stays there up to 5 metres. Three regions: a long block 5 metres long and 300 high, a block 2 metres long from 300 to 800, and a thin triangle on top of it.")
    ax = _panel(f, (60, 32, 520, 230), (0, 5.4), (0, 1000), (1, 100), (0, 1, 2, 3, 4, 5), (0, 300, 800))
    ax.area([(0, 0), (5, 0), (5, 300), (0, 300)], "done")
    ax.area([(0, 300), (2, 300), (2, 800), (0, 800)], "warn")
    ax.area([(0, 800), (2, 800), (0, 900)], "active")
    ax.seg(0, 900, 2, 800, "path", 3)
    ax.seg(2, 300, 5, 300, "path", 3)
    ax.seg(2, 300, 2, 800, "path", 2, dash=True)
    ax.seg(0, 300, 2, 300, "muted", 1.4)
    ax.seg(0, 800, 2, 800, "muted", 1.4)
    ax.label(2.5, 150, "300 · 5 = 1,500", "ink", 15, bold=True)
    ax.label(1, 550, "the jump: 500 · 2 = 1,000", "ink", 14, bold=True)
    ax.label(2.15, 860, "the leak: 100", "active", 14, "start", bold=True)
    ax.label(0, 1000, "force, newtons", "ink", 13, "start", dx=8, dy=-12, bold=True)
    ax.label(5.4, 0, "position, metres", "ink", 12.5, "end", dy=33)
    return f


@figure("ip-saver")
def _():
    f = Fig(700, 290, "Two panels with the number of shares from 0 to 192 on the lower axis and the price on the other. In both a box is 192 wide and 50 high. Left: the path rises from 50 to 74 and comes back to 50. Right: the path falls from 50 to 26 and comes back to 50.")
    for i, (sign, title, tone) in enumerate(((1, "up, then down", "warn"), (-1, "down, then up", "done"))):
        ax = _panel(f, (48 + 346 * i, 38, 288, 194), (0, 204), (0, 82), (24, 10), (0, 96, 192), (0, 26, 50, 74))
        price = lambda q, sign=sign: 50 + sign * (q / 8) * (24 - q / 8) / 6  # noqa: E731
        qs = [192 * k / 100 for k in range(101)]
        if sign > 0:
            ax.area([(0, 0), (192, 0), (192, 50), (0, 50)], "path")
        else:
            ax.area([(0, 0)] + [(q, price(q)) for q in qs] + [(192, 0)], "path")
        ax.area([(q, price(q)) for q in qs], tone)
        ax.seg(0, 50, 192, 50, "ink", 1.6)
        ax.seg(192, 0, 192, 50, "ink", 1.6)
        ax.plot(price, "path", 3, domain=(0, 192))
        ax.label(96, 60 if sign > 0 else 40, "loss 3,072" if sign > 0 else "gain 3,072", tone, 14, dy=0, bold=True)
        ax.label(0, 82, f"price, euros: {title}", "ink", 13, "start", dx=8, dy=-12, bold=True)
        ax.label(204, 0, "shares", "ink", 12.5, "end", dy=33)
    return f


@figure("ip-museum")
def _():
    f = Fig(640, 310, "Visitors over the fee from 0 to 40 euros. The curve falls from 400 to 0. A block 8 wide and 256 high is marked 2,048. The area under the curve to the right of 8 is marked 2,731. One thin row in it, at the height of 100 visitors, reaches from 8 to the curve at 20.")
    q = lambda p: 400 * (1 - p / 40) ** 2  # noqa: E731
    ax = _panel(f, (60, 32, 530, 220), (0, 42), (0, 420), (5, 50), (0, 8, 20, 30, 40), (0, 100, 256, 400))
    ax.area([(0, 0), (8, 0), (8, 256), (0, 256)], "active")
    _under(ax, q, 8, 40, "done")
    ax.plot(q, "path", 3, domain=(0, 40))
    ax.seg(8, 0, 8, 256, "ink", 1.6)
    ax.seg(0, 256, 8, 256, "ink", 1.6)
    ax.seg(8, 100, 20, 100, "warn", 5)
    ax.label(4, 128, "2,048", "ink", 15, bold=True)
    ax.label(13.2, 50, "2,731", "ink", 15, bold=True)
    ax.label(20.6, 112, "one visitor with the limit 20 gains 12", "warn", 13.5, "start", dy=-6, bold=True)
    ax.label(0, 420, "visitors a day", "ink", 13, "start", dx=8, dy=-11, bold=True)
    ax.label(42, 0, "fee, euros", "ink", 12.5, "end", dy=33)
    return f


@figure("ip-recipe")
def _():
    f = Fig(660, 300, "The numbers E 0 to E 8. The true values fall slowly from 0.63 to 0.10. The forward recipe follows them up to E 5, is visibly too low at E 6, too high at E 7 and at −0.73 at E 8. The backward recipe, from E 12 = 0 on the right, joins the true values at once.")
    true = [0.63212, 0.36788, 0.26424, 0.20728, 0.17089, 0.14553, 0.12680, 0.11238, 0.10093, 0.09161, 0.08388, 0.07735, 0.07177]
    forward = [0.6321, 0.3679, 0.2642, 0.2074, 0.1704, 0.1480, 0.1120, 0.2160, -0.7280]
    back = {12: 0.0, 11: 0.08333, 10: 0.08333, 9: 0.09167, 8: 0.10093}
    ax = _panel(f, (56, 28, 560, 220), (0, 12.6), (-0.8, 0.8), (1, 0.2), range(0, 13), (-0.8, -0.4, 0, 0.4, 0.8))
    f.poly([(ax.X(k), ax.Y(v)) for k, v in enumerate(true)], "path", None, 2.4)
    f.poly([(ax.X(k), ax.Y(v)) for k, v in enumerate(forward)], "warn", None, 2.2, dash=True)
    f.poly([(ax.X(k), ax.Y(v)) for k, v in back.items()], "done", None, 2.2, dash=True)
    for k, v in enumerate(forward):
        ax.dot(k, v, "warn")
    for k, v in back.items():
        ax.dot(k, v, "done")
    ax.label(7.3, -0.5, "forwards", "warn", 14, "end", bold=True)
    ax.label(11, 0.08, "backwards", "done", 14, dy=-24, bold=True)
    ax.label(1.2, 0.42, "true values", "path", 14, "start", dx=2, dy=-4, bold=True)
    ax.label(12.6, -0.8, "number *n*", "ink", 12.5, "end", dy=33)
    return f


@figure("ip-edge")
def _():
    f = Fig(690, 260, "Left: a bell curve over −3.4 to 3.4 that is practically 0 at both ends. Right: a density that is 0 for negative x, jumps to 0.4 at 0 and falls from there. The height at 0 is marked.")
    ax = _panel(f, (40, 34, 290, 170), (-3.6, 3.6), (0, 0.48), (1, 0.1), (-3, 0, 3), (0, 0.2, 0.4))
    bx = _panel(f, (386, 34, 290, 170), (-1.5, 9), (0, 0.48), (1, 0.1), (0, 3, 6, 9), (0, 0.2, 0.4))
    bell = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi)  # noqa: E731
    wait = lambda x: 0.4 * math.exp(-0.4 * x)  # noqa: E731
    _under(ax, bell, -3.6, 3.6, "done")
    _under(bx, wait, 0, 9, "done")
    ax.plot(bell, "path", 3)
    bx.plot(wait, "path", 3, domain=(0, 9))
    bx.seg(-1.5, 0, 0, 0, "path", 3)
    bx.seg(0, 0, 0, 0.4, "warn", 4)
    bx.dot(0, 0.4, "warn")
    for x in (-3.3, 3.3):
        ax.dot(x, bell(x), "active")
    ax.label(-3.3, 0.04, "0", "active", 15, dy=-10, bold=True)
    ax.label(3.3, 0.04, "0", "active", 15, dy=-10, bold=True)
    bx.label(0.3, 0.42, "not 0 at this end", "warn", 14, "start", bold=True)
    return f


# -- 10.7 trigonometric integrals and substitutions ---------------------------------


def _ring(cx, cy, r, a0, a1, steps=60):
    """Points on a circle from angle a0 to a1 in degrees, counter-clockwise."""
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / steps)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * k / steps))) for k in range(steps + 1)]


@figure("tr-eclipse")
def _():
    f = Fig(660, 270, "Left: two discs of the same size. The centre of the second lies on the edge of half of the diameter of the first, one radius away. Their common part is a lens, cut into two equal caps by a vertical line at one half. Right: the right-hand cap alone, between the line at one half and the edge at 1, above and below the axis.")
    r, y0, xs = 100, 135, 130
    f.circle(xs, y0, r, "active", "active", 2)
    f.poly(_ring(xs, y0, r, -60, 60) + _ring(xs + r, y0, r, 120, 240), "path", "path", 1.5, closed=True)
    f.circle(xs + r, y0, r, "path", None, 2)
    f.line(xs + r / 2, y0 - 87, xs + r / 2, y0 + 87, "ink", 1.6, dash=True)
    f.dot(xs, y0, "ink", 4)
    f.dot(xs + r, y0, "ink", 4)
    f.text(xs - 45, y0 - 40, "sun", "ink", 15, bold=True)
    f.text(xs + r + 48, y0 - 40, "moon", "ink", 15, bold=True)
    f.text(xs - 10, y0 + 17, "0", "ink", 13)
    f.text(xs + r + 6, y0 + 17, "1", "ink", 13)
    x1, s = 420, 190
    f.poly(_ring(x1, y0, s * 0.62, -60, 60), "path", "path", 2.4, closed=True)
    f.line(x1 - 14, y0, x1 + s * 0.62 + 60, y0, "muted", 1.6, arrow=True)
    top = y0 - s * 0.62 * math.sin(math.radians(60))
    f.line(x1 + s * 0.31, top, x1 + s * 0.31, y0 + (y0 - top), "ink", 1.6, dash=True)
    xx = x1 + s * 0.62 * 0.8
    f.line(xx, y0, xx, y0 - s * 0.62 * 0.6, "warn", 3)
    f.text(xx + 34, y0 - s * 0.62 * 0.6 + 8, "√(1 − *x*²)", "warn", 15, "start", bold=True)
    f.dot(x1, y0, "ink", 4)
    f.text(x1, y0 + 17, "0", "ink", 13)
    f.text(x1 + s * 0.31 - 13, y0 + 17, "½", "ink", 15)
    f.text(x1 + s * 0.62 + 10, y0 + 17, "1", "ink", 13)
    f.text(xx + 4, y0 + 17, "*x*", "warn", 15, bold=True)
    return f


@figure("tr-squares")
def _():
    f = Fig(640, 250, "Two curves between 0 and 1 over a full turn. The squared cosine begins at 1, falls to 0 at 90 degrees and rises again to 1 at 180 degrees, twice in a turn. The squared sine does the opposite. A level line at one half runs through the middle of both.")
    ax = _panel(f, (46, 28, 560, 170), (0, 2 * math.pi), (0, 1.12), (math.pi / 2, 0.5), [k * math.pi / 2 for k in range(5)], (0, 0.5, 1), lambda v: f"{math.degrees(v):.0f}°", lambda v: "½" if v == 0.5 else show(v))
    cos2 = lambda t: math.cos(t) ** 2  # noqa: E731
    _under(ax, cos2, 0, 2 * math.pi, "path", 300)
    ax.seg(0, 0.5, 2 * math.pi, 0.5, "ink", 2, dash=True)
    ax.plot(cos2, "path", 3, samples=300)
    ax.plot(lambda t: math.sin(t) ** 2, "warn", 3, samples=300)
    ax.label(math.pi, 1, "cos² *θ*", "path", 15, dy=-13, bold=True)
    ax.label(math.pi / 2, 1, "sin² *θ*", "warn", 15, dy=-13, bold=True)
    return f


@figure("tr-sector")
def _():
    f = Fig(420, 330, "A quarter of the unit circle. The strip from 0 to x under the arc is cut by the radius that goes to the point on the arc. Above the radius lies a sector with the angle theta at the centre, below it a right triangle with the base x and the height root of one minus x squared.")
    ax = _panel(f, (50, 26, 280, 265), (0, 1.12), (0, 1.06), (0.5, 0.5), (0, 1), (1,))
    th = math.radians(44)
    x, y = math.sin(th), math.cos(th)
    arc = [(math.sin(th * k / 40), math.cos(th * k / 40)) for k in range(41)]
    ax.area([(0, 0)] + arc, "active")
    ax.area([(0, 0), (x, 0), (x, y)], "done")
    ax.plot(lambda v: math.sqrt(max(0, 1 - v * v)), "path", 3, domain=(0, 1), samples=400)
    ax.seg(0, 0, x, y, "ink", 2.4)
    ax.seg(x, 0, x, y, "warn", 3)
    f.arc(ax.X(0), ax.Y(0), 62, 46, 90, "ink", 1.6)
    ax.label(0.115, 0.3, "*θ*", "ink", 17, bold=True)
    ax.label(0.25, 0.7, "½ *θ*", "ink", 17, bold=True)
    ax.label(0.44, 0.17, "½ *x* √(1 − *x*²)", "ink", 14, bold=True)
    ax.label(x, 0, "*x*", "warn", 16, dy=15, bold=True)
    ax.label(x, 0.13, "√(1 − *x*²)", "warn", 14, "start", dx=7, dy=0, bold=True)
    ax.label(0.42, 0.42, "1", "ink", 15, dx=-14, dy=-8, bold=True)
    return f


@figure("tr-triangles")
def _():
    f = Fig(700, 250, "Three right triangles with the angle theta at the lower left. First: hypotenuse a, opposite side x, the root of a squared minus x squared along the bottom. Second: bottom a, opposite side x, the hypotenuse is the root of a squared plus x squared. Third: bottom a, hypotenuse x, the opposite side is the root of x squared minus a squared.")
    data = (
        (30, 160, 120, "√(*a*² − *x*²)", "*x*", "*a*", ("warn", "ink", "path"), "*x* = *a* sin *θ*"),
        (275, 130, 130, "*a*", "*x*", "√(*a*² + *x*²)", ("path", "ink", "warn"), "*x* = *a* tan *θ*"),
        (500, 105, 140, "*a*", "√(*x*² − *a*²)", "*x*", ("path", "warn", "ink"), "*x* = *a*/cos *θ*"),
    )
    y0 = 185
    for x0, w, h, low, side, hyp, tones, rule in data:
        f.poly([(x0, y0), (x0 + w, y0), (x0 + w, y0 - h)], "muted", "muted", 1, closed=True)
        f.line(x0, y0, x0 + w, y0, tones[0], 3.4)
        f.line(x0 + w, y0, x0 + w, y0 - h, tones[1], 3.4)
        f.line(x0, y0, x0 + w, y0 - h, tones[2], 3.4)
        f.rect(x0 + w - 11, y0 - 11, 11, 11, "ink", None, 1.2)
        f.arc(x0, y0, 34, 0, math.degrees(math.atan2(h, w)), "ink", 1.6)
        f.text(x0 + 46, y0 - 15, "*θ*", "ink", 16, bold=True)
        f.text(x0 + w / 2, y0 + 17, low, tones[0], 15, bold=True)
        f.text(x0 + w + 8, y0 - h / 2, side, tones[1], 15, "start", bold=True)
        f.text(x0 + w / 2 - 12, y0 - h / 2 - 16, hyp, tones[2], 15, "end", bold=True)
        f.text(x0 + w / 2, y0 + 47, rule, "ink", 16, bold=True)
    return f


@figure("tr-half")
def _():
    f = Fig(520, 330, "A unit circle. From the point (−1, 0) on its left edge a line rises to the right and meets the circle in a second point. The angle between this line and the axis is half of theta. The angle at the centre between the axis and the radius to the second point is theta. On the vertical axis the line cuts off the height t.")
    cx, cy, r = 240, 172, 130
    th = math.radians(66)
    px, py = cx + r * math.cos(th), cy - r * math.sin(th)
    t = math.tan(th / 2)
    f.line(cx - r - 36, cy, cx + r + 60, cy, "muted", 1.5, arrow=True)
    f.line(cx, cy + r + 18, cx, cy - r - 26, "muted", 1.5, arrow=True)
    f.circle(cx, cy, r, "path", None, 2.6)
    f.line(cx - r, cy, px + 0.32 * (px - cx + r), py - 0.32 * (cy - py), "warn", 3)
    f.line(cx, cy, px, py, "ink", 2.4)
    f.arc(cx, cy, 32, 0, 66, "ink", 1.8)
    f.arc(cx - r, cy, 52, 0, 33, "warn", 1.8)
    f.text(cx + 45, cy - 23, "*θ*", "ink", 17, bold=True)
    f.text(cx - r + 72, cy - 17, "*θ*/2", "warn", 16, bold=True)
    f.line(cx, cy, cx, cy - r * t, "done", 4)
    f.text(cx - 12, cy - r * t / 2 - 2, "*t*", "done", 18, "end", bold=True)
    f.dot(cx - r, cy, "warn", 5)
    f.dot(px, py, "path", 5)
    f.text(cx - r - 8, cy + 18, "(−1, 0)", "ink", 14, "end", bold=True)
    f.text(px + 26, py + 6, "(cos *θ*, sin *θ*)", "path", 15, "start", bold=True)
    return f


@figure("tr-mercator")
def _():
    f = Fig(640, 370, "Left: a quarter of the globe with parallels of latitude every 10 degrees. Right: the same parallels on Mercator's map. Near the equator they lie as far apart as on the globe. At 60 degrees the steps are twice as large, at 80 degrees nearly six times. The top line of the map is 85.05 degrees.")
    r, x0, y0 = 104, 40, 350
    left, right = 330, 600
    high = lambda d: r * math.log(1 / math.cos(math.radians(d)) + math.tan(math.radians(d)))  # noqa: E731
    f.arc(x0, y0, r, 0, 90, "path", 3)
    f.line(x0, y0, x0 + r, y0, "muted", 1.5)
    f.line(x0, y0, x0, y0 - r, "muted", 1.5)
    for d in (0, 10, 20, 30, 40, 50, 60, 70, 80):
        big = d in (0, 30, 60, 80)
        a = math.radians(d)
        gx, gy = x0 + r * math.cos(a), y0 - r * math.sin(a)
        f.line(x0, gy, gx, gy, "path" if big else "muted", 2 if big else 1.1)
        f.line(gx, gy, left, y0 - high(d), "muted", 1, dash=True)
        f.line(left, y0 - high(d), right, y0 - high(d), "path" if big else "muted", 2.4 if big else 1.3)
        if big:
            f.text(right + 6, y0 - high(d), f"{d}°", "path", 14, "start", bold=True)
    top = high(85.0511)
    f.line(left, y0 - top, right, y0 - top, "warn", 3)
    f.text(right + 6, y0 - top, "85°", "warn", 14, "start", bold=True)
    f.line(left, y0, left, y0 - top, "ink", 1.4)
    f.line(right, y0, right, y0 - top, "ink", 1.4)
    f.text(x0, y0 - r - 34, "globe", "ink", 15, "start", bold=True)
    f.text((left + right) / 2, y0 - high(80) - 32, "map", "ink", 15, bold=True)
    return f


@figure("tr-jump")
def _():
    f = Fig(640, 300, "Time over angle for one turn of the crank. The true time rises all the way, more steeply around 180 degrees, up to 3.63 seconds. The formula with the half angle agrees up to 180 degrees, drops there from 1.81 to −1.81 and rises back to 0.")
    ax = _panel(f, (54, 26, 540, 230), (0, 6.6), (-2, 4), (math.pi / 2, 1), [k * math.pi / 2 for k in range(5)], (-2, 0, 2, 4), lambda v: f"{math.degrees(v):.0f}°")
    s = math.sqrt(3)
    F = lambda a: 2 / s * math.atan(math.tan(a / 2) / s)  # noqa: E731
    e = 1e-4
    ax.plot(F, "path", 3.2, domain=(0, math.pi - e))
    ax.plot(lambda a: F(a) + 2 * math.pi / s, "done", 3.2, domain=(math.pi + e, 2 * math.pi))
    ax.plot(F, "warn", 3.2, domain=(math.pi + e, 2 * math.pi))
    ax.seg(math.pi, math.pi / s, math.pi, -math.pi / s, "warn", 2, dash=True)
    ax.dot(2 * math.pi, 2 * math.pi / s, "done")
    ax.dot(2 * math.pi, 0, "warn")
    ax.label(2 * math.pi, 2 * math.pi / s, "3.63", "done", 15, "end", dx=-10, dy=-8, bold=True)
    ax.label(4.6, 3.55, "the time that passes", "done", 14, "end", bold=True)
    ax.label(4.9, -1.3, "the formula alone", "warn", 14, "start", bold=True)
    ax.label(0, 4, "seconds", "ink", 13, "start", dx=8, dy=-11, bold=True)
    return f


@figure("tr-window")
def _():
    f = Fig(560, 280, "Left: a round window with a horizontal strip at the height y above the centre. Right: arrows for the pressure, short at the top edge and longer towards the bottom. The hinge is at the top, the latch at the bottom.")
    cx, cy, r = 150, 140, 105
    f.circle(cx, cy, r, "path", "path", 2.6)
    y = 42
    w = math.sqrt(r * r - y * y)
    f.rect(cx - w, cy - y - 5, 2 * w, 10, "warn", "warn", 2)
    f.line(cx - r - 20, cy, cx + r + 20, cy, "muted", 1.3, dash=True)
    f.line(cx, cy, cx, cy - y + 5, "ink", 2)
    f.text(cx + 12, cy - y / 2 + 2, "*y*", "ink", 16, bold=True)
    f.text(cx, cy - y - 20, "2 √(*r*² − *y*²)", "warn", 14, bold=True)
    f.text(cx, cy - r - 16, "hinge", "ink", 14, bold=True)
    f.text(cx, cy + r + 18, "latch", "ink", 14, bold=True)
    x1 = 330
    f.line(x1, cy - r, x1, cy + r, "path", 5)
    for k in range(9):
        yy = cy - r + 2 * r * k / 8
        size = 70 + 90 * k / 8
        f.line(x1 + size + 10, yy, x1 + 8, yy, "active", 2.2, arrow=True)
    f.text(x1 + 100, cy - r - 16, "pressure", "active", 14, bold=True)
    return f


@figure("tr-net")
def _():
    import random
    rng = random.Random(5)
    f = Fig(520, 260, "A tangle of thin roots on a net of squares. Each place where a root crosses a line of the net is marked with a dot.")
    s, x0, y0, nx, ny = 40, 40, 20, 11, 5.5
    for k in range(nx + 1):
        f.line(x0 + k * s, y0, x0 + k * s, y0 + ny * s, "muted", 1)
    for k in range(6):
        f.line(x0, y0 + k * s, x0 + nx * s, y0 + k * s, "muted", 1)
    marks = []
    for start in ((60, 70, 10), (70, 180, -25), (250, 40, 60), (470, 60, 160), (300, 215, -40), (170, 120, 20)):
        x, y, a = start
        a = math.radians(a)
        pts = [(x, y)]
        for _k in range(34):
            a += rng.uniform(-0.32, 0.32)
            nx1, ny1 = x + 7 * math.cos(a), y + 7 * math.sin(a)
            if not (x0 + 4 < nx1 < x0 + nx * s - 4 and y0 + 4 < ny1 < y0 + ny * s - 4):
                a += 0.9
                continue
            for lines, p, q, other in ((x0, x, nx1, 0), (y0, y, ny1, 1)):
                if math.floor((p - lines) / s) != math.floor((q - lines) / s):
                    c = lines + s * max(math.floor((p - lines) / s), math.floor((q - lines) / s))
                    t = (c - p) / (q - p)
                    marks.append((x + t * (nx1 - x), y + t * (ny1 - y)))
            x, y = nx1, ny1
            pts.append((x, y))
        f.poly(pts, "done", None, 2.6)
    for mx, my in marks:
        f.dot(mx, my, "warn", 4)
    return f


@figure("tr-units")
def _():
    f = Fig(520, 320, "A circle of directions. The arrow x points to the right, the arrow y is turned from it by 50 degrees. One half of the circle belongs to x, another half to y. The two halves overlap in a sector of 130 degrees, from −40 to 90 degrees.")
    cx, cy, r, th = 250, 165, 112, 50
    f.arc(cx, cy, r, -90, 90, "path", 1.2, fill="path")
    f.arc(cx, cy, r, th - 90, th + 90, "active", 1.2, fill="active")
    f.arc(cx, cy, r, th - 90, 90, "done", 2.4, fill="done")
    f.circle(cx, cy, r, "muted", None, 1.4)
    f.line(cx, cy, cx + r + 38, cy, "path", 3.4, arrow=True)
    a = math.radians(th)
    f.line(cx, cy, cx + (r + 38) * math.cos(a), cy - (r + 38) * math.sin(a), "active", 3.4, arrow=True)
    f.arc(cx, cy, 40, 0, th, "ink", 1.8)
    f.text(cx + 54, cy - 22, "*θ*", "ink", 16, bold=True)
    f.text(cx + r + 52, cy, "*x*", "path", 18, bold=True)
    f.text(cx + (r + 54) * math.cos(a), cy - (r + 54) * math.sin(a), "*y*", "active", 18, bold=True)
    f.text(cx + r + 14, cy + 74, "both answer", "done", 14, "start", bold=True)
    f.text(cx + 20, cy + r + 18, "only *x*", "path", 14, "start", bold=True)
    f.text(cx - r + 14, cy - r + 6, "only *y*", "active", 14, "end", bold=True)
    f.text(cx - r - 12, cy + 50, "neither", "muted", 14, "end", bold=True)
    return f


@figure("tr-depth")
def _():
    f = Fig(640, 290, "The angle after each of 32 layers, for four starts: 180, 90, 45 and 20 degrees. All four curves fall. The first falls to 90 and then to 71 degrees in two layers. After 32 layers all of them lie between 9 and 14 degrees.")
    ax = _panel(f, (56, 26, 540, 220), (0, 33), (0, 190), (4, 30), range(0, 33, 4), (0, 90, 180), show, lambda v: f"{v}°")
    step = lambda t: math.acos(min(1.0, (math.sin(t) + (math.pi - t) * math.cos(t)) / math.pi))  # noqa: E731
    for start, tone in ((180, "warn"), (90, "path"), (45, "active"), (20, "done")):
        t = math.radians(start)
        pts = []
        for k in range(33):
            pts.append((ax.X(k), ax.Y(math.degrees(t))))
            t = step(t)
        f.poly(pts, tone, None, 2.4)
        for p in pts:
            f.dot(*p, tone, 2.8)
    ax.label(1.6, 128, "start at 180°", "warn", 14, "start", bold=True)
    ax.label(33, 0, "layers", "ink", 12.5, "end", dy=33)
    ax.label(0, 190, "angle", "ink", 13, "start", dx=8, dy=-10, bold=True)
    return f


# -- 10.8 integrating rational functions ---------------------------------


@figure("rf-train")
def _():
    f = Fig(640, 300, "The speed of the train against time. The curve starts at 10 metres per second, passes 20 after 108 seconds, 25 after 266, 27.5 after 449 and 28.75 after 644 seconds. It bends towards a dashed level line at 30 and stays below it.")
    ax = _panel(f, (62, 26, 530, 214), (0, 1000), (0, 34), (200, 10), (0, 200, 400, 600, 800, 1000), (0, 10, 20, 30), show, show)
    time = lambda v: 10 * (30 * math.log(20 / (30 - v)) - (v - 10))  # noqa: E731
    pts = [(time(v), v) for v in [10 + 19.55 * k / 200 for k in range(201)] if time(v) <= 1000]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        ax.seg(x0, y0, x1, y1, "path", 3)
    ax.seg(0, 30, 1000, 30, "warn", 2, dash=True)
    ax.label(20, 30, "top speed on this grade", "warn", 14, "start", dy=-9, bold=True)
    for v, word in ((10, "gap 20"), (20, "gap 10"), (25, "gap 5"), (27.5, "gap 2.5"), (28.75, "gap 1.25")):
        ax.dot(time(v), v, "active")
        ax.label(time(v), v, word, "ink", 13, "start", dx=6, dy=19)
    f.text(80, 17, "metres per second", "ink", 13, "start")
    f.text(592, 284, "seconds after the slow stretch", "ink", 13, "end")
    return f


@figure("rf-ratio")
def _():
    f = Fig(640, 260, "The curve one over x to the right of its pole at 0. Two areas are shaded. One reaches from 1 to 2 and is tall and narrow. The other reaches from 4 to 8, is four times as wide and a quarter as high. Both carry the label ln 2.")
    ax = _panel(f, (50, 24, 550, 190), (0, 9), (0, 1.45), (1, 0.5), range(0, 10), (0, 0.5, 1), show, show)
    g = lambda x: 1 / x  # noqa: E731
    _under(ax, g, 1, 2, "active", 60)
    _under(ax, g, 4, 8, "compare", 60)
    ax.plot(g, "path", 3, domain=(0.7, 9), samples=200)
    ax.seg(0, 0, 0, 1.42, "warn", 3)
    ax.label(0.12, 1.3, "pole", "warn", 14, "start", bold=True)
    ax.label(1.45, 0.3, "ln 2", "ink", 15, bold=True)
    ax.label(5.8, 0.07, "ln 2", "ink", 15, bold=True)
    ax.label(2.6, 0.55, "1/*x*", "path", 15, "start", bold=True)
    return f


@figure("rf-cross")
def _():
    f = Fig(640, 300, "The formula for the time against the speed, from 10 to 50. The left branch starts at 0, passes 266 at 25 and rises without bound at 30. The right branch comes down from above at 30 and passes 166 at the speed 35. A dashed vertical line at 30 separates them.")
    ax = _panel(f, (66, 26, 530, 214), (10, 45), (-100, 900), (5, 200), range(10, 50, 5), (0, 200, 400, 600, 800), show, show)
    t = lambda v: 10 * (30 * math.log(20 / abs(30 - v)) - (v - 10))  # noqa: E731
    ax.plot(t, "path", 3, domain=(10, 29.46), samples=300)
    ax.plot(t, "muted", 3, domain=(30.4, 40.8), samples=300, dash=True)
    ax.seg(30, -100, 30, 900, "warn", 2.4)
    ax.label(30, -65, "pole", "warn", 14, "start", dx=8, bold=True)
    ax.dot(25, t(25), "active")
    ax.dot(35, t(35), "warn")
    ax.label(25, t(25), "25: 266 s", "ink", 14, "end", dx=-9, dy=-6)
    ax.label(35, t(35), "“35: 166 s”", "ink", 14, "start", dx=10, dy=-6)
    f.text(80, 17, "value of the formula in seconds", "ink", 13, "start")
    f.text(596, 284, "speed in metres per second", "ink", 13, "end")
    return f


@figure("rf-reports")
def _():
    f = Fig(640, 270, "The fraction between 2 and 6. Under it, from 3 to 5, lie two layers. The lower one belongs to the pole at minus 1 and is nearly level. The upper one belongs to the pole at 2 and gets thinner quickly.")
    ax = _panel(f, (50, 24, 550, 200), (2, 6.4), (0, 4.6), (1, 1), (2, 3, 4, 5, 6), (0, 1, 2, 3, 4), show, show)
    low = lambda x: 3 / (x + 1)  # noqa: E731
    top = lambda x: 2 / (x - 2) + 3 / (x + 1)  # noqa: E731
    xs = [3 + 2 * k / 60 for k in range(61)]
    ax.area([(3, 0)] + [(x, low(x)) for x in xs] + [(5, 0)], "compare")
    ax.area([(x, low(x)) for x in xs] + [(x, top(x)) for x in reversed(xs)], "active")
    ax.plot(low, "compare", 2.4, domain=(2, 6.4), samples=100)
    ax.plot(top, "path", 3, domain=(2.55, 6.4), samples=200)
    ax.seg(2, 0, 2, 4.5, "warn", 3)
    ax.label(2.08, 4.2, "pole at 2", "warn", 14, "start", bold=True)
    ax.label(4, 0.24, "from the pole at −1: 1.216", "ink", 14, bold=True)
    ax.label(3.62, 0.98, "from the pole at 2: 2.197", "ink", 14, "start", bold=True)
    return f


@figure("rf-watcher")
def _():
    f = Fig(640, 300, "A straight road from left to right. Above it, 3 metres to the side and level with the mark 2, stands the watcher. A line of length 3 goes from the watcher straight to the road at 2, a second line of length 5 to the road at 6. Between them lies the angle that the head turns.")
    x0, y0, s = 110, 235, 68
    px = lambda x: x0 + s * x  # noqa: E731
    wx, wy = px(2), y0 - 3 * s
    f.poly([(wx, wy), (px(2), y0), (px(6), y0)], "active", "active", 1.4, closed=True)
    f.line(40, y0, 610, y0, "ink", 3, arrow=True)
    for k in range(0, 8):
        f.line(px(k), y0 - 5, px(k), y0 + 5, "ink", 1.4)
        f.text(px(k), y0 + 22, str(k), "ink", 13)
    f.line(wx, wy, px(2), y0, "path", 3)
    f.line(wx, wy, px(6), y0, "path", 3)
    f.arc(wx, wy, 46, -90, -90 + math.degrees(math.atan(4 / 3)), "warn", 3)
    f.dot(wx, wy, "warn", 7)
    f.text(wx - 14, wy + 4, "watcher (2, 3)", "warn", 15, "end", bold=True)
    f.text(wx - 9, y0 - 1.4 * s, "3", "path", 16, "end", bold=True)
    f.text(px(4) + 18, y0 - 1.6 * s, "5", "path", 16, "start", bold=True)
    f.text(wx + 12, wy + 112, "53.1° = 0.927", "warn", 14, "start", bold=True)
    f.dot(px(2), y0, "ink", 5)
    f.dot(px(6), y0, "ink", 5)
    f.text(px(2), y0 + 44, "start", "ink", 14)
    f.text(px(6), y0 + 44, "end", "ink", 14)
    return f


@figure("rf-step")
def _():
    f = Fig(640, 310, "The watcher above the road, a line of sight of length r down to a point on the road, and one step dx on the road. A small right triangle at the step has one side along the line of sight, dr, and one side across it, r times d theta. The large right triangle has the sides b, x minus a, and r.")
    y0, wx, wy = 240, 120, 50
    ex = 450
    d = 120
    far = math.hypot(ex + d - wx, y0 - wy)
    ux, uy = (ex + d - wx) / far, (y0 - wy) / far
    along = (ex - wx) * ux + (y0 - wy) * uy
    f.line(50, y0, 610, y0, "ink", 2.4, arrow=True)
    f.line(wx, wy, wx, y0, "muted", 2, dash=True)
    f.line(wx, wy, ex, y0, "path", 3)
    f.line(wx, wy, ex + d, y0, "path", 1.8, dash=True)
    # foot of the small triangle: from the start of the step at a right angle to the new line of sight
    fx, fy = wx + along * ux, wy + along * uy
    f.poly([(ex, y0), (ex + d, y0), (fx, fy)], "active", "active", 1.4, closed=True)
    f.line(ex, y0, ex + d, y0, "ink", 4)
    f.line(fx, fy, ex + d, y0, "done", 4)
    f.line(ex, y0, fx, fy, "warn", 4)
    f.dot(wx, wy, "warn", 7)
    f.text(wx + 14, wy - 10, "watcher", "warn", 15, "start", bold=True)
    f.text(wx - 9, (wy + y0) / 2, "*b*", "ink", 16, "end", bold=True)
    f.text((wx + ex) / 2, y0 + 22, "*x* − *a*", "ink", 16, bold=True)
    f.text((wx + ex) / 2 - 12, (wy + y0) / 2 + 22, "*r*", "path", 16, "end", bold=True)
    f.text(ex + d / 2, y0 + 22, "d*x*", "ink", 16, bold=True)
    f.text((fx + ex + d) / 2 + 12, (fy + y0) / 2 - 8, "d*r*", "done", 16, "start", bold=True)
    f.text(fx + 2, fy - 16, "*r* d*θ*", "warn", 16, "start", bold=True)
    f.text(ex + d / 2, y0 + 46, "one step", "ink", 13)
    return f


@figure("rf-soap")
def _():
    f = Fig(640, 290, "The amount that has reacted against time. The curve rises quickly from 0, reaches 0.027 after 694 seconds and 0.0297 after 1,683 seconds and comes close to a dashed level line at 0.030. A second dashed line lies far above at 0.050.")
    ax = _panel(f, (66, 26, 530, 206), (0, 2400), (0, 0.056), (400, 0.01), (0, 400, 800, 1200, 1600, 2000, 2400), (0, 0.01, 0.02, 0.03, 0.04, 0.05), lambda v: f"{v:,.0f}", lambda v: f"{v:.2f}" if v else "0")

    def x(t):
        q = 5 / 3 * math.exp(0.0022 * t)
        return (0.03 * q - 0.05) / (q - 1)
    ax.plot(x, "path", 3, samples=300)
    ax.seg(0, 0.03, 2400, 0.03, "warn", 2, dash=True)
    ax.seg(0, 0.05, 2400, 0.05, "muted", 2, dash=True)
    ax.label(2380, 0.03, "all the lye: pole", "warn", 14, "end", dy=-9, bold=True)
    ax.label(2380, 0.05, "all the ester: the other pole", "ink", 14, "end", dy=-9)
    ax.dot(693.66, 0.027, "active")
    ax.dot(1683.5, 0.0297, "active")
    ax.label(693.66, 0.027, "90% after 694 s", "ink", 14, "start", dx=6, dy=22)
    ax.label(1683.5, 0.0297, "99% after 1,683 s", "ink", 14, dy=24)
    f.text(80, 17, "mol per litre", "ink", 13, "start")
    f.text(596, 274, "seconds", "ink", 13, "end")
    return f


@figure("rf-wind")
def _():
    f = Fig(640, 300, "Three curves of force against speed. The pull of the locomotive falls from 300 at 10 to 86 at 35. The level line at 100 is the grade alone and meets the pull at 30. The curve of grade and air rises slowly and meets the pull at 24.3. A vertical line marks the speed 25 of the timetable, just to the right of that.")
    ax = _panel(f, (62, 26, 534, 214), (10, 35), (0, 310), (5, 100), range(10, 36, 5), (0, 100, 200, 300), show, show)
    pull = lambda v: 3000 / v  # noqa: E731
    back = lambda v: 100 + 0.04 * v * v  # noqa: E731
    ax.seg(25, 0, 25, 300, "warn", 2, dash=True)
    ax.plot(pull, "path", 3, samples=200)
    ax.seg(10, 100, 35, 100, "muted", 2.4)
    ax.plot(back, "compare", 3, samples=100)
    ax.dot(30, 100, "ink")
    ax.dot(24.277, back(24.277), "ink")
    ax.label(13, pull(13), "pull of the locomotive", "path", 14, "start", dx=8, dy=-6, bold=True)
    ax.label(10.4, 100, "grade alone", "ink", 14, "start", dy=20)
    ax.label(35, back(35), "grade and air", "compare", 14, "end", dy=-10, bold=True)
    ax.label(25, 285, "timetable: 25", "warn", 14, "start", dx=7, bold=True)
    ax.label(24.277, back(24.277), "24.3", "ink", 14, "end", dx=-4, dy=-10)
    ax.label(30, 100, "30", "ink", 14, dy=20)
    f.text(80, 17, "kilonewtons", "ink", 13, "start")
    f.text(596, 284, "metres per second", "ink", 13, "end")
    return f


@figure("rf-neighbours")
def _():
    f = Fig(640, 290, "Three functions from minus 8 to 4. For c = 5 there are two poles, at minus 5 and minus 1, and the curve is negative between them. For c = 9 there is one double pole at minus 3. For c = 13 there is only a hump at minus 3 with the height one quarter. From 1 to 3 the three curves lie close together.")
    ax = _panel(f, (50, 24, 550, 220), (-8, 4), (-1, 1.5), (1, 0.5), range(-8, 5, 2), (-1, -0.5, 0, 0.5, 1, 1.5), lambda v: show(v).replace("-", "−"), lambda v: show(v).replace("-", "−"))
    g5 = lambda x: 1 / ((x + 1) * (x + 5))  # noqa: E731
    g9 = lambda x: 1 / (x + 3) ** 2  # noqa: E731
    g13 = lambda x: 1 / ((x + 3) ** 2 + 4)  # noqa: E731
    _under(ax, g5, 1, 3, "active", 40)
    for lo, hi in ((-8, -5.17), (-4.72, -1.28), (-0.84, 4)):
        ax.plot(g5, "active", 3, domain=(lo, hi), samples=200)
    for lo, hi in ((-8, -3.82), (-2.18, 4)):
        ax.plot(g9, "compare", 3, domain=(lo, hi), samples=200)
    ax.plot(g13, "path", 3, samples=200)
    ax.label(0.15, 1.1, "*c* = 5", "active", 15, "start", bold=True)
    ax.label(-3, 1.1, "*c* = 9", "compare", 15, bold=True)
    ax.label(-3, 0.25, "*c* = 13", "path", 15, dy=-10, bold=True)
    return f


@figure("rf-wires")
def _():
    f = Fig(640, 280, "The strength of the field between two wires that are 1.2 metres apart. It is very high beside each wire, falls quickly, and is low and nearly level in the middle.")
    ax = _panel(f, (66, 26, 530, 200), (0, 1.2), (0, 1.0), (0.2, 0.2), (0, 0.2, 0.4, 0.6, 0.8, 1, 1.2), (0, 0.2, 0.4, 0.6, 0.8, 1), show, show)
    b = lambda x: 0.02 * (1 / x + 1 / (1.2 - x))  # noqa: E731
    _under(ax, b, 0.0205, 1.1795, "active", 400)
    ax.plot(b, "path", 3, domain=(0.0205, 1.1795), samples=500)
    ax.seg(0, 0, 0, 1, "warn", 3)
    ax.seg(1.2, 0, 1.2, 1, "warn", 3)
    ax.label(0.06, 0.88, "wire", "warn", 14, "start", bold=True)
    ax.label(1.14, 0.88, "wire", "warn", 14, "end", bold=True)
    f.text(80, 17, "millitesla", "ink", 13, "start")
    f.text(596, 266, "metres from the first wire", "ink", 13, "end")
    return f


@figure("rf-panel")
def _():
    f = Fig(640, 300, "Temperature against time. In the sun the panel rises from 165 to 297 kelvin in 444 seconds and then creeps towards the dashed line at 330. In the shadow it falls from 297 to 165 kelvin in 1,646 seconds, ever more slowly.")
    ax = _panel(f, (62, 26, 534, 214), (0, 2000), (100, 350), (500, 50), (0, 500, 1000, 1500, 2000), (100, 150, 200, 250, 300, 350), lambda v: f"{v:,.0f}", show)
    g = lambda y: 0.25 * math.log((1 + y) / (1 - y)) + 0.5 * math.atan(y)  # noqa: E731
    warm = [(745 * (g(y) - g(0.5)), 330 * y) for y in [0.5 + 0.4999 * k / 400 for k in range(401)]]
    warm = [p for p in warm if p[0] <= 2000]
    cool = [(745 / 3 * (1 / y**3 - 1 / 0.9**3), 330 * y) for y in [0.9 - 0.45 * k / 300 for k in range(301)]]
    cool = [p for p in cool if p[0] <= 2000]
    for pts, colour in ((warm, "active"), (cool, "path")):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            ax.seg(x0, y0, x1, y1, colour, 3)
    ax.seg(0, 330, 2000, 330, "warn", 2, dash=True)
    ax.label(1990, 330, "330 K", "warn", 14, "end", dy=-8, bold=True)
    ax.dot(444, 297, "active")
    ax.dot(1646, 165, "path")
    ax.label(444, 297, "444 s", "ink", 14, "start", dx=8, dy=16)
    ax.label(1646, 165, "1,646 s", "ink", 14, dy=-12)
    ax.label(120, 195, "in the sun", "active", 15, "start", dx=16, bold=True)
    ax.label(760, 215, "in the shadow", "path", 15, "start", dy=-8, bold=True)
    f.text(80, 17, "kelvin", "ink", 13, "start")
    f.text(596, 284, "seconds", "ink", 13, "end")
    return f


@figure("rf-butter")
def _():
    f = Fig(660, 270, "A road with two watchers beside it, level with minus 0.7 and plus 0.7. Lines go from each of them to the start of the walk at 0. The first watcher looks forward at 45 degrees and turns by another 45 degrees until she looks along the road. The second looks back at 45 degrees and turns by 135 degrees.")
    x0, y0, s = 250, 215, 150
    c = 1 / math.sqrt(2)
    f.line(40, y0, 640, y0, "ink", 3, arrow=True)
    for wx, a0, turn, word, side in ((-c, -45, 45, "45°", -1), (c, -135, 135, "135°", 1)):
        X, Y = x0 + s * wx, y0 - s * c
        f.poly([(X, Y)] + [(X + 44 * math.cos(math.radians(a0 + turn * k / 40)), Y - 44 * math.sin(math.radians(a0 + turn * k / 40))) for k in range(41)], "active", "active", 1.6, closed=True)
        f.line(X, Y, x0, y0, "path", 2.6)
        f.line(X, Y, X + 150, Y, "path", 2.6, dash=True, arrow=True)
        f.dot(X, Y, "warn", 7)
        f.text(X, Y - 16, "first" if wx < 0 else "second", "warn", 15, bold=True)
        f.text(X + 62, Y + 28, word, "ink", 15, "start", bold=True)
    f.dot(x0, y0, "ink", 5)
    f.text(x0, y0 + 22, "0", "ink", 14)
    f.text(600, y0 + 22, "far out", "ink", 14)
    return f


@figure("rf-enzyme")
def _():
    f = Fig(640, 310, "The constant against the share of the sugar that has been cut, from 0 to 1. The dots, calculated with the two halves taking places, lie between 0.039 and 0.052 all the way. The rings, calculated without, start at the same height and fall to between 0.023 and 0.037 at the right end.")
    ax = _panel(f, (66, 26, 530, 224), (0, 1.02), (0, 0.06), (0.2, 0.01), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06), show, lambda v: f"{v:.2f}" if v else "0")
    data = {
        0.333: ((7, 0.0164), (14, 0.0316), (26, 0.0528), (49, 0.0923), (75, 0.1404), (117, 0.2137), (1052, 0.9834)),
        0.1667: ((8, 0.0350), (16, 0.0636), (28, 0.1080), (52, 0.1980), (82, 0.3000), (103, 0.3780)),
        0.0833: ((49.5, 0.352), (90, 0.575), (125, 0.690), (151, 0.766), (208, 0.900)),
        0.0416: ((10.25, 0.1147), (30.75, 0.3722), (61.75, 0.615), (90.75, 0.747), (112.7, 0.850), (132.7, 0.925), (154.7, 0.940)),
        0.0208: ((17, 0.331), (27, 0.452), (38, 0.611), (62, 0.736), (95, 0.860)),
    }
    for q, solid in ((0, False), (28, True)):
        for a, rows in data.items():
            for t, s in rows:
                c = ((1 + q * a) * -math.log(1 - s) + (60 - q) * a * s) / t
                if solid:
                    ax.dot(s, c, "path")
                else:
                    f.circle(ax.X(s), ax.Y(c), 4.6, "warn", None, 2)
    ax.seg(0, 0.0456, 1.02, 0.0456, "path", 1.6, dash=True)
    ax.label(0.03, 0.0555, "dots: the halves take places too", "path", 14, "start", bold=True)
    ax.label(0.03, 0.023, "rings: only the sugar takes places", "warn", 14, "start", bold=True)
    f.text(80, 17, "constant", "ink", 13, "start")
    f.text(596, 296, "share of the sugar that has been cut", "ink", 13, "end")
    return f


# -- 10.9 numerical integration ---------------------------------


def _parabola(p, q, r):
    """The parabola through three points with equal steps in x, as a function."""
    (x0, y0), (x1, y1), (x2, y2) = p, q, r
    h = x1 - x0
    b, c = (y2 - y0) / (2 * h), ((y0 + y2) / 2 - y1) / (h * h)
    return lambda x: y1 + b * (x - x1) + c * (x - x1) ** 2


@figure("nu-barrel")
def _():
    f = Fig(640, 280, "A barrel lying on its side, 90 centimetres long. Two lids with a diameter of 56 and a belly of 70. Three cuts are marked, at the left lid, in the middle and at the right lid. A dashed line runs from the bung hole at the top of the belly slanting down to the lower edge of the right lid.")
    x0, y0, s = 95, 135, 5
    r = lambda t: (35 - 7 * ((t - 45) / 45) ** 2) * 2.9  # noqa: E731
    top = [(x0 + s * t, y0 - r(t)) for t in range(0, 91, 3)]
    low = [(x0 + s * t, y0 + r(t)) for t in range(90, -1, -3)]
    f.poly(top + low, "muted", "active", 2, closed=True)
    for t, colour in ((0, "path"), (45, "warn"), (90, "path")):
        x = x0 + s * t
        f.poly([(x + 13 * math.cos(math.radians(a)), y0 - r(t) * math.sin(math.radians(a))) for a in range(0, 360, 6)], colour, colour, 2.2, closed=True)
    f.line(x0 + s * 45, y0 - r(45), x0 + s * 90, y0 + r(90), "ink", 2.4, dash=True)
    f.dot(x0 + s * 45, y0 - r(45), "ink", 5)
    f.text(x0 + s * 45 + 12, y0 - r(45) - 8, "bung hole", "ink", 14, "start")
    f.text(x0 + s * 48, y0 + 52, "the merchant's stick", "ink", 14, "start")
    for t, word in ((0, "56 cm"), (45, "70 cm"), (90, "56 cm")):
        f.text(x0 + s * t, y0 + 128, word, "ink", 15, bold=True)
    return f


@figure("nu-parabola")
def _():
    f = Fig(620, 290, "A curve and a dashed parabola that meets it at three readings with equal distances h. The area under the parabola is shaded. Below the three readings stand the weights 1, 4 and 1.")
    ax = _panel(f, (50, 26, 520, 210), (0, 6), (0, 4.6), (10, 10), (), (), show, show)
    g = lambda x: 1.2 + 2.6 * math.sin(0.62 * x) ** 2 + 0.12 * x  # noqa: E731
    xs = (1.2, 2.9, 4.6)
    par = _parabola(*[(x, g(x)) for x in xs])
    _under(ax, par, xs[0], xs[2], "active", 60)
    ax.plot(g, "path", 3, samples=200)
    ax.plot(par, "warn", 2.6, domain=(0.75, 5.05), dash=True, samples=100)
    for x, word, w in zip(xs, ("*y*₀", "*y*₁", "*y*₂"), ("1", "4", "1")):
        ax.seg(x, 0, x, g(x), "ink", 1.8)
        ax.dot(x, g(x), "ink")
        ax.label(x, g(x) / 2, word, "ink", 16, "start", dx=8, bold=True)
        ax.label(x, 0, w, "warn", 20, dy=28, bold=True)
    ax.label((xs[0] + xs[1]) / 2, 0, "*h*", "ink", 15, dy=-9)
    ax.label((xs[1] + xs[2]) / 2, 0, "*h*", "ink", 15, dy=-9)
    ax.label(5.1, par(5.05), "parabola", "warn", 15, "start", dx=3, dy=6, bold=True)
    f.text(60, 264, "weights", "warn", 14, "start")
    return f


@figure("nu-order")
def _():
    f = Fig(660, 330, "Four straight falling lines on scales with powers of ten. The trapezoid line falls by two steps for each step to the right, Simpson's by four steps. Simpson for a curve with an upright edge falls by one and a half steps. The left sum falls by one step.")
    box, xr, yr = (78, 26, 400, 250), (0, 2.1), (-10, 0)
    ax = _panel(f, box, xr, yr, (1, 1), (0, 1, 2), (-10, -8, -6, -4, -2, 0), lambda v: str(10 ** int(v)), lambda v: "1" if v == 0 else "10" + "".join("⁻⁰¹²³⁴⁵⁶⁷⁸⁹"["-0123456789".index(c)] for c in str(int(v))))
    inv = lambda x: 1 / x  # noqa: E731
    circ = lambda x: 4 * math.sqrt(max(0, 1 - x * x))  # noqa: E731

    def simp(fn, a, b, n):
        h = (b - a) / n
        return h / 3 * (fn(a) + fn(b) + sum((4 if k % 2 else 2) * fn(a + k * h) for k in range(1, n)))

    def trap(fn, a, b, n):
        h = (b - a) / n
        return h * (fn(a) / 2 + fn(b) / 2 + sum(fn(a + k * h) for k in range(1, n)))
    left = lambda n: abs(trap(inv, 1, 2, n) + 0.25 / n - math.log(2))  # noqa: E731
    rows = (
        (left, "muted", "left sum"),
        (lambda n: abs(simp(circ, 0, 1, n) - math.pi), "warn", "Simpson, upright"),
        (lambda n: abs(trap(inv, 1, 2, n) - math.log(2)), "compare", "trapezoid"),
        (lambda n: abs(simp(inv, 1, 2, n) - math.log(2)), "path", "Simpson"),
    )
    for fn, colour, word in rows:
        pts = [(math.log10(n), math.log10(fn(n))) for n in (2, 4, 8, 16, 32, 64, 100)]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            ax.seg(x0, y0, x1, y1, colour, 3)
        for x, y in pts:
            ax.dot(x, y, colour)
        ax.label(*pts[-1], word, "ink" if colour == "muted" else colour, 14, "start", dx=12, dy=5 if word != "left sum" else 0, bold=True)
    f.text(92, 17, "miss", "ink", 13, "start")
    f.text(478, 316, "number of strips", "ink", 13, "end")
    return f


@figure("nu-ferry")
def _():
    f = Fig(660, 270, "The waterline of a ferry from above, pointed at the bow on the left and cut off at the stern on the right. Nine stations stand across it, 10 metres apart, with half widths from 0 over 8.4 to 3.0.")
    x0, y0, s = 60, 122, 6.7
    y = [0, 4.1, 6.6, 7.9, 8.4, 8.4, 8.0, 6.3, 3.0]
    up = []
    for k in range(0, 8, 2):
        par = _parabola((10 * k, y[k]), (10 * k + 10, y[k + 1]), (10 * k + 20, y[k + 2]))
        up += [(x0 + s * (10 * k + 20 * j / 24), par(10 * k + 20 * j / 24)) for j in range(25)]
    v = 10
    f.poly([(x, y0 - v * h) for x, h in up] + [(x, y0 + v * h) for x, h in reversed(up)], "path", "active", 2.6, closed=True)
    f.line(x0 - 20, y0, x0 + 80 * s + 20, y0, "muted", 1.4, dash=True)
    for k, h in enumerate(y):
        x = x0 + 10 * k * s
        f.line(x, y0 - v * h, x, y0 + v * h, "warn" if k % 2 else "ink", 2)
        f.text(x, y0 + 114, str(10 * k), "ink", 13)
        f.text(x, y0 + 138, "1" if k in (0, 8) else "4" if k % 2 else "2", "warn" if k % 2 else "ink", 15, bold=True)
    f.text(x0 + 80 * s + 40, y0 + 5, "stern", "ink", 13)
    f.text(x0 - 4, y0 - 14, "bow", "ink", 13, "end")
    return f


@figure("nu-heart")
def _():
    f = Fig(640, 290, "The concentration of dye against time. It rises from 0 to 8 at 9 seconds and falls to 0.9 at 24 seconds. From there a dashed tail continues towards 0. The area under the readings and the area under the tail are shaded differently.")
    ax = _panel(f, (56, 26, 540, 206), (0, 40), (0, 9), (3, 2), range(0, 40, 6), (0, 2, 4, 6, 8), show, show)
    y = [0, 1.2, 4.9, 8.0, 7.4, 5.0, 2.9, 1.6, 0.9]
    for k in range(0, 8, 2):
        par = _parabola((3 * k, y[k]), (3 * k + 3, y[k + 1]), (3 * k + 6, y[k + 2]))
        _under(ax, par, 3 * k, 3 * k + 6, "active", 30)
        ax.plot(par, "path", 3, domain=(3 * k, 3 * k + 6), samples=30)
    tail = lambda t: 0.9 * math.exp(-0.1918 * (t - 24))  # noqa: E731
    _under(ax, tail, 24, 40, "compare", 60)
    ax.plot(tail, "compare", 3, domain=(24, 40), dash=True, samples=60)
    for k, v in enumerate(y):
        ax.dot(3 * k, v, "ink")
    ax.label(9.5, 2.4, "94.5", "ink", 16, bold=True)
    ax.label(28, 1.0, "tail: 4.7", "compare", 15, "start", dy=-8, bold=True)
    f.text(72, 17, "milligrams per litre", "ink", 13, "start")
    f.text(596, 276, "seconds", "ink", 13, "end")
    return f


@figure("nu-quarter")
def _():
    f = Fig(640, 340, "Left: a quarter circle with four strips and two parabolas through the readings. On the left half the first parabola covers the arc. Right: the last two strips enlarged. The second parabola runs clearly below the arc close to the upright edge.")
    g = lambda x: math.sqrt(max(0, 1 - x * x))  # noqa: E731
    p1 = _parabola((0, 1), (0.25, g(0.25)), (0.5, g(0.5)))
    p2 = _parabola((0.5, g(0.5)), (0.75, g(0.75)), (1, 0))
    arc = [(math.cos(math.radians(90 - a)), math.sin(math.radians(90 - a))) for a in range(0, 91, 2)]
    ax = _panel(f, (44, 26, 256, 256), (0, 1.08), (0, 1.08), (0.25, 0.25), (0, 0.5, 1), (0, 0.5, 1), show, show)
    bx = _panel(f, (376, 26, 232, 256), (0.5, 1.04), (0, 0.94), (0.25, 0.25), (0.5, 0.75, 1), (0, 0.25, 0.5, 0.75), show, show)
    for a, pieces in ((ax, ((p1, 0, 0.5), (p2, 0.5, 1))), (bx, ((p2, 0.5, 1),))):
        for par, lo, hi in pieces:
            _under(a, par, lo, hi, "active", 50)
        pts = [p for p in arc if p[0] >= (0 if a is ax else 0.5)]
        pts = pts if a is ax else [(0.5, g(0.5))] + pts
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            a.seg(x0, y0, x1, y1, "path", 3)
        for par, lo, hi in pieces:
            a.plot(par, "warn", 2.6, domain=(lo, hi), dash=True, samples=60)
        for x in (0, 0.25, 0.5, 0.75, 1):
            if a is ax or x >= 0.5:
                a.dot(x, g(x), "ink")
    bx.label(0.93, 0.5, "arc", "path", 15, "start", dy=-6, bold=True)
    bx.label(0.6, 0.45, "parabola", "warn", 15, "start", dx=8, bold=True)
    f.text(172, 326, "four strips", "ink", 14)
    f.text(492, 326, "the last two, enlarged", "ink", 14)
    return f


@figure("nu-dam")
def _():
    f = Fig(660, 300, "Left: three trapezoid-shaped cuts through the dam, nested, 10 metres wide at the top and 2, 5 and 8 metres high. Right: the area of the cut against the distance, rising from 28 over 100 to 208 on a curve that bends upwards. A straight dashed line joins the two ends above the curve, and the space between is shaded.")
    x0, y0, s = 150, 46, 6.4
    for h, colour in ((8, "path"), (5, "warn"), (2, "ink")):
        f.poly([(x0 - 5 * s, y0), (x0 + 5 * s, y0), (x0 + (5 + 2 * h) * s, y0 + h * s * 2.4), (x0 - (5 + 2 * h) * s, y0 + h * s * 2.4)], colour, None, 2.6, closed=True)
        f.text(x0, y0 + h * s * 2.4 - 8, f"{h} m", colour, 14, bold=True)
    f.text(x0, y0 - 12, "10 m", "ink", 14)
    f.text(x0, 220, "heights drawn enlarged", "ink", 13)
    ax = _panel(f, (366, 26, 262, 214), (0, 62), (0, 220), (30, 50), (0, 30, 60), (0, 50, 100, 150, 200), show, show)
    area = lambda x: 10 * (2 + x / 10) + 2 * (2 + x / 10) ** 2  # noqa: E731
    xs = [60 * k / 40 for k in range(41)]
    ax.area([(x, area(x)) for x in xs], "warn")
    ax.plot(area, "path", 3, domain=(0, 60), samples=60)
    ax.seg(0, 28, 60, 208, "warn", 2.4, dash=True)
    for x in (0, 30, 60):
        ax.dot(x, area(x), "ink")
    ax.label(30, 118, "contract", "warn", 15, "end", dx=-8, dy=-14, bold=True)
    ax.label(32, 100, "dam", "path", 15, "start", dx=8, dy=20, bold=True)
    f.text(380, 17, "square metres", "ink", 13, "start")
    f.text(628, 286, "metres along the road", "ink", 13, "end")
    return f


@figure("nu-fridge")
def _():
    f = Fig(660, 270, "Two rows with the same blocks of power, 5 minutes on and 10 minutes off, over two hours. In the upper row the readings come every 15 minutes, and all of them fall into a block. In the lower row there is one reading at a random moment in each quarter of an hour, and three of eight fall into a block.")
    x0, w = 40, 4.85
    rnd = (6.2, 17.1, 41.5, 47.0, 71.9, 83.4, 92.8, 112.6)
    for y0, times in ((96, [2 + 15 * k for k in range(8)]), (214, rnd)):
        for k in range(8):
            f.rect(x0 + w * 15 * k, y0 - 52, w * 5, 52, "path", "path", 1)
        f.line(x0 - 6, y0, x0 + w * 120 + 8, y0, "ink", 2)
        for t in times:
            on = t % 15 < 5
            y = y0 - 52 if on else y0
            f.line(x0 + w * t, y0 + 14, x0 + w * t, y, "warn", 2)
            f.dot(x0 + w * t, y, "warn", 5.5)
    f.text(x0, 30, "every 15 minutes: always 120 watts", "ink", 14, "start", bold=True)
    f.text(x0, 148, "at a random moment of each quarter of an hour", "ink", 14, "start", bold=True)
    f.text(x0 + w * 120, 252, "two hours", "ink", 13, "end")
    return f


@figure("nu-recall")
def _():
    f = Fig(560, 300, "Precision against recall between two settings, from recall 0.25 with precision 0.5 to recall 0.5 with precision 0.25. A dashed straight line joins them. The true curve sags below the line and passes 0.30 where the line has 0.375.")
    ax = _panel(f, (60, 26, 440, 214), (0.2, 0.55), (0, 0.6), (0.05, 0.1), (0.2, 0.3, 0.4, 0.5), (0, 0.2, 0.4, 0.6), show, show)
    true = lambda r: (20 * r) / (10 + 6 * (20 * r - 5))  # noqa: E731
    line = lambda r: 0.75 - r  # noqa: E731
    xs = [0.25 + 0.25 * k / 40 for k in range(41)]
    _under(ax, true, 0.25, 0.5, "active", 60)
    ax.area([(x, line(x)) for x in xs] + [(x, true(x)) for x in reversed(xs)], "warn")
    ax.plot(true, "path", 3, domain=(0.25, 0.5), samples=80)
    ax.seg(0.25, 0.5, 0.5, 0.25, "warn", 2.4, dash=True)
    ax.dot(0.25, 0.5, "ink")
    ax.dot(0.5, 0.25, "ink")
    ax.label(0.385, line(0.385), "straight line", "warn", 15, "start", dx=8, dy=-8, bold=True)
    ax.label(0.36, 0.15, "what the settings deliver", "ink", 14, bold=True)
    ax.label(0.25, 0.5, "5 of 10 alarms", "ink", 13, "start", dx=6, dy=-10)
    ax.label(0.5, 0.25, "10 of 40", "ink", 13, "start", dx=-2, dy=-12)
    f.text(74, 17, "precision", "ink", 13, "start")
    f.text(500, 286, "recall", "ink", 13, "end")
    return f


@figure("nu-ray")
def _():
    f = Fig(660, 380, "A ray from 2 to 6. Above, the density: haze of 0.1 up to 4, then a wall of density 10. Four samples at 2.5, 3.5, 4.2 and 5.5 are marked, and each value is held until the next sample. Below, the light that is left: it falls slowly from 1 to 0.84 and drops to 0 at 4.2.")
    ax = _panel(f, (66, 30, 550, 116), (2, 6), (0, 12), (1, 5), (2, 3, 4, 5, 6), (0, 5, 10), show, show)
    ax.area([(2, 0), (2, 0.5), (4, 0.5), (4, 10), (6, 10), (6, 0)], "active")
    for x0, x1, y in ((2.5, 3.5, 0.5), (3.5, 4.2, 0.5), (4.2, 5.5, 10), (5.5, 6, 10)):
        ax.seg(x0, y, x1, y, "warn", 4)
    ax.seg(4.2, 0.5, 4.2, 10, "warn", 1.6, dash=True)
    for x, y in ((2.5, 0.5), (3.5, 0.5), (4.2, 10), (5.5, 10)):
        ax.dot(x, y, "ink")
    ax.label(3, 2.2, "haze", "ink", 14, bold=True)
    ax.label(5, 5, "wall", "ink", 14, bold=True)
    f.text(80, 20, "density", "ink", 13, "start")
    bx = _panel(f, (66, 206, 550, 130), (2, 6), (0, 1.15), (1, 0.5), (2, 3, 4, 5, 6), (0, 0.5, 1), show, show)
    left = lambda t: math.exp(-0.1 * (t - 2)) if t < 4 else math.exp(-0.2 - 10 * (t - 4))  # noqa: E731
    bx.plot(left, "path", 3, samples=400)
    steps = [(2.5, 1.0), (3.5, 0.9048), (4.2, 0.8437), (4.75, 0.0)]
    rule = lambda t: 1 if t < 2.5 else math.exp(-0.1 * (t - 2.5)) if t < 4.2 else 0.8437 * math.exp(-10 * (t - 4.2))  # noqa: E731
    bx.plot(rule, "warn", 2.4, dash=True, samples=400)
    for x, y in steps[:3]:
        bx.dot(x, y, "ink")
    bx.label(2.5, 1.0, "1", "ink", 13, dy=-10)
    bx.label(3.5, 0.9048, "0.905", "ink", 13, dy=-12)
    bx.label(4.2, 0.8437, "0.844", "ink", 13, "start", dx=8, dy=-2)
    bx.label(4.75, 0.5, "dashed: as the rule sees it", "warn", 14, "start", bold=True)
    bx.label(2.6, 0.5, "light that is left", "path", 14, "start", bold=True)
    f.text(616, 372, "distance along the ray", "ink", 13, "end")
    return f


# -- 10.10 improper integrals ---------------------------------


@figure("ii-well")
def _():
    f = Fig(640, 320, "Four falling curves over ten years. All start at 60 and pass through 30 after one year. Curve A is close to zero after six years, curve D is still above ten after ten years.")
    ax = _panel(f, (56, 26, 500, 240), (0, 10), (0, 64), (1, 10), range(0, 11, 2), (0, 20, 40, 60), show, show)
    r2 = math.sqrt(2) - 1
    rows = (
        (lambda t: 60 / math.sqrt(1 + 3 * t), "warn", "D", 3),
        (lambda t: 60 / (1 + t), "compare", "C", -2),
        (lambda t: 60 / (1 + r2 * t) ** 2, "done", "B", 0),
        (lambda t: 60 * 2.0**-t, "path", "A", 6),
    )
    for fn, colour, word, dy in rows:
        ax.plot(fn, colour, 3, samples=200)
        ax.label(10, fn(10), word, colour, 16, "start", dx=8, dy=dy, bold=True)
    for t, y in ((0, 60), (1, 30)):
        ax.dot(t, y, "ink")
    ax.label(1, 30, "the two readings", "ink", 14, "start", dx=60, dy=-62)
    ax.seg(1.12, 31.5, 2.1, 44, "muted", 1.4)
    f.text(72, 17, "million cubic metres a year", "ink", 13, "start")
    f.text(556, 306, "years", "ink", 13, "end")
    return f


@figure("ii-blocks")
def _():
    f = Fig(640, 440, "Two curves from 1 to 16, cut at 2, 4 and 8. Under 1/x the four pieces have the same area, 0.693. Under 1/x squared the areas are a half, a quarter, an eighth and a sixteenth.")
    for y0, fn, words, name in (
        (26, lambda x: 1 / x, ("0.693",) * 4, "1/*x*"),
        (240, lambda x: 1 / x**2, ("0.5", "0.25", "0.125", "0.0625"), "1/*x*²"),
    ):
        ax = _panel(f, (50, y0, 560, 150), (0, 16.6), (0, 1.08), (1, 0.5), (1, 2, 4, 8, 16), (0, 0.5, 1), show, show)
        for k in range(4):
            a = 2**k
            _under(ax, fn, a, 2 * a, "active" if k % 2 == 0 else "compare", 40)
        ax.plot(fn, "path", 3, domain=(0.93, 16.5), samples=300)
        for k in range(5):
            ax.seg(2**k, 0, 2**k, fn(2**k), "ink", 1.6)
        for k, word in enumerate(words):
            x = 1.5 * 2**k
            ax.label(x, fn(x), word, "ink", 14, "start" if k < 2 else "middle", dx=8 if k < 2 else 0, dy=-10 if k == 1 else -14, bold=True)
        f.text(600, y0 + 14, name, "path", 18, "end", bold=True)
    return f


@figure("ii-mirror")
def _():
    f = Fig(470, 440, "The first quadrant with the diagonal as a dashed line. A chimney rises over the stretch from 0 to 1 on the horizontal axis. A tail runs along the horizontal axis from 1 to the right. Chimney and tail are mirror images. Between them lies a square with side 1.")
    ax = _panel(f, (50, 26, 380, 380), (0, 5), (0, 5), (1, 1), range(6), range(6), show, show)
    pts = [(0, 1), (0, 5)] + [(1 / y**2, y) for y in [5 - 4 * k / 60 for k in range(61)]]
    ax.area(pts, "compare")
    ax.area([(0, 0), (0, 1), (1, 1), (1, 0)], "muted")
    _under(ax, lambda x: 1 / x**2, 1, 5, "active", 80)
    ax.seg(0, 0, 5, 5, "muted", 1.6, dash=True)
    ax.plot(lambda x: x**-0.5, "compare", 3, domain=(0.04, 1), samples=300)
    ax.plot(lambda x: 1 / x**2, "path", 3, domain=(1, 5), samples=200)
    ax.dot(1, 1, "ink")
    ax.label(0.7, 0.2, "1", "ink", 18, bold=True)
    ax.label(0.72, 2.6, "chimney of 1/√*x*", "compare", 15, "start", bold=True)
    ax.label(2.5, 0.5, "tail of 1/*x*²", "path", 15, "start", bold=True)
    return f


@figure("ii-arches")
def _():
    f = Fig(640, 280, "The curve sine x over x from 0 to 19. The first arch is large and above the axis, with the area 1.852. Then smaller arches follow, below and above the axis in turn, with the areas 0.434, 0.257, 0.183, 0.142 and 0.116.")
    ax = _panel(f, (50, 26, 560, 220), (0, 19), (-0.4, 1.1), (math.pi, 0.5), (), (0, 0.5, 1), show, show)
    g = lambda x: math.sin(x) / x if x else 1.0  # noqa: E731
    words = ("1.852", "0.434", "0.257", "0.183", "0.142", "0.116")
    for k, word in enumerate(words):
        a, b = k * math.pi, (k + 1) * math.pi
        _under(ax, g, a, b, "active" if k % 2 == 0 else "compare", 50)
        mid = (a + b) / 2
        if k == 0:
            ax.label(1.2, 0.4, word, "ink", 16, bold=True)
        else:
            ax.label(mid, g(mid), ("−" if k % 2 else "") + word, "ink", 13, dy=22 if k % 2 else -12)
    ax.plot(g, "path", 3, samples=400)
    ax.seg(0, 0, 19, 0, "ink", 1.4)
    return f


@figure("ii-robot")
def _():
    f = Fig(640, 300, "Distance to the shelf against time. The curve with the root reaches zero after five seconds and ends there. The other curve comes closer and closer to zero and is still above it after twelve seconds.")
    ax = _panel(f, (56, 26, 520, 216), (0, 12), (0, 4.3), (1, 1), range(0, 13, 2), range(5), show, show)
    ax.plot(lambda t: 4 * math.exp(-0.5 * t), "warn", 3, samples=200)
    ax.plot(lambda t: (2 - 0.4 * t) ** 2, "path", 3, domain=(0, 5), samples=100)
    ax.seg(5, 0, 12, 0, "path", 4)
    ax.dot(5, 0, "path")
    ax.label(0.2, 0.45, "with the root", "path", 15, "start", bold=True)
    ax.label(3.4, 1.1, "speed = half of what is left", "warn", 15, "start", bold=True)
    f.text(70, 17, "metres to go", "ink", 13, "start")
    f.text(576, 286, "seconds", "ink", 13, "end")
    return f


@figure("ii-rings")
def _():
    f = Fig(560, 380, "A phone in the middle of many masts. Its own mast is close to it. Rings around the phone are shaded in turn. The outer rings contain more masts than the inner ones.")
    cx, cy, s = 280, 190, 40
    for k in range(4, 0, -1):
        f.circle(cx, cy, s * (k + 0.4), "muted", "active" if k % 2 else "path", 1.2)
    f.circle(cx, cy, s * 0.9, "muted", None, 1.2)
    seed = 7
    for i in range(-7, 8):
        for j in range(-5, 6):
            seed = (seed * 1103515245 + 12345) % 2**31
            u = seed / 2**31 - 0.5
            seed = (seed * 1103515245 + 12345) % 2**31
            v = seed / 2**31 - 0.5
            x, y = i + 0.55 * u, j + 0.55 * v
            r = math.hypot(x, y)
            if r < 1 or abs(x * s) > 268 or abs(y * s) > 180:
                continue
            f.dot(cx + s * x, cy + s * y, "ink", 3.2)
    f.line(cx, cy, cx + 14, cy - 14, "warn", 2.4)
    f.dot(cx + 14, cy - 14, "warn", 5)
    f.rect(cx - 5, cy - 8, 10, 16, "ink", "done", 2)
    return f


@figure("ii-bugs")
def _():
    f = Fig(640, 320, "The number of mistakes found against the weeks, on an axis on which equal steps double the time. The curve is still rising steeply at week 27, where it stands at 146. A dashed line marks the total of 300.")
    ax = _panel(f, (56, 26, 530, 232), (0, 12), (0, 320), (1, 100), range(13), (0, 100, 200, 300), lambda k: str(2 ** int(k) - 1) if k <= 9 or k % 2 == 0 else "", show)
    g = lambda k: 300 * (1 - 2 ** (-0.2 * k))  # noqa: E731
    _under(ax, g, 0, math.log2(28), "active", 60)
    ax.plot(g, "path", 3, samples=200)
    ax.seg(0, 300, 12, 300, "warn", 2.2, dash=True)
    ax.label(8.6, 300, "all of them: 300", "warn", 14, "start", dy=18, bold=True)
    for w, n in ((6, "97"), (13, "123"), (27, "146")):
        k = math.log2(1 + w)
        ax.dot(k, g(k), "ink")
        ax.label(k, g(k), n, "ink", 14, "end", dx=-8, dy=-8, bold=True)
    ax.label(math.log2(28), 60, "today", "ink", 14, "end", dx=-6)
    ax.seg(math.log2(28), 0, math.log2(28), g(math.log2(28)), "ink", 1.6)
    f.text(70, 17, "mistakes found", "ink", 13, "start")
    f.text(586, 304, "weeks", "ink", 13, "end")
    return f


@figure("ii-crack")
def _():
    f = Fig(620, 300, "Tension against the distance from the tip of the crack, from 0 to 10 millimetres. The curve climbs without a bound near 0. A dashed line at 500 megapascals meets it at 0.57 millimetres.")
    ax = _panel(f, (66, 26, 500, 216), (0, 10), (0, 1500), (1, 500), range(0, 11, 2), (0, 500, 1000, 1500), show, lambda v: f"{int(v):,}")
    g = lambda x: 30 / math.sqrt(2 * math.pi * x / 1000)  # noqa: E731
    lo = 0.0637
    ax.area([(0, 0), (0, 1500)] + [(lo + (10 - lo) * (k / 120) ** 2, g(lo + (10 - lo) * (k / 120) ** 2)) for k in range(121)] + [(10, 0)], "active")
    pts = [(lo + (10 - lo) * (k / 120) ** 2, g(lo + (10 - lo) * (k / 120) ** 2)) for k in range(121)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        ax.seg(x0, y0, x1, y1, "path", 3)
    ax.seg(0, 500, 10, 500, "warn", 2.2, dash=True)
    ax.seg(0.573, 0, 0.573, 500, "warn", 1.8)
    ax.label(5.2, 500, "here the metal gives way", "warn", 14, "start", dy=-9, bold=True)
    ax.label(3, 80, "carries 12 kilonewtons", "ink", 14, "start")
    f.text(80, 17, "megapascals", "ink", 13, "start")
    f.text(566, 286, "millimetres in front of the tip", "ink", 13, "end")
    return f


@figure("ii-horn")
def _():
    f = Fig(640, 260, "A horn lying on its side. Its mouth is on the left, at 1, with radius 1. To the right it gets narrower and narrower and never ends.")
    x0, y0, s, v = 70, 130, 62, 100
    xs = [1 + 8.2 * (k / 90) ** 1.6 for k in range(91)]
    px = lambda x: x0 + s * (x - 1)  # noqa: E731
    f.poly([(px(x), y0 - v / x) for x in xs] + [(px(x), y0 + v / x) for x in reversed(xs)], "active", "active", 0.5, closed=True)
    for side in (-1, 1):
        f.poly([(px(x), y0 + side * v / x) for x in xs], "path", None, 2.6)
    f.line(x0 - 30, y0, px(9.2) + 30, y0, "muted", 1.4, dash=True)
    for x in (1, 2, 3, 5, 8):
        r = v / x
        pts = [(px(x) + 0.24 * r * math.cos(math.radians(a)), y0 - r * math.sin(math.radians(a))) for a in range(0, 360, 8)]
        f.poly(pts, "compare" if x == 1 else "muted", "compare" if x == 1 else None, 2, closed=True)
        f.text(px(x), 252, str(x), "ink", 13)
    f.text(px(3.0), 54, "radius 1/*x*", "ink", 15, "start")
    f.line(px(2.95), 60, px(2.1), y0 - v / 2.1 - 3, "muted", 1.4)
    return f


@figure("ii-mean")
def _():
    f = Fig(640, 320, "The mean against the cut b, from 1 to 10,000 on a scale of powers of ten. For alpha 2.5 the curve becomes flat at 3. For alpha 2 it is a straight line up to 9.2. For alpha 1.7 it climbs faster and faster to 34.6.")
    ax = _panel(f, (56, 26, 480, 236), (0, 4), (0, 37), (1, 10), range(5), (0, 10, 20, 30), lambda k: f"{10 ** int(k):,}", show)
    rows = (
        (lambda k: 0.7 / 0.3 * (10 ** (0.3 * k) - 1), "warn", "α = 1.7"),
        (lambda k: k * math.log(10), "compare", "α = 2"),
        (lambda k: 3 * (1 - 10 ** (-0.5 * k)), "path", "α = 2.5"),
    )
    for fn, colour, word in rows:
        ax.plot(fn, colour, 3, samples=120)
        ax.label(4, fn(4), word, colour, 15, "start", dx=10, dy=5, bold=True)
    f.text(70, 17, "part of the mean from values up to b", "ink", 13, "start")
    f.text(536, 306, "cut off at *b*", "ink", 13, "end")
    return f


# -- 10.11 areas, volumes and lengths --------------------------


def _bowl1011(ax, layers=0, rim=True):
    """The wall of the bowl r = 4 sqrt(z), and layers as wide as the bowl at their lower edge."""
    h = 9 / layers if layers else 0
    for k in range(1, layers):
        r = 4 * math.sqrt(k * h)
        ax.area([(-r, k * h), (r, k * h), (r, k * h + h), (-r, k * h + h)], "active")
        ax.seg(-r, k * h, r, k * h, "active", 1)
        ax.seg(-r, k * h + h, r, k * h + h, "active", 1)
        for s in (-1, 1):
            ax.seg(s * r, k * h, s * r, k * h + h, "warn", 2.4)
    ax.plot(lambda x: x * x / 16, "path", 3, domain=(-12, 12), samples=200)
    if rim:
        ax.seg(-12, 9, 12, 9, "muted", 1.4, dash=True)


def _oval(ax, z, r, flat):
    """A circle around the upright axis, seen a little from above."""
    return [(ax.X(r * math.cos(t)), ax.Y(z + r * flat * math.sin(t))) for t in [math.pi * k / 40 for k in range(81)]]


@figure("al-bowl")
def _():
    f = Fig(660, 308, "The bowl from the side, twice. On the left it is filled with nine flat discs with upright edges, on the right with thirty. The discs on the right follow the wall so closely that the steps can hardly be seen.")
    for x0, n, word in ((20, 9, "9 layers"), (345, 30, "30 layers")):
        ax = Axes(f, (x0, 50, 295, 221), (-12.4, 12.4), (0, 9.2), grid=None, ticks=None, xname="", yname="", tick_labels=False)
        _bowl1011(ax, n, rim=False)
        f.text(x0 + 147, 20, word, "ink", 15, bold=True)
    f.text(330, 298, "24 cm wide, 9 cm deep", "muted", 13)
    return f


@figure("al-cut")
def _():
    f = Fig(660, 330, "The region between the parabola x equals y squared and the line x equals y plus 2, twice. On the left there are two upright strips. The first goes from the lower branch of the parabola to the upper one, the second from the line to the upper branch. On the right there are two lying strips. Both go from the parabola on the left to the line on the right.")
    for x0, word in ((36, "upright strips: two kinds"), (366, "lying strips: one kind")):
        ax = _panel(f, (x0, 40, 270, 250), (-0.3, 4.3), (-1.4, 2.4), (1, 1), (0, 1, 2, 3, 4), (-1, 0, 1, 2), show, show)
        ys = [-1 + 3 * k / 80 for k in range(81)]
        ax.area([(y * y, y) for y in ys], "path")
        if x0 < 100:
            for a, lo, colour in ((0.5, lambda x: -math.sqrt(x), "warn"), (2.5, lambda x: x - 2, "compare")):
                b = a + 0.22
                ax.area([(a, lo(a)), (b, lo(b)), (b, math.sqrt(b)), (a, math.sqrt(a))], colour)
                ax.area([(a, lo(a)), (b, lo(b)), (b, math.sqrt(b)), (a, math.sqrt(a))], colour)
                ax.seg(a, lo(a), a, math.sqrt(a), colour, 2)
                ax.seg(b, lo(b), b, math.sqrt(b), colour, 2)
            ax.seg(1, -1, 1, 1, "muted", 1.6, dash=True)
        else:
            for a in (-0.5, 1.1):
                b = a + 0.18
                pts = [(a * a, a), (a + 2, a), (b + 2, b), (b * b, b)]
                ax.area(pts, "warn")
                ax.area(pts, "warn")
                ax.seg(a * a, a, a + 2, a, "warn", 2)
                ax.seg(b * b, b, b + 2, b, "warn", 2)
        ax.plot(lambda x: math.sqrt(x), "path", 3, domain=(0, 4.3), samples=300)
        ax.plot(lambda x: -math.sqrt(x), "path", 3, domain=(0, 1.9), samples=300)
        ax.seg(0.6, -1.4, 4.3, 2.3, "active", 3)
        f.text(x0 + 135, 22, word, "ink", 15, bold=True)
    return f


@figure("al-shell")
def _():
    f = Fig(660, 352, "The bowl twice, seen a little from above. On the left one flat disc lies in it, at the height z, with the radius r. On the right one thin upright tube stands in it, at the distance r from the axis. It reaches from the wall of the bowl up to the rim.")
    flat = 0.16
    for x0, word in ((20, "a disc: πr² dz"), (345, "a tube: 2πr · h dr")):
        ax = Axes(f, (x0, 100, 295, 222), (-12.4, 12.4), (-0.2, 9.2), grid=None, ticks=None, xname="", yname="", tick_labels=False)
        ax.plot(lambda x: x * x / 16, "path", 3, domain=(-12, 12), samples=200)
        f.poly(_oval(ax, 9, 12, flat), "path", None, 1.6, closed=True)
        if x0 < 100:
            z, r = 4.4, 4 * math.sqrt(4.4)
            low, top = _oval(ax, z, r, flat), _oval(ax, z + 0.55, r, flat)
            f.poly(low, "active", "active", 1.6, closed=True)
            f.poly(top, "active", "active", 2.4, closed=True)
            ax.seg(0, z + 0.55, r, z + 0.55, "ink", 2, arrow=True)
            ax.label(r / 2, z + 0.55, "*r*", "ink", 17, dy=-11, bold=True)
            ax.seg(0, 0, 0, z, "muted", 1.6, dash=True)
            ax.label(0, 2.0, "*z*", "ink", 17, "start", dx=8, bold=True)
        else:
            r = 6.4
            z = r * r / 16
            for s in (-1, 1):
                ax.area([(s * r, z), (s * (r - 0.55), z), (s * (r - 0.55), 9), (s * r, 9)], "active")
                ax.seg(s * r, z, s * r, 9, "active", 2.4)
            f.poly(_oval(ax, 9, r, flat), "active", None, 2.4, closed=True)
            f.poly(_oval(ax, 9, r - 0.55, flat), "active", None, 1.4, closed=True)
            f.poly(_oval(ax, z, r, flat), "active", "active", 1.6, closed=True)
            ax.seg(0, 9, r, 9, "ink", 2, arrow=True)
            ax.label(r / 2, 9, "*r*", "ink", 17, dy=-11, bold=True)
            ax.label(r, 5.6, "*h*", "ink", 17, "start", dx=9, bold=True)
        f.text(x0 + 147, 22, word, "ink", 15, bold=True)
    return f


@figure("al-chord")
def _():
    f = Fig(600, 380, "A narrow piece of a curve over a stretch dx. Below it lies a tall column, marked: grows with dx. On top of the column sits a small triangle with the sides dx and dy, marked: grows with dx squared. Its long side is the chord ds, and the curve runs close along it.")
    x0, x1, yb, y0, y1 = 170, 350, 340, 200, 70
    f.poly([(x0, yb), (x0, y0), (x1, y0), (x1, yb)], "path", "path", 1.6, closed=True)
    f.poly([(x0, y0), (x1, y0), (x1, y1)], "warn", "warn", 1.6, closed=True)
    f.line(x0, y0, x1, y1, "ink", 3)
    pts = []
    for k in range(-14, 75):
        u = k / 60
        pts.append((x0 + (x1 - x0) * u, y0 - (y0 - y1) * (u + 0.28 * u * (u - 1))))
    f.poly(pts, "active", None, 3, closed=False)
    f.text((x0 + x1) / 2, 276, "area:", "ink", 15)
    f.text((x0 + x1) / 2, 298, "grows with d*x*", "ink", 15)
    f.text(x1 + 22, 178, "area: grows with d*x*²", "warn", 15, "start", bold=True)
    f.line(x1 + 18, 174, x1 - 26, 168, "warn", 1.4)
    f.text((x0 + x1) / 2 - 14, 116, "d*s*", "ink", 19, "end", bold=True)
    f.text((x0 + x1) / 2, 222, "d*x*", "ink", 17, bold=True)
    f.text(x1 + 12, 120, "d*y* = *y*′ d*x*", "ink", 17, "start", bold=True)
    f.line(110, yb, 420, yb, "ink", 1.6)
    return f


@figure("al-lens")
def _():
    f = Fig(520, 500, "One half of a lens, drawn to scale. It is a flat cap, 80 wide and 8.35 deep. Two lines of length 100 run from the centre of the sphere, far below, to the top of the cap and to its edge. In the cap one slice is marked, at the depth t below the top, with the radius r.")
    s, cx, cy = 4.4, 230, 474
    X, Y = (lambda x: cx + s * x), (lambda y: cy - s * y)
    c = math.sqrt(8400)
    cap = [(X(-40 + 80 * k / 80), Y(math.sqrt(10000 - (-40 + k) ** 2))) for k in range(81)]
    f.poly(cap, "path", "path", 2.6, closed=True)
    y = 100 - 4
    r = math.sqrt(10000 - y * y)
    f.line(X(-r), Y(y), X(r), Y(y), "warn", 4.5)
    f.line(X(0), Y(0), X(0), Y(c), "muted", 1.6, dash=True)
    f.line(X(0), Y(0), X(40), Y(c), "ink", 1.8)
    f.line(X(0), Y(0), X(-40), Y(c), "ink", 1.8)
    f.dot(X(0), Y(0), "ink", 4)
    f.text(X(0) + 12, Y(0) + 4, "centre of the sphere", "ink", 13, "start")
    f.text(X(-22), Y(46), "100", "ink", 16, "end", bold=True)
    f.text(X(2), Y(50), "91.65", "muted", 15, "start")
    f.text(X(20), Y(c) + 20, "40", "ink", 15, bold=True)
    f.line(X(0), Y(c) + 8, X(40), Y(c) + 8, "ink", 1.4, arrow=True)
    f.line(X(48), Y(100), X(48), Y(y), "warn", 2)
    f.line(X(0), Y(100), X(50), Y(100), "muted", 1.2, dash=True)
    f.line(X(r), Y(y), X(50), Y(y), "muted", 1.2, dash=True)
    f.text(X(51), Y(98) + 5, "*t*", "warn", 17, "start", bold=True)
    f.text(X(-r) - 38, Y(y) + 3, "slice", "warn", 14, "end")
    f.line(X(-r) - 34, Y(y), X(-r) - 6, Y(y), "warn", 1.4)
    return f


@figure("al-pipe")
def _():
    f = Fig(660, 330, "Left: a pipe from the front with a thin ring at the distance r from the axis. Right: the speed against the distance from the axis, as shares of the largest speed and of the radius. The slow profile is a parabola and falls to 0 at the wall. It has its mean, 0.5, at 0.707. The fast profile stays high and drops just before the wall. It has its mean, 0.817, at 0.758.")
    cx, cy, big = 145, 170, 112
    f.circle(cx, cy, big, "ink", None, 3)
    pts = _ring(cx, cy, 70, 0, 360, 80) + _ring(cx, cy, 60, 360, 0, 80)
    f.poly(pts, "active", "active", 0.5, closed=True)
    f.circle(cx, cy, 70, "active", None, 2)
    f.circle(cx, cy, 60, "active", None, 2)
    f.dot(cx, cy, "ink", 3.5)
    f.line(cx, cy, cx + 59, cy, "ink", 2, arrow=True)
    f.text(cx + 30, cy - 10, "*r*", "ink", 17, bold=True)
    f.line(cx, cy, cx - big * 0.7071, cy + big * 0.7071, "muted", 1.6, arrow=True)
    f.text(cx - 74, cy + 58, "*R*", "ink", 17, bold=True)
    f.text(cx, 306, "2π*r* long, d*r* wide", "active", 14, bold=True)
    ax = _panel(f, (330, 40, 290, 230), (0, 1.04), (0, 1.08), (0.25, 0.25), (0, 0.5, 1), (0, 0.5, 1), show, show)
    ax.plot(lambda x: 1 - x * x, "path", 3, domain=(0, 1), samples=200)
    ax.plot(lambda x: max(0.0, 1 - x) ** (1 / 7), "compare", 3, domain=(0, 1), samples=1500)
    a, b = 1 / math.sqrt(2), 1 - (49 / 60) ** 7
    ax.seg(0, 0.5, a, 0.5, "path", 1.5, dash=True)
    ax.seg(0, 49 / 60, b, 49 / 60, "compare", 1.5, dash=True)
    ax.dot(a, 0.5, "path")
    ax.dot(b, 49 / 60, "compare")
    ax.label(a, 0.5, "0.707", "path", 14, "end", dx=-10, dy=17, bold=True)
    ax.label(b, 49 / 60, "0.758", "compare", 14, "end", dx=-8, dy=19, bold=True)
    ax.label(0.2, 0.96, "slow", "path", 14, dy=22)
    ax.label(0.5, 0.91, "fast", "compare", 14, dy=-13)
    f.text(346, 22, "speed, as a share of the largest", "ink", 13, "start")
    f.text(620, 306, "distance from the axis / *R*", "ink", 13, "end")
    return f


@figure("al-gps")
def _():
    f = Fig(640, 270, "The same straight walk of 50 metres, noted twice. Above, one note every second: the line jumps from one side to the other and back again and again. Below, one note every ten seconds: the line is almost straight. The errors are one metre to the side in both.")
    signs = (1, -1, -1, 1, 1, 1, 1, 1, 1, 1, -1, 1, -1, -1, -1, -1, -1, 1, -1, 1, -1, 1, 1, -1, -1, -1, -1, 1, -1, 1, 1, -1, -1, 1, 1, -1, 1, 1, -1, 1, 1)
    s = 11.6
    for y0, step, word in ((90, 1, "a note every second"), (200, 10, "a note every ten seconds")):
        f.line(30, y0, 30 + 50 * s, y0, "muted", 6)
        pts = [(30 + 1.25 * k * s, y0 - signs[k] * s) for k in range(0, 41, step)]
        f.poly(pts, "warn", None, 2.4, closed=False)
        for x, y in pts:
            f.dot(x, y, "ink", 2.8)
        f.text(30, y0 - 30, word, "ink", 15, "start", bold=True)
        ks = list(range(0, 41, step))
        total = sum(math.hypot(1.25 * step, signs[a] - signs[b]) for a, b in zip(ks, ks[1:]))
        f.text(30 + 50 * s, y0 - 30, f"{total:.1f} m instead of 50 m", "warn", 15, "end", bold=True)
    f.line(30, 246, 30 + 10 * s, 246, "ink", 2)
    f.text(30 + 10 * s + 10, 250, "10 m", "ink", 13, "start")
    return f


@figure("al-tunnels")
def _():
    f = Fig(440, 430, "Two bands of the same width cross at a right angle. Their common part is a square. A circle inside the square touches all four sides.")
    c, h = 215, 78
    for pts in ([(20, c - h), (410, c - h), (410, c + h), (20, c + h)], [(c - h, 20), (c + h, 20), (c + h, 410), (c - h, 410)]):
        f.poly(pts, "path", "path", 0.5, closed=True)
    for a in (-h, h):
        for lo, hi in ((20, c - h), (c + h, 410)):
            f.line(lo, c + a, hi, c + a, "path", 2.6)
            f.line(c + a, lo, c + a, hi, "path", 2.6)
    f.poly([(c - h, c - h), (c + h, c - h), (c + h, c + h), (c - h, c + h)], "active", "active", 3, closed=True)
    f.circle(c, c, h, "compare", None, 3)
    f.line(c - h, 52, c + h, 52, "ink", 1.6)
    for x in (c - h, c + h):
        f.line(x, 46, x, 58, "ink", 1.6)
    f.text(c, 42, "2√(9 − *z*²)", "ink", 16, bold=True)
    f.text(c, c + 5, "the ball", "compare", 14, bold=True)
    f.text(c + h + 14, c + h + 26, "4(9 − *z*²)", "active", 16, "start", bold=True)
    f.line(c + h + 20, c + h + 14, c + h - 10, c + h - 10, "active", 1.4)
    return f


@figure("al-globe")
def _():
    f = Fig(560, 360, "A circle for the Earth and a satellite to the right of it. Two lines from the satellite touch the circle above and below. The part of the circle between the two points is the cap that the satellite sees. The chord between them is at the distance x from the centre. The radius to the upper point makes a right angle with the line of sight.")
    cx, cy, rad = 180, 180, 140
    d = 1.75 * rad
    x = rad * rad / d
    y = math.sqrt(rad * rad - x * x)
    a = math.degrees(math.acos(x / rad))
    f.circle(cx, cy, rad, "path", None, 3)
    f.poly(_ring(cx, cy, rad, -a, a, 60), "active", "active", 4, closed=True)
    f.line(cx, cy, cx + d, cy, "muted", 1.6, dash=True)
    for s in (-1, 1):
        f.line(cx + d, cy, cx + x, cy + s * y, "ink", 2)
    f.line(cx, cy, cx + x, cy - y, "ink", 2)
    f.dot(cx, cy, "ink", 4)
    f.dot(cx + d, cy, "ink", 6)
    f.dot(cx + x, cy - y, "ink", 4)
    f.text(cx + d + 12, cy + 5, "satellite", "ink", 14, "start")
    f.text(cx + x / 2 - 10, cy - y / 2 - 4, "*R*", "ink", 17, "end", bold=True)
    f.line(cx, cy + 14, cx + x, cy + 14, "ink", 1.6)
    f.text(cx + x / 2, cy + 34, "*x*", "ink", 17, bold=True)
    f.line(cx + x, cy + 14, cx + rad, cy + 14, "active", 3)
    f.text(cx + (x + rad) / 2, cy + 36, "*R* − *x*", "active", 15, bold=True)
    f.text(cx + (rad + d) / 2 + 4, cy - 10, "*h*", "ink", 17, bold=True)
    f.text(cx + rad * 0.95, cy - y - 14, "what it sees", "active", 14, "start", bold=True)
    return f


@figure("al-ring")
def _():
    f = Fig(660, 340, "Two balls from the side, each with a hole drilled through the middle. In both the ring that remains is 6 high. The left ball is small, and its ring is thick. The right ball is larger, its hole is much wider, and its ring is thin.")
    s = 25
    for cx, big in ((150, 3.9), (470, 6.4)):
        cy = 172
        b = math.sqrt(big * big - 9)
        f.circle(cx, cy, s * big, "muted", None, 1.4)
        a = math.degrees(math.asin(3 / big))
        for s0 in (0, 180):
            f.poly(_ring(cx, cy, s * big, s0 - a, s0 + a, 50), "active", "active", 2.4, closed=True)
        for y in (-3, 3):
            f.line(cx - s * b, cy + s * y, cx + s * b, cy + s * y, "muted", 1.6, dash=True)
        f.text(cx, cy - 22, "hole", "muted", 14)
        f.line(cx, cy, cx + s * big, cy, "ink", 1.6)
        f.text(cx + 14, cy + 20, "*R*", "ink", 16, bold=True)
        f.dot(cx, cy, "ink", 3)
    f.line(282, 172 - 75, 282, 172 + 75, "ink", 2)
    f.line(276, 97, 288, 97, "ink", 2)
    f.line(276, 247, 288, 247, "ink", 2)
    f.text(272, 178, "6", "ink", 18, "end", bold=True)
    return f


@figure("al-fold")
def _():
    f = Fig(640, 340, "Left: a quarter of a circle from (1, 0) to (0, 1), of length 1.571. Right: what the layer makes of it. From (1, 1) an arc runs down to the axis at 1.414, and from there the curve runs back along the axis to (1, 0). The lengths of the two parts are 1.111 and 0.414.")
    for x0, word in ((50, "before: 1.571"), (370, "after: 1.111 + 0.414 = 1.525")):
        ax = _panel(f, (x0, 40, 240, 240), (0, 1.6), (0, 1.6), (0.5, 0.5), (0, 0.5, 1, 1.5), (0, 0.5, 1, 1.5), show, show)
        q = math.pi / 4
        first = [q * k / 40 for k in range(41)]
        second = [q + t for t in first]
        if x0 < 100:
            one = [(math.cos(t), math.sin(t)) for t in first]
            two = [(math.cos(t), math.sin(t)) for t in second]
        else:
            one = [(math.cos(t) + math.sin(t), math.cos(t) - math.sin(t)) for t in first]
            two = [(math.cos(t) + math.sin(t), 0.0) for t in second]
        f.poly([(ax.X(x), ax.Y(y)) for x, y in one], "path", None, 4, closed=False)
        f.poly([(ax.X(x), ax.Y(y)) for x, y in two], "warn", None, 6 if x0 > 100 else 4, closed=False)
        ax.dot(*one[0], "path")
        ax.dot(*one[-1], "ink")
        ax.dot(*two[-1], "warn")
        f.text(x0 + 120, 22, word, "ink", 15, bold=True)
    f.text(330, 326, "first half of the arc: both units on. second half: one is silent", "muted", 13)
    return f


# -- 10.12 averages and accumulated quantities -----------------


def _pulse1012(t):
    """Blood pressure during one beat of 0.9 seconds."""
    return 80 + 400 * t if t < 0.1 else 75 + 45 * math.exp(-(t - 0.1) / (0.8 / math.log(9)))


@figure("av-pulse")
def _():
    f = Fig(640, 340, "The pressure during one heartbeat of 0.9 seconds. It rises from 80 to 120 in the first tenth of a second and then falls, quickly at first and then slowly, back to 80. A dashed line marks 100. A solid line at 94 marks the mean. The area between the curve and this line is shaded above it and below it.")
    ax = _panel(f, (62, 34, 520, 250), (0, 0.93), (74, 124), (0.1, 10), (0, 0.3, 0.6, 0.9), (80, 100, 120), show, show)
    m = 93.96
    ts = [0.9 * k / 360 for k in range(361)]
    up = [(t, max(m, _pulse1012(t))) for t in ts]
    down = [(t, min(m, _pulse1012(t))) for t in ts]
    ax.area([(0, m)] + up + [(0.9, m)], "active")
    ax.area([(0, m)] + down + [(0.9, m)], "compare")
    ax.seg(0, 100, 0.92, 100, "muted", 1.8, dash=True)
    ax.seg(0, m, 0.92, m, "ink", 2.4)
    ax.plot(_pulse1012, "path", 3.2, domain=(0, 0.9), samples=900)
    ax.label(0.92, 100, "100, the middle", "muted", 14, "end", dy=-12, bold=True)
    ax.label(0.92, m, "94, the mean", "ink", 14, "end", dy=-9, bold=True)
    f.text(80, 18, "pressure", "ink", 13, "start")
    f.text(582, 326, "seconds", "ink", 13, "end")
    return f


@figure("av-balance")
def _():
    f = Fig(600, 340, "The region under the square root of x from 0 to 4 as a flat plate. It lies on a pointed support at 2.4. A strip to the left of the support and a strip to the right are marked, each with an arrow for its distance from the support.")
    s, x0, y0 = 110, 70, 250
    X, Y = (lambda x: x0 + s * x), (lambda y: y0 - s * y)
    pts = [(X(0), Y(0))] + [(X(4 * (k / 80) ** 2), Y(2 * k / 80)) for k in range(81)] + [(X(4), Y(0))]
    f.poly(pts, "path", "path", 2.8, closed=True)
    for a, colour in ((0.9, "warn"), (3.3, "active")):
        b = a + 0.14
        strip = [(X(a), Y(0)), (X(a), Y(math.sqrt(a))), (X(b), Y(math.sqrt(b))), (X(b), Y(0))]
        f.poly(strip, colour, colour, 2, closed=True)
        c = (a + b) / 2
        f.line(X(2.4), Y(-0.16), X(c), Y(-0.16), colour, 2.2, arrow=True)
    f.poly([(X(2.4), Y(0)), (X(2.4) - 20, Y(0) + 40), (X(2.4) + 20, Y(0) + 40)], "ink", "ink", 2, closed=True)
    f.line(X(2.4), Y(0), X(2.4), Y(0.75), "muted", 1.6, dash=True)
    f.dot(X(2.4), Y(0.75), "ink", 5)
    f.text(X(2.4) + 12, Y(0.75) + 5, "(2.4, 0.75)", "ink", 15, "start", bold=True)
    f.text(X(1.6), Y(-0.16) + 24, "*x* − 2.4 < 0", "warn", 15)
    f.text(X(2.98), Y(-0.16) + 24, "*x* − 2.4 > 0", "active", 15, "middle")
    f.text(X(0), Y(0) + 20, "0", "muted", 14)
    f.text(X(4), Y(0) + 20, "4", "muted", 14)
    f.text(X(1.35), Y(1.42), "*y* = √*x*", "path", 17, "end", bold=True)
    return f


@figure("av-pond")
def _():
    f = Fig(640, 330, "The pond from the side. The flat bottom is 4 metres wide, the surface 12. A layer at the height z is marked, with an arrow from it up to the height of the top of the wall. The wall ends half a metre above the water.")
    s, cx, y0 = 44, 280, 290
    X, Y = (lambda x: cx + s * x), (lambda z: y0 - s * 2.2 * z)
    f.poly([(X(-2), Y(0)), (X(2), Y(0)), (X(6), Y(2)), (X(-6), Y(2))], "path", "path", 0.5, closed=True)
    f.poly([(X(-6), Y(2)), (X(-2), Y(0)), (X(2), Y(0)), (X(6), Y(2)), (X(6), Y(2.5)), (X(6.5), Y(2.5)), (X(6.5), Y(1.2))], "ink", None, 3, closed=False)
    f.line(X(-6), Y(2), X(6), Y(2), "path", 2.4)
    z, dz = 0.62, 0.13
    f.poly([(X(-2 - 2 * z), Y(z)), (X(2 + 2 * z), Y(z)), (X(2 + 2 * (z + dz)), Y(z + dz)), (X(-2 - 2 * (z + dz)), Y(z + dz))], "active", "active", 2, closed=True)
    f.line(X(-1), Y(z + dz), X(-1), Y(2.5), "active", 2.6, arrow=True)
    f.text(X(-1) + 12, Y(1.55), "2.5 − *z*", "active", 17, "start", bold=True)
    f.line(X(1.4), Y(0), X(1.4), Y(z), "ink", 1.8, arrow=True)
    f.text(X(1.4) + 10, Y(0.3) + 5, "*z*", "ink", 17, "start", bold=True)
    f.line(X(-1.6), Y(2.5), X(6), Y(2.5), "muted", 1.5, dash=True)
    f.line(X(0), Y(z + dz / 2), X(2 + 2 * z + dz), Y(z + dz / 2), "ink", 1.4)
    f.text(X(2 + 2 * z) + 16, Y(z) + 4, "radius 2 + 2*z*", "ink", 15, "start")
    f.text(X(6.5), Y(2.5) - 10, "wall", "ink", 14, "end")
    return f


@figure("av-sign")
def _():
    f = Fig(600, 300, "The sign. The upper edge is straight, 1.2 long. The left edge is 0.5 long. The lower edge is a parabola that rises to the right end. A dot marks the centre of mass, 0.45 from the left end and 0.20 below the edge. A dashed circle of radius 0.1 sits to the left of it.")
    s, x0, y0 = 400, 70, 60
    X, Y = (lambda x: x0 + s * x), (lambda d: y0 + s * d)
    curve = [(X(1.2 * k / 60), Y(0.5 * (1 - (k / 60) ** 2))) for k in range(61)]
    f.poly([(X(0), Y(0))] + curve + [(X(1.2), Y(0))], "path", "path", 3, closed=True)
    f.circle(X(0.3), Y(0.2), s * 0.1, "warn", None, 2.4)
    f.line(X(0.45), Y(0), X(0.45), Y(0.2), "ink", 1.6, dash=True)
    f.dot(X(0.45), Y(0.2), "ink", 6)
    f.text(X(0.45) + 12, Y(0.2) + 5, "centre of mass", "ink", 15, "start", bold=True)
    f.line(X(0), Y(0) - 16, X(0.45), Y(0) - 16, "ink", 1.6, arrow=True)
    f.text(X(0.225), Y(0) - 24, "0.45", "ink", 15, bold=True)
    f.text(X(0.45) + 9, Y(0.1) + 4, "0.20", "ink", 15, "start", bold=True)
    f.text(X(1.2), Y(0) - 12, "1.2 m", "muted", 14, "end")
    f.text(X(0) - 10, Y(0.25), "0.5 m", "muted", 14, "end")
    f.text(X(0.3), Y(0.2) + 5, "window", "warn", 13)
    return f


@figure("av-bus")
def _():
    f = Fig(660, 280, "Ten right triangles in a row over 100 minutes. Each starts at the height of its gap and falls to zero. The highest ones, 17 and 18, are also the widest. A horizontal line at 6.3 marks the mean.")
    ax = _panel(f, (50, 34, 580, 190), (0, 101), (0, 19), (10, 5), range(0, 101, 20), (0, 5, 10, 15), show, show)
    t = 0
    for g in (3, 17, 6, 14, 10, 2, 18, 9, 11, 10):
        ax.area([(t, 0), (t, g), (t + g, 0)], "active")
        ax.seg(t, g, t + g, 0, "active", 2.6)
        ax.seg(t, 0, t, g, "active", 1.4, dash=True)
        t += g
    ax.seg(0, 6.3, 100, 6.3, "warn", 2.6)
    ax.label(100, 6.3, "6.3", "warn", 15, "end", dy=-10, bold=True)
    f.text(68, 18, "minutes to wait", "ink", 13, "start")
    f.text(630, 266, "you come at this minute", "ink", 13, "end")
    return f


@figure("av-lorry")
def _():
    f = Fig(660, 280, "A lorry from the side. The front axle is at 0, the rear axle at 5, the bed reaches from 1 to 7. The load on the bed rises from front to rear like a ramp. An arrow points down at 4.5, the centre of mass of the load. Two arrows point up at the axles.")
    s, x0, y0 = 72, 90, 190
    X = lambda x: x0 + s * x
    f.poly([(X(-0.7), y0 - 6), (X(-0.7), y0 - 58), (X(-0.3), y0 - 100), (X(0.8), y0 - 100), (X(0.8), y0 - 6)], "muted", "muted", 2, closed=True)
    f.rect(X(1), y0 - 22, 6 * s, 14, "ink", "ink", 1.5)
    f.poly([(X(1), y0 - 22), (X(1), y0 - 22 - 40), (X(7), y0 - 22 - 120), (X(7), y0 - 22)], "active", "active", 2.4, closed=True)
    for x in (0, 5):
        f.circle(X(x), y0 + 8, 22, "ink", "ink", 3)
        f.line(X(x), y0 + 78, X(x), y0 + 36, "compare", 3, arrow=True)
    f.line(X(4.5), y0 - 128, X(4.5), y0 - 30, "warn", 3.4, arrow=True)
    f.text(X(4.5), y0 - 138, "6 t at 4.5 m", "warn", 15, bold=True)
    f.text(X(0) + 12, y0 + 66, "0 m", "ink", 15, "start", bold=True)
    f.text(X(5) + 12, y0 + 66, "5 m", "ink", 15, "start", bold=True)
    f.text(X(1.05), y0 - 84, "0.5 t/m", "active", 14, "start")
    f.text(X(6.95), y0 - 150, "1.5 t/m", "active", 14, "end")
    return f


@figure("av-can")
def _():
    f = Fig(560, 340, "The height of the centre of mass against the level of the drink, from 0 to 12 centimetres. The curve starts at 6, falls steeply to 2.07 at the level 2.07, and climbs again to 6 at the level 12. A dashed line for the level itself meets the curve at its lowest point.")
    ax = _panel(f, (56, 34, 440, 250), (0, 12.3), (0, 7), (2, 1), range(0, 13, 2), range(0, 8, 2), show, show)
    ax.seg(0, 0, 7, 7, "muted", 2, dash=True)
    ax.plot(lambda h: (90 + 13.75 * h * h) / (15 + 27.5 * h), "path", 3.2, domain=(0, 12), samples=400)
    ax.dot(2.07, 2.07, "warn")
    ax.label(2.07, 2.07, "2.07", "warn", 15, "start", dx=8, dy=20, bold=True)
    ax.label(5.6, 5.6, "the level", "muted", 14, "end", dx=-10, dy=-6)
    ax.label(9.2, 4.7, "centre of mass", "path", 14, "start", dx=-6, dy=18)
    f.text(72, 18, "height in cm", "ink", 13, "start")
    f.text(496, 326, "level of the drink in cm", "ink", 13, "end")
    return f


@figure("av-wall")
def _():
    f = Fig(600, 330, "The wall from the side with water on its left. The pressure is drawn as a triangle that becomes wider with the depth. One thick arrow acts on the wall at a third of the height of the water. In the wall an arrow points down from its middle, and the rear lower edge is marked as the turning point.")
    x0, y0, top, w = 330, 280, 60, 82
    f.poly([(30, 88), (x0, 88), (x0, y0), (30, y0)], "path", "path", 0.5, closed=True)
    f.line(30, 88, x0, 88, "path", 2.6)
    f.poly([(x0, 88), (x0 - 120, y0), (x0, y0)], "active", "active", 2, closed=True)
    for k in range(1, 6):
        y = 88 + (y0 - 88) * k / 5.4
        f.line(x0 - 120 * k / 5.4, y, x0 - 3, y, "active", 1.8, arrow=True)
    f.rect(x0, top, w, y0 - top, "ink", "ink", 3)
    yp = y0 - (y0 - 88) / 3
    f.line(x0 - 190, yp, x0 - 3, yp, "warn", 5, arrow=True)
    f.text(x0 - 200, yp + 5, "4,905*h*²", "warn", 17, "end", bold=True)
    f.line(x0 + w / 2, 160, x0 + w / 2, 236, "ink", 4, arrow=True)
    f.text(x0 + w / 2, 148, "weight", "ink", 14, bold=True)
    f.dot(x0 + w, y0, "compare", 7)
    f.text(x0 + w + 6, y0 + 24, "turns here", "compare", 14, "start", bold=True)
    f.line(20, y0, 580, y0, "ink", 2)
    f.line(x0 + w + 24, y0, x0 + w + 24, yp, "warn", 1.8)
    f.line(x0 + w + 4, yp, x0 + w + 30, yp, "muted", 1.4, dash=True)
    f.text(x0 + w + 36, (yp + y0) / 2 - 8, "*h*/3", "warn", 16, "start", bold=True)
    f.text(44, 80, "water", "path", 14, "start")
    f.text(x0 + w / 2, y0 + 24, "*d*", "ink", 17, bold=True)
    return f


@figure("av-count")
def _():
    f = Fig(660, 400, "Above: seven bars, one for each customer, from the arrival to the leaving. Below: the number of people inside, a staircase between 0 and 3. Every step in the lower picture is the start or the end of a bar.")
    people = ((5, 25), (12, 42), (20, 50), (40, 60), (47, 82), (75, 95), (90, 115))
    ax = _panel(f, (50, 30, 570, 168), (0, 121), (0, 7.2), (20, 1), range(0, 121, 20), (), show, show)
    for k, (a, b) in enumerate(people):
        y = 6.2 - k
        colour = "active" if k % 2 == 0 else "compare"
        ax.area([(a, y), (b, y), (b, y + 0.8), (a, y + 0.8)], colour)
        for p, q in (((a, y), (b, y)), ((b, y), (b, y + 0.8)), ((b, y + 0.8), (a, y + 0.8)), ((a, y + 0.8), (a, y))):
            ax.seg(*p, *q, colour, 1.6)
        ax.label((a + b) / 2, y + 0.4, str(b - a), "ink", 13, dy=1, bold=True)
    bx = _panel(f, (50, 250, 570, 108), (0, 121), (0, 3.3), (20, 1), range(0, 121, 20), (0, 1, 2, 3), show, show)
    steps = sorted([(a, 1) for a, _ in people] + [(b, -1) for _, b in people])
    n, last, pts = 0, 0, [(0, 0)]
    for t, c in steps:
        pts += [(t, n), (t, n + c)]
        n += c
    pts.append((120, 0))
    bx.area(pts, "path")
    for p, q in zip(pts, pts[1:]):
        bx.seg(*p, *q, "path", 2.4)
    bx.seg(0, 1.5, 120, 1.5, "warn", 2, dash=True)
    bx.label(119, 1.5, "*L* = 1.5", "warn", 14, "end", dy=-9, bold=True)
    f.text(66, 18, "who is inside, and for how many minutes", "ink", 13, "start")
    f.text(66, 238, "how many are inside", "ink", 13, "start")
    f.text(620, 392, "minutes", "ink", 13, "end")
    return f


# -- 10.13 sums and integrals ----------------------------------


@figure("si-records")
def _():
    f = Fig(660, 300, "The rain of an invented town as 136 thin bars, one for each year from 1890 to 2025. The heights go up and down by chance. Five bars are marked, because each of them was the highest so far: 1890, 1891, 1893, 1921 and 1962.")
    ax = _panel(f, (62, 34, 580, 216), (0, 137), (0, 1000), (10, 250), (), (0, 500, 1000), show, show)
    rng, best = Random(60), 0
    for k in range(136):
        v = 620 + 110 * rng.gauss(0, 1)
        new = v > best
        best = max(best, v)
        ax.area([(k + 0.12, 0), (k + 0.12, v), (k + 0.88, v), (k + 0.88, 0)], "path")
        if new:
            ax.seg(k + 0.5, 0, k + 0.5, v, "warn", 3.2)
            ax.dot(k + 0.5, v + 26, "warn")
    for year in (1890, 1920, 1950, 1980, 2010):
        f.text(ax.X(year - 1889.5), ax.y + ax.h + 16, str(year), "muted", 12)
    f.text(80, 18, "rain in mm", "ink", 13, "start")
    f.text(642, 288, "year", "ink", 13, "end")
    return f


@figure("si-bracket")
def _():
    f = Fig(680, 270, "Two drawings of the curve 1/x with bars of the heights 1, 1/2, 1/3, 1/4 and 1/5. On the left the bars reach from 1 to 6 and each rises above the curve. On the right they reach from 0 to 5 and the curve runs above each of them.")
    for x0, shift, colour in ((44, 0, "active"), (384, -1, "compare")):
        ax = _panel(f, (x0, 24, 270, 200), (0, 6.3), (0, 1.12), (1, 0.25), range(0, 7), (0, 0.5, 1), show, show)
        for k in range(1, 6):
            _column(ax, k + shift, k + 1 + shift, 1 / k, colour, 1.8)
        ax.plot(lambda x: 1 / x, "path", 3.2, domain=(0.9, 6.3), samples=200)
    f.text(179, 258, "bars to the right: too much", "active", 14, bold=True)
    f.text(519, 258, "bars to the left: too little", "compare", 14, bold=True)
    return f


@figure("si-gaps")
def _():
    f = Fig(660, 320, "The bars 1/k from 1 to 8 with the curve 1/x. The pieces above the curve are shaded. In the column between 0 and 1 the same pieces stand above one another, from the height 1 downwards, without overlap.")
    ax = _panel(f, (44, 24, 590, 250), (0, 9.2), (0, 1.1), (1, 0.25), range(0, 10), (0, 0.5, 1), show, show)
    for k in range(1, 9):
        for a, b, c, d in ((k, 1 / k, k + 1, 1 / k), (k, 0, k, 1 / k), (k + 1, 0, k + 1, 1 / k)):
            ax.seg(a, b, c, d, "muted", 1.4)
        for base in (k, 0):
            piece = [(base, 1 / k), (base + 1, 1 / k)] + [(base + j / 20, 1 / (k + j / 20)) for j in range(20, -1, -1)]
            ax.area(piece, "warn")
            for p, q in zip(piece[1:], piece[2:]):
                ax.seg(*p, *q, "warn", 1)
            ax.seg(base, 1 / k, base + 1, 1 / k, "warn", 1.8)
    ax.seg(0, 1, 1, 1, "ink", 2)
    ax.seg(1, 0, 1, 1, "ink", 2)
    ax.plot(lambda x: 1 / x, "path", 3.2, domain=(1, 9.2), samples=200)
    for k in (2, 3):
        f.line(ax.X(k + 0.72), ax.Y(1 / k - 0.035), ax.X(1.08), ax.Y(1 / k - 0.035), "ink", 1.6, arrow=True)
    ax.label(4.6, 0.62, "each piece slides to the left", "ink", 15, "start", bold=True)
    return f


@figure("si-centred")
def _():
    f = Fig(660, 290, "The curve 1/x and bars of the heights 1/2, 1/3, 1/4 and 1/5, each centred over its number. In every bar a small piece of the bar lies above the curve on the right, and a small piece under the curve lies above the bar on the left.")
    ax = _panel(f, (44, 24, 590, 218), (1.2, 5.9), (0, 0.72), (1, 0.25), range(2, 6), (0, 0.25, 0.5), show, show)
    for k in range(2, 6):
        for a, b, c, d in ((k - 0.5, 1 / k, k + 0.5, 1 / k), (k - 0.5, 0, k - 0.5, 1 / k), (k + 0.5, 0, k + 0.5, 1 / k)):
            ax.seg(a, b, c, d, "ink", 2)
        left = [(k - 0.5 + j / 40, 1 / (k - 0.5 + j / 40)) for j in range(21)]
        right = [(k + j / 40, 1 / (k + j / 40)) for j in range(21)]
        ax.area(left + [(k - 0.5, 1 / k)], "compare")
        ax.area(right + [(k + 0.5, 1 / k)], "active")
        ax.seg(k, 0, k, 1 / k, "muted", 1.4, dash=True)
        ax.dot(k, 1 / k, "path")
    ax.plot(lambda x: 1 / x, "path", 3.2, domain=(1.42, 5.9), samples=200)
    ax.label(2.62, 0.56, "curve above the bar", "compare", 14, "start")
    ax.label(2.62, 0.49, "bar above the curve", "active", 14, "start")
    f.text(ax.X(1.5), 282, "1.5", "ink", 13, bold=True)
    f.text(ax.X(5.5), 282, "5.5", "ink", 13, bold=True)
    return f


@figure("si-log")
def _():
    f = Fig(660, 280, "Bars of the heights ln 1 to ln 12, each centred over its number. The curve ln x passes through the middle of each top.")
    ax = _panel(f, (44, 24, 590, 208), (0, 13), (0, 2.8), (1, 0.5), range(1, 13), (0, 1, 2), show, show)
    for k in range(2, 13):
        _column(ax, k - 0.5, k + 0.5, math.log(k), "active", 1.4)
    ax.plot(math.log, "path", 3.2, domain=(1, 13), samples=200)
    ax.label(4.1, 2.1, "ln *x*", "path", 17, "end", bold=True)
    f.text(634, 272, "*k*", "ink", 14, "end")
    return f


@figure("si-tail")
def _():
    f = Fig(660, 280, "The first bars of 1 over k squared, each centred over its number, up to 5. From a dashed line at 5.5 on the area under the curve is shaded instead.")
    ax = _panel(f, (44, 24, 590, 208), (0, 13), (0, 0.32), (1, 0.1), range(1, 13), (0, 0.1, 0.2, 0.3), show, show)
    for k in range(1, 6):
        h = min(0.32, 1 / k**2)
        _column(ax, k - 0.5, k + 0.5, h, "active", 1.6)
    _under(ax, lambda x: 1 / x**2, 5.5, 13, "compare")
    ax.plot(lambda x: 1 / x**2, "path", 3, domain=(1.78, 13), samples=200)
    ax.seg(5.5, 0, 5.5, 0.27, "ink", 2, dash=True)
    ax.label(5.3, 0.29, "added by hand", "active", 15, "end", bold=True)
    ax.label(5.7, 0.29, "one area", "compare", 15, "start", bold=True)
    return f


@figure("si-wave")
def _():
    f = Fig(660, 240, "The wave cosine of 2 pi x from 0 to 6.4. It has a crest at every whole number. A dot marks each of these crests, and all dots lie at the height 1.")
    ax = _panel(f, (44, 24, 590, 176), (0, 6.6), (-1.15, 1.25), (1, 1), range(0, 7), (-1, 0, 1), show, show)
    ax.plot(lambda x: math.cos(2 * math.pi * x), "path", 3, domain=(0, 6.5), samples=600)
    ax.seg(0, 1, 6.5, 1, "warn", 1.8, dash=True)
    for k in range(1, 7):
        ax.dot(k, 1, "warn")
    return f


@figure("si-fence")
def _():
    f = Fig(660, 300, "Ten bars for the ten years, from 40 to 62 thousand tonnes, each centred over its number. The part from 1 to 10 is shaded in one way, the first half of the first bar and the last half of the last bar in another.")
    ax = _panel(f, (56, 34, 580, 208), (0, 11), (0, 79), (1, 10), range(1, 11), (0, 20, 40, 60), show, show)
    for k in range(1, 11):
        h = 40 * 1.05 ** (k - 1)
        ax.area([(k - 0.5, 0), (k - 0.5, h), (k + 0.5, h), (k + 0.5, 0)], "path")
        if k == 1:
            ax.area([(0.5, 0), (0.5, h), (1, h), (1, 0)], "warn")
        if k == 10:
            ax.area([(10, 0), (10, h), (10.5, h), (10.5, 0)], "warn")
        for a, b, c, d in ((k - 0.5, h, k + 0.5, h), (k - 0.5, 0, k - 0.5, h), (k + 0.5, 0, k + 0.5, h)):
            ax.seg(a, b, c, d, "ink", 1.4)
    for x in (1, 10):
        ax.seg(x, 0, x, 70, "ink", 2.2, dash=True)
    f.line(ax.X(1.05), ax.Y(66), ax.X(9.95), ax.Y(66), "ink", 2, arrow=True)
    ax.label(5.5, 66, "from 1 to 10: nine steps", "ink", 15, dy=-8, bold=True)
    f.text(74, 18, "thousand tonnes", "ink", 13, "start")
    f.text(636, 290, "year", "ink", 13, "end")
    return f


@figure("si-gorge")
def _():
    f = Fig(660, 280, "Twelve cars as bars, in the order in which they drive in. The heights are the speeds the drivers would like: 74, 78, 89, 57, 79, 93, 95, 51, 79, 77, 70, 98. The first, the fourth and the eighth are marked. Each is lower than all bars before it.")
    ax = _panel(f, (56, 34, 580, 196), (0, 12.6), (0, 110), (1, 20), range(1, 13), (0, 50, 100), show, show)
    slow = 999
    for k, v in enumerate((74, 78, 89, 57, 79, 93, 95, 51, 79, 77, 70, 98), 1):
        head = v < slow
        slow = min(slow, v)
        _column(ax, k - 0.36, k + 0.36, v, "warn" if head else "path", 2)
        ax.label(k, v, str(v), "warn" if head else "path", 13, dy=-9, bold=head)
    f.text(74, 18, "speed in km/h", "ink", 13, "start")
    f.text(636, 272, "place in the line", "ink", 13, "end")
    return f


@figure("si-led")
def _():
    f = Fig(660, 290, "The brightness along the cover from 0 to 4, measured against its mean. For half a spacing the curve swings between 0.92 and 1.09. For one spacing it is almost a straight line at 1.")
    ax = _panel(f, (56, 34, 580, 206), (0, 4.02), (0.86, 1.14), (0.5, 0.05), range(0, 5), (0.9, 1.0, 1.1), show, lambda v: f"{v:.1f}")

    def light(h, x):
        q = 2 * math.pi
        return math.sinh(q * h) / (math.cosh(q * h) - math.cos(q * x))

    ax.plot(lambda x: light(0.5, x), "warn", 3, domain=(0, 4), samples=400)
    ax.plot(lambda x: light(1, x), "path", 3, domain=(0, 4), samples=400)
    for k in range(5):
        ax.dot(k, 0.865, "ink")
    ax.label(1.5, 0.92, "height ½", "warn", 15, dy=26, bold=True)
    ax.label(2.5, 1, "height 1", "path", 15, dy=-12, bold=True)
    f.text(74, 18, "brightness, mean = 1", "ink", 13, "start")
    f.text(636, 278, "place along the strip (dots: LEDs)", "ink", 13, "end")
    return f


@figure("si-spiral")
def _():
    f = Fig(560, 350, "Twelve right triangles around one centre. Each stands on the long side of the one before, and every outer side has the same length. Together they turn through about three quarters of a circle.")
    s, cx, cy = 50, 290, 146
    angle = -0.35
    r, names = 1.0, []
    P = lambda r, a: (cx + s * r * math.cos(a), cy - s * r * math.sin(a))
    for k in range(1, 13):
        nxt = angle + math.atan(1 / math.sqrt(k))
        colour = "active" if k % 2 else "path"
        f.poly([(cx, cy), P(r, angle), P(math.sqrt(k + 1), nxt)], colour, colour, 2, closed=True)
        mid = [(p + q) / 2 for p, q in zip(P(r, angle), P(math.sqrt(k + 1), nxt))]
        out = math.hypot(mid[0] - cx, mid[1] - cy)
        f.text(mid[0] + 13 * (mid[0] - cx) / out, mid[1] + 13 * (mid[1] - cy) / out + 5, "1", "ink", 14)
        if k in (1, 2, 3):
            q = P(0.7 * math.sqrt(k + 1), nxt + 0.2)
            names.append((q[0], q[1] + 5, f"√{k + 1}"))
        angle, r = nxt, math.sqrt(k + 1)
    for x, y, s in names:
        f.text(x, y, s, "ink", 13, bold=True)
    f.dot(cx, cy, "ink", 5)
    return f


@figure("si-cache")
def _():
    f = Fig(640, 320, "The hit ratio against the size of the cache on a scale of powers of ten from 1 to 1,000,000. Exact sums are marked as points, at 0.07, 0.20, 0.36, 0.52, 0.68, 0.84 and 1. A straight line runs below them at a constant distance of 0.04, from 0 to 0.96.")
    ax = _panel(f, (62, 34, 550, 230), (-0.15, 6.2), (0, 1.08), (1, 0.2), (), (0, 0.2, 0.4, 0.6, 0.8, 1), show, show)
    omega = 1 / 14.392727
    for e, total in enumerate((1, 2.928968, 5.187378, 7.485471, 9.787606, 12.090146, 14.392727)):
        ax.dot(e, total * omega, "active")
        if e:
            ax.seg(e, math.log(10**e) * omega, e, total * omega, "warn", 2)
        f.text(ax.X(e), ax.y + ax.h + 16, f"{10**e:,}", "muted", 12)
    ax.seg(0, 0, 6, math.log(10**6) * omega, "path", 3)
    ax.label(3.1, 0.40, "Ω ln *C*", "path", 16, "start", dy=14, bold=True)
    ax.label(2.9, 0.58, "exact sum", "active", 16, "end", bold=True)
    f.text(80, 18, "hit ratio", "ink", 13, "start")
    f.text(612, 310, "pages in the cache, *C*", "ink", 13, "end")
    return f


# -- 10.14 functions defined by integrals -----------------------


@figure("fi-pipe")
def _():
    f = Fig(620, 330, "Temperature against depth from 0 to 3 metres. All three curves start at minus 10 at the surface and climb towards plus 10. After 1 day the curve is steep and reaches 0 at 0.21 metres. After 7 days it reaches 0 at 0.56 metres, after 30 days at 1.17 metres.")
    ax = _panel(f, (56, 34, 540, 240), (0, 3.05), (-11, 11.5), (0.5, 5), (0, 1, 2, 3), (-10, -5, 0, 5, 10), show, show)
    ax.seg(0, 0, 3, 0, "ink", 2, dash=True)
    for days, colour, at, dy in ((1, "path", 0.42, -12), (7, "active", 1.12, -10), (30, "warn", 2.05, 22)):
        w = math.sqrt(0.2 * days)
        ax.plot(lambda x, w=w: -10 + 20 * math.erf(x / w), colour, 3, domain=(0, 3), samples=240)
        zero = 0.47694 * w
        ax.dot(zero, 0, colour)
        ax.label(at, -10 + 20 * math.erf(at / w), f"{days} day" + ("s" if days > 1 else ""), colour, 15, "start" if days == 30 else "end", dx=6 if days == 30 else -8, dy=dy, bold=True)
    f.text(74, 18, "degrees", "ink", 13, "start")
    f.text(596, 322, "depth in metres", "ink", 13, "end")
    return f


@figure("fi-ln")
def _():
    f = Fig(640, 280, "The curve 1/t from 0.8 to 6.5. The area from 1 to 2 and the area from 3 to 6 are shaded. The second is wide and flat, the first narrow and high.")
    ax = _panel(f, (44, 24, 570, 210), (0, 6.6), (0, 1.15), (1, 0.25), range(0, 7), (0, 0.5, 1), show, show)
    _under(ax, lambda t: 1 / t, 1, 2, "active")
    _under(ax, lambda t: 1 / t, 3, 6, "compare")
    ax.plot(lambda t: 1 / t, "path", 3.2, domain=(0.88, 6.6), samples=240)
    for t in (1, 2, 3, 6):
        ax.seg(t, 0, t, 1 / t, "ink", 1.8)
    ax.label(1.5, 0.3, "0.693", "active", 15, bold=True)
    ax.label(4.4, 0.08, "0.693", "compare", 15, bold=True)
    f.line(ax.X(1.9), ax.Y(0.72), ax.X(3.9), ax.Y(0.36), "ink", 2, arrow=True)
    ax.label(3.0, 0.62, "3 times as wide, a third as high", "ink", 14, "start")
    f.text(614, 272, "*t*", "ink", 14, "end")
    return f


@figure("fi-erf")
def _():
    f = Fig(680, 270, "Left: the hill e to the minus t squared from minus 2.5 to 2.5, with the area from 0 to 1 shaded. Right: the error function. It climbs from minus 1 on the left through 0 to plus 1 on the right. The point at 1 has the height 0.84.")
    a1 = _panel(f, (40, 24, 290, 200), (-2.6, 2.6), (0, 1.15), (1, 0.5), range(-2, 3), (0.5, 1), show, show)
    bell = lambda t: math.exp(-t * t)
    _under(a1, bell, 0, 1, "active")
    a1.plot(bell, "path", 3, domain=(-2.6, 2.6), samples=240)
    a1.seg(1, 0, 1, bell(1), "ink", 1.8)
    a2 = _panel(f, (384, 24, 280, 200), (-2.6, 2.6), (-1.15, 1.15), (1, 0.5), range(-2, 3), (-1, 1), show, show)
    for y in (-1, 1):
        a2.seg(-2.6, y, 2.6, y, "muted", 1.6, dash=True)
    a2.plot(math.erf, "active", 3.2, domain=(-2.6, 2.6), samples=240)
    a2.seg(1, 0, 1, math.erf(1), "ink", 1.8)
    a2.dot(1, math.erf(1), "warn")
    a2.label(1, math.erf(1), "0.84", "warn", 15, "start", dx=8, dy=20, bold=True)
    f.text(185, 262, "the curve inside", "path", 14, bold=True)
    f.text(524, 262, "erf", "active", 14, bold=True)
    return f


@figure("fi-gamma")
def _():
    f = Fig(680, 280, "Left: four curves. For x = 1 it falls from 1. For 2, 3 and 4 it starts at 0, has a hill further to the right each time, and is higher each time. Right: the gamma function from 0.3 to 4.4. It comes down from the left, has a lowest point of 0.89 near 1.5, and climbs through 1, 2 and 6 at 2, 3 and 4.")
    a1 = _panel(f, (40, 24, 300, 210), (0, 9), (0, 1.5), (1, 0.5), range(0, 9, 2), (0.5, 1), show, show)
    for x, colour in ((1, "muted"), (2, "path"), (3, "active"), (4, "warn")):
        a1.plot(lambda t, x=x: t ** (x - 1) * math.exp(-t), colour, 2.8, domain=(0, 9), samples=240)
    for x, colour in ((4, "warn"), (3, "active"), (2, "path"), (1, "muted")):
        y = 0.8 + 0.16 * x
        a1.seg(6.0, y, 6.8, y, colour, 3)
        a1.label(7.0, y, f"*x* = {x}", "ink", 14, "start", dy=5)
    a2 = _panel(f, (392, 24, 270, 210), (0, 4.5), (0, 8), (1, 1), range(0, 5), (0, 2, 4, 6, 8), show, show)
    a2.plot(math.gamma, "active", 3.2, domain=(0.13, 4.4), samples=300)
    for n in range(1, 5):
        a2.dot(n, math.gamma(n), "warn")
    a2.label(4, 6, "Γ(4) = 3!", "warn", 14, "end", dx=-10, dy=-4, bold=True)
    a2.label(3, 2, "Γ(3) = 2!", "warn", 14, "end", dx=-6, dy=-10, bold=True)
    f.text(190, 272, "the curves inside", "ink", 14)
    f.text(527, 272, "their areas", "ink", 14)
    return f


@figure("fi-tail")
def _():
    f = Fig(600, 280, "The hill e to the minus t squared between 0.8 and 3. The tail to the right of 1.5 is shaded. A second curve starts at the same point at 1.5 and stays a little above the first.")
    ax = _panel(f, (50, 24, 520, 210), (0.8, 3), (0, 0.55), (0.5, 0.1), (1, 1.5, 2, 2.5, 3), (0, 0.2, 0.4), show, show)
    bell = lambda t: math.exp(-t * t)
    _under(ax, bell, 1.5, 3, "active")
    ax.plot(bell, "path", 3, domain=(0.8, 3), samples=240)
    ax.plot(lambda t: t / 1.5 * bell(t), "warn", 2.6, domain=(1.5, 3), dash=True, samples=240)
    ax.seg(1.5, 0, 1.5, bell(1.5), "ink", 2)
    f.line(ax.X(2.05), ax.Y(0.2), ax.X(1.86), ax.Y(0.055), "warn", 1.8, arrow=True)
    ax.label(2.0, 0.22, "with the factor *t*/1.5", "warn", 15, "start", bold=True)
    f.text(570, 272, "*t*", "ink", 14, "end")
    return f


def _tram1014(s):
    """The transition of 20 metres into a circle of 50: position after s metres."""
    n = 40
    h = s / n
    total = [0.0, 0.0]
    for k in range(n + 1):
        w = 1 if k in (0, n) else 4 if k % 2 else 2
        turn = (k * h) ** 2 / 2000
        total[0] += w * math.cos(turn)
        total[1] += w * math.sin(turn)
    return total[0] * h / 3, total[1] * h / 3


@figure("fi-tram")
def _():
    f = Fig(660, 260, "The track from above. It comes from the left as a straight line, bends more and more between two marks, and goes on as an arc of a circle. A dashed line continues the straight piece.")
    s, x0, y0 = 11, 150, 220
    X, Y = (lambda x: x0 + s * x), (lambda y: y0 - s * y)
    f.line(X(-12), Y(0), X(0), Y(0), "ink", 4)
    f.line(X(0), Y(0), X(44), Y(0), "muted", 1.8, dash=True)
    pts = [(X(x), Y(y)) for x, y in (_tram1014(20 * k / 40) for k in range(1, 41))]
    f.poly([(X(0), Y(0))] + pts, "warn", None, 4, closed=False)
    cx, cy = 9.98668, 50.33286
    arc = [(X(cx + 50 * math.sin(0.2 + 0.55 * k / 40)), Y(cy - 50 * math.cos(0.2 + 0.55 * k / 40))) for k in range(41)]
    f.poly(arc, "path", None, 4, closed=False)
    for x, y in ((0, 0), _tram1014(20)):
        f.circle(X(x), Y(y), 6, "ink", "ink", 1)
    f.text(X(-6), Y(0) - 14, "straight", "ink", 15, bold=True)
    f.text(X(9), Y(0) - 26, "transition, 20 m", "warn", 15, bold=True)
    f.text(X(30), Y(8), "circle, *R* = 50 m", "path", 15, "end", bold=True)
    return f


@figure("fi-air")
def _():
    f = Fig(640, 300, "Carbon dioxide in litres against minutes from 0 to 60. The solid curve climbs to 175 at minute 45 and falls to 106 at minute 60. The dashed line climbs straight to 338 at minute 45 and then stays level.")
    ax = _panel(f, (62, 34, 550, 208), (0, 61), (0, 370), (15, 50), range(0, 61, 15), (0, 100, 200, 300), show, show)
    true = lambda m: 225 * (1 - math.exp(-m / 30)) if m <= 45 else 174.796 * math.exp(-(m - 45) / 30)
    ax.plot(true, "path", 3.4, domain=(0, 60), samples=480)
    ax.plot(lambda m: 7.5 * min(m, 45), "warn", 2.6, domain=(0, 60), dash=True, samples=240)
    ax.seg(45, 0, 45, 360, "muted", 1.8, dash=True)
    ax.label(33, 20, "lesson", "ink", 15)
    ax.label(52.5, 20, "break", "ink", 15)
    ax.label(28, 210, "the program", "warn", 15, "end", dx=-4, dy=-10, bold=True)
    ax.label(38, 162, "the room", "path", 15, "middle", dy=28, bold=True)
    f.text(80, 18, "litres", "ink", 13, "start")
    f.text(612, 290, "minutes", "ink", 13, "end")
    return f


@figure("fi-si")
def _():
    f = Fig(640, 290, "The function S from 0 to 20. It climbs to 1.85 at pi, falls to 1.42 at 2 pi, and swings with smaller and smaller waves around a dashed line at 1.57.")
    ax = _panel(f, (50, 24, 560, 218), (0, 20.2), (0, 2.1), (math.pi, 0.5), (), (0, 0.5, 1, 1.5, 2), show, show)
    total, step, pts = 0.0, 0.02, [(0.0, 0.0)]
    g = lambda t: math.sin(t) / t if t else 1.0
    for k in range(1000):
        t = k * step
        total += step / 6 * (g(t) + 4 * g(t + step / 2) + g(t + step))
        if k % 5 == 4:
            pts.append((t + step, total))
    ax.seg(0, math.pi / 2, 20, math.pi / 2, "muted", 1.8, dash=True)
    for p, q in zip(pts, pts[1:]):
        ax.seg(*p, *q, "active", 3)
    for k, name, y in ((1, "π", 1.852), (2, "2π", 1.418), (3, "3π", 1.675), (4, "4π", 1.492)):
        ax.dot(k * math.pi, y, "warn")
        f.text(ax.X(k * math.pi), ax.y + ax.h + 18, name, "ink", 14)
    ax.label(math.pi, 1.852, "1.852", "warn", 15, dy=-12, bold=True)
    ax.label(2 * math.pi, 1.418, "1.418", "warn", 15, dy=24, bold=True)
    f.text(610, 282, "*x*", "ink", 14, "end")
    return f


@figure("fi-wind")
def _():
    f = Fig(640, 300, "Two hills over the wind speed from 0 to 20 metres per second. The shares of the time have their peak near 5. The shares of the energy have their peak near 9.6 and are almost nothing below 3.")
    ax = _panel(f, (44, 24, 570, 226), (0, 20.2), (0, 0.145), (2, 0.05), range(0, 21, 4), (), show, show)
    c = 6 / math.gamma(1.5)
    share = lambda v: 2 * v / c**2 * math.exp(-((v / c) ** 2))
    energy = lambda v: v**3 * share(v) / (c**3 * math.gamma(2.5))
    _under(ax, share, 0, 20, "path")
    _under(ax, energy, 0, 20, "active")
    ax.plot(share, "path", 3, domain=(0, 20), samples=240)
    ax.plot(energy, "active", 3, domain=(0, 20), samples=240)
    ax.seg(6, 0, 6, 0.138, "ink", 1.8, dash=True)
    ax.label(6, 0.138, "mean", "ink", 14, "start", dx=6, dy=2)
    ax.label(3.4, 0.118, "time", "path", 16, "end", dx=-10, bold=True)
    ax.label(12.4, 0.092, "energy", "active", 16, "start", dx=4, bold=True)
    f.text(614, 292, "wind speed in m/s", "ink", 13, "end")
    return f


@figure("fi-rice")
def _():
    f = Fig(640, 290, "Two bell curves over the weight from 965 to 1045 grams. The wide one is centred at 1008.5, the narrow one at 1000. A line marks 985. The small area of the wide curve to the left of the line is shaded.")
    ax = _panel(f, (44, 24, 570, 214), (965, 1046), (0, 0.075), (10, 0.02), range(970, 1041, 10), (), show, show)
    bell = lambda m, s: lambda g: math.exp(-(((g - m) / s) ** 2) / 2) / (s * math.sqrt(2 * math.pi))
    old, new = bell(1008.5, 12), bell(1000, 6)
    _under(ax, old, 965, 985, "active")
    ax.plot(old, "warn", 3, domain=(965, 1046), samples=240)
    ax.plot(new, "path", 3, domain=(970, 1030), samples=240)
    ax.seg(985, 0, 985, 0.068, "ink", 2.2)
    ax.label(985, 0.068, "985 g", "ink", 14, "end", dx=-8, dy=6, bold=True)
    ax.label(1006, 0.052, "new machine", "path", 15, "start", dx=4, bold=True)
    ax.label(1021, 0.022, "old machine", "warn", 15, "start", dx=6, bold=True)
    f.text(614, 280, "weight in grams", "ink", 13, "end")
    return f


@figure("fi-gelu")
def _():
    f = Fig(620, 330, "Three curves from minus 4 to 2. The ReLU is 0 on the left and x on the right. The GELU dips to minus 0.17 near minus 0.75 and is almost 0 at minus 3. The short cut dips in the same way but is still visibly below 0 at minus 3.")
    ax = _panel(f, (50, 24, 540, 262), (-4.05, 1.6), (-0.3, 1.0), (1, 0.2), range(-4, 2), (-0.2, 0, 0.2, 0.4, 0.6, 0.8, 1), show, lambda v: f"{v:.1f}".replace("-", "−"))
    ax.seg(-4, 0, 0, 0, "muted", 3.2)
    ax.seg(0, 0, 1, 1, "muted", 3.2)
    gelu = lambda x: x * (1 + math.erf(x / math.sqrt(2))) / 2
    fast = lambda x: x / (1 + math.exp(-1.702 * x))
    ax.plot(fast, "warn", 2.6, domain=(-4, 1.12), dash=True, samples=240)
    ax.plot(gelu, "active", 3.4, domain=(-4, 1.13), samples=240)
    ax.dot(-0.7518, -0.17, "active")
    ax.label(-0.75, -0.17, "−0.17", "active", 14, dy=24, bold=True)
    ax.label(1.06, 0.72, "GELU", "active", 16, "start", bold=True)
    ax.label(0.7, 0.86, "ReLU", "muted", 16, "end", bold=True)
    ax.label(-3.3, -0.05, "short cut", "warn", 15, dy=22, bold=True)
    return f


# -- 10.15 first differential equations --------------------------


def _field(ax, rule, xs, ys, colour="muted", half=8, width=1.6):
    """Short lines that show the slope a rule demands, all of the same length on the page."""
    sx, sy = ax.X(1) - ax.X(0), ax.Y(0) - ax.Y(1)
    for x in xs:
        for y in ys:
            dx, dy = sx, rule(x, y) * sy
            c = half / math.hypot(dx, dy)
            ax.f.line(ax.X(x) - c * dx, ax.Y(y) + c * dy, ax.X(x) + c * dx, ax.Y(y) - c * dy, colour, width)


@figure("fd-rope")
def _():
    f = Fig(700, 300, "Left: a round post from above. A rope comes from the hand on the left, goes round the post three times and leaves to the ferry on the right. Right: a short piece of the rope on the post, enlarged. It covers the small angle d theta. At its left end pulls T, at its right end T plus dT, and both arrows point a little inwards.")
    cx, cy = 180, 130
    f.circle(cx, cy, 54, "ink", "muted", 2)
    pts = []
    for k in range(0, 541):
        w = math.radians(-90 + 2 * k)
        r = 60 + 24 * k / 540
        pts.append((cx + r * math.cos(w), cy - r * math.sin(w)))
    f.poly([(30, cy + 60)] + pts + [(340, cy + 84)], "warn", None, 3.5)
    f.text(30, cy + 84, "hand, 100 N", "ink", 14, "start")
    f.text(340, cy + 108, "ferry, 20,000 N", "ink", 14, "end")
    f.text(cx, cy + 5, "post", "ink", 14)
    ox, oy, r = 530, 270, 170
    a0, a1 = math.radians(68), math.radians(112)
    P, Q = (ox + r * math.cos(a0), oy - r * math.sin(a0)), (ox + r * math.cos(a1), oy - r * math.sin(a1))
    f.line(ox, oy, *P, "muted", 1.6, dash=True)
    f.line(ox, oy, *Q, "muted", 1.6, dash=True)
    f.arc(ox, oy, r - 6, 40, 140, "ink", 2)
    f.arc(ox, oy, r, 68, 112, "warn", 7)
    f.arc(ox, oy, 46, 68, 112, "ink", 1.8)
    f.text(ox, oy - 56, "d*θ*", "ink", 15)
    f.line(*P, P[0] + 92 * math.sin(a0), P[1] + 92 * math.cos(a0), "path", 3, arrow=True)
    f.line(*Q, Q[0] - 78 * math.sin(a1), Q[1] - 78 * math.cos(a1), "path", 3, arrow=True)
    f.text(P[0] + 46, P[1] - 6, "*T* + d*T*", "path", 15, "start", bold=True)
    f.text(Q[0] - 46, Q[1] - 6, "*T*", "path", 15, "end", bold=True)
    return f


@figure("fd-field")
def _():
    f = Fig(640, 340, "A slope field for turns from 0 to 2 and pulls from 0 to 3,000 newtons. The short lines are flat near 0 and steeper further up. Three curves start at 50, 100 and 200 newtons and rise to 1,157, 2,314 and beyond the upper edge.")
    ax = _panel(f, (64, 26, 550, 250), (0, 2.05), (0, 3000), (0.5, 500), (0, 0.5, 1, 1.5, 2), (0, 1000, 2000, 3000), show, _thousands)
    g = 0.5 * math.pi
    _field(ax, lambda x, y: g * y, [0.1 + 0.15 * k for k in range(13)], [125 + 250 * k for k in range(12)])
    for start, colour in ((50, "path"), (100, "active"), (200, "warn")):
        end = min(2, math.log(2950 / start) / g)
        ax.plot(lambda x, s=start: s * math.exp(g * x), colour, 3.2, domain=(0, end), samples=200)
    ax.label(1.66, 2720, "200", "warn", 15, "end", dx=-10, bold=True)
    ax.label(1.84, 1880, "100", "active", 15, "end", dx=-10, bold=True)
    ax.label(1.93, 760, "50", "path", 15, "start", dx=4, bold=True)
    f.text(80, 16, "pull in newtons", "ink", 13, "start")
    f.text(614, 316, "turns", "ink", 13, "end")
    return f


@figure("fd-clock")
def _():
    f = Fig(640, 300, "The curve 1 over 0.25 T from 90 to 850 newtons. It falls from 0.044 to 0.005 radians per newton. The areas from 100 to 200, from 200 to 400 and from 400 to 800 are shaded. Each has the value 2.77.")
    ax = _panel(f, (64, 26, 550, 210), (0, 860), (0, 0.045), (100, 0.01), (0, 100, 200, 400, 600, 800), (0, 0.01, 0.02, 0.03, 0.04), show, show)
    cost = lambda t: 4 / t
    for a, b, colour in ((100, 200, "active"), (200, 400, "compare"), (400, 800, "path")):
        _under(ax, cost, a, b, colour)
    ax.plot(cost, "ink", 3, domain=(90, 850), samples=240)
    for t in (100, 200, 400, 800):
        ax.seg(t, 0, t, cost(t), "ink", 1.8)
    ax.label(150, 0.0105, "2.77", "active", 15, bold=True)
    ax.label(290, 0.0055, "2.77", "compare", 15, bold=True)
    ax.label(560, 0.0024, "2.77", "path", 15, bold=True)
    f.text(80, 16, "radians for one more newton", "ink", 13, "start")
    f.text(614, 276, "pull in newtons", "ink", 13, "end")
    return f


@figure("fd-level")
def _():
    f = Fig(640, 300, "Three curves over five time constants. One starts at 6 and falls, one starts at 3 and falls, one starts at 0 and rises. All come close to the level 2. From each start a dashed tangent goes to the point where one time constant has passed and the level is reached.")
    ax = _panel(f, (44, 24, 570, 220), (0, 5.1), (0, 6.4), (1, 1), range(0, 6), (0, 2, 4, 6), show, show)
    ax.seg(0, 2, 5.1, 2, "ink", 2)
    ax.label(4.9, 2, "level", "ink", 15, "end", dy=20)
    for start, colour in ((6, "warn"), (3.4, "active"), (0, "path")):
        ax.plot(lambda t, s=start: 2 + (s - 2) * math.exp(-t), colour, 3.2, domain=(0, 5), samples=200)
        ax.seg(0, start, 1, 2, "muted", 2.2, dash=True)
        ax.dot(0, start, colour)
    ax.dot(1, 2, "ink")
    f.text(614, 290, "time constants", "ink", 13, "end")
    return f


@figure("fd-logistic")
def _():
    f = Fig(700, 290, "Left: the growth per day against the number who know the story. It is a hill that starts at 0, reaches 250 at 500 people and is back at 0 at 1,000. Right: the number who know, over 14 days. It stays near 0 for four days, passes 500 on day 6.9 and is close to 1,000 from day 11 on.")
    a1 = _panel(f, (48, 28, 280, 200), (0, 1050), (0, 280), (250, 50), (0, 500, 1000), (0, 100, 200), _thousands, show)
    a1.plot(lambda y: y * (1 - y / 1000), "path", 3.2, domain=(0, 1000), samples=200)
    a1.seg(500, 0, 500, 250, "muted", 2, dash=True)
    a1.dot(500, 250, "warn")
    a2 = _panel(f, (404, 28, 280, 200), (0, 14.4), (0, 1100), (2, 250), range(0, 15, 2), (0, 500, 1000), show, _thousands)
    a2.seg(0, 1000, 14.4, 1000, "muted", 2, dash=True)
    a2.plot(lambda t: 1000 / (1 + 999 * math.exp(-t)), "active", 3.2, domain=(0, 14.2), samples=240)
    a2.seg(6.907, 0, 6.907, 500, "muted", 2, dash=True)
    a2.dot(6.907, 500, "warn")
    f.text(62, 18, "new listeners per day", "ink", 13, "start")
    f.text(328, 270, "people who know", "ink", 13, "end")
    f.text(418, 18, "people who know", "ink", 13, "start")
    f.text(684, 270, "days", "ink", 13, "end")
    return f


@figure("fd-shapes")
def _():
    f = Fig(640, 340, "Five curves that start at the point 0, 1 with the slope 1. At time 2 the lowest is at 2.2, the line at 3, the parabola at 4. The exponential passes 6 at time 1.8. The curve for y squared shoots up and reaches infinity at time 1.")
    ax = _panel(f, (44, 24, 570, 260), (0, 3.4), (0, 6.3), (0.5, 1), range(0, 4), range(0, 7), show, show)
    ax.seg(1, 0, 1, 6.3, "muted", 2, dash=True)
    ax.plot(lambda t: math.sqrt(1 + 2 * t), "path", 3.2, domain=(0, 2.7), samples=200)
    ax.plot(lambda t: 1 + t, "ink", 3.2, domain=(0, 2.7))
    ax.plot(lambda t: (1 + t / 2) ** 2, "active", 3.2, domain=(0, 2.7), samples=200)
    ax.plot(math.exp, "compare", 3.2, domain=(0, 1.8), samples=200)
    ax.plot(lambda t: 1 / (1 - t), "warn", 3.2, domain=(0, 0.838), samples=200)
    ax.dot(0, 1, "ink")
    for x, y, s, colour in ((2.76, 2.5, "1/*y*", "path"), (2.76, 3.7, "constant", "ink"), (2.76, 5.5, "√*y*", "active")):
        ax.label(x, y, s, colour, 16, "start", dy=5, bold=True)
    ax.label(1.84, 5.9, "*y*", "compare", 16, "start", dy=5, bold=True)
    ax.label(0.78, 5.6, "*y*²", "warn", 16, "end", dy=5, bold=True)
    f.text(614, 326, "*t*", "ink", 14, "end")
    return f


@figure("fd-two")
def _():
    f = Fig(640, 290, "The height of the water in four barrels over time. They start at 1, 2.25, 4 and 6.25 and are empty at the times 2, 3, 4 and 5. Each curve meets the axis flat. From time 5 on all four lie on the axis.")
    ax = _panel(f, (44, 24, 570, 210), (0, 7.2), (0, 6.6), (1, 1), range(0, 8), (0, 2, 4, 6), show, show)
    for end, colour in ((2, "path"), (3, "active"), (4, "compare"), (5, "warn")):
        ax.plot(lambda t, e=end: ((e - t) / 2) ** 2, colour, 3, domain=(0, end), samples=160)
        ax.dot(end, 0, colour)
    ax.seg(5, 0, 7.1, 0, "warn", 4.5)
    ax.label(6.1, 0.55, "all empty", "ink", 15)
    f.text(58, 14, "height of the water", "ink", 13, "start")
    f.text(614, 278, "time", "ink", 13, "end")
    return f


@figure("fd-yeast")
def _():
    f = Fig(700, 300, "Left: nineteen measurements of yeast from 9.6 at hour 0 to 661.8 at hour 18, on an S-shaped curve with the ceiling 665. Right: the logarithm of the odds for the same values. They lie on a straight line from minus 4.2 to 5.3.")
    data = [9.6, 18.3, 29.0, 47.2, 71.1, 119.1, 174.6, 257.3, 350.7, 441.0, 513.3, 559.7, 594.8, 629.4, 640.8, 651.1, 655.9, 659.6, 661.8]
    a1 = _panel(f, (44, 28, 290, 210), (0, 18.8), (0, 720), (4, 100), range(0, 19, 4), range(0, 601, 200), show, show)
    a1.seg(0, 665, 18.8, 665, "muted", 2, dash=True)
    a1.plot(lambda t: 665 / (1 + math.exp(4.223 - 0.5313 * t)), "active", 2.6, domain=(0, 18.4), samples=200)
    a2 = _panel(f, (394, 28, 290, 210), (0, 18.8), (-5, 6), (4, 1), range(4, 19, 4), (-4, -2, 0, 2, 4, 6), show, show)
    a2.plot(lambda t: -4.223 + 0.5313 * t, "active", 2.6, domain=(0, 18.4))
    for t, y in enumerate(data):
        a1.dot(t, y, "path")
        a2.dot(t, math.log(y / (665 - y)), "path")
    f.text(58, 18, "yeast", "ink", 13, "start")
    f.text(408, 18, "ln odds", "ink", 13, "start")
    f.text(334, 282, "hours", "ink", 13, "end")
    f.text(684, 282, "hours", "ink", 13, "end")
    return f


@figure("fd-tablet")
def _():
    f = Fig(640, 310, "The share of the tablet that is left over 60 minutes. Three curves start at 1 and meet at one half after 10 minutes. The straight line reaches 0 at 20 minutes, the curve of the surface at 48.5 minutes. The curve of the half-life is still above 0 at 60 minutes.")
    ax = _panel(f, (48, 24, 566, 230), (0, 61.5), (0, 1.08), (10, 0.25), range(0, 61, 10), (0, 0.25, 0.5, 0.75, 1), show, show)
    ax.plot(lambda t: 1 - t / 20, "muted", 3, domain=(0, 20))
    ax.plot(lambda t: 0.5 ** (t / 10), "path", 3, domain=(0, 60), samples=200, dash=True)
    ax.plot(lambda t: (1 - 0.02063 * t) ** 3, "warn", 3.4, domain=(0, 48.47), samples=200)
    ax.dot(10, 0.5, "ink")
    ax.dot(48.5, 0, "warn")
    ax.label(17.5, 0.06, "constant", "ink", 14, "end", bold=True)
    ax.label(33, 0.16, "half-life", "path", 14, "start", bold=True)
    ax.label(48.5, 0.0, "gone", "warn", 14, "middle", dy=-46, bold=True)
    f.line(ax.X(48.5), ax.Y(0) - 40, ax.X(48.5), ax.Y(0) - 10, "warn", 2, arrow=True)
    f.text(62, 14, "share that is left", "ink", 13, "start")
    f.text(614, 298, "minutes", "ink", 13, "end")
    return f


@figure("fd-fish")
def _():
    f = Fig(700, 300, "Left: the growth of the stock is a hill with its top at 20 for a stock of 100. A horizontal line at 18 cuts it at 68.4 and 131.6. A line at 22 lies above it. Right: the stock with the quota 22 falls from 200 to 150 in four years, then slowly to 50 in 32 years, then to 0 in four years.")
    a1 = _panel(f, (44, 28, 290, 210), (0, 210), (0, 25), (50, 5), range(0, 201, 50), (0, 10, 20), show, show)
    a1.plot(lambda y: 0.4 * y * (1 - y / 200), "path", 3.2, domain=(0, 200), samples=200)
    a1.seg(0, 18, 210, 18, "active", 2.6)
    a1.seg(0, 22, 210, 22, "warn", 2.6)
    for y in (68.4, 131.6):
        a1.dot(y, 18, "active")
    a1.label(200, 18, "18", "active", 15, "end", dy=18, bold=True)
    a1.label(200, 22, "22", "warn", 15, "end", dy=-9, bold=True)
    a2 = _panel(f, (394, 28, 290, 210), (0, 42), (0, 210), (10, 50), range(0, 41, 10), range(0, 201, 50), show, show)
    s = math.sqrt(1000)
    a2.plot(lambda t: 100 + s * math.tan(math.atan(100 / s) - t * s / 500), "warn", 3.2, domain=(0, 39.98), samples=400)
    for t, y in ((4.07, 150), (35.9, 50)):
        a2.dot(t, y, "ink")
    f.text(58, 18, "growth per year", "ink", 13, "start")
    f.text(408, 18, "stock", "ink", 13, "start")
    f.text(334, 282, "stock", "ink", 13, "end")
    f.text(684, 282, "years", "ink", 13, "end")
    return f


@figure("fd-census")
def _():
    f = Fig(660, 320, "The population of the United States in millions from 1790 to 2020. The curve goes through the three marked censuses of 1790, 1850 and 1910 and flattens towards 197. The later censuses follow it until 1950 with 151 and then rise far above it, to 331 in 2020.")
    ax = _panel(f, (48, 26, 590, 240), (1785, 2045), (0, 350), (50, 50), range(1800, 2001, 50), range(0, 301, 100), lambda v: str(v), show)
    ax.seg(1785, 197.3, 2045, 197.3, "muted", 2, dash=True)
    ax.plot(lambda t: 197.27 / (1 + 49.21 * math.exp(-0.03134 * (t - 1790))), "active", 3.2, domain=(1785, 2040), samples=240)
    for t, y in ((1820, 9.6), (1880, 50.2), (1930, 123), (1950, 151), (1970, 203), (1990, 249), (2000, 281), (2010, 309), (2020, 331)):
        ax.dot(t, y, "path")
    for t, y in ((1790, 3.929), (1850, 23.192), (1910, 91.972)):
        ax.dot(t, y, "warn")
        f.circle(ax.X(t), ax.Y(y), 9, "warn", None, 2)
    ax.label(1830, 197.3, "ceiling 197", "ink", 14, dy=-10)
    f.text(62, 16, "millions", "ink", 13, "start")
    f.text(638, 308, "year", "ink", 13, "end")
    return f


@figure("fd-trailer")
def _():
    f = Fig(680, 190, "A straight line for the hitch. The path of the trailer's wheels starts 3 metres beside it and comes closer and closer. Four rods of 9 metres join the wheels to the hitch, and each lies along the direction of the path.")
    k, x0, base = 16.6, 24, 120
    wheel = []
    x = 0.0
    n = 2600
    for i in range(n + 1):
        s = 27.0 * i / n
        y = 3 * math.exp(-s / 9)
        wheel.append((x, y))
        x += math.sqrt(81 - y * y) / 9 * 27.0 / n
    P = lambda x, y: (x0 + k * x, base - k * y)
    f.line(*P(0, 0), *P(38.6, 0), "ink", 2)
    f.poly([P(*q) for q in wheel[::20]], "warn", None, 3.2)
    for s in (0, 7, 14, 21):
        wx, wy = wheel[int(s / 27.0 * n)]
        hx = wx + math.sqrt(81 - wy * wy)
        f.line(*P(wx, wy), *P(hx, 0), "path", 2.2)
        f.dot(*P(wx, wy), "warn", 5)
        f.dot(*P(hx, 0), "path", 5)
    f.text(P(0.4, 3)[0], P(0, 3)[1] - 14, "wheels", "warn", 15, "start", bold=True)
    f.text(P(8.5, 0)[0], base + 26, "hitch", "path", 15, bold=True)
    f.line(*P(0, -0.2), *P(0, 2.8), "muted", 1.6, dash=True)
    f.text(P(0, 0)[0], base + 26, "3 m", "ink", 14, "start")
    f.text(P(38.6, 0)[0], base + 26, "direction of travel", "ink", 13, "end")
    return f


@figure("fd-worm")
def _():
    f = Fig(640, 310, "The share of infected machines from 4 o'clock to 20 o'clock. It is close to 0 until 9, passes 1 per cent at 9:21, one half at 11:54 and 99 per cent at 14:27, and then stays at 1.")
    ax = _panel(f, (48, 24, 566, 230), (4, 20.4), (0, 1.08), (2, 0.25), range(4, 21, 2), (0, 0.25, 0.5, 0.75, 1), show, show)
    share = lambda t: 1 / (1 + math.exp(-1.8 * (t - 11.9)))
    ax.plot(share, "warn", 3.4, domain=(4, 20), samples=300)
    for t, s, anchor, dx, dy in ((9.347, "1 %", "end", -6, -12), (11.9, "half", "end", -12, 4), (14.453, "99 %", "start", 8, 24)):
        ax.seg(t, 0, t, share(t), "muted", 2, dash=True)
        ax.dot(t, share(t), "ink")
        ax.label(t, share(t), s, "ink", 15, anchor, dx=dx, dy=dy, bold=True)
    f.text(62, 14, "share infected", "ink", 13, "start")
    f.text(614, 298, "hour of the day", "ink", 13, "end")
    return f


# -- 10.17 mixed practice ------------------------------------------------------


@figure("mi-bikes")
def _():
    f = Fig(640, 330, "Bicycles per hour from 6 to 12 o'clock. The solid line rises from 0 at 6 to 40 at 8, falls to 10 at 10 and stays there. The dashed line is 0 until 7, rises to 30 at 10 and stays there.")
    ax = _panel(f, (66, 36, 540, 246), (6, 12), (0, 44), (1, 10), (6, 7, 8, 9, 10, 11, 12), (0, 10, 20, 30, 40), lambda v: f"{v}:00", show)
    out = ((6, 0), (8, 40), (10, 10), (12, 10))
    back = ((6, 0), (7, 0), (10, 30), (12, 30))
    for p, q in zip(out, out[1:]):
        ax.seg(*p, *q, "path", 3)
    for p, q in zip(back, back[1:]):
        ax.seg(*p, *q, "compare", 3, dash="7 5")
    ax.label(7.1, 30, "taken", "path", 15, "end", bold=True)
    ax.label(11, 34, "brought back", "compare", 15, bold=True)
    f.text(66, 18, "bicycles per hour", "ink", 13, "start")
    f.text(336, 318, "time of day", "ink", 13)
    return f


@figure("mi-hut")
def _():
    f = Fig(660, 320, "Power over one day. A half wave from 6 to 18 o'clock with the top at 8 kilowatts, and a level line at 2.55 kilowatts. The part of the half wave above the line is shaded, and so are the parts below the line in the night, where the hut uses more than the cells give.")
    ax = _panel(f, (56, 34, 580, 238), (0, 24), (0, 9), (3, 1), (0, 6, 12, 18, 24), (0, 2, 4, 6, 8), show, show)
    use = 8 / math.pi
    sun = lambda t: 8 * math.sin(math.pi * (t - 6) / 12) if 6 < t < 18 else 0.0
    lo = 6 + math.asin(1 / math.pi) * 12 / math.pi
    hi = 24 - lo
    ts = [lo + (hi - lo) * k / 120 for k in range(121)]
    ax.area([(t, sun(t)) for t in ts], "active")
    for a, b in ((0, lo), (hi, 24)):
        us = [a + (b - a) * k / 80 for k in range(81)]
        ax.area([(a, use), (b, use)] + [(t, sun(t)) for t in reversed(us)], "compare")
    ax.plot(sun, "active", 3, domain=(0, 24), samples=300)
    ax.seg(0, use, 24, use, "ink", 2)
    ax.label(12, 5.2, "into the battery", "ink", 14, bold=True)
    ax.label(3, 1.2, "out of it", "ink", 14, bold=True)
    ax.label(21, 1.2, "out of it", "ink", 14, bold=True)
    ax.label(20.9, 3.1, "the hut uses 2.55 kW", "ink", 13)
    f.text(56, 17, "power in kW", "ink", 13, "start")
    f.text(346, 310, "time of day in hours", "ink", 13)
    return f


@figure("mi-glasses")
def _():
    f = Fig(640, 270, "Three glasses from the side, all equally high. A tumbler with upright walls, a bowl with a rounded bottom whose wall is a parabola, and a cocktail glass with straight slanted walls that meet in a point on a stem.")
    top, low, k = 44, 212, 21
    for cx, shape, word in ((110, lambda z: 2.6, "tumbler"), (320, lambda z: math.sqrt(z), "bowl"), (530, lambda z: 0.6 * z, "cocktail glass")):
        left = [(cx - k * shape(8 - 8 * i / 60), low - k * (8 - 8 * i / 60)) for i in range(61)]
        right = [(2 * cx - x, y) for x, y in reversed(left)]
        f.poly(left + right, "path", "path", 2.5, closed=False)
        f.text(cx, 22, word, "ink", 15, bold=True)
    f.line(530, low, 530, 236, "path", 3)
    f.line(502, 237, 558, 237, "path", 3)
    f.line(292, 214, 348, 214, "path", 3)
    f.line(22, top, 22, low, "muted", 1.5, arrow=True)
    f.line(22, low, 22, top, "muted", 1.5, arrow=True)
    f.text(28, 262, "8 cm deep", "muted", 13, "start")
    return f


@figure("mi-cup")
def _():
    f = Fig(640, 330, "The cup lies tilted, seen from the side, twice. On the left the level surface goes from the rim to the opposite edge of the bottom, and half of the cup is filled. On the right the cup is tilted further. The surface goes from the rim to the middle of the bottom, and only a corner is filled.")
    k = 17
    for ox, oy, far, word in ((150, 262, 8, "until the edge"), (450, 262, 4, "until the middle")):
        t = math.atan2(10, far)
        put = lambda u, v, t=t, ox=ox, oy=oy: (ox - k * (u * math.cos(t) - v * math.sin(t)) - 30, oy - k * (u * math.sin(t) + v * math.cos(t)))
        a, b, c = put(0, 0), put(far, 0), put(0, 10)
        f.poly([a, b, c], "compare", "compare", 1.5)
        cup = [put(0, 10), put(0, 0), put(8, 0), put(8, 10)]
        f.poly(cup, "ink", None, 3, closed=False)
        f.line(b[0] - 22, b[1], c[0] + 26, c[1], "compare", 2, dash="5 4")
        f.text((b[0] + c[0]) / 2, 22, word, "ink", 15, bold=True)
    f.text(320, 318, "8 cm wide, 10 cm deep", "muted", 13)
    return f


@figure("mi-slides")
def _():
    f = Fig(660, 350, "Three slides from a platform 2 metres high to a point 4 metres away on the ground. One is straight. One goes down at 45 degrees and then runs along the ground. One is curved. It starts straight down, dips a little below the ground and comes up at the end.")
    ax = _panel(f, (70, 34, 560, 268), (0, 4.2), (-0.2, 2.1), (1, 1), (0, 1, 2, 3, 4), (0, 1, 2), show, show)
    ax.seg(0, 0, 4.2, 0, "ink", 1.5)
    ax.seg(0, 2, 4, 0, "path", 3)
    ax.seg(0, 2, 2, 0, "compare", 3, dash="8 5")
    ax.seg(2, 0, 4, 0, "compare", 3, dash="8 5")
    r, end = 1.0341, 3.5083
    ps = [end * k / 120 for k in range(121)]
    f.poly([(ax.X(r * (p - math.sin(p))), ax.Y(2 - r * (1 - math.cos(p)))) for p in ps], "done", None, 3.5)
    ax.dot(0, 2, "ink")
    ax.dot(4, 0, "ink")
    ax.label(2.6, 1.0, "straight", "path", 15, bold=True)
    ax.label(1.32, 1.08, "bent", "compare", 15, bold=True)
    ax.label(0.62, 0.38, "curved", "done", 15, bold=True)
    f.text(70, 18, "height in m", "ink", 13, "start")
    f.text(350, 340, "distance in m", "ink", 13)
    return f


@figure("mi-dimmer")
def _():
    f = Fig(660, 290, "One full wave of the voltage over the angle from 0 to 360 degrees. In each half wave the part from 0 to alpha is only an outline, the part from alpha to the end of the half wave is shaded.")
    ax = _panel(f, (40, 30, 590, 218), (0, 360), (-1.15, 1.15), (90, 0.5), (0, 180, 360), (), lambda v: f"{v}°", show)
    wave = lambda d: math.sin(math.radians(d))
    cut = 70
    _under(ax, wave, cut, 180, "active")
    _under(ax, wave, 180 + cut, 360, "active")
    ax.plot(wave, "muted", 1.8, domain=(0, 360), dash="5 4", samples=240)
    for a, b in ((cut, 180), (180 + cut, 360)):
        ax.plot(wave, "active", 3, domain=(a, b), samples=160)
        ax.seg(a, 0, a, wave(a), "active", 3)
    ax.seg(0, 0, 360, 0, "ink", 1.5)
    ax.seg(180, 0, 180 + cut, 0, "active", 3)
    ax.seg(0, 0, cut, 0, "active", 3)
    ax.label(cut / 2, -0.17, "α", "ink", 16, bold=True)
    ax.label(180 + cut / 2, 0.17, "α", "ink", 16, bold=True)
    f.text(40, 17, "voltage", "ink", 13, "start")
    f.text(335, 282, "angle", "ink", 13)
    return f


# -- 10.18 paper lab 10 --------------------------------------------------------


@figure("lab10-layers")
def _():
    f = Fig(660, 330, "The curve x cubed over e to the x minus 1 for x from 0 to 11. The area under it is made of layers. The lowest and by far the largest is x cubed times e to the minus x. The second lies on top of it and is thin, the third is hardly visible.")
    ax = _panel(f, (56, 36, 576, 240), (0, 11), (0, 1.6), (1, 0.4), (0, 2, 4, 6, 8, 10), (0, 0.4, 0.8, 1.2, 1.6), show, show)
    layer = lambda n: (lambda x: sum(x**3 * math.exp(-j * x) for j in range(1, n + 1)) if x > 0 else 0.0)
    xs = [11 * k / 220 for k in range(221)]
    for n, colour in ((1, "path"), (2, "active"), (3, "done")):
        low = layer(n - 1) if n > 1 else (lambda x: 0.0)
        ax.area([(x, layer(n)(x)) for x in xs] + [(x, low(x)) for x in reversed(xs)], colour)
        ax.plot(layer(n), colour, 1.6, domain=(0, 11), samples=240)
    ax.plot(lambda x: x**3 / (math.exp(x) - 1) if x > 0 else 0.0, "ink", 2.6, domain=(0, 11), samples=260)
    ax.label(3.3, 0.6, "first layer: area 6", "path", 15, bold=True)
    ax.seg(1.55, 0.98, 0.95, 1.3, "active", 1.4)
    ax.label(1.0, 1.4, "second: 6/16", "active", 14, bold=True)
    ax.label(6.6, 1.2, "Planck's curve: 6.494", "ink", 15, bold=True)
    f.text(56, 18, "energy for each unit of x", "ink", 13, "start")
    f.text(344, 318, "x = frequency, measured in kϑ/h", "ink", 13)
    return f


@figure("lab10-quarter")
def _():
    f = Fig(660, 300, "Left: a hole in a level wall. A column of light goes straight through it, and a slanted column of the same length goes through it at the angle phi. The slanted one is narrower. Right: a half ball cut into rings. A ring at the angle phi from the upright line has the radius sine of phi.")
    base = 236
    f.line(20, base, 128, base, "ink", 3)
    f.line(212, base, 330, base, "ink", 3)
    f.poly([(128, base), (212, base), (212, 90), (128, 90)], "path", "path", 1.4)
    s, c = math.sin(math.radians(42)), math.cos(math.radians(42))
    dx, dy = 200 * s, 200 * c
    f.poly([(128, base), (212, base), (212 + dx, base - dy), (128 + dx, base - dy)], "active", "active", 1.4)
    f.line(170, base, 170, 58, "muted", 1.6, dash="5 4")
    f.line(170, base, 170 + 226 * s, base - 226 * c, "muted", 1.6, dash="5 4")
    f.arc(170, base, 58, 48, 90, "ink", 2)
    f.text(194, 166, "φ", "ink", 16, bold=True)
    f.text(170, base + 24, "the hole", "ink", 14)
    f.text(116, 84, "straight", "path", 14, "end", bold=True)
    f.text(300, 200, "slanted", "active", 14, bold=True)
    cx, r = 520, 118
    f.arc(cx, base, r, 0, 180, "ink", 2.4)
    f.line(cx - r, base, cx + r, base, "ink", 2.4)
    for deg in range(10, 90, 10):
        y = base - r * math.cos(math.radians(deg))
        w = r * math.sin(math.radians(deg))
        f.line(cx - w, y, cx + w, y, "muted", 1)
    y0, y1 = (base - r * math.cos(math.radians(d)) for d in (40, 50))
    w0, w1 = (r * math.sin(math.radians(d)) for d in (40, 50))
    f.poly([(cx - w0, y0), (cx + w0, y0), (cx + w1, y1), (cx - w1, y1)], "active", "active", 1.6)
    f.line(cx, base, cx, base - r - 24, "muted", 1.6, dash="5 4")
    f.line(cx, base, cx + w1, y1, "ink", 1.8)
    f.arc(cx, base, 34, 42, 90, "ink", 2)
    f.text(cx + 14, base - 42, "φ", "ink", 16, bold=True)
    f.text(cx, base + 24, "all directions: rings", "ink", 14)
    return f


@figure("lab10-round")
def _():
    f = Fig(680, 330, "Four rows of sixteen digits. Row one: 3 1 4 1 5 9 2 6 5 3 5 8 9 7 9 3. A curved line joins the third digit and the last one, which change places. In row two the fifth and the tenth change places, in row three the sixth and the seventh. In the last row a line joins the 3 at the front and the 2 at the sixth place, which change places last.")
    row = [int(ch) for ch in "3141592653589793"]
    x = lambda i: 60 + 37.5 * i
    for r, pair in enumerate(((2, 15), (4, 9), (5, 6), (0, 5))):
        y = 48 + 72 * r
        for i, digit in enumerate(row):
            hot = i in pair
            f.rect(x(i) - 14, y - 15, 28, 30, "active" if hot else ("path" if i == 0 and r < 3 else "muted"), "active" if hot else None)
            f.text(x(i), y + 5, str(digit), "ink", 16, bold=hot or (i == 0 and r < 3))
        a, b = pair
        for px in (x(a), x(b)):
            f.line(px, y + 15, px, y + 28, "active", 2)
        f.line(x(a), y + 28, x(b), y + 28, "active", 2)
        f.text(22, y + 5, str(r + 1), "muted", 14)
        row[a], row[b] = row[b], row[a]
    return f


@figure("lab10-bars")
def _():
    f = Fig(640, 320, "The rising curve 2 x ln x from 1 to 8 and seven bars below it. The bar for k stands from k to k plus 1 and has the height of the curve at k, so its upper left corner lies on the curve.")
    ax = _panel(f, (56, 34, 556, 236), (0, 8.4), (0, 36), (1, 10), (1, 2, 3, 4, 5, 6, 7, 8), (0, 10, 20, 30), show, show)
    grow = lambda t: 2 * t * math.log(t) if t > 0 else 0.0
    for k in range(2, 8):
        _column(ax, k, k + 1, grow(k), "path")
    ax.plot(grow, "compare", 3, domain=(1, 8.3), samples=160)
    for k in range(1, 8):
        ax.dot(k, grow(k), "compare")
    ax.label(4.6, 23, "2x ln x", "compare", 15, bold=True)
    ax.label(6.05, 6, "bars: 2k ln k", "path", 15, bold=True)
    return f


@figure("lab10-cut")
def _():
    f = Fig(680, 290, "Left: the curve h of x between 0 and 1. It is 0 at both ends, rises steeply, and has its top 0.693 at one half. At one tenth it is still 0.325. Right: two densities on the same stretch. The one for a single random card is level at 1. The one for the middle of three cards is a parabola, 0 at the ends and 1.5 in the middle.")
    ax = _panel(f, (50, 40, 270, 200), (0, 1), (0, 0.8), (0.1, 0.2), (0, 0.5, 1), (0, 0.2, 0.4, 0.6, 0.8), show, show)
    worth = lambda x: -x * math.log(x) - (1 - x) * math.log(1 - x) if 0 < x < 1 else 0.0
    _under(ax, worth, 0, 1, "path", 200)
    ax.plot(worth, "path", 3, domain=(0, 1), samples=300)
    ax.seg(0.1, 0, 0.1, worth(0.1), "ink", 1.8, dash="4 4")
    ax.dot(0.1, worth(0.1), "ink")
    ax.dot(0.5, worth(0.5), "ink")
    ax.label(0.17, 0.27, "0.325", "ink", 13, "start", dx=-8)
    ax.label(0.5, 0.62, "ln 2", "ink", 14, bold=True)
    f.text(185, 22, "what the cut is worth", "ink", 15, bold=True)
    bx = _panel(f, (390, 40, 270, 200), (0, 1), (0, 1.8), (0.1, 0.3), (0, 0.5, 1), (0, 0.6, 1.2, 1.8), show, show)
    bx.plot(lambda x: 1.0, "muted", 3, domain=(0, 1), dash="7 5")
    bx.plot(lambda x: 6 * x * (1 - x), "done", 3, domain=(0, 1), samples=160)
    bx.label(0.5, 0.82, "one card", "ink", 14, bold=True)
    bx.label(0.5, 1.62, "middle of three", "done", 14, bold=True)
    f.text(525, 22, "how often it happens", "ink", 15, bold=True)
    f.text(185, 280, "share x of the cut", "ink", 13)
    f.text(525, 280, "share x of the cut", "ink", 13)
    return f


@figure("lab10-stop")
def _():
    f = Fig(640, 320, "Dots for M from 1 to 25. The value falls from 5.6 at M = 1 to minus 6.7 at M = 5, reaches its lowest value of minus 8.5 at M = 9 and rises slowly, to minus 3.3 at M = 20 and 0.7 at M = 25.")
    ax = _panel(f, (60, 34, 550, 236), (0, 26), (-10, 7), (1, 2), (1, 5, 9, 15, 20, 25), (-10, -6, -2, 2, 6), show, show)
    har = [0.0]
    for k in range(1, 40):
        har.append(har[-1] + 1 / k)
    val = lambda m: (8 * m + 71 - 70 * har[m + 2] + 270 / (m + 2) + 54 / (2 * m + 3) - 36 * har[m + 1] / (m + 2)) / 6
    ax.area([(5, -10), (5, 7), (20, 7), (20, -10)], "done")
    ax.seg(0, 0, 26, 0, "ink", 1.2)
    for m in range(1, 25):
        ax.seg(m, val(m), m + 1, val(m + 1), "path", 1.6)
    for m in range(1, 26):
        ax.dot(m, val(m), "active" if m == 9 else "path")
    ax.label(12.5, 4.6, "from 5 to 20", "done", 15, bold=True)
    ax.label(9, -7.2, "M = 9", "active", 15, bold=True)
    f.text(60, 18, "f(M)", "ink", 13, "start")
    f.text(335, 308, "M, the largest part that is left alone", "ink", 13)
    return f
