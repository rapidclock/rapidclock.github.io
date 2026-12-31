"""Figures of Stage 4, Exponentials, logarithms and power laws."""

from __future__ import annotations

import math

from . import Axes, Fig, figure, n, show  # noqa: F401
from .stage_03 import curve, thousands  # noqa: F401

# -- 4.1 exponential growth and decay -----------------------------------------


@figure("exp-iodine")
def _():
    f = Fig(660, 320, "The share of iodine-131 that is left, in percent, against the time in days from 0 to 60. A curve starts at 100, passes 50 at 8 days, 25 at 16 days, 12.5 at 24 days and comes close to the axis without touching it. A dashed straight line runs from 100 at day 0 through 50 at day 8 down to 0 at day 16.")
    ax = Axes(f, (70, 30, 540, 234), (0, 62), (0, 108), grid=(4, 10), ticks=(8, 20), xname="", yname="")
    f.text(610, 306, "days", "ink", 12.5, "end")
    f.text(82, 18, "percent left", "ink", 12.5, "start")
    ax.seg(0, 100, 16, 0, "warn", 1.8, dash=True)
    ax.label(13.76, 14, "gone by day 16?", "warn", 12.5, anchor="end", dx=-8, dy=4)
    ax.plot(lambda t: 100 * 0.5 ** (t / 8), "path", 2.8, domain=(0, 62))
    for k in range(0, 8):
        ax.dot(8 * k, 100 * 0.5**k, "path")
    ax.label(8, 50, "50", "path", 12.5, anchor="start", dx=9, dy=-6)
    ax.label(16, 25, "25", "path", 12.5, anchor="start", dx=9, dy=-6)
    ax.label(24, 12.5, "12.5", "path", 12.5, anchor="start", dx=7, dy=-8)
    ax.label(56, 0.78, "0.78", "path", 12.5, anchor="middle", dx=0, dy=-12)
    return f


@figure("exp-add-multiply")
def _():
    f = Fig(660, 300, "Two graphs that start together at 1. A straight line rises to 3.5 after 50 steps. A curve stays close to the line for the first ten steps, then bends upwards and reaches 11.5 after 50 steps.")
    ax = Axes(f, (70, 30, 540, 214), (0, 52), (0, 12.5), grid=(5, 1), ticks=(10, 2), xname="", yname="")
    f.text(610, 286, "steps", "ink", 12.5, "end")
    ax.plot(lambda t: 1 + 0.05 * t, "compare", 2.4, domain=(0, 50))
    ax.plot(lambda t: 1.05**t, "path", 2.8, domain=(0, 50))
    ax.label(50, 3.5, "adds 5% of the start: 3.5", "compare", 12.5, anchor="end", dx=-4, dy=20)
    ax.label(50, 11.47, "adds 5% of what is there: 11.5", "path", 12.5, anchor="end", dx=-16, dy=4)
    ax.dot(50, 3.5, "compare")
    ax.dot(50, 1.05**50, "path")
    return f


@figure("exp-half-step")
def _():
    f = Fig(660, 170, "A time line from day 0 to day 8. One long arrow above it goes from day 0 to day 8 and is marked times 0.5. Two shorter arrows below it go from day 0 to day 4 and from day 4 to day 8, each marked times 0.707. Under the line the amounts are 100 at day 0, 70.7 at day 4 and 50 at day 8.")
    x0, x1, xm, y = 110, 550, 330, 86
    f.line(x0 - 30, y, x1 + 40, y, "ink", 1.6, arrow=True)
    for x, lab, amt in ((x0, "day 0", "100"), (xm, "day 4", "70.7"), (x1, "day 8", "50")):
        f.line(x, y - 6, x, y + 6, "ink", 1.6)
        f.text(x, y + 26, lab, "muted", 12.5)
        f.text(x, y + 50, amt, "ink", 15, bold=True)
    f.line(x0 + 6, y - 46, x1 - 6, y - 46, "path", 2.2, arrow=True)
    f.text((x0 + x1) / 2, y - 56, "× 0.5", "path", 14, bold=True)
    f.line(x0 + 6, y - 16, xm - 6, y - 16, "done", 2.2, arrow=True)
    f.line(xm + 6, y - 16, x1 - 6, y - 16, "done", 2.2, arrow=True)
    f.text((x0 + xm) / 2, y - 24, "× 0.707", "done", 13.5, bold=True)
    f.text((xm + x1) / 2, y - 24, "× 0.707", "done", 13.5, bold=True)
    return f


@figure("exp-shapes")
def _():
    f = Fig(660, 320, "Five curves that all pass through the point 0, 1. Three rise to the right, the steepest for the factor 3, then 2, then 1.5. Two fall to the right, for the factors one half and one third; they are the mirror images of the curves for 2 and 3. Every curve comes close to the horizontal axis on one side and never touches it.")
    ax = Axes(f, (70, 24, 540, 250), (-3.2, 3.2), (0, 8.6), grid=(1, 1), ticks=(1, 2), xname="*t*", yname="")
    for b, col in ((3, "compare"), (2, "path"), (1.5, "done")):
        ax.plot(lambda t, b=b: b**t, col, 2.6)
        ax.plot(lambda t, b=b: b ** (-t), col, 1.6, dash=True) if b != 1.5 else None
    ax.label(1.9, 3**1.9, "*b* = 3", "compare", 13, anchor="end", dx=-8, dy=0)
    ax.label(2.9, 2**2.9, "*b* = 2", "path", 13, anchor="end", dx=-8, dy=-4)
    ax.label(3.1, 1.5**3.1, "*b* = 1.5", "done", 13, anchor="end", dx=-2, dy=-12)
    ax.label(-1.9, 3**1.9, "*b* = 1/3", "compare", 13, anchor="start", dx=8, dy=0)
    ax.label(-2.9, 2**2.9, "*b* = 1/2", "path", 13, anchor="start", dx=10, dy=-4)
    ax.dot(0, 1, "ink")
    return f


@figure("exp-doubling")
def _():
    f = Fig(660, 320, "A rising exponential curve through the points 0 and 5, 3 and 10, 6 and 20, 9 and 40. Dashed steps show that each move of 3 units to the right doubles the height: from 5 to 10, from 10 to 20 and from 20 to 40.")
    ax = Axes(f, (70, 24, 540, 250), (0, 10.4), (0, 46), grid=(1, 5), ticks=(3, 10), xname="*t*", yname="")
    fn = lambda t: 5 * 2 ** (t / 3)  # noqa: E731
    ax.plot(fn, "path", 2.8, domain=(0, 9.6))
    for k in range(3):
        t0, t1 = 3 * k, 3 * k + 3
        ax.seg(t0, fn(t0), t1, fn(t0), "done", 1.6, dash=True)
        ax.seg(t1, fn(t0), t1, fn(t1), "done", 1.6, dash=True)
        ax.label((t0 + t1) / 2, fn(t0), "3", "done", 12.5, dy=16)
        ax.label(t1, (fn(t0) + fn(t1)) / 2, "× 2", "done", 12.5, anchor="start", dx=8, dy=4, bold=True)
    for k in range(4):
        ax.dot(3 * k, fn(3 * k), "path")
    return f


@figure("exp-level")
def _():
    f = Fig(660, 250, "Two small graphs. In the left one a curve starts high and falls, quickly at first and then ever more slowly, towards a dashed horizontal line that it does not reach. In the right one a curve starts low and rises, quickly at first and then ever more slowly, towards a dashed horizontal line from below.")
    for i, (fn, title, sub) in enumerate(((lambda t: 1.2 + 3.2 * 0.62**t, "falls towards a level", "the gap to the level shrinks by a constant factor"), (lambda t: 4.2 - 3.4 * 0.62**t, "rises towards a level", "the gap to the level shrinks by a constant factor"))):
        x0 = 30 + 320 * i
        ax = Axes(f, (x0, 36, 280, 160), (0, 8), (0, 5), grid=1, ticks=0, xname="", yname="", tick_labels=False)
        lvl = 1.2 if i == 0 else 4.2
        ax.seg(0, lvl, 8, lvl, "warn", 1.5, dash=True)
        ax.label(7.9, lvl, "the level *L*", "warn", 12.5, anchor="end", dy=17 if i == 0 else -8)
        ax.plot(fn, "path", 2.8, domain=(0, 8))
        f.text(x0 + 140, 22, title, "ink", 13.5, bold=True)
        f.text(x0 + 140, 226, sub, "muted", 13)
    return f


@figure("exp-reservoir")
def _():
    f = Fig(660, 320, "The water use of a city in millions of cubic metres against the years from now. A curve starts at 40, passes about 80 after 20 years and crosses a horizontal line at 100 after about 27 years. A dashed straight line also starts at 40 and reaches 100 only after about 43 years.")
    ax = Axes(f, (70, 30, 540, 234), (0, 48), (0, 165), grid=(5, 20), ticks=(10, 40), xname="", yname="")
    f.text(610, 306, "years from now", "ink", 12.5, "end")
    f.text(82, 18, "millions of cubic metres a year", "ink", 12.5, "start")
    ax.seg(0, 100, 48, 100, "warn", 1.8)
    ax.label(1, 100, "the supply: 100", "warn", 12.5, anchor="start", dy=-8)
    ax.seg(0, 40, 46, 40 + 1.4 * 46, "compare", 1.8, dash=True)
    ax.plot(lambda t: 40 * 1.035**t, "path", 2.8, domain=(0, 41))
    ax.dot(26.64, 100, "path")
    ax.dot(42.86, 100, "compare", hollow=True)
    ax.label(26.64, 100, "after 27 years", "path", 12.5, anchor="end", dx=-8, dy=-9)
    ax.label(42.86, 100, "the line: 43 years", "compare", 12.5, anchor="end", dx=-10, dy=36)
    return f


@figure("exp-coffee")
def _():
    f = Fig(660, 320, "The temperature of a cup of coffee against the minutes, from 0 to 60. Four measured points at 0, 5, 10 and 15 minutes fall from 90 to about 56 degrees. A solid curve through them flattens out just above a dashed horizontal line at 20 degrees, the room. A dashed curve through the first two points keeps falling, crosses the room line after about 45 minutes and reaches about 12 degrees after an hour.")
    ax = Axes(f, (70, 30, 540, 234), (0, 63), (0, 100), grid=(5, 10), ticks=(10, 20), xname="", yname="")
    f.text(610, 306, "minutes", "ink", 12.5, "end")
    f.text(82, 18, "temperature in °C", "ink", 12.5, "start")
    ax.seg(0, 20, 63, 20, "muted", 1.6, dash=True)
    ax.label(1, 20, "the room: 20", "muted", 12.5, anchor="start", dy=16)
    ax.plot(lambda t: 90 * (76 / 90) ** (t / 5), "warn", 1.8, domain=(0, 62), dash=True)
    ax.plot(lambda t: 20 + 70 * 0.8 ** (t / 5), "path", 2.8, domain=(0, 62))
    for t, v in ((0, 90), (5, 76), (10, 64.8), (15, 55.84)):
        ax.dot(t, v, "done")
    ax.label(60, 90 * (76 / 90) ** 12, "the readings shrink: 12", "warn", 12.5, anchor="end", dx=-6, dy=16)
    ax.label(60, 20 + 70 * 0.8**12, "the gap to the room shrinks: 25", "path", 12.5, anchor="end", dx=-6, dy=-37)
    return f


# -- 4.2 the number e -----------------------------------------------------------


def _steps(ax, parts, colour, width=1.8):
    """The balance of one unit at 100% a year, paid in `parts` equal parts."""
    value = 1.0
    for i in range(parts):
        t0, t1 = i / parts, (i + 1) / parts
        ax.seg(t0, value, t1, value, colour, width)
        new = value * (1 + 1 / parts)
        ax.seg(t1, value, t1, new, colour, width)
        value = new
    return value


@figure("e-compounding")
def _():
    f = Fig(660, 340, "The balance of an account over one year at 100 percent interest. Paid once, the balance stays at 1 and jumps to 2 at the end. Paid twice it reaches 2.25, paid four times 2.44, paid twelve times 2.61. A smooth curve lies above all the staircases and ends at 2.718.")
    ax = Axes(f, (70, 24, 540, 268), (0, 1.5), (0.9, 2.85), grid=(0.25, 0.25), ticks=(0.25, 0.5), xname="", yname="")
    f.text(430, 322, "years", "ink", 12.5, "end")
    for parts, col in ((1, "muted"), (2, "compare"), (4, "done"), (12, "new")):
        _steps(ax, parts, col)
    ax.plot(lambda t: math.exp(t), "path", 2.8, domain=(0, 1))
    for v, lab, col, dy in ((2, "once: 2", "muted", 4), (2.25, "twice: 2.25", "compare", 4), (2.4414, "4 times: 2.44", "done", 5), (2.613, "12 times: 2.61", "new", 2), (math.e, "without a pause: 2.718", "path", -2)):
        ax.dot(1, v, col)
        ax.label(1, v, lab, col, 12.5, anchor="start", dx=12, dy=dy)
    return f


@figure("e-limit")
def _():
    f = Fig(660, 300, "The value of one unit after a year at 100 percent, for interest paid 1, 2, 4, 12, 52, 365 and 8,760 times a year: 2, 2.25, 2.441, 2.613, 2.693, 2.7146 and 2.7181. The points rise ever more slowly towards a dashed line at 2.71828, the number e.")
    data = ((1, "yearly", 2.0, "2"), (2, "", 2.25, "2.25"), (4, "quarterly", 2.44141, "2.441"), (12, "monthly", 2.61304, "2.613"), (52, "weekly", 2.6926, "2.693"), (365, "daily", 2.71457, "2.7146"), (8760, "hourly", 2.71813, "2.7181"))
    y = lambda v: 232 - (v - 1.9) / 0.9 * 190  # noqa: E731
    f.line(50, 232, 630, 232, "ink", 1.5)
    f.line(50, y(math.e), 630, y(math.e), "warn", 1.6, dash=True)
    f.text(56, y(math.e) - 9, "*e* = 2.71828…", "warn", 13, "start", bold=True)
    pts = []
    for i, (nn, name, v, lab) in enumerate(data):
        x = 90 + i * 82
        pts.append((x, y(v)))
        f.line(x, 232, x, y(v), "muted", 1.2, dash=True)
        f.text(x, 252, f"{nn:,}", "ink", 13, bold=True)
        f.text(x, 270, name, "muted", 12)
        f.text(x + (0 if i < 5 else 0), y(v) + (22 if i >= 4 else -12), lab, "path", 12.5)
    f.poly(pts, "path", width=1.6)
    for x, yy in pts:
        f.dot(x, yy, "path")
    f.text(50, 292, "times a year that interest is paid", "muted", 12.5, "start")
    return f


@figure("e-layers")
def _():
    f = Fig(660, 190, "A bar of total length 2.718 cut into pieces of length 1, 1, one half, one sixth, one twenty-fourth and a sliver. The pieces are named: the deposit, its interest, interest on the interest, and interest on that. A scale below runs from 0 to 3 with a mark at e.")
    x0, u, y, h = 40, 196, 62, 40
    parts = ((1, "path", "1"), (1, "done", "1"), (0.5, "compare", "1/2"), (1 / 6, "new", "1/6"), (1 / 24, "warn", ""), (math.e - 2.5 - 1 / 6 - 1 / 24, "muted", ""))
    x = x0
    for w, col, lab in parts:
        f.rect(x, y, w * u, h, col, fill=col, width=1)
        if lab:
            f.text(x + w * u / 2, y + 26, lab, "ink", 14, bold=True)
        x += w * u
    f.text(x0 + 0.5 * u, y - 12, "the deposit", "path", 12.5)
    f.text(x0 + 1.5 * u, y - 12, "its interest", "done", 12.5)
    f.text(x0 + 2.25 * u, y - 28, "interest on", "compare", 12.5)
    f.text(x0 + 2.25 * u, y - 12, "the interest", "compare", 12.5)
    f.text(652, y - 44, "and on that:", "new", 12.5, "end")
    f.text(652, y - 28, "1/24, 1/120, …", "new", 12.5, "end")
    f.line(x0 + 2.62 * u, y - 4, x0 + 2.72 * u, y - 24, "new", 1.2)
    ys = y + h + 26
    f.line(x0, ys, x0 + 3.05 * u, ys, "ink", 1.5, arrow=True)
    for v, lab in ((0, "0"), (1, "1"), (2, "2"), (2.5, "2.5"), (3, "3")):
        f.line(x0 + v * u, ys - 5, x0 + v * u, ys + 5, "ink", 1.5)
        f.text(x0 + v * u, ys + 22, lab, "muted", 12.5)
    f.line(x0 + math.e * u, y + h, x0 + math.e * u, ys + 8, "warn", 1.6, dash=True)
    f.text(x0 + math.e * u, ys + 40, "*e*", "warn", 14, bold=True)
    return f


@figure("e-slopes")
def _():
    f = Fig(660, 340, "Three exponential curves through the point 0, 1, for the bases 2, e and 3, and the straight line 1 plus x through the same point. The curve for base e touches the line at that point. The curve for base 2 crosses it less steeply, and the curve for base 3 more steeply.")
    ax = Axes(f, (70, 24, 540, 270), (-1.6, 1.6), (0, 4.2), grid=(0.5, 0.5), ticks=(0.5, 1), xname="*x*", yname="")
    ax.seg(-1, 0, 1.6, 2.6, "ink", 1.5, dash=True)
    ax.plot(lambda x: 2**x, "done", 2.0)
    ax.plot(lambda x: 3**x, "compare", 2.0)
    ax.plot(lambda x: math.exp(x), "path", 3.0)
    ax.dot(0, 1, "ink")
    ax.label(1.25, 3**1.25, "base 3", "compare", 13, anchor="end", dx=-10, dy=0)
    ax.label(1.36, math.exp(1.36), "base *e*", "path", 13, anchor="start", dx=8, dy=6, bold=True)
    ax.label(-1.55, 2**-1.55, "base 2", "done", 13, anchor="start", dx=0, dy=-10)
    ax.label(-0.6, 0.1, "the line 1 + *x*", "ink", 12.5, anchor="start")
    ax.label(0, 1, "all pass through (0, 1)", "muted", 12.5, anchor="end", dx=-16, dy=-24)
    return f


@figure("e-capacitor")
def _():
    f = Fig(660, 290, "The voltage of a capacitor against time. A curve starts at 12 volts and falls ever more slowly: 4.4 volts after 2 seconds, 1.6 after 4 seconds, and almost nothing after 10 seconds. A dashed straight line starts with the same slope, reaches 0 after 2 seconds and goes on below the axis.")
    ax = Axes(f, (70, 28, 540, 240), (0, 10.6), (-3, 13), grid=(1, 1), ticks=(2, 4), xname="", yname="")
    f.text(610, 258, "seconds", "ink", 12.5, "end")
    f.text(82, 16, "volts", "ink", 12.5, "start")
    ax.seg(0, 12, 2.5, -3, "warn", 1.8, dash=True)
    ax.plot(lambda t: 12 * math.exp(-t / 2), "path", 2.8, domain=(0, 10.6))
    for t in (2, 4, 10):
        ax.dot(t, 12 * math.exp(-t / 2), "path")
    ax.label(2, 12 * math.exp(-1), "after 2 s: 4.4 V, 36.8%", "path", 12.5, anchor="start", dx=10, dy=-6)
    ax.label(4, 12 * math.exp(-2), "after 4 s: 1.6 V", "path", 12.5, anchor="start", dx=8, dy=-10)
    ax.label(10, 12 * math.exp(-5), "after 10 s: 0.08 V", "path", 12.5, anchor="end", dx=6, dy=-12)
    ax.label(2.4, -2.2, "the line 12 − 6*t*", "warn", 12.5, anchor="start", dx=10, dy=4)
    return f


# -- 4.3 logarithms -------------------------------------------------------------


@figure("log-mirror")
def _():
    f = Fig(660, 440, "Two curves and a dashed diagonal line. The curve of 2 to the power x passes through 0 and 1, 1 and 2, 2 and 4, 3 and 8. The curve of the logarithm to base 2 passes through 1 and 0, 2 and 1, 4 and 2, 8 and 3. Each is the mirror image of the other in the diagonal.")
    ax = Axes(f, (110, 20, 420, 380), (-2.4, 9), (-2.4, 9), grid=1, ticks=2, xname="", yname="")
    ax.seg(-2.2, -2.2, 8.8, 8.8, "muted", 1.4, dash=True)
    ax.plot(lambda x: 2**x, "compare", 2.6, domain=(-2.4, 3.17))
    ax.plot(lambda x: math.log2(x), "path", 2.8, domain=(0.19, 9))
    for x, y in ((0, 1), (1, 2), (2, 4), (3, 8)):
        ax.dot(x, y, "compare")
        ax.dot(y, x, "path")
        ax.seg(x, y, y, x, "muted", 1.0, dash=True)
    ax.label(3, 8, "(3, 8)", "compare", 12.5, anchor="end", dx=-9, dy=2)
    ax.label(8, 3, "(8, 3)", "path", 12.5, anchor="middle", dx=0, dy=20)
    ax.label(1.9, 6.4, "2 to the power *x*", "compare", 13, anchor="end", dx=-12, dy=0, bold=True)
    ax.label(6.2, 2.1, "log to base 2 of *x*", "path", 13, anchor="middle", dx=10, dy=24, bold=True)
    ax.label(7.2, 7.2, "the line *y* = *x*", "muted", 12.5, anchor="start", dx=6, dy=10)
    return f


@figure("log-three-bases")
def _():
    f = Fig(660, 360, "The graphs of the logarithm to base 2, the natural logarithm and the logarithm to base 10, for inputs from just above 0 to 11. There is no graph at or left of 0. All three pass through the point 1, 0. Left of it they are negative and fall steeply along the vertical axis. Right of it they are positive and rise ever more slowly. The base 2 curve reaches the height 1 at 2, the natural logarithm at e, and the base 10 curve at 10.")
    ax = Axes(f, (70, 20, 540, 300), (-0.6, 11.2), (-3.2, 3.8), grid=(1, 1), ticks=(1, 1), xname="*x*", yname="")
    ax.seg(0, 1, 11.2, 1, "muted", 1.2, dash=True)
    for fn, col, w in ((math.log2, "done", 2.2), (math.log, "path", 2.8), (math.log10, "compare", 2.2)):
        ax.plot(fn, col, w, domain=(0.02, 11.2), samples=900)
    ax.dot(1, 0, "ink")
    for x, col in ((2, "done"), (math.e, "path"), (10, "compare")):
        ax.dot(x, 1, col)
    ax.label(10.9, math.log2(10.9), "base 2", "done", 13, anchor="end", dx=-4, dy=-10, bold=True)
    ax.label(10.9, math.log(10.9), "base *e*: ln", "path", 13, anchor="end", dx=-4, dy=-10, bold=True)
    ax.label(8.2, math.log10(8.2), "base 10", "compare", 13, anchor="end", dx=0, dy=20, bold=True)
    ax.label(1, 0, "(1, 0)", "ink", 12.5, anchor="start", dx=10, dy=36)
    ax.label(4.2, -2.3, "inputs between 0 and 1: negative", "muted", 12.5, anchor="start")
    ax.seg(4.1, -2.2, 0.75, -1.2, "muted", 1.0)
    ax.label(0.3, 3.3, "no logarithm for *x* ≤ 0", "warn", 12.5, anchor="start")
    return f


@figure("log-ladder")
def _():
    f = Fig(660, 200, "Two rows of numbers joined by vertical lines. The top row is 0.01, 0.1, 1, 10, 100, 1,000, 10,000, and each step to the right multiplies by 10. The bottom row is minus 2, minus 1, 0, 1, 2, 3, 4, and each step to the right adds 1.")
    tops = ("0.01", "0.1", "1", "10", "100", "1,000", "10,000")
    xs = [86 + i * 82 for i in range(7)]
    y1, y2 = 62, 142
    f.text(20, y1 + 5, "*y*", "path", 14, "start", bold=True)
    f.text(20, y2 + 5, "log", "done", 13, "start", bold=True)
    for i, x in enumerate(xs):
        f.text(x, y1 + 5, tops[i], "path", 14.5, bold=True)
        f.text(x, y2 + 5, show(i - 2), "done", 14.5, bold=True)
        f.line(x, y1 + 14, x, y2 - 14, "muted", 1.2, dash=True)
        if i < 6:
            f.line(x + 24, y1 - 18, xs[i + 1] - 24, y1 - 18, "path", 1.5, arrow=True)
            f.text((x + xs[i + 1]) / 2, y1 - 26, "× 10", "path", 12)
            f.line(x + 24, y2 + 24, xs[i + 1] - 24, y2 + 24, "done", 1.5, arrow=True)
            f.text((x + xs[i + 1]) / 2, y2 + 42, "+ 1", "done", 12)
    return f


@figure("log-bracket")
def _():
    f = Fig(660, 170, "A scale marked with the powers of ten from 1 to 100,000, evenly spaced and labelled below with their exponents 0 to 5. The number 4,700 sits between 1,000 and 10,000, about two thirds of the way along, at the exponent 3.67.")
    x0, step, y = 60, 108, 78
    f.line(x0 - 20, y, x0 + 5 * step + 30, y, "ink", 1.6, arrow=True)
    names = ("1", "10", "100", "1,000", "10,000", "100,000")
    for k in range(6):
        x = x0 + k * step
        f.line(x, y - 7, x, y + 7, "ink", 1.6)
        f.text(x, y - 16, names[k], "ink", 13.5, bold=True)
        f.text(x, y + 28, f"10^{k}".replace("^0", "⁰").replace("^1", "¹").replace("^2", "²").replace("^3", "³").replace("^4", "⁴").replace("^5", "⁵"), "muted", 13)
        f.text(x, y + 50, str(k), "done", 14, bold=True)
    f.text(x0 - 34, y + 54, "log", "done", 12.5, "end")
    xv = x0 + math.log10(4700) * step
    f.dot(xv, y, "path", 5)
    f.line(xv, y - 10, xv, y - 34, "path", 1.4)
    f.text(xv, y - 42, "4,700", "path", 14, bold=True)
    f.line(xv, y + 10, xv, y + 62, "path", 1.2, dash=True)
    f.text(xv, y + 80, "3.67", "path", 14, bold=True)
    return f


# -- 4.4 laws of logarithms ---------------------------------------------------


@figure("laws-slide-rule")
def _():
    f = Fig(660, 230, "Two rulers whose marks are spaced by the logarithms of their numbers. The lower ruler runs from 1 to 100. The upper ruler runs from 1 to 10 and is pushed to the right so that its 1 stands over the 4 of the lower ruler. The 5 of the upper ruler then stands over the 20 of the lower one. Two arrows show the lengths from 1 to 4 and from 1 to 5 laid end to end, reaching 20.")
    x0, L = 40, 290
    X = lambda v: x0 + L * math.log10(v)  # noqa: E731
    yl, yu = 150, 92
    f.rect(x0 - 14, yl - 22, 2 * L + 28, 44, "ink", fill="muted", width=1.2, r=4)
    shift = X(4) - x0
    f.rect(x0 + shift - 14, yu - 22, L + 28, 44, "path", fill="path", width=1.2, r=4)
    for v in list(range(1, 10)) + list(range(10, 101, 10)):
        x = X(v)
        f.line(x, yl - 22, x, yl - 10, "ink", 1.3)
        if v in (1, 2, 3, 4, 5, 7, 10, 20, 30, 50, 100):
            f.text(x, yl + 12, str(v), "ink", 13, bold=v in (4, 20))
    for v in range(1, 11):
        x = X(v) + shift
        f.line(x, yu + 22, x, yu + 10, "path", 1.3)
        if v in (1, 2, 3, 5, 7, 10):
            f.text(x, yu - 4, str(v), "path", 13, bold=v in (1, 5))
    f.line(X(1), yl + 40, X(4) - 3, yl + 40, "done", 2, arrow=True)
    f.text((X(1) + X(4)) / 2, yl + 60, "log 4", "done", 13, bold=True)
    f.line(X(4), yu - 38, X(20) - 3, yu - 38, "compare", 2, arrow=True)
    f.text((X(4) + X(20)) / 2, yu - 46, "log 5", "compare", 13, bold=True)
    f.line(X(20), yu - 32, X(20), yu - 23, "warn", 1.6)
    f.line(X(20), yl + 23, X(20), yl + 48, "warn", 1.6)
    f.text(X(20) + 8, yl + 60, "log 4 + log 5 = log 20", "warn", 13, "start", bold=True)
    return f


@figure("laws-geomean")
def _():
    f = Fig(660, 180, "A scale of powers of ten from 10 to 10 million, evenly spaced. Three samples are marked at 100, 1,000 and 1,000,000. The geometric mean, 4,642, lies among them at the balance point of the three marks. The ordinary mean, 333,700, lies close to the largest sample, far to the right of the other two.")
    x0, step, y = 50, 93, 96
    X = lambda v: x0 + (math.log10(v) - 1) * step  # noqa: E731
    f.line(x0 - 15, y, x0 + 6 * step + 25, y, "ink", 1.6, arrow=True)
    names = ("10", "100", "1,000", "10,000", "100,000", "1,000,000", "10,000,000")
    for k in range(7):
        x = x0 + k * step
        f.line(x, y - 6, x, y + 6, "ink", 1.5)
        f.text(x, y + 26, names[k], "muted", 12.5)
    for v in (100, 1000, 1_000_000):
        f.dot(X(v), y, "done", 6)
    f.text(X(1000), y - 60, "three samples", "done", 12.5)
    for v in (100, 1000, 1_000_000):
        f.line(X(1000) + (X(v) - X(1000)) * 0.12, y - 52, X(v), y - 9, "done", 1.0)
    xg, xa = X(4641.6), X(333700)
    f.line(xg, y + 8, xg, y + 44, "path", 1.6)
    f.text(xg, y + 60, "geometric mean: 4,642", "path", 13, bold=True)
    f.line(xa, y + 8, xa, y + 44, "warn", 1.6)
    f.text(xa, y + 60, "mean: 333,700", "warn", 13, bold=True)
    return f


# -- 4.5 exponential and logarithmic equations ---------------------------------


@figure("eq-uranium")
def _():
    f = Fig(660, 320, "The share of uranium-235 in natural uranium in percent, against the time before today in billions of years, from 0 to 2.6. The curve starts at 0.72 percent today and climbs faster and faster. It crosses a horizontal line at 3 percent at 1.75 billion years before today.")
    r0 = 0.0072 / 0.9928
    k = 1 / 0.704 - 1 / 4.468

    def share(t):
        r = r0 * 2 ** (k * t)
        return 100 * r / (1 + r)

    ax = Axes(f, (70, 30, 540, 234), (0, 2.65), (0, 6.2), grid=(0.25, 1), ticks=(0.5, 1), xname="", yname="")
    f.text(610, 306, "billions of years before today", "ink", 12.5, "end")
    f.text(82, 18, "share of uranium-235 in percent", "ink", 12.5, "start")
    ax.seg(0, 3, 2.65, 3, "warn", 1.8)
    ax.label(0.04, 3, "as in the fuel of a power reactor: 3", "warn", 12.5, anchor="start", dy=-8)
    ax.plot(share, "path", 2.8, domain=(0, 2.6))
    ax.dot(0, 0.72, "done")
    ax.label(0.05, 0.72, "today: 0.72", "done", 12.5, anchor="start", dx=8, dy=17)
    ax.seg(1.749, 0, 1.749, 3, "path", 1.4, dash=True)
    ax.dot(1.749, 3, "path")
    ax.label(1.749, 3, "1.75", "path", 13, anchor="start", dx=8, dy=18, bold=True)
    return f


@figure("eq-co2")
def _():
    f = Fig(660, 300, "The carbon dioxide in a room in parts per million against the minutes after a meeting, from 0 to 62. The curve starts at 1,200 and falls, fast at first and then more slowly, towards a dashed line at 420, the air outside. It crosses a horizontal line at 600 after 22 minutes.")
    ax = Axes(f, (70, 30, 540, 214), (0, 63), (0, 1300), grid=(5, 100), ticks=(10, 200), xname="", yname="", fmt=thousands)
    f.text(610, 286, "minutes after the meeting", "ink", 12.5, "end")
    f.text(82, 18, "carbon dioxide in parts per million", "ink", 12.5, "start")
    ax.seg(0, 420, 63, 420, "muted", 1.6, dash=True)
    ax.label(62, 420, "outside: 420", "muted", 12.5, anchor="end", dy=16)
    ax.seg(0, 600, 63, 600, "warn", 1.8)
    ax.label(62, 600, "the target: 600", "warn", 12.5, anchor="end", dy=-8)
    ax.plot(lambda t: 420 + 780 * math.exp(-t / 15), "path", 2.8, domain=(0, 62))
    ax.seg(22, 0, 22, 600, "path", 1.4, dash=True)
    ax.dot(22, 600, "path")
    ax.label(22, 600, "22 minutes", "path", 13, anchor="start", dx=8, dy=-10, bold=True)
    ax.dot(0, 1200, "done")
    ax.label(0, 1200, "1,200 when the meeting ends", "done", 12.5, anchor="start", dx=10, dy=-4)
    return f


@figure("eq-chain")
def _():
    f = Fig(660, 280, "A chain hangs between two posts. Its lowest point is in the middle, 10 metres above the ground. A dashed horizontal line at 12.5 metres meets the chain at two points, 6.93 metres to the left and 6.93 metres to the right of the middle.")
    ax = Axes(f, (60, 26, 560, 204), (-13, 13), (0, 19.5), grid=(1, 2.5), ticks=(2, 0), xname="", yname="")
    f.text(620, 270, "metres from the middle", "ink", 12.5, "end")
    f.text(350, 16, "height in metres", "ink", 12.5, "start")
    chain = lambda x: 5 * (math.exp(x / 10) + math.exp(-x / 10))  # noqa: E731
    ax.plot(chain, "path", 3, domain=(-12, 12))
    for x in (-12, 12):
        ax.seg(x, 0, x, chain(x), "muted", 3)
    ax.seg(-13, 12.5, 13, 12.5, "warn", 1.6, dash=True)
    ax.label(-3, 12.5, "12.5 metres", "warn", 12.5, dy=-7)
    for x in (-6.931, 6.931):
        ax.seg(x, 0, x, 12.5, "done", 1.3, dash=True)
        ax.dot(x, 12.5, "done")
    ax.label(-6.931, 12.5, "−6.93", "done", 13, anchor="end", dx=-8, dy=18, bold=True)
    ax.label(6.931, 12.5, "6.93", "done", 13, anchor="start", dx=8, dy=18, bold=True)
    ax.dot(0, 10, "path")
    ax.label(0, 10, "lowest point: 10", "path", 12.5, anchor="start", dx=8, dy=18)
    return f


@figure("eq-strangers")
def _():
    f = Fig(660, 330, "Two curves and a horizontal line at height 4. Right of the dashed vertical line at 6, a solid curve rises from far below and crosses the line at 8: this is the left side of the equation, and also the single logarithm that replaces it. Left of 0, a dashed curve falls from the upper left and crosses the line at minus 2: this branch belongs only to the single logarithm. Between 0 and 6 there is no curve.")
    ax = Axes(f, (50, 30, 570, 250), (-7, 13), (-2.5, 7.5), grid=(1, 1), ticks=(2, 2), xname="x", yname="")
    ax.seg(-7, 4, 13, 4, "muted", 1.6)
    ax.label(12.9, 4, "4", "muted", 13, anchor="end", dy=-7, bold=True)
    ax.seg(6, -2.5, 6, 7.5, "muted", 1.2, dash=True)
    ax.plot(lambda x: math.log2(x * (x - 6)) if x < 0 else None, "warn", 2.4, domain=(-7, -0.02), dash=True)
    ax.plot(lambda x: math.log2(x) + math.log2(x - 6) if x > 6 else None, "path", 3, domain=(6.02, 13))
    ax.dot(8, 4, "path")
    ax.label(8, 4, "8: a solution", "path", 13, anchor="start", dx=9, dy=18, bold=True)
    ax.dot(-2, 4, "warn", hollow=True)
    ax.label(-2, 4, "−2: a stranger", "warn", 13, anchor="end", dx=-10, dy=20, bold=True)
    ax.label(12.9, 7.0, "both logarithms exist: *x* > 6", "path", 12.5, anchor="end")
    ax.label(-6.8, 7.0, "only the single logarithm", "warn", 12.5, anchor="start")
    ax.label(3, -1.6, "no curve at all", "muted", 12.5)
    return f


@figure("eq-storage")
def _():
    f = Fig(660, 320, "Terabytes against the years from now, from 0 to 12.5. A straight line, the capacity, rises from 400 to about 2,300. A curve, the demand, starts at 50, stays far below the line for eight years, then bends upward and crosses the line at 10.6 years, at about 2,000 terabytes.")
    ax = Axes(f, (70, 30, 540, 234), (0, 12.7), (0, 3300), grid=(1, 250), ticks=(2, 500), xname="", yname="", fmt=thousands)
    f.text(610, 306, "years from now", "ink", 12.5, "end")
    f.text(82, 18, "terabytes", "ink", 12.5, "start")
    ax.plot(lambda t: 400 + 150 * t, "compare", 2.2, domain=(0, 12.6))
    ax.plot(lambda t: 50 * 2 ** (t / 2), "path", 2.8, domain=(0, 12.05))
    ax.label(1.0, 1400, "capacity: 400 + 150*t*", "compare", 12.5, anchor="start")
    ax.label(11.7, 3150, "demand: 50 · 2 to the power *t*/2", "path", 12.5, anchor="end")
    ax.seg(10.64, 0, 10.64, 1996, "done", 1.4, dash=True)
    ax.dot(10.64, 1996, "done")
    ax.label(10.64, 1996, "10.6", "done", 13, anchor="end", dx=-8, dy=-8, bold=True)
    return f


@figure("eq-fish")
def _():
    f = Fig(660, 320, "The number of fish in a lake against the years, from 0 to 17. An S-shaped curve starts at 400, rises slowly, then fast, then slowly again, and flattens just below a dashed line at 12,000. It passes 6,000 after 5.6 years and 11,000 after 9.6 years.")
    ax = Axes(f, (70, 30, 540, 234), (0, 17.3), (0, 13500), grid=(1, 1000), ticks=(2, 2000), xname="", yname="", fmt=thousands)
    f.text(610, 306, "years", "ink", 12.5, "end")
    f.text(82, 18, "fish", "ink", 12.5, "start")
    ax.seg(0, 12000, 17.3, 12000, "muted", 1.6, dash=True)
    ax.label(0.3, 12000, "what the lake can feed: 12,000", "muted", 12.5, anchor="start", dy=-8)
    fish = lambda t: 12000 / (1 + 29 * math.exp(-0.6 * t))  # noqa: E731
    ax.plot(fish, "path", 2.8, domain=(0, 17))
    for t, v, name in ((5.612, 6000, "5.6 years"), (9.609, 11000, "9.6 years")):
        ax.seg(t, 0, t, v, "done", 1.3, dash=True)
        ax.seg(0, v, t, v, "done", 1.3, dash=True)
        ax.dot(t, v, "done")
        ax.label(t, v, name, "done", 13, anchor="start", dx=9, dy=16, bold=True)
    ax.dot(0, 400, "path")
    ax.label(0, 400, "400", "path", 12.5, anchor="start", dx=8, dy=-17)
    return f


@figure("eq-lakes")
def _():
    f = Fig(660, 320, "The solvent in the lower lake in micrograms per litre against the years after the spill, from 0 to 12.5. The curve starts at 0, rises steeply to its highest value of 12.7 after about a year and a half, and then falls slowly. A horizontal line at 5 meets it twice: on the way up after 0.23 years and on the way down after 6.93 years. A dashed curve, the slow term alone, starts at 20 and joins the solid curve from about 3 years on.")
    ax = Axes(f, (70, 30, 540, 234), (0, 12.7), (0, 21), grid=(1, 2.5), ticks=(2, 5), xname="", yname="")
    f.text(610, 306, "years after the spill", "ink", 12.5, "end")
    f.text(82, 18, "micrograms per litre", "ink", 12.5, "start")
    ax.seg(0, 5, 12.7, 5, "warn", 1.8)
    ax.label(12.6, 5, "the limit: 5", "warn", 12.5, anchor="end", dy=-8)
    ax.plot(lambda t: 20 * math.exp(-0.2 * t), "compare", 1.8, domain=(0, 12.6), dash=True)
    ax.plot(lambda t: 20 * (math.exp(-0.2 * t) - math.exp(-1.5 * t)), "path", 2.8, domain=(0, 12.6))
    ax.label(1.2, 17.2, "the slow term alone", "compare", 12.5, anchor="start", dx=6)
    ax.dot(0.2337, 5, "done")
    ax.label(0.2337, 5, "0.23", "done", 13, anchor="start", dx=9, dy=17, bold=True)
    ax.dot(6.931, 5, "done")
    ax.label(6.931, 5, "6.93", "done", 13, anchor="start", dx=6, dy=-10, bold=True)
    return f


# -- 4.6 power laws and scaling ---------------------------------------------------


def _ladder(f, x0, y0, title, top, bottom, top_step, bottom_step, colour):
    """Two rows of boxes with the step between neighbours written over the gaps."""
    f.text(x0, y0 - 20, title, "ink", 13.5, "start", bold=True)
    w, gap, h = 42, 16, 30
    for row, (name, values, step, tone) in enumerate((("x", top, top_step, "muted"), ("y", bottom, bottom_step, colour))):
        y = y0 + row * 74
        f.text(x0 - 14, y + h / 2, f"*{name}*", "ink", 14, "end")
        for i, v in enumerate(values):
            x = x0 + i * (w + gap)
            f.rect(x, y, w, h, tone, None, 1.6, r=4)
            f.text(x + w / 2, y + h / 2, v, "ink", 13.5)
            if i:
                f.text(x - gap / 2, y + h + 15, step, tone, 12, bold=True)
                f.line(x - gap + 2, y + h / 2, x - 3, y + h / 2, tone, 1.3, arrow=True)


@figure("pow-ladders")
def _():
    f = Fig(660, 210, "Two pairs of rows of numbers. Left, a power law, y equals x squared: x goes 1, 2, 4, 8, 16, times 2 at each step, and y goes 1, 4, 16, 64, 256, times 4 at each step. Right, an exponential, y equals 2 to the power x: x goes 0, 1, 2, 3, 4, plus 1 at each step, and y goes 1, 2, 4, 8, 16, times 2 at each step.")
    _ladder(f, 30, 44, "A power law: *y* = *x* squared", ("1", "2", "4", "8", "16"), ("1", "4", "16", "64", "256"), "×2", "×4", "path")
    _ladder(f, 364, 44, "An exponential: *y* = 2 to the power *x*", ("0", "1", "2", "3", "4"), ("1", "2", "4", "8", "16"), "+1", "×2", "compare")
    return f


@figure("pow-family")
def _():
    f = Fig(660, 340, "Four curves of the form y equals x to the power p, for x from 0 to 3.3. All pass through the point 1 and 1. For p equal to 2 the curve bends upwards and leaves the picture at x equal to 2.1. For p equal to 1 it is a straight line. For p equal to one half it rises and flattens. For p equal to minus 1 it falls from far above on the left and flattens towards the axis.")
    ax = Axes(f, (60, 24, 540, 280), (0, 3.35), (0, 4.4), grid=(0.5, 0.5), ticks=(1, 1), xname="x", yname="y")
    ax.plot(lambda x: x**2, "path", 2.8, domain=(0, 2.09))
    ax.plot(lambda x: x, "ink", 2.0, domain=(0, 3.3))
    ax.plot(lambda x: x**0.5, "done", 2.6, domain=(0, 3.3))
    ax.plot(lambda x: 1 / x, "warn", 2.6, domain=(0.228, 3.3))
    ax.dot(1, 1, "ink")
    ax.label(2.09, 4.3, "*p* = 2", "path", 13, anchor="start", dx=8, bold=True)
    ax.label(2.85, 3.25, "*p* = 1", "ink", 13, anchor="end", bold=True)
    ax.label(3.3, 3.3**0.5, "*p* = ½", "done", 13, anchor="end", dy=-10, bold=True)
    ax.label(3.3, 1 / 3.3, "*p* = −1", "warn", 13, anchor="end", dy=-17, bold=True)
    return f


def _iso(f, x, y, n_cubes, s, colour):
    """A cube of n by n by n small cubes with edge s, seen from the front right. (x, y) is the lower front left corner."""
    side = n_cubes * s
    dx, dy = 0.5 * side, -0.32 * side
    f.poly([(x, y), (x + side, y), (x + side, y - side), (x, y - side)], colour, None, 1.8, closed=True)
    f.poly([(x, y - side), (x + dx, y - side + dy), (x + side + dx, y - side + dy), (x + side, y - side)], colour, None, 1.8, closed=True)
    f.poly([(x + side, y), (x + side + dx, y + dy), (x + side + dx, y - side + dy), (x + side, y - side)], colour, None, 1.8, closed=True)
    for i in range(1, n_cubes):
        t = i * s
        f.line(x + t, y, x + t, y - side, colour, 1)
        f.line(x, y - t, x + side, y - t, colour, 1)
        f.line(x + t, y - side, x + t + dx, y - side + dy, colour, 1)
        f.line(x + dx * i / n_cubes, y - side + dy * i / n_cubes, x + side + dx * i / n_cubes, y - side + dy * i / n_cubes, colour, 1)
        f.line(x + side, y - t, x + side + dx, y - t + dy, colour, 1)
        f.line(x + side + dx * i / n_cubes, y + dy * i / n_cubes, x + side + dx * i / n_cubes, y - side + dy * i / n_cubes, colour, 1)


@figure("pow-cube")
def _():
    f = Fig(660, 250, "Left: a small square and a square with twice the side, which is divided into 4 squares of the small size. Right: a small cube and a cube with twice the edge, which is divided into 8 cubes of the small size.")
    s = 44
    y = 196
    f.rect(40, y - s, s, s, "path", None, 1.8)
    f.rect(122, y - 2 * s, 2 * s, 2 * s, "path", None, 1.8)
    f.line(122 + s, y - 2 * s, 122 + s, y, "path", 1)
    f.line(122, y - s, 122 + 2 * s, y - s, "path", 1)
    f.text(40 + s / 2, y + 20, "side 1", "ink", 12.5)
    f.text(122 + s, y + 20, "side 2", "ink", 12.5)
    f.text(125, 40, "area: 4 times", "path", 13.5, bold=True)
    _iso(f, 340, y, 1, s, "done")
    _iso(f, 440, y, 2, s, "done")
    f.text(340 + s / 2, y + 20, "edge 1", "ink", 12.5)
    f.text(440 + s, y + 20, "edge 2", "ink", 12.5)
    f.text(470, 40, "volume: 8 times", "done", 13.5, bold=True)
    f.text(470, 60, "surface: 4 times", "done", 12.5)
    return f


@figure("pow-vs-exp")
def _():
    f = Fig(660, 330, "The graphs of x squared and of 2 to the power x for x from 0 to 6.6. They cross at x equal to 2, where both are 4, and at x equal to 4, where both are 16. Between 2 and 4 the square is a little larger. After 4 the exponential pulls away: at 6 it is 64 against 36.")
    ax = Axes(f, (60, 24, 540, 262), (0, 6.75), (0, 72), grid=(1, 8), ticks=(1, 16), xname="x", yname="")
    ax.plot(lambda x: x**2, "path", 2.8, domain=(0, 6.65))
    ax.plot(lambda x: 2**x, "compare", 2.8, domain=(0, 6.15))
    for x, y in ((2, 4), (4, 16)):
        ax.dot(x, y, "ink")
    ax.label(2, 4, "equal at 2", "ink", 12.5, anchor="end", dx=-8, dy=-12)
    ax.label(4, 16, "equal at 4", "ink", 12.5, anchor="start", dx=10, dy=12)
    ax.dot(6, 36, "path")
    ax.dot(6, 64, "compare")
    ax.label(6, 36, "*x* squared: 36", "path", 13, anchor="start", dx=10, dy=14, bold=True)
    ax.label(6, 64, "2 to the power *x*: 64", "compare", 13, anchor="end", dx=-10, dy=-4, bold=True)
    return f


@figure("pow-moons")
def _():
    f = Fig(660, 320, "The time for one orbit in days against the distance from Jupiter in thousands of kilometres, for the four large moons. Io is at 422 and 1.8 days, Europa at 671 and 3.6 days, Ganymede at 1,070 and 7.2 days, Callisto at 1,883 and 16.7 days. A curve that bends upwards passes through all four. A hollow point on the curve at 1,000 marks 6.5 days.")
    ax = Axes(f, (70, 30, 540, 234), (0, 2050), (0, 19), grid=(250, 2), ticks=(500, 4), xname="", yname="", fmt=thousands)
    f.text(610, 306, "distance from Jupiter in thousands of kilometres", "ink", 12.5, "end")
    f.text(82, 18, "days for one orbit", "ink", 12.5, "start")
    ax.plot(lambda r: 1.769 * (r / 421.7) ** 1.5, "path", 2.4, domain=(0, 2030))
    for name, r, t, dx, dy, anchor in (("Io", 421.7, 1.769, 0, -12, "middle"), ("Europa", 671.1, 3.551, -8, -10, "end"), ("Ganymede", 1070.4, 7.155, -10, -8, "end"), ("Callisto", 1882.7, 16.689, -10, -6, "end")):
        ax.dot(r, t, "done")
        ax.label(r, t, name, "done", 12.5, anchor=anchor, dx=dx, dy=dy, bold=True)
    ax.dot(1000, 6.46, "warn", hollow=True)
    ax.label(1000, 6.46, "at 1,000: 6.5 days", "warn", 12.5, anchor="start", dx=10, dy=14)
    return f


@figure("pow-benchmark")
def _():
    f = Fig(660, 330, "The running time of a program in seconds against the number of rows, from 0 to 6,600. Seven measured points lie on a solid curve that bends upwards and reaches 1,139 seconds at 6,400 rows. A dashed curve through the first two points is almost a straight line and reaches only 417 seconds at 6,400 rows.")
    ax = Axes(f, (70, 30, 540, 244), (0, 6700), (0, 1250), grid=(800, 100), ticks=(1600, 200), xname="", yname="", fmt=thousands)
    f.text(610, 316, "rows", "ink", 12.5, "end")
    f.text(82, 18, "seconds", "ink", 12.5, "start")
    time = lambda rows: (50 * rows + 0.02 * rows * rows) / 1000  # noqa: E731
    p = math.log2(time(200) / time(100))
    ax.plot(lambda rows: 5.2 * (rows / 100) ** p if rows > 0 else 0, "warn", 2.0, domain=(0, 6600), dash=True)
    ax.plot(time, "path", 2.8, domain=(0, 6500))
    for rows in (100, 200, 400, 800, 1600, 3200, 6400):
        ax.dot(rows, time(rows), "done")
    ax.label(6400, time(6400), "measured: 1,139", "done", 13, anchor="end", dx=-12, dy=-2, bold=True)
    ax.label(6550, 110, "the power law from the first two points: 417", "warn", 12.5, anchor="end")
    return f


# -- 4.7 log scales -------------------------------------------------------------

# Cost of sequencing one human genome in dollars: (year, month, cost). National Human Genome
# Research Institute, "DNA Sequencing Costs: Data", table of May 2022.
_GENOME = (
    (2001, 9, 95263072), (2002, 3, 70175437), (2002, 9, 61448422), (2003, 3, 53751684), (2003, 10, 40157554), (2004, 1, 28780376),
    (2004, 4, 20442576), (2004, 7, 19934346), (2004, 10, 18519312), (2005, 1, 17534970), (2005, 4, 16159699), (2005, 7, 16180224),
    (2005, 10, 13801124), (2006, 1, 12585659), (2006, 4, 11732535), (2006, 7, 11455315), (2006, 10, 10474556), (2007, 1, 9408739),
    (2007, 4, 9047003), (2007, 7, 8927342), (2007, 10, 7147571), (2008, 1, 3063820), (2008, 4, 1352982), (2008, 7, 752080), (2008, 10, 342502),
    (2009, 1, 232735), (2009, 4, 154714), (2009, 7, 108065), (2009, 10, 70333), (2010, 1, 46774), (2010, 4, 31512), (2010, 7, 31125),
    (2010, 10, 29092), (2011, 1, 20963), (2011, 4, 16712), (2011, 7, 10497), (2011, 10, 7743), (2012, 1, 7666), (2012, 4, 5901), (2012, 7, 5985),
    (2012, 10, 6618), (2013, 1, 5671), (2013, 4, 5550), (2013, 7, 5550), (2013, 10, 5096), (2014, 1, 4008), (2014, 4, 4920), (2014, 7, 4905),
    (2014, 10, 5731), (2015, 1, 3970), (2015, 4, 4211), (2015, 7, 1363), (2015, 10, 1245), (2016, 5, 1176), (2016, 8, 1508), (2016, 11, 1356),
    (2017, 2, 1015), (2017, 5, 1333), (2017, 8, 1134), (2017, 11, 1844), (2018, 2, 1232), (2018, 5, 1463), (2018, 8, 1467), (2018, 11, 1392),
    (2019, 2, 993), (2019, 5, 606), (2019, 8, 942), (2019, 11, 695), (2020, 2, 645), (2020, 5, 702), (2020, 8, 689), (2020, 11, 512), (2021, 2, 851),
    (2021, 5, 454), (2021, 8, 562), (2021, 11, 552), (2022, 2, 525), (2022, 5, 525),
)

# Men's world records in running as listed at the end of 2026: (metres, seconds).
_RECORDS = ((100, 9.58), (200, 19.19), (400, 43.03), (800, 100.91), (1500, 206.0), (5000, 755.36), (10000, 1571.0), (21097.5, 3411.0), (42195, 7170.0))
_RECORD_P = math.log(7170 / 206) / math.log(42195 / 1500)

# People counted by the census of the United States, in millions, every ten years from 1790.
_CENSUS = (3.929, 5.308, 7.240, 9.638, 12.866, 17.069, 23.192, 31.443, 38.558, 50.189, 62.980, 76.212, 92.228, 106.022, 123.203, 132.165, 151.326, 179.323, 203.212, 226.546, 248.710, 281.422, 308.746, 331.449)


def year(v: float) -> str:
    return str(int(round(v)))


def _when(y: int, m: int) -> float:
    return y + (m - 1) / 12


def _logaxis(f, ax, axis, marks, minor=(), grid=False):
    """Ticks and labels of a log axis. The Axes holds log10 of the values along that axis."""
    for value in minor:
        v = math.log10(value)
        if axis == "y":
            if grid:
                f.line(ax.x, ax.Y(v), ax.x + ax.w, ax.Y(v), "muted", 0.35)
            f.line(ax.ax_x - 2, ax.Y(v), ax.ax_x + 2, ax.Y(v), "ink", 0.8)
        else:
            if grid:
                f.line(ax.X(v), ax.y, ax.X(v), ax.y + ax.h, "muted", 0.35)
            f.line(ax.X(v), ax.ax_y - 2, ax.X(v), ax.ax_y + 2, "ink", 0.8)
    for value, label in marks:
        v = math.log10(value)
        if axis == "y":
            f.line(ax.ax_x - 4, ax.Y(v), ax.ax_x + 4, ax.Y(v), "ink", 1)
            f.text(ax.ax_x - 9, ax.Y(v), label, "muted", 11, "end")
        else:
            f.line(ax.X(v), ax.ax_y - 4, ax.X(v), ax.ax_y + 4, "ink", 1)
            f.text(ax.X(v), ax.ax_y + 15, label, "muted", 11)


def _minor(lo: int, hi: int):
    """The values 2, 3, ..., 9 of every decade from 10^lo up to 10^hi."""
    return [k * 10.0**d for d in range(lo, hi) for k in range(2, 10)]


@figure("logs-genome-plain")
def _():
    f = Fig(660, 320, "The cost of sequencing one human genome in millions of dollars against the year, on an ordinary axis from 0 to 100 million. The curve starts at 95 million in 2001, falls steeply to about 18 million by late 2004 and to 3 million in January 2008. From 2009 to 2022 every point lies on the horizontal axis and nothing can be read.")
    ax = Axes(f, (70, 34, 540, 236), (2001, 2023), (0, 100), grid=(0, 20), ticks=(5, 20), xname="", yname="", fmt=year)
    f.text(82, 18, "cost of one genome in millions of dollars", "ink", 12.5, "start")
    f.text(610, 306, "year", "ink", 12.5, "end")
    f.poly([(ax.X(_when(y, m)), ax.Y(c / 1e6)) for y, m, c in _GENOME], "path", None, 2.2)
    for y, m, c in _GENOME:
        f.dot(ax.X(_when(y, m)), ax.Y(c / 1e6), "path", 2.3)
    ax.label(2001.67, 95.26, "September 2001: 95 million", "path", 12.5, anchor="start", dx=10, bold=True)
    ax.label(2008, 3.06, "January 2008: 3 million", "ink", 12.5, anchor="start", dx=4, dy=-18)
    ax.label(2015.5, 30, "from 2009 on, every point lies on the axis", "warn", 12.5, bold=True)
    return f


def _genome_log(rates: bool, alt: str) -> Fig:
    f = Fig(660, 360, alt)
    ax = Axes(f, (92, 34, 518, 272), (2001, 2023), (2, 8.3), grid=(0, 1), ticks=(5, 0), xname="", yname="", fmt=year)
    f.text(104, 18, "cost of one genome in dollars, on a log axis", "ink", 12.5, "start")
    f.text(610, 346, "year", "ink", 12.5, "end")
    _logaxis(f, ax, "y", ((100, "100"), (1e3, "1,000"), (1e4, "10,000"), (1e5, "100,000"), (1e6, "1 million"), (1e7, "10 million"), (1e8, "100 million")), minor=_minor(2, 8))
    pts = [(_when(y, m), math.log10(c)) for y, m, c in _GENOME]
    if rates:
        t0, v0 = pts[0]
        ax.seg(t0, v0, 2022.4, v0 - (2022.4 - t0) * math.log10(2) / 2, "compare", 1.6, dash=True)
        ax.label(2022.4, 7.15, "a cost that halves every 2 years, for comparison", "compare", 12, anchor="end")
        for (ya, ma), (yb, mb) in (((2001, 9), (2007, 10)), ((2007, 10), (2010, 1)), ((2015, 10), (2022, 5))):
            a = next(p for p, (y, m, _) in zip(pts, _GENOME) if (y, m) == (ya, ma))
            b = next(p for p, (y, m, _) in zip(pts, _GENOME) if (y, m) == (yb, mb))
            ax.seg(a[0], a[1], b[0], b[1], "done", 5)
        ax.label(2004.4, 7.75, "halves every 1.6 years", "done", 12.5, anchor="start", bold=True)
        ax.label(2010.3, 5.25, "halves every 3.7 months", "done", 12.5, anchor="start", bold=True)
        ax.label(2019, 3.42, "halves every 5.3 years", "done", 12.5, bold=True)
    f.poly([(ax.X(t), ax.Y(v)) for t, v in pts], "path", None, 1.6)
    for t, v in pts:
        f.dot(ax.X(t), ax.Y(v), "path", 2.3)
    if not rates:
        ax.label(2001.67, 7.979, "September 2001: 95 million", "path", 12.5, anchor="start", dx=16, dy=-10, bold=True)
        ax.label(2008, 6.486, "January 2008: 3 million", "ink", 12.5, anchor="start", dx=12)
        ax.label(2022.33, 2.72, "May 2022: 525", "path", 12.5, anchor="end", dx=4, dy=18, bold=True)
    return f


@figure("logs-genome-log")
def _():
    return _genome_log(False, "The same costs with a log axis for the cost: the marks 100, 1,000, 10,000 and so on up to 100 million are equally spaced. Every one of the 78 points can now be read. The points fall gently from 95 million in 2001 to 7 million in late 2007, plunge to about 8,000 by late 2011, and then fall slowly to 525 in May 2022.")


@figure("logs-genome-rates")
def _():
    return _genome_log(True, "The costs on the log axis again, with three straight stretches marked. From September 2001 to October 2007 the cost halves every 1.6 years. From October 2007 to January 2010 the line is much steeper and the cost halves every 3.7 months. From October 2015 to May 2022 the line is nearly flat and the cost halves every 5.3 years. A dashed line for a cost that halves every 2 years starts at the first point and ends near 74,000 in 2022, far above the data.")


@figure("logs-ruler")
def _():
    f = Fig(660, 236, "Two axes carry the same seven numbers 1, 2, 5, 10, 20, 50 and 100. On the plain axis from 0 to 100, the numbers 1, 2 and 5 crowd together at the left end and equal steps add 20. On the log axis from 1 to 100 the seven numbers are spread out: the step from 1 to 2 is as long as the step from 10 to 20, and the step from 1 to 10 is as long as the step from 10 to 100.")
    x0, w = 60, 540
    f.text(x0, 22, "plain axis: equal steps add the same amount", "ink", 13, "start", bold=True)
    f.line(x0, 62, x0 + w + 12, 62, "ink", 1.5, arrow=True)
    for v in range(0, 101, 20):
        f.line(x0 + v * w / 100, 58, x0 + v * w / 100, 66, "ink", 1)
        f.text(x0 + v * w / 100, 78, str(v), "muted", 11)
    for v in (1, 2, 5, 10, 20, 50, 100):
        f.dot(x0 + v * w / 100, 62, "path", 4)
    f.text(x0 + 16, 44, "1, 2 and 5", "path", 12, "start")
    f.brace(x0 + 20 * w / 100, x0 + 40 * w / 100, 62, "", "warn", below=False)
    f.text(x0 + 30 * w / 100, 44, "+20", "warn", 12.5, bold=True)
    f.brace(x0 + 60 * w / 100, x0 + 80 * w / 100, 62, "", "warn", below=False)
    f.text(x0 + 70 * w / 100, 44, "+20", "warn", 12.5, bold=True)
    f.text(x0, 116, "log axis: equal steps multiply by the same factor", "ink", 13, "start", bold=True)
    X = lambda v: x0 + math.log10(v) * w / 2  # noqa: E731
    f.line(x0, 160, x0 + w + 12, 160, "ink", 1.5, arrow=True)
    for v in (1, 2, 5, 10, 20, 50, 100):
        f.line(X(v), 156, X(v), 164, "ink", 1)
        f.text(X(v), 176, str(v), "muted", 11)
        f.dot(X(v), 160, "path", 4)
    for a, b in ((1, 2), (10, 20)):
        f.brace(X(a), X(b), 160, "", "warn", below=False)
        f.text((X(a) + X(b)) / 2, 142, "×2", "warn", 12.5, bold=True)
    for a, b in ((1, 10), (10, 100)):
        f.brace(X(a) + 3, X(b) - 3, 192, "×10", "done", below=True)
    return f


@figure("logs-decade")
def _():
    f = Fig(660, 214, "One decade of a log axis, from 1,000 to 10,000, drawn large. Above each mark is its share of the way across: 2,000 sits at 0.30, 3,000 at 0.48, 4,000 at 0.60, 5,000 at 0.70, 6,000 at 0.78, 7,000 at 0.85, 8,000 at 0.90 and 9,000 at 0.95. The halfway point is 3,162, not 5,500. Two values are marked: 1,245 near the left end at 0.10 and 7,743 at 0.89.")
    x0, w, y = 50, 560, 104
    X = lambda v: x0 + math.log10(v / 1000) * w  # noqa: E731
    f.text(x0, 24, "share of the way across the decade", "muted", 12, "start")
    f.text(x0 + w / 2, 150, "value, in thousands", "muted", 12)
    f.line(x0, y, x0 + w, y, "ink", 1.5)
    shares = ("0", "0.30", "0.48", "0.60", "0.70", "0.78", "0.85", "0.90", "0.95", "1")
    for k in range(1, 11):
        f.line(X(k * 1000), y - 7, X(k * 1000), y + 7, "ink", 1.2)
        f.text(X(k * 1000), y + 20, str(k), "ink", 12)
        f.text(X(k * 1000), y - 20 - (13 if k in (7, 9) else 0), shares[k - 1], "muted", 11)
    half = x0 + w / 2
    f.line(half, y - 44, half, y + 7, "warn", 1.6, dash=True)
    f.text(half, y - 56, "halfway is 3,162, not 5,500", "warn", 12.5, bold=True)
    for v, label, anchor, dx in ((1245, "1,245 sits at 0.10", "start", -6), (7743, "7,743 sits at 0.89", "end", 6)):
        f.dot(X(v), y, "done", 4.5)
        f.line(X(v), y + 8, X(v), y + 64, "done", 1, dash=True)
        f.text(X(v) + dx, y + 78, label, "done", 12.5, anchor, bold=True)
    return f


@figure("logs-records")
def _():
    f = Fig(660, 420, "A log-log plot of the men's world record time in seconds against the distance in metres, for nine distances from 100 metres to the marathon. Both axes have decades of the same length. The points look as if they lie on one straight line. A line is drawn through the 1500 metres and the marathon: it runs 1.449 decades across and rises 1.542 decades, so its slope is 1.064. Carried back as a dashed line, it passes above the points for 100, 200 and 400 metres.")
    ax = Axes(f, (96, 40, 313.5, 341), (1.85, 4.7), (0.8, 3.9), grid=(1, 1), ticks=0, xname="", yname="")
    _logaxis(f, ax, "x", ((100, "100 m"), (1000, "1 km"), (10000, "10 km")), minor=[v for v in _minor(1, 5) if 71 < v < 50000], grid=True)
    _logaxis(f, ax, "y", ((10, "10 s"), (100, "100 s"), (1000, "1,000 s")), minor=[v for v in _minor(0, 4) if 6.4 < v < 7900], grid=True)
    f.text(96, 18, "record time, log axis", "ink", 12.5, "start")
    f.text(409, 410, "distance, log axis", "ink", 12.5, "end")
    line = lambda u: math.log10(206) + _RECORD_P * (u - math.log10(1500))  # noqa: E731
    ax.seg(2, line(2), math.log10(1500), math.log10(206), "path", 1.8, dash=True)
    ax.seg(math.log10(1500), math.log10(206), math.log10(42195), math.log10(7170), "path", 2.6)
    ax.seg(math.log10(1500), math.log10(206), math.log10(42195), math.log10(206), "warn", 1.2, dash=True)
    ax.seg(math.log10(42195), math.log10(206), math.log10(42195), math.log10(7170), "warn", 1.2, dash=True)
    ax.label(3.9, math.log10(206), "1.449 decades across", "warn", 12, dy=14)
    ax.label(math.log10(42195), 3.05, "1.542", "warn", 12, anchor="end", dx=-6)
    ax.label(math.log10(42195), 2.92, "up", "warn", 12, anchor="end", dx=-6)
    for d, t in _RECORDS:
        ax.dot(math.log10(d), math.log10(t), "done")
    ax.label(2, math.log10(9.58), "100 m", "done", 12, anchor="start", dx=10, dy=8)
    ax.label(math.log10(1500), math.log10(206), "1500 m", "done", 12, anchor="end", dx=-10, dy=-6)
    ax.label(math.log10(42195), math.log10(7170), "marathon", "done", 12, anchor="end", dx=-10, dy=-8)
    f.text(440, 60, "The records", "ink", 13, "start", bold=True)
    rows = (("100 m", "9.58 s"), ("200 m", "19.19 s"), ("400 m", "43.03 s"), ("800 m", "1:40.91"), ("1500 m", "3:26.00"), ("5000 m", "12:35.36"), ("10,000 m", "26:11.00"), ("half marathon", "56:51"), ("marathon", "1:59:30"))
    for i, (name, time) in enumerate(rows):
        f.text(440, 86 + i * 22, name, "muted", 12.5, "start")
        f.text(636, 86 + i * 22, time, "ink", 12.5, "end", mono=True)
    f.text(440, 306, "slope of the line:", "path", 12.5, "start")
    f.text(440, 326, "1.542 ÷ 1.449 = 1.064", "path", 13, "start", bold=True)
    return f


@figure("logs-three-papers")
def _():
    f = Fig(660, 262, "Three small plots of the same two curves: the power law y = 3 x squared and the exponential y = 1.5 times 2 to the x, for x from 1 to 8. On plain paper both curves bend upward. With a log axis for y only, the exponential is a straight line and the power law bends over. With log axes for both x and y, the power law is a straight line and the exponential bends upward.")
    power = lambda x: 3 * x * x  # noqa: E731
    expo = lambda x: 1.5 * 2**x  # noqa: E731
    boxes = ((48, "plain paper", "both bend"), (263, "log axis for *y*", "the exponential is straight"), (478, "log axes for *x* and *y*", "the power law is straight"))
    for i, (x, title, verdict) in enumerate(boxes):
        f.text(x + 80, 22, title, "ink", 13, bold=True)
        if i == 0:
            ax = Axes(f, (x, 48, 160, 160), (0, 8.4), (0, 400), grid=0, ticks=0, xname="", yname="")
            ax.plot(power, "path", 2.4, domain=(1, 8))
            ax.plot(expo, "compare", 2.4, domain=(1, 8))
            ax.label(8.3, 36, "power law", "path", 12, anchor="end")
            ax.label(6.1, 330, "exponential", "compare", 12, anchor="end", dx=-6)
        elif i == 1:
            ax = Axes(f, (x, 48, 160, 160), (0, 8.4), (0, 2.7), grid=0, ticks=0, xname="", yname="")
            ax.plot(lambda v: math.log10(power(v)), "path", 2.4, domain=(1, 8))
            ax.plot(lambda v: math.log10(expo(v)), "compare", 2.4, domain=(1, 8))
        else:
            ax = Axes(f, (x, 48, 160, 160), (-0.06, 0.95), (0, 2.7), grid=0, ticks=0, xname="", yname="")
            ax.plot(lambda u: math.log10(power(10**u)), "path", 2.4, domain=(0, math.log10(8)))
            ax.plot(lambda u: math.log10(expo(10**u)), "compare", 2.4, domain=(0, math.log10(8)))
        f.text(x + 80, 236, verdict, "ink", 12.5)
    return f


def _census(later: bool, alt: str) -> Fig:
    line = lambda yr: math.log10(3.929) + (yr - 1790) * math.log10(31.443 / 3.929) / 70  # noqa: E731
    if not later:
        f = Fig(660, 366, alt)
        ax = Axes(f, (80, 34, 530, 280), (1790, 1863), (math.log10(3), math.log10(42)), grid=(10, 0), ticks=(10, 0), xname="", yname="", fmt=year)
        marks = [(v, str(v)) for v in (3, 4, 5, 6, 8, 10, 20, 30, 40)]
        for v in (3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40):
            f.line(ax.x, ax.Y(math.log10(v)), ax.x + ax.w, ax.Y(math.log10(v)), "muted", 0.6)
        _logaxis(f, ax, "y", marks)
        ax.seg(1790, line(1790), 1860, line(1860), "path", 2.4)
        for i in range(8):
            ax.dot(1790 + 10 * i, math.log10(_CENSUS[i]), "done")
        f.text(92, 18, "people in millions, on a log axis", "ink", 12.5, "start")
        f.text(610, 352, "year of the census", "ink", 12.5, "end")
        return f
    f = Fig(660, 380, alt)
    ax = Axes(f, (80, 34, 530, 292), (1790, 2026), (math.log10(3), 3.72), grid=(0, 1), ticks=(50, 0), xname="", yname="", fmt=year)
    _logaxis(f, ax, "y", ((10, "10"), (100, "100"), (1000, "1,000")), minor=[v for v in _minor(0, 4) if 3 < v < 5200])
    ax.seg(1860, line(1860), 2020, line(2020), "warn", 2, dash=True)
    ax.seg(1790, line(1790), 1860, line(1860), "path", 2.6)
    for i, people in enumerate(_CENSUS):
        ax.dot(1790 + 10 * i, math.log10(people), "done", size=13)
    ax.dot(2020, line(2020), "warn", hollow=True)
    ax.label(2020, line(2020), "the line carried on: 3,700 million", "warn", 12.5, anchor="end", dx=-12, bold=True)
    ax.label(2020, math.log10(331.449), "counted in 2020: 331 million", "done", 12.5, anchor="end", dx=6, dy=58, bold=True)
    ax.label(1838, line(1838), "the line through 1790 and 1860", "path", 12.5, anchor="start", dx=8, dy=18)
    f.text(92, 18, "people in millions, on a log axis", "ink", 12.5, "start")
    f.text(610, 366, "year of the census", "ink", 12.5, "end")
    return f


@figure("logs-census")
def _():
    return _census(False, "The people counted by the first eight censuses of the United States, 1790 to 1860, in millions on a log axis with marks at 3, 4, 5, 6, 8, 10, 20, 30 and 40. The eight points lie close to one straight line that starts just below 4 in 1790 and ends just above 30 in 1860.")


@figure("logs-census-later")
def _():
    return _census(True, "All twenty-four censuses from 1790 to 2020 on a log axis from 3 million to 5,000 million. The line through 1790 and 1860 fits the first eight points. Carried on as a dashed line it reaches about 3,700 million in 2020. The points after 1860 fall further and further below it and reach 331 million in 2020.")


@figure("logs-geiger")
def _():
    f = Fig(660, 356, "Counts per minute against time in minutes, on a log axis for the counts. The counts as measured start at 1,540 and bend: they flatten out towards a dashed level at 40, the background. With the background of 40 taken away, the points lie on a straight line from 1,500 at the start down to 7 at 20 minutes.")
    ax = Axes(f, (80, 34, 530, 270), (0, 21), (0.6, 3.4), grid=(2, 1), ticks=(2, 0), xname="", yname="", fmt=year)
    _logaxis(f, ax, "y", ((10, "10"), (100, "100"), (1000, "1,000")), minor=[v for v in _minor(0, 4) if 4 < v < 2500])
    f.text(92, 18, "counts per minute, on a log axis", "ink", 12.5, "start")
    f.text(610, 342, "minutes", "ink", 12.5, "end")
    net = lambda t: 1500 * 2 ** (-t / 2.55)  # noqa: E731
    ax.seg(0, math.log10(40), 20.6, math.log10(40), "muted", 1.4, dash=True)
    ax.label(0.4, math.log10(40), "background: 40", "muted", 12, anchor="start", dy=13)
    ax.plot(lambda t: math.log10(net(t) + 40), "warn", 2.2, domain=(0, 20.4))
    ax.plot(lambda t: math.log10(net(t)), "done", 2.2, domain=(0, 20.4))
    for t in (0, 2, 4, 6, 8, 10, 12, 14, 16, 20):
        ax.dot(t, math.log10(round(net(t)) + 40), "warn")
        ax.dot(t, math.log10(round(net(t))), "done")
    ax.label(13, math.log10(net(13) + 40), "as counted: it bends", "warn", 12.5, anchor="start", dx=4, dy=-16, bold=True)
    ax.label(9, math.log10(net(9)), "background taken away: straight", "done", 12.5, anchor="end", dx=-12, dy=14, bold=True)
    return f


@figure("logs-speed")
def _():
    f = Fig(660, 330, "The average speed of each world record in metres per second against the distance on a log axis. The speed is 10.4 for 100 and 200 metres, drops to 9.3 at 400 metres, 7.9 at 800 metres and 7.3 at 1500 metres, and then slides slowly to 5.9 for the marathon. The power law fitted from 1500 metres to the marathon follows the last five points and passes far below the three sprints.")
    ax = Axes(f, (80, 34, 530, 240), (2, 4.75), (5, 11), grid=(0, 1), ticks=(0, 1), xname="", yname="", fmt=year)
    _logaxis(f, ax, "x", ((100, "100 m"), (1000, "1 km"), (10000, "10 km")), minor=[v for v in _minor(2, 5) if v < 56000])
    f.text(92, 18, "average speed in metres per second", "ink", 12.5, "start")
    f.text(610, 316, "distance, log axis", "ink", 12.5, "end")
    law = lambda u: 10**u / (206 * (10**u / 1500) ** _RECORD_P)  # noqa: E731
    ax.plot(law, "path", 1.8, domain=(2, math.log10(1500)), dash=True)
    ax.plot(law, "path", 2.6, domain=(math.log10(1500), math.log10(42195)))
    for d, t in _RECORDS:
        ax.dot(math.log10(d), d / t, "done")
    ax.label(math.log10(200), 10.42, "100 m and 200 m: 10.4", "done", 12.5, anchor="start", dx=12, bold=True)
    ax.label(math.log10(800), 7.93, "800 m: 7.9", "done", 12.5, anchor="start", dx=10, dy=-6)
    ax.label(math.log10(42195), 5.885, "marathon: 5.9", "done", 12.5, anchor="end", dx=-6, dy=18, bold=True)
    ax.label(2.05, 6.9, "the long-race law, carried back", "path", 12.5, anchor="start")
    return f


@figure("logs-knee")
def _():
    f = Fig(660, 350, "A log-log plot of the running time 50 n plus 0.02 n squared in milliseconds against the number of rows n, from 10 to a million. For small n the curve follows a dashed line of slope 1. For large n it follows a dashed line of slope 2. The two dashed lines cross at 2,500 rows, and there the curve bends from the one slope to the other.")
    ax = Axes(f, (96, 34, 500, 262), (1, 6.1), (2.4, 10.6), grid=(1, 1), ticks=0, xname="", yname="")
    _logaxis(f, ax, "x", ((10, "10"), (100, "100"), (1000, "1,000"), (1e4, "10,000"), (1e5, "100,000"), (1e6, "1 million")))
    _logaxis(f, ax, "y", ((1e3, "1,000"), (1e6, "1 million"), (1e9, "1,000 million")))
    f.text(108, 18, "milliseconds, log axis", "ink", 12.5, "start")
    f.text(610, 336, "rows, log axis", "ink", 12.5, "end")
    ax.plot(lambda u: math.log10(50) + u, "compare", 1.8, domain=(1, 5.6), dash=True)
    ax.plot(lambda u: math.log10(0.02) + 2 * u, "new", 1.8, domain=(2.1, 6), dash=True)
    ax.plot(lambda u: math.log10(50 * 10**u + 0.02 * 10 ** (2 * u)), "path", 2.8, domain=(1, 6))
    knee = math.log10(2500)
    ax.dot(knee, math.log10(250000), "warn")
    ax.label(knee, math.log10(250000), "the knee: 2,500 rows", "warn", 12.5, anchor="end", dx=-12, dy=-8, bold=True)
    ax.label(1.9, math.log10(50) + 1.9, "slope 1", "compare", 12.5, anchor="end", dx=-10, dy=-8, bold=True)
    ax.label(5.4, math.log10(0.02) + 10.8, "slope 2", "new", 12.5, anchor="end", dx=-12, dy=-6, bold=True)
    ax.label(5.3, math.log10(50) + 5.3, "50 *n* alone", "compare", 12, anchor="start", dx=4, dy=14)
    ax.label(2.5, math.log10(0.02) + 5, "0.02 *n*² alone", "new", 12, anchor="start", dx=10, dy=6)
    return f


# -- mixed practice -------------------------------------------------------------


@figure("mix4-users")
def _():
    f = Fig(660, 356, "A chart of the users of a service against the months since its launch, from 0 to 22, with a log axis for the users from 1,000 to above a million. The chart is one straight rising line. It crosses the first small mark above 1,000 at month 0 and the first small mark above 100,000 at month 20.")
    ax = Axes(f, (92, 34, 518, 268), (0, 22.5), (3, 6.25), grid=(2, 1), ticks=(2, 0), xname="", yname="", fmt=year)
    _logaxis(f, ax, "y", ((1e3, "1,000"), (1e4, "10,000"), (1e5, "100,000"), (1e6, "1 million")), minor=[v for v in _minor(3, 7) if v < 1.7e6], grid=True)
    f.text(104, 18, "users, on a log axis", "ink", 12.5, "start")
    f.text(610, 342, "months since the launch", "ink", 12.5, "end")
    ax.plot(lambda t: math.log10(2000) + t / 10, "path", 2.8, domain=(0, 22.2))
    return f


@figure("mix4-cropped")
def _():
    f = Fig(660, 250, "Left: a screenshot of a plot with one straight rising line. The numbers on both axes have been cut off. Right: the same line with the numbers restored. The marks on the horizontal axis read 1, 2 and 3 and are equally spaced. The marks on the vertical axis read 10, 100 and 1,000 and are equally spaced.")
    for i, (x, title) in enumerate(((60, "the screenshot"), (380, "with the marks restored"))):
        f.text(x + 110, 22, title, "ink", 13, bold=True)
        ax = Axes(f, (x, 50, 220, 150), (0, 3.6), (0, 3.6), grid=0, ticks=0, xname="", yname="")
        ax.seg(0.3, 0.3, 3.4, 3.4, "path", 2.8)
        if i == 1:
            for k, label in ((1, "10"), (2, "100"), (3, "1,000")):
                f.line(ax.ax_x - 4, ax.Y(k), ax.ax_x + 4, ax.Y(k), "ink", 1)
                f.text(ax.ax_x - 9, ax.Y(k), label, "muted", 11, "end")
                f.line(ax.X(k), ax.ax_y - 4, ax.X(k), ax.ax_y + 4, "ink", 1)
                f.text(ax.X(k), ax.ax_y + 15, str(k), "muted", 11)
    return f


# -- paper lab: Moore 1965 and Faloutsos 1999 -------------------------------------

# Figure 3 of Moore's paper, read from the print: the year and the height of each point.
_MOORE = ((1959, 0.0), (1962, 2.8), (1963, 4.2), (1964, 4.9), (1965, 6.0))

# Figure 1 of Moore's paper, read from the print. For each curve: its lowest point, its
# left end and its right end as (log10 of the components, log10 of the relative cost),
# and the power with which the right branch rises.
_MOORE_COSTS = {
    "1962": ((math.log10(11), math.log10(9000)), (0.383, 4.457), (1.495, 4.512), 2.0),
    "1965": ((math.log10(50), math.log10(600)), (0.383, 3.775), (2.316, 3.86), 2.0),
    "1970": ((3.0, math.log10(32)), (0.36, 3.163), (4.425, 3.062), 2.5),
}

# The three snapshots of Faloutsos, Faloutsos and Faloutsos: name, nodes, edges, largest
# outdegree, and the constant and the exponent of the line fitted to the rank plot.
_INTERNET = (
    ("November 1997", 3015, 5156, 590, 6.34763, -0.811392),
    ("April 1998", 3530, 6432, 745, 6.62082, -0.821274),
    ("December 1998", 4389, 8256, 979, 6.16576, -0.74496),
)


def _cost_curve(low, left, right, q):
    """A curve on log-log paper that falls from `left` to its lowest point and rises to `right`."""
    (u0, v0), (ul, vl), (ur, vr) = low, left, right
    a = (vl - v0) / (u0 - ul) ** 1.7
    b = (vr - v0) / (ur - u0) ** q
    return lambda u: v0 + (a * (u0 - u) ** 1.7 if u < u0 else b * (u - u0) ** q)


def _moore(minima: bool, alt: str) -> Fig:
    f = Fig(660, 400, alt)
    ax = Axes(f, (70, 34, 540, 320), (1958.5, 1975.5), (0, 16.6), grid=(1, 1), ticks=(1, 1), xname="", yname="", fmt=year)
    f.text(82, 18, "log₂ of the number of components per integrated function", "ink", 12.5, "start")
    f.text(610, 388, "year", "ink", 12.5, "end")
    ax.seg(1965, 6, 1975, 16, "path", 2.2, dash=True)
    curve(ax, _MOORE, "path", 2.6)
    for t, v in _MOORE:
        ax.dot(t, v, "path")
    if not minima:
        ax.label(1970.6, 9.2, "the dashed part holds no points", "muted", 12.5, anchor="start")
    if minima:
        for t, c in ((1962, 11), (1965, 50), (1970, 1000)):
            ax.dot(t, math.log2(c), "warn", hollow=True)
        ax.label(1962, math.log2(11), "11", "warn", 12.5, anchor="end", dx=-9, dy=-8, bold=True)
        ax.label(1965, math.log2(50), "50", "warn", 12.5, anchor="start", dx=10, dy=10, bold=True)
        ax.label(1970, math.log2(1000), "1,000", "warn", 12.5, anchor="start", dx=10, dy=10, bold=True)
        ax.label(1960.2, 13.6, "rings: the lowest points of the three cost curves", "warn", 12.5, anchor="start", bold=True)
    return f


@figure("lab4-moore-line")
def _():
    return _moore(False, "Moore's third figure, redrawn. The horizontal axis shows the years 1959 to 1975. The vertical axis shows the logarithm to base 2 of the number of components per integrated function, from 0 to 16. Five points are joined by a solid line: 1959 at 0, 1962 at 2.8, 1963 at 4.2, 1964 at 4.9 and 1965 at 6. From the last point a dashed straight line runs on to 16 in the year 1975.")


@figure("lab4-moore-both")
def _():
    return _moore(True, "Moore's third figure with three rings added. The rings show the number of components at the lowest point of each cost curve of his first figure: 11 in 1962 at the height 3.5, 50 in 1965 at the height 5.6, and 1,000 in 1970 at the height 10. The ring of 1962 lies above the plotted point of that year, the ring of 1965 a little below the point, and the ring of 1970 one unit below the dashed line.")


@figure("lab4-moore-costs")
def _():
    f = Fig(660, 430, "Moore's first figure, redrawn on log-log paper. The horizontal axis shows the number of components per integrated circuit from 1 to 100,000, the vertical axis the relative manufacturing cost per component from 1 to 100,000. Three curves, each shaped like a hanging chain, are marked 1962, 1965 and 1970. Each falls from the upper left, reaches a lowest point and rises again. The lowest points are at about 11 components and a cost of 9,000 for 1962, 50 components and 600 for 1965, and 1,000 components and 32 for 1970.")
    ax = Axes(f, (96, 40, 340, 340), (0, 5), (0, 5), grid=(1, 1), ticks=0, xname="", yname="")
    marks = ((1, "1"), (10, "10"), (100, "100"), (1e3, "1,000"), (1e4, "10⁴"), (1e5, "10⁵"))
    _logaxis(f, ax, "x", marks, minor=_minor(0, 5), grid=True)
    _logaxis(f, ax, "y", marks, minor=_minor(0, 5), grid=True)
    f.text(96, 18, "relative manufacturing cost per component", "ink", 12.5, "start")
    f.text(436, 414, "components per integrated circuit", "ink", 12.5, "end")
    for name, (low, left, right, q) in _MOORE_COSTS.items():
        ax.plot(_cost_curve(low, left, right, q), "path", 2.6, domain=(left[0], right[0]))
        ax.dot(low[0], low[1], "done")
        ax.label(right[0], right[1], name, "path", 13, anchor="start", dx=7, bold=True)
    f.text(458, 70, "Redrawn from the print.", "ink", 12.5, "start")
    f.text(458, 92, "The dots are this page's", "muted", 12.5, "start")
    f.text(458, 110, "addition. Each marks the", "muted", 12.5, "start")
    f.text(458, 128, "lowest point of a curve.", "muted", 12.5, "start")
    f.text(458, 164, "Both axes are log axes", "muted", 12.5, "start")
    f.text(458, 182, "with decades of the", "muted", 12.5, "start")
    f.text(458, 200, "same length.", "muted", 12.5, "start")
    return f


@figure("lab4-rank")
def _():
    f = Fig(660, 262, "Three small log-log plots side by side, for November 1997, April 1998 and December 1998. Each shows the outdegree from 1 to 1,000 against the rank from 1 to 10,000 and holds one falling straight line, the line that the paper fitted. A ring at rank 1 marks the largest outdegree in the paper's table. In the first two plots the ring sits on the start of the line, at 590 and 745. In the third plot the ring, at 979, sits clearly above the start of the line, which begins at 476.")
    for i, (name, nodes, _, top, a, r) in enumerate(_INTERNET):
        x = 56 + i * 204
        ax = Axes(f, (x, 44, 180, 148.5), (0, 4), (0, 3.3), grid=(1, 1), ticks=0, xname="", yname="")
        _logaxis(f, ax, "x", ((1, "1"), (10, "10"), (100, "100"), (1e3, "1,000"), (1e4, "")))
        _logaxis(f, ax, "y", ((1, "1"), (10, "10"), (100, "100"), (1e3, "1,000")))
        f.text(x + 90, 24, name, "ink", 13, bold=True)
        end = min(math.log10(nodes), -a / math.log(10) / r)
        ax.seg(0, a / math.log(10), end, a / math.log(10) + r * end, "path", 2.6)
        ax.dot(0, math.log10(top), "warn", hollow=True)
        ax.label(0, math.log10(top), f"largest: {top}", "warn", 12, anchor="start", dx=10, dy=-4, bold=True)
        ax.label(2.0, 2.05, f"slope {r:.2f}".replace("-", "−"), "path", 12, anchor="start")
    f.text(56, 246, "outdegree against rank, both on log axes. Line: the paper's fit. Ring: the largest outdegree in its Table 6.", "muted", 12, "start")
    return f


@figure("lab4-hops")
def _():
    f = Fig(660, 300, "Left: a ring of sixteen nodes. One node is marked as the start. The two nodes next to it are within 1 hop and the two after those within 2 hops, so 3 nodes lie within 1 hop and 5 within 2 hops. Right: a square grid of nodes. Around a marked start node, the nodes within 1 hop form a small diamond of 5, those within 2 hops a diamond of 13, and those within 3 hops a diamond of 25.")
    cx, cy, rad = 150, 150, 92
    pts = [(cx + rad * math.sin(2 * math.pi * k / 16), cy - rad * math.cos(2 * math.pi * k / 16)) for k in range(16)]
    f.poly(pts, "muted", None, 1.4, closed=True)
    for k, (px, py) in enumerate(pts):
        hop = min(k, 16 - k)
        f.dot(px, py, ("warn", "path", "done")[hop] if hop <= 2 else "muted", 6 if hop == 0 else 5)
    f.text(cx, cy - 12, "a ring", "ink", 13, bold=True)
    f.text(cx, cy + 8, "within 1 hop: 3", "path", 12.5)
    f.text(cx, cy + 26, "within 2 hops: 5", "done", 12.5)
    gx, gy, step = 330, 30, 30
    for i in range(9):
        f.line(gx, gy + i * step, gx + 8 * step, gy + i * step, "muted", 0.8)
        f.line(gx + i * step, gy, gx + i * step, gy + 8 * step, "muted", 0.8)
    for i in range(9):
        for j in range(9):
            hop = abs(i - 4) + abs(j - 4)
            colour = ("warn", "path", "done", "compare")[hop] if hop <= 3 else "muted"
            f.dot(gx + i * step, gy + j * step, colour, 6 if hop == 0 else (5 if hop <= 3 else 3))
    f.text(596, 60, "a grid", "ink", 13, "start", bold=True)
    f.text(596, 84, "1 hop: 5", "path", 12.5, "start")
    f.text(596, 104, "2 hops: 13", "done", 12.5, "start")
    f.text(596, 124, "3 hops: 25", "compare", 12.5, "start")
    return f


@figure("lab4-diameter")
def _():
    f = Fig(660, 330, "A log-log plot of the number of pairs of nodes within h hops against h, for December 1998. A rising straight line starts at 20,901 pairs for 1 hop and has the slope 4.71. A horizontal line marks the largest possible number of pairs, about 19.3 million. The two lines cross at 4.26 hops, which is marked as the effective diameter. The decades of the two axes do not have the same length.")
    ax = Axes(f, (96, 40, 500, 236), (-0.04, 1.02), (4, 7.7), grid=0, ticks=0, xname="", yname="")
    _logaxis(f, ax, "x", tuple((h, str(h)) for h in range(1, 11)), grid=False)
    _logaxis(f, ax, "y", ((1e4, "10,000"), (1e5, "100,000"), (1e6, "1 million"), (1e7, "10 million")), minor=[v for v in _minor(4, 8) if v < 5e7], grid=True)
    f.text(96, 18, "pairs of nodes within h hops, log axis", "ink", 12.5, "start")
    f.text(596, 316, "hops h, log axis", "ink", 12.5, "end")
    c, top, slope = math.log10(20901), math.log10(4389**2), 4.71
    meet = (top - c) / slope
    ax.seg(0, top, 1.02, top, "compare", 2.2)
    ax.seg(0, c, meet, top, "path", 2.8)
    ax.seg(meet, top, meet + 0.05, top + 0.05 * slope, "path", 1.6, dash=True)
    ax.seg(meet, 4, meet, top, "warn", 1.4, dash=True)
    ax.dot(0, c, "path")
    ax.dot(meet, top, "warn")
    ax.label(0, c, "1 hop: N + 2E = 20,901", "path", 12.5, anchor="start", dx=10, dy=8)
    ax.label(0.3, 5.85, "slope 4.71", "path", 12.5, anchor="end", dx=-12, bold=True)
    ax.label(0.99, top, "all pairs: N² = 19,263,321", "compare", 12.5, anchor="end", dy=15)
    ax.label(meet, 4.5, "4.26 hops", "warn", 12.5, anchor="start", dx=8, bold=True)
    return f
