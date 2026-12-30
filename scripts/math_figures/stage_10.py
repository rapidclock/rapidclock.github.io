"""Figures of Stage 10, Integral calculus."""

from __future__ import annotations

import math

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
    ax.label(6, 3, "kilowatts into the battery", "ink", 13, "start", dx=8, dy=-14)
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
