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
    ax.label(60, 20 + 70 * 0.8**12, "the gap to the room shrinks: 25", "path", 12.5, anchor="end", dx=-6, dy=-22)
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
    ax.label(9.4, 7.0, "both sides exist: *x* > 6", "path", 12.5, anchor="start")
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
